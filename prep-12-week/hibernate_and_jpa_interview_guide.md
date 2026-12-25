# V03 · Hibernate and JPA Interview Preparation Guide

| Topic | Title | Rating | Questions | Status |
|---|---|---|---|---|
| [**HB1**](#hb1) | Persistence context and lifecycle | ★★★ Must have | 4 | Ready |
| [**HB2**](#hb2) | Mappings and keys | ★★★ Must have | 4 | Ready |
| [**HB3**](#hb3) | Performance | ★★★ Must have | 4 | Ready |
| [**HB4**](#hb4) | Locking and concurrency | ★★★ Must have | 3 | Ready |
| [**HB5**](#hb5) | Envers, soft delete and multi-tenancy | ★★ Should have | 3 | Ready |
| [**HB6**](#hb6) | Beyond Hibernate | ★ Good to have | 2 | Ready |
| [**HBQ**](#hbq) | Self-check quiz | ★★ Should have | 8 | Ready |

---

<a id="hb1"></a>

## HB1 · Persistence context and lifecycle (★★★ Must have)

<a id="hb1-1"></a>

#### HB1.1 · ★★★ · What is the Persistence Context (First-Level Cache), and how do the four JPA entity states transition (`persist`, `merge`, `remove`, `detach`)?

> **SHORT ANSWER**
>
> **The Persistence Context (`EntityManager` / Hibernate `Session`) is a short-lived, transaction-scoped identity map (1st-level cache) that guarantees at most one Java object instance per database row `(EntityClass, @Id)` and buffers SQL writes until flush time (transactional write-behind).** Entities move across four states: **Transient** (new in Java, unknown to DB), **Managed** (tracked by the context; field mutations auto-sync to DB via dirty checking), **Detached** (previously managed, context closed or evicted), and **Removed** (scheduled for `DELETE` on flush).

**DETAILED ANSWER**

Think of the `EntityManager` not as a stateless DAO, but as an **in-memory unit-of-work state machine**.

```text
  new Entity() ──► [ TRANSIENT ]
                       │
                 em.persist(e)
                       ▼
      em.find() ──► [ MANAGED ] ◄──── returns managed copy ──── em.merge(detached)
                    │         │                                        ▲
         em.remove()│         │ em.detach(e) / em.clear() / em.close() │
                    ▼         ▼                                        │
               [ REMOVED ]  [ DETACHED ] ──────────────────────────────┘
```

**Core Guarantees of the Persistence Context**

1. **Repeatable Read Identity (`a == b`):** Calling `em.find(Account.class, 1L)` three times inside the same transaction executes **1 SQL `SELECT`** and returns the **exact same Java object reference** (`acc1 == acc2`).
2. **Automatic Dirty Checking:** When a `Managed` entity's fields change, Hibernate compares its current field values against the **loaded state snapshot** stored inside the `PersistenceContext` at flush time, generating an `UPDATE` automatically without calling `persist()` or `save()`.
3. **Transactional Write-Behind:** `em.persist()` or `em.remove()` tries to delay executing SQL `INSERT`/`UPDATE`/`DELETE` statements as late as possible (until flush) so Hibernate can reorder statements (avoiding foreign-key violations) and combine JDBC batches. *(Exception: `GenerationType.IDENTITY` breaks write-behind on `persist()`—see [HB2.1](#hb2-1)).*

**The `persist()` vs `merge()` Trap**
- **`em.persist(transientEntity)`:** Transitions the **exact instance you passed in** from `Transient` to `Managed`. Calling `persist()` on a `Detached` entity throws `EntityExistsException` or `PersistentObjectException`!
- **`Entity managedCopy = em.merge(detachedEntity)`:** Looks up the ID in the current `PersistenceContext` (loading it via `SELECT` from the DB if not already cached!), copies field values from `detachedEntity` onto the `managedCopy`, and returns `managedCopy`. **Crucial catch:** The original `detachedEntity` argument remains **Detached**! Any mutations made to `detachedEntity` *after* calling `em.merge(detachedEntity)` are silently lost!

```java
// Classic merge() bug vs correct usage
void updateEmail(EntityManager em, Customer detachedCustomer) {
    Customer managed = em.merge(detachedCustomer);
    detachedCustomer.setVerified(true); // BUG: mutates detached object, NEVER saved to DB!
    managed.setVerified(true);          // CORRECT: mutates tracked managed instance
}
```

**Watch out.** Never store an `EntityManager` (or Hibernate `Session`) in a singleton field or share it across threads! The Persistence Context is **strictly not thread-safe** and is designed to live for a single transaction / unit of work. Also beware holding 200,000 managed entities in one batch loop—the 1st-level cache retains every entity *plus* its dirty-checking snapshot until `OutOfMemoryError`, unless you periodically call `em.flush(); em.clear();`!

**See also:** [HB1.2](#hb1-2) · [HB1.4](#hb1-4) · [HB3.3](#hb3-3)

**Read more:** [Persistence Context (Hibernate ORM 6.6 User Guide)](https://docs.jboss.org/hibernate/orm/6.6/userguide/html_single/Hibernate_User_Guide.html#pc)

---

<a id="hb1-2"></a>

#### HB1.2 · ★★★ · When does Hibernate `flush()` automatically, in what exact order are SQL statements executed, and why do `UniqueConstraint` errors happen surprisingly inside `flush()`?

> **SHORT ANSWER**
>
> **Flushing synchronizes in-memory managed entity changes to the database via SQL *without* committing the transaction (`commit` always flushes first, whereas `flush` alone stays uncommitted and rollback-able).** Under `FlushModeType.AUTO` (the default), Hibernate flushes before transaction commit, when explicitly calling `em.flush()`, and **before executing any JPQL/HQL/Criteria query whose target tables overlap with pending queued entity changes**. Within a single flush, Hibernate executes queued actions in a fixed order where **`INSERT`s always run BEFORE `DELETE`s**—which causes unexpected `UniqueConstraint` violations if you `remove()` an old row and `persist()` a new row with the same unique business key in one flush!

**DETAILED ANSWER**

Understanding Hibernate's `ActionQueue` execution order explains some of the most baffling production SQL constraint errors.

**1. When `FlushModeType.AUTO` Triggers Before Queries**
Suppose you modify `order.setStatus(PAID)` in memory (no SQL executed yet!) and immediately run:
- `SELECT o FROM Order o WHERE o.status = 'PAID'` $\rightarrow$ Hibernate detects table space overlap (`orders`), **auto-flushes** the pending `UPDATE` first so your query sees consistent read-your-own-writes results!
- `SELECT c FROM Currency c` $\rightarrow$ Hibernate 6 inspects query spaces; because `currencies` does not overlap pending `orders` mutations, it skips the premature flush!
- **Native SQL trap (`em.createNativeQuery(...)`):** Unless you register affected synchronized table spaces (`.unwrap(NativeQuery.class).addSynchronizedEntityClass(Order.class)`), Hibernate may not know which tables a raw SQL string reads—either flushing everything defensively or missing stale data depending on configuration!

**2. Exact `ActionQueue` SQL Execution Order During `flush()`**
Hibernate **does not** execute SQL in the chronological order you called `em.remove()` and `em.persist()` in Java! Every flush executes queued actions in this strict sequence:
1. `OrphanRemovalAction` / entity insertions (`EntityInsertAction` — **`INSERT`s run FIRST!**)
2. Entity property updates (`EntityUpdateAction` — **`UPDATE`s**)
3. Collection deletions (`CollectionRemoveAction`)
4. Collection element deletions/updates/insertions (`CollectionUpdateAction`)
5. Collection insertions (`CollectionRecreateAction`)
6. Entity deletions (`EntityDeleteAction` — **`DELETE`s run LAST!**)

**The Unique Constraint Swap Trap:**
Suppose `User` has a `UNIQUE(email)` constraint. You delete user A (`alice@corp.com`) and immediately insert user B with `alice@corp.com`:

```java
// Inside one @Transactional method:
User oldUser = em.find(User.class, 10L); // email = 'alice@corp.com'
em.remove(oldUser);                      // Queues DELETE (Step 6!)

User newUser = new User("alice@corp.com");
em.persist(newUser);                     // Queues INSERT (Step 1!)
// On commit/flush -> Step 1 runs INSERT BEFORE Step 6 runs DELETE -> SQL IntegrityConstraintViolationException!
```

**Fix:** Call **`em.flush()`** explicitly right after `em.remove(oldUser)` before calling `em.persist(newUser)` to force the `DELETE` out to the database immediately!

**Watch out.** Interviewers often ask: *"Does `em.flush()` commit data so other transactions can see it?"* **No!** Under `READ_COMMITTED` or higher isolation, flushed SQL statements sit inside the open database transaction holding row locks on the DB server; other transactions cannot see them (unless using `READ_UNCOMMITTED`), and rolling back the transaction cleanly undoes every flushed statement.

**See also:** [HB1.1](#hb1-1) · [HB2.2](#hb2-2)

**Read more:** [Flushing & ActionQueue Order (Hibernate ORM User Guide)](https://docs.jboss.org/hibernate/orm/6.6/userguide/html_single/Hibernate_User_Guide.html#flushing)

---

<a id="hb1-3"></a>

#### HB1.3 · ★★★ · How do Hibernate Lazy Proxies work internally, what triggers `LazyInitializationException`, and why can `@OneToOne(mappedBy = ...)` defeat lazy loading?

> **SHORT ANSWER**
>
> **For lazy associations (`FetchType.LAZY`), Hibernate injects a runtime ByteBuddy subclass proxy (for single-valued `@ManyToOne`) or a `PersistentBag`/`PersistentSet` wrapper (for collections) holding only the foreign key ID.** Accessing any non-ID property initializes the proxy via a DB `SELECT`; if the creating `Session` is already closed, Hibernate throws `LazyInitializationException`. Inverse `@OneToOne(mappedBy = "...", fetch = LAZY)` **cannot be proxied lazily by default** because the foreign key lives on the *other* table—Hibernate has no way to know whether the reference should be `null` or a proxy Object without executing a `SELECT` immediately!

**DETAILED ANSWER**

Here is how Hibernate represents lazy references in memory and why specific mappings silently degrade to eager queries.

**1. ByteBuddy Entity Proxies & The `getId()` Optimization**
- When loading `Order` with `@ManyToOne(fetch = FetchType.LAZY) private Customer customer;`, the `orders` row already contains the column `customer_id = 99`.
- Hibernate instantiates `Customer$HibernateProxy` (generated via ByteBuddy) holding `id = 99` and an uninitialized `LazyInitializer` tied to the current `Session`.
- Calling `order.getCustomer().getId()` returns `99` **without hitting the database**—*provided* you placed `@Id` on the field with standard getter naming (or `@Access(AccessType.PROPERTY)`), and did not make `getId()` `final`! Calling `order.getCustomer().getName()` triggers the `SELECT * FROM customer WHERE id = 99` SQL query.

**2. Why `LazyInitializationException` Happens (and How NOT to Fix It)**
- It occurs when code outside the Persistence Context lifecycle (e.g., a web controller or Jackson serializer when `open-in-view=false`, an `@Async` thread, or a cache entry) touches an uninitialized proxy after `session.close()`.
- **Anti-pattern fixes to reject in interviews:**
  - Turning on `hibernate.enable_lazy_load_no_trans=true` (secretly opens a brand-new temporary DB connection + transaction *per lazy getter call*, causing horrific connection starvation and broken transactional consistency!).
  - Switching mappings to `FetchType.EAGER` globally (loads huge object graphs on every query).
- **Clean fixes:** Fetch the exact data required *inside* the service transaction via **DTO projections**, **`JOIN FETCH`**, or **`@EntityGraph`**.

**3. The Inverse `@OneToOne(mappedBy = ...)` Eager Trap**
Suppose `Post` (`posts` table: `id, title`) has a one-to-one optional `PostDetails` (`post_details` table: `id, post_id, notes`).

```java
@Entity
public class Post {
    @Id private Long id;

    // TRAP: Even with LAZY, Hibernate fires an immediate SELECT on post_details for EVERY Post!
    @OneToOne(mappedBy = "post", fetch = FetchType.LAZY, optional = true)
    private PostDetails details;
}
```
Why? In Java, `post.getDetails()` must immediately be either `null` or a `PostDetails$HibernateProxy` reference. Because `posts` has **no `post_details_id` column**, Hibernate cannot tell whether a matching row exists in `post_details` without querying `SELECT ... FROM post_details WHERE post_id = ?` right when `Post` is loaded!
- **How to fix it:** Skip the parent-side `@OneToOne(mappedBy = ...)` field completely! Put `@OneToOne(fetch = LAZY) @MapsId @JoinColumn(name = "id")` **only on `PostDetails`**, and query `em.find(PostDetails.class, post.getId())` whenever you actually need the details! (Alternatively, compile-time Hibernate bytecode enhancement enables lazy field interception even for `optional = true` associations).

**Watch out.** Remember JPA's default fetch types! Collections (`@OneToMany`, `@ManyToMany`) default to **`LAZY`**, whereas single-valued associations (`@ManyToOne`, `@OneToOne`) default to **`EAGER`**. Make it an ironclad rule: **explicitly set `fetch = FetchType.LAZY` on every `@ManyToOne` and `@OneToOne`!**

**See also:** [HB1.4](#hb1-4) · [HB2.2](#hb2-2) · [HB3.1](#hb3-1)

**Read more:** [Fetching & Lazy Proxies (Hibernate ORM User Guide)](https://docs.jboss.org/hibernate/orm/6.6/userguide/html_single/Hibernate_User_Guide.html#fetching)

---

<a id="hb1-4"></a>

#### HB1.4 · ★★★ · How do ByteBuddy proxies and generated `@Id`s break standard `equals()` and `hashCode()` on JPA Entities—and how do Records (`@Embeddable`) fit in?

> **SHORT ANSWER**
>
> **A JPA `@Entity` cannot be a Java `record` (entities require mutable state transitions, non-final classes/methods for ByteBuddy proxies, and a no-arg constructor), and its DB-generated `@Id` mutates from `null` to a number on `persist()`—corrupting any `HashSet`/`HashMap` if `hashCode()` uses `id`!** Furthermore, `getClass() == o.getClass()` returns `false` when comparing a real `Customer` against a `Customer$HibernateProxy`. Use immutable `@NaturalId` business keys if available; otherwise check `Hibernate.getClass(this) == Hibernate.getClass(o)`, require `id != null` for equality, and return a constant per-class `hashCode()`. Java `record`s *are* supported in Hibernate 6.2+ for immutable **`@Embeddable` value objects**, **`@IdClass` composite keys**, and **DTO query projections**!

**DETAILED ANSWER**

There are **four consistency rules** every `@Entity` must preserve across all 4 lifecycle states (`Transient`, `Managed`, `Detached`, `Removed`) and against lazy proxies:
1. Two distinct unsaved `Transient` entities (`id == null`) must **never** be `.equals()` to each other (`a.equals(b)` must be `false` unless `a == b`), otherwise adding two new `OrderLine` items to a `Set<OrderLine>` silently overwrites the first!
2. An entity added to a `HashSet` while `Transient` (`id == null`) must still be found via `set.contains(e)` *after* `em.persist(e)` populates its `id`! Therefore, **`hashCode()` must not change when `id` is assigned**!
3. A loaded entity must equal a lazy proxy representing the same DB row (`entity.equals(proxy)` and `proxy.equals(entity)` must both be `true`).
4. Inside `equals()`, always read the *other* object's ID via its **getter (`that.getId()`)**, never via direct field access (`that.id`)! On an uninitialized ByteBuddy proxy, `that.id` on the superclass field is **`null`**—only calling `that.getId()` intercepts the proxy!

```java
import jakarta.persistence.*;
import org.hibernate.Hibernate;
import org.hibernate.annotations.NaturalId;
import java.util.Objects;

public class EntityEqualityPatterns {

    // PATTERN A: Best when an immutable business key exists (@NaturalId or client-generated UUID)
    @Entity
    public static class Book {
        @Id @GeneratedValue private Long id;

        @NaturalId // Immutable, non-null from construction!
        @Column(nullable = false, unique = true, updatable = false)
        private String isbn;

        protected Book() {} // Required by JPA spec (package/protected is fine!)
        public Book(String isbn) { this.isbn = Objects.requireNonNull(isbn); }
        public String getIsbn() { return isbn; }

        @Override
        public boolean equals(Object o) {
            if (this == o) return true;
            if (!(o instanceof Book that)) return false; // Works cleanly with ByteBuddy subclass proxies!
            return Objects.equals(this.isbn, that.getIsbn()); // Always use getter on 'that'!
        }

        @Override
        public int hashCode() {
            return Objects.hashCode(isbn); // Immutable & well-distributed across hash buckets!
        }
    }

    // PATTERN B: Surrogate DB-generated @Id with NO natural business key
    @Entity
    public static class InvoiceLine {
        @Id @GeneratedValue(strategy = GenerationType.SEQUENCE)
        private Long id;

        public Long getId() { return id; }

        @Override
        public final boolean equals(Object o) {
            if (this == o) return true;
            if (o == null || Hibernate.getClass(this) != Hibernate.getClass(o)) return false;
            InvoiceLine that = (InvoiceLine) o;
            return getId() != null && Objects.equals(getId(), that.getId());
        }

        @Override
        public final int hashCode() {
            // Constant per entity hierarchy so hash bucket NEVER shifts on persist()!
            return Hibernate.getClass(this).hashCode();
        }
    }

    // BONUS (Hibernate 6.2+): Java Record as an immutable @Embeddable Value Object!
    @Embeddable
    public record Money(java.math.BigDecimal amount, String currency) {}
}
```

**Watch out.** Mentioning **`that.getId()` vs `that.id` on an uninitialized proxy** is an absolute slam-dunk detail in Hibernate interviews—direct field access `that.id` bypassing the ByteBuddy method interceptor has caused countless real-world production bugs.

**See also:** [HB1.1](#hb1-1) · [HB1.3](#hb1-3) · [HB2.1](#hb2-1)

**Read more:** [Implementing equals() and hashCode() (Hibernate ORM 6.6 User Guide)](https://docs.jboss.org/hibernate/orm/6.6/userguide/html_single/Hibernate_User_Guide.html#mapping-model-pojo-equalshashcode)

---

<a id="hb2"></a>

## HB2 · Mappings and keys (★★★ Must have)

<a id="hb2-1"></a>

#### HB2.1 · ★★★ · Compare `@GeneratedValue` strategies (`IDENTITY`, `SEQUENCE`, `TABLE`, `UUID`)—why does `IDENTITY` silently kill JDBC batch inserts?

> **SHORT ANSWER**
>
> **`GenerationType.IDENTITY` relies on an auto-increment column (`SERIAL`/`BIGSERIAL`/`AUTO_INCREMENT`) whose value is unknown until the SQL `INSERT` actually executes—forcing Hibernate to execute each `INSERT` *immediately* inside `em.persist()`, disabling transactional write-behind and completely disabling JDBC batch inserts!** `GenerationType.SEQUENCE` lets Hibernate pre-allocate blocks of IDs in memory (using `pooled` / `pooled-lo` optimizers with `allocationSize = 50`), doing 1 sequence roundtrip per 50 rows and flushing all 50 `INSERT`s in a single high-speed JDBC batch.

**DETAILED ANSWER**

Every managed entity in Hibernate's `PersistenceContext` (`Map<EntityKey, Object>`) **must** have a known primary key the instant `em.persist(entity)` finishes. That single architectural requirement dictates how each generator behaves:

| Strategy | Database Mechanism | JDBC Batching | Extra DB Roundtrips | Verdict |
|---|---|---|---|---|
| **`SEQUENCE`** | DB `CREATE SEQUENCE` (Postgres, Oracle, SQL Server, MariaDB) | **Full support!** | 1 `nextval` call per `allocationSize` (default `50`). | **Best choice** whenever your RDBMS supports sequences! |
| **`UUID`** | Random RFC 4122 v4 or time-ordered UUIDv7 generated in JVM | **Full support!** | **Zero** DB roundtrips for IDs! | **Great for distributed systems** (prefer **UUIDv7** over random v4 to avoid B-Tree index fragmentation!). |
| **`IDENTITY`** | `AUTO_INCREMENT` / `GENERATED BY DEFAULT AS IDENTITY` (MySQL) | **DISABLED!** | Executes immediate `INSERT` per `persist()`. | Use on MySQL (which lacks sequences), knowing batch `INSERT`s require plain JDBC. |
| **`TABLE`** | Simulates sequence via a shared `hibernate_sequences` row lock (`SELECT FOR UPDATE`) | Supported | Heavy row-lock contention under load! | **Avoid in production**—severe scalability bottleneck. |

**How `SEQUENCE` Pooled Optimizer Works (and the `INCREMENT BY` Mismatch Trap!)**

```java
@Entity
public class LedgerEvent {
    @Id
    @GeneratedValue(strategy = GenerationType.SEQUENCE, generator = "ledger_seq_gen")
    @SequenceGenerator(
        name = "ledger_seq_gen",
        sequenceName = "ledger_event_seq",
        allocationSize = 50 // Default in JPA is 50! DB sequence MUST match: INCREMENT BY 50!
    )
    private Long id;
}
```
With `allocationSize = 50`, Hibernate's `pooled-lo` optimizer calls `SELECT nextval('ledger_event_seq')` once (say it returns `101`), and assigns IDs `101..150` purely in JVM memory with zero DB chatter!
- **Critical DDL Requirement:** Your Flyway/Liquibase SQL migration **must** define `CREATE SEQUENCE ledger_event_seq START WITH 1 INCREMENT BY 50;`! If the DB sequence has `INCREMENT BY 1` while JPA has `allocationSize = 50` (and another app inserts rows or Hibernate expects step 50), ID ranges can collide (`UniqueConstraint` primary key crash) or throw `MappingException` on schema validation in Hibernate 6!

**UUIDv4 vs UUIDv7 Index Fragmentation:**
Random `UUID.randomUUID()` (v4) scatters inserts across random pages of a clustered B-Tree index (especially fatal in MySQL InnoDB where the Primary Key *is* the physical table storage order!), causing massive page splits, WAL amplification, and buffer-pool cache misses. Time-ordered **UUIDv7** places a 48-bit Unix millisecond timestamp in the most significant bits, keeping B-Tree inserts append-only and sequential like `BIGINT` sequences!

**Watch out.** In an interview, explicitly connect **`IDENTITY` $\rightarrow$ immediate `INSERT` on `persist()` $\rightarrow$ disabled JDBC `hibernate.jdbc.batch_size`** AND mention **UUIDv7 vs random UUIDv4 B-Tree page splits**. That combination demonstrates both ORM internals and database storage engine mastery.

**See also:** [HB1.1](#hb1-1) · [HB3.3](#hb3-3)

**Read more:** [Identifiers & Sequence Optimizers (Hibernate ORM 6.6 User Guide)](https://docs.jboss.org/hibernate/orm/6.6/userguide/html_single/Hibernate_User_Guide.html#identifiers)

---

<a id="hb2-2"></a>

#### HB2.2 · ★★★ · Explain the "owning side" (`mappedBy`), why unidirectional `@OneToMany` generates awful SQL, and `CascadeType.REMOVE` vs `orphanRemoval = true`.

> **SHORT ANSWER**
>
> **In relational databases, only the child table holds the foreign key column (`order_id`), so the `@ManyToOne` child side is ALWAYS the owning side—Hibernate inspects *only* the owning side to write the foreign key to the DB (`mappedBy` marks the inverse read-only mirror)!** A unidirectional `@OneToMany` without `@JoinColumn` silently creates a 3rd join table; even *with* `@JoinColumn`, inserting $N$ children emits $N$ `INSERT`s with `NULL` FK followed by $N$ extra `UPDATE`s! Always prefer **bidirectional `@OneToMany` + `@ManyToOne`** (with helper sync methods) or **just a `@ManyToOne` on the child**. Finally, `CascadeType.REMOVE` deletes children only when the *parent entity itself is deleted*, whereas `orphanRemoval = true` *also* deletes a child row whenever you remove that child from the parent's Java collection (`order.getItems().remove(item)`).

**DETAILED ANSWER**

Examine the SQL difference and exact bidirectional boilerplate required to prevent stale in-memory state.

**1. Why Unidirectional `@OneToMany` Hurts Performance**
- **Case 1: `@OneToMany List<OrderItem> items;` (no `@JoinColumn`):** JPA defaults to creating a superfluous 3-table join schema (`orders`, `order_items`, and `orders_items` join table)! Removing one item causes Hibernate to `DELETE` *all* join rows for that order and re-`INSERT` the remaining ones!
- **Case 2: `@OneToMany @JoinColumn(name = "order_id") List<OrderItem> items;` (unidirectional with FK on child):** Because `OrderItem` has no `@ManyToOne Order` field, when `OrderItem` is inserted first, it doesn't know its `order_id` yet! So the column cannot easily be `NOT NULL`, and Hibernate runs:
  1. `INSERT INTO order_items (sku, order_id) VALUES ('ABC', NULL)` ($N$ times)
  2. `UPDATE order_items SET order_id = 10 WHERE id = ?` ($N$ extra `UPDATE` statements!)

**2. The Gold-Standard Bidirectional `@OneToMany` / `@ManyToOne` Pattern**

```java
@Entity
public class Order {
    @Id @GeneratedValue(strategy = GenerationType.SEQUENCE)
    private Long id;

    // Inverse (non-owning) side: mappedBy tells Hibernate "look at OrderItem.order for the FK!"
    @OneToMany(mappedBy = "order", cascade = CascadeType.ALL, orphanRemoval = true)
    private List<OrderItem> items = new ArrayList<>();

    // ALWAYS provide bidirectional sync helper methods!
    public void addItem(OrderItem item) {
        items.add(item);
        item.setOrder(this); // CRITICAL: sets the owning side so FK is written in 1 single INSERT!
    }

    public void removeItem(OrderItem item) {
        items.remove(item);
        item.setOrder(null); // Triggers orphanRemoval DELETE on flush!
    }
}

@Entity
public class OrderItem {
    @Id @GeneratedValue(strategy = GenerationType.SEQUENCE)
    private Long id;

    // Owning side: controls the physical 'order_id' FK column! ALWAYS mark FetchType.LAZY!
    @ManyToOne(fetch = FetchType.LAZY, optional = false)
    @JoinColumn(name = "order_id", nullable = false)
    private Order order;

    void setOrder(Order order) { this.order = order; }
}
```
If a developer calls `order.getItems().add(item)` *without* calling `item.setOrder(order)`, Hibernate ignores `order.getItems()` during flush (because it's the `mappedBy` inverse side!) and either throws a `NOT NULL` constraint error on `order_id` or inserts `order_id = NULL`!

**3. `CascadeType.REMOVE` vs `orphanRemoval = true`**
- **`cascade = CascadeType.REMOVE`:** Propagates `em.remove(order)` down to every `OrderItem`. Calling `order.getItems().remove(0)` alone does **not** delete the `OrderItem` row from the database!
- **`orphanRemoval = true`:** Domain-Driven Design Aggregate Root lifecycle semantics: an `OrderItem` cannot exist without its parent `Order`. Removing an item from `order.getItems()` (and setting `item.setOrder(null)`) automatically issues `DELETE FROM order_items WHERE id = ?` on flush! *(Never enable `orphanRemoval` or `CascadeType.REMOVE` on `@ManyToMany`—removing one Tag from Post A would delete the Tag itself or wipe join links across other posts!)*

**Watch out.** Often you don't even *need* a `@OneToMany` collection on the parent! If a `Customer` can have 50,000 `Order`s over 5 years, putting `@OneToMany List<Order> orders` on `Customer` is a ticking memory bomb—someone will eventually call `customer.getOrders().size()` and pull 50,000 rows into RAM! Instead, put **only `@ManyToOne Customer customer` on `Order`** and query `orderRepository.findByCustomerId(customerId, pageable)`!

**See also:** [HB1.2](#hb1-2) · [HB2.3](#hb2-3)

**Read more:** [Associations & Bidirectional Sync (Hibernate ORM User Guide)](https://docs.jboss.org/hibernate/orm/6.6/userguide/html_single/Hibernate_User_Guide.html#associations-one-to-many)

---

<a id="hb2-3"></a>

#### HB2.3 · ★★★ · Why must `@ManyToMany` collections use `Set` instead of `List` (`Bag`), and when should you promote a join table to an explicit Entity?

> **SHORT ANSWER**
>
> **In Hibernate, a `List` without `@OrderColumn` is mapped as an unordered `Bag` (`PersistentBag`): if you remove 1 element from a `@ManyToMany List<Tag>`, Hibernate executes `DELETE FROM post_tags WHERE post_id = ?` (wiping ALL join rows for that parent!) and re-inserts the remaining $N - 1$ rows one by one!** Changing `List<Tag>` to `Set<Tag>` (`PersistentSet`) tracks element identity cleanly and issues a **single targeted `DELETE FROM post_tags WHERE post_id = ? AND tag_id = ?`**. Whenever the join relationship carries extra attributes (`assigned_at`, `role`, `created_by`), replace `@ManyToMany` with an explicit join `@Entity` using `@EmbeddedId` + `@MapsId` and two `@ManyToOne` associations.

**DETAILED ANSWER**

Look at the actual SQL difference when removing one tag (`tag_id = 3`) from a `Post` (`post_id = 100`) that currently has 5 tags (`1, 2, 3, 4, 5`):

```sql
-- WITH @ManyToMany List<Tag> tags (Bag semantics - allows duplicates, no index column!):
DELETE FROM post_tag WHERE post_id = 100;              -- Wipes ALL 5 rows (locks whole range!)
INSERT INTO post_tag (post_id, tag_id) VALUES (100, 1);
INSERT INTO post_tag (post_id, tag_id) VALUES (100, 2);
INSERT INTO post_tag (post_id, tag_id) VALUES (100, 4);
INSERT INTO post_tag (post_id, tag_id) VALUES (100, 5);

-- WITH @ManyToMany Set<Tag> tags (Set semantics - matches composite PK (post_id, tag_id)!):
DELETE FROM post_tag WHERE post_id = 100 AND tag_id = 3; -- Single surgical DELETE!
```

**Why does Hibernate behave this way for `List` (`Bag`)?**
A SQL join table without an index column could theoretically contain duplicate `(100, 3)` pairs if no primary key exists. If you remove *one* occurrence of `3` in Java, SQL `DELETE ... WHERE post_id = 100 AND tag_id = 3` would delete *both* duplicate rows! To faithfully preserve Java `Bag` semantics, Hibernate nukes all join rows for `post_id = 100` and re-inserts what remains in the Java `List`. Using `Set<Tag>` aligns Java semantics with the relational composite primary key `PRIMARY KEY (post_id, tag_id)`.

**Promoting `@ManyToMany` to an Explicit Join Entity (`@EmbeddedId` + `@MapsId`)**
In real production schemas, join tables almost always acquire metadata within months (`added_at`, `granted_by`, `sort_order`). Promoting early avoids painful refactoring:

```java
@Embeddable
public record PostTagId(Long postId, Long tagId) implements java.io.Serializable {}

@Entity
@Table(name = "post_tag")
public class PostTag {
    @EmbeddedId
    private PostTagId id;

    @ManyToOne(fetch = FetchType.LAZY)
    @MapsId("postId") // Shares column with PostTagId.postId — zero duplicate FK columns!
    private Post post;

    @ManyToOne(fetch = FetchType.LAZY)
    @MapsId("tagId")
    private Tag tag;

    @Column(nullable = false, updatable = false)
    private java.time.Instant linkedAt = java.time.Instant.now();

    protected PostTag() {}
    public PostTag(Post post, Tag tag) {
        this.post = post;
        this.tag = tag;
        this.id = new PostTagId(post.getId(), tag.getId());
    }
}
```

**Watch out.** Reminder: **NEVER put `CascadeType.ALL` or `CascadeType.REMOVE` on `@ManyToMany`!** `CascadeType.ALL` includes `REMOVE`, which means deleting one `Post` cascades `em.remove(tag)` onto shared `Tag` entities—either failing with foreign-key violations or deleting tags attached to thousands of other posts! Only cascade `{CascadeType.PERSIST, CascadeType.MERGE}`.

**See also:** [HB1.4](#hb1-4) · [HB2.2](#hb2-2) · [HB3.1](#hb3-1)

**Read more:** [Many-to-Many & Bags vs Sets (Hibernate ORM User Guide)](https://docs.jboss.org/hibernate/orm/6.6/userguide/html_single/Hibernate_User_Guide.html#associations-many-to-many)

---

<a id="hb2-4"></a>

#### HB2.4 · ★★ · Compare the JPA Inheritance mapping strategies (`SINGLE_TABLE`, `JOINED`, `TABLE_PER_CLASS`, and `@MappedSuperclass`).

> **SHORT ANSWER**
>
> **`@MappedSuperclass` is not an entity itself—it just shares common columns (`created_at`, `created_by`, `version`) onto child tables without polymorphic queries.** Among true entity inheritance strategies: **`SINGLE_TABLE`** (the default) stores the entire hierarchy in one table with a `@DiscriminatorColumn`, giving unbeatable polymorphic query speed (zero `JOIN`s or `UNION`s) at the price of nullable subclass-specific columns; **`JOINED`** normalizes each subclass into its own table (`NOT NULL` constraints hold cleanly, but polymorphic queries require multi-table `LEFT JOIN`s); and **`TABLE_PER_CLASS`** duplicates base columns across separate tables, requiring expensive `UNION ALL` for polymorphic queries.

**DETAILED ANSWER**

Choosing the right hierarchy strategy depends on **polymorphic query frequency** versus **data integrity (`NOT NULL` constraints)**.

| Strategy | Polymorphic Query SQL (`SELECT p FROM Payment p`) | `NOT NULL` on Subclass Columns? | Schema & Write Performance | Best Fit |
|---|---|---|---|---|
| **`@MappedSuperclass`** | *Not allowed* (unless querying concrete child `CardPayment`) | **Yes!** | Fastest, clean independent tables. | Shared audit columns (`id`, `createdAt`, `updatedAt`, `@Version`). |
| **`SINGLE_TABLE`** | `SELECT * FROM payment` (**Fastest — 0 joins!**) | **No** (DB columns for sibling types must allow `NULL` unless enforced via DB `CHECK (dtype != 'CARD' OR last4 IS NOT NULL)`). | 1 `INSERT`, single index scan. | Hierarchies with few subtype-specific columns and heavy polymorphic reads/pagination. |
| **`JOINED`** | `SELECT ... FROM payment p LEFT JOIN card_payment c ON p.id = c.id LEFT JOIN upi_payment u ON p.id = u.id` | **Yes!** Clean normalized 3NF schema. | Insert into subclass requires **2 `INSERT`s** (base + child); deep hierarchies degrade with 6+ `JOIN`s. | Wide subtypes with many non-null columns and strict relational integrity. |
| **`TABLE_PER_CLASS`** | `SELECT ... FROM (SELECT ... FROM card_payment UNION ALL SELECT ... FROM upi_payment)` | **Yes!** | Cannot use `IDENTITY` IDs (must share `SEQUENCE` or `UUID` across all tables!). | Concrete-type queries dominate; polymorphic queries almost never happen. |

```java
// Pro tip: Combine SINGLE_TABLE speed with DB-level integrity using PostgreSQL CHECK constraints,
// or use @MappedSuperclass when you never query across subtypes polymorphically!
@Entity
@Inheritance(strategy = InheritanceType.SINGLE_TABLE)
@DiscriminatorColumn(name = "payment_kind", discriminatorType = DiscriminatorType.STRING)
public abstract class Payment {
    @Id @GeneratedValue(strategy = GenerationType.SEQUENCE)
    private Long id;

    @Column(nullable = false)
    private java.math.BigDecimal amount;
}

@Entity
@DiscriminatorValue("CARD")
public class CardPayment extends Payment {
    private String cardLast4; // Nullable in SQL unless guarded by CHECK (payment_kind <> 'CARD' OR card_last4 IS NOT NULL)
}
```

**Watch out.** A subtle Hibernate performance trap with **`JOINED`** inheritance: even a lazy `@ManyToOne(fetch = LAZY) private Payment payment;` proxy can face polymorphic type uncertainty! When `Order` holds `payment_id = 55`, Hibernate creates a proxy of the abstract base class `Payment`—if client code does `if (order.getPayment() instanceof CardPayment)`, `instanceof` returns **`false`** against `Payment$HibernateProxy`! Use the Visitor pattern on the entity or `Hibernate.unproxy(order.getPayment())` before `instanceof` type checks on polymorphic hierarchies!

**See also:** [HB1.3](#hb1-3) · [HB2.1](#hb2-1)

**Read more:** [Inheritance Mapping Strategies (Hibernate ORM User Guide)](https://docs.jboss.org/hibernate/orm/6.6/userguide/html_single/Hibernate_User_Guide.html#entity-inheritance)

---

<a id="hb3"></a>

## HB3 · Performance (★★★ Must have)

<a id="hb3-1"></a>

#### HB3.1 · ★★★ · Diagnose every way N+1 queries sneak in (including `FetchType.EAGER`!), and compare `JOIN FETCH`, `@EntityGraph`, `@BatchSize`, and `MultipleBagFetchException` fixes.

> **SHORT ANSWER**
>
> **N+1 occurs whenever 1 query loads $N$ root entities and accessing an uninitialized association triggers $N$ follow-up `SELECT` statements—and astonishingly, `@ManyToOne(fetch = FetchType.EAGER)` *still causes N+1* on JPQL queries (`SELECT o FROM Order o`) because JPQL respects the explicit query plan first and then eagerly issues $N$ secondary `SELECT`s for every missing `EAGER` association!** Fix read-heavy endpoints with **DTO projections**, or load entity graphs via **`JOIN FETCH` / `@EntityGraph`** (for 1 association), **sequential queries in the same `Session`** (to avoid `MultipleBagFetchException` Cartesian products across 2+ collections), or **`@BatchSize`** (to keep SQL pagination intact).

**DETAILED ANSWER**

Let's debunk the biggest myth in JPA interviews first:
- **`em.find(Order.class, 1L)` with `@ManyToOne(fetch = EAGER)`:** Hibernate generates a single `LEFT JOIN` SQL query.
- **`em.createQuery("SELECT o FROM Order o", Order.class)` returning 100 orders with `@ManyToOne(fetch = EAGER) Customer customer`:** Because the JPQL string did **not** specify `JOIN FETCH o.customer`, Hibernate executes `SELECT * FROM orders` (1 query), discovers `customer` is marked `EAGER`, and **immediately fires up to 100 individual `SELECT * FROM customers WHERE id = ?` queries before `getResultList()` even returns**—even if the caller never touches `order.getCustomer()`! That is why `FetchType.EAGER` is the *worst* of both worlds.

**Comparing the 4 N+1 Solutions**

| Solution | SQL Shape | Works with `setMaxResults` Pagination? | Handles 2+ `@OneToMany` Lists? |
|---|---|---|---|
| **DTO Projection (`record`)** | `SELECT ...` exact columns | **Yes** (for flat / aggregated views) | N/A (flat or custom collector) |
| **`JOIN FETCH` / `@EntityGraph`** | 1 SQL `LEFT JOIN` | **NO for collections!** (`HHH90003004` in-memory OOM!) **Yes** for `@ManyToOne`. | **NO!** Throws `MultipleBagFetchException` + $M \times K$ Cartesian product! |
| **Two-Step Sequential Queries** | Query 1: `JOIN FETCH` List A<br>Query 2: `JOIN FETCH` List B | **Yes!** (When preceded by ID-only pagination query!) | **Yes!** $M + K$ rows instead of $M \times K$! |
| **`@BatchSize(size = 50)`** | `1 + ceil(N / 50)` `WHERE fk IN (?, ...)` | **Yes!** SQL `LIMIT`/`OFFSET` works natively! | **Yes!** Zero Cartesian product! |

**Solving `MultipleBagFetchException` Cleanly (Without Blindly Switching to `Set`!)**
Suppose `Post` has `List<Comment> comments` (20 rows) and `List<Attachment> attachments` (15 rows).
- If you blindly change both `List`s to `Set` just to silence `MultipleBagFetchException` and run `SELECT p FROM Post p LEFT JOIN FETCH p.comments LEFT JOIN FETCH p.attachments`, the database builds a **Cartesian product returning $20 \times 15 = 300$ rows per Post** over the network!
- **Superior Hibernate Pattern (Sequential Queries in One Persistence Context):**

```java
// Inside ONE @Transactional(readOnly = true) session:
List<Long> postIds = em.createQuery(
        "SELECT p.id FROM Post p ORDER BY p.createdAt DESC", Long.class)
    .setFirstResult(0).setMaxResults(20)
    .getResultList(); // Query 1: Fast paginated ID lookup in SQL!

List<Post> posts = em.createQuery(
        "SELECT p FROM Post p LEFT JOIN FETCH p.comments WHERE p.id IN :ids", Post.class)
    .setParameter("ids", postIds)
    .getResultList(); // Query 2: Fetches 20 posts + their comments into 1st-level cache (20 * 20 = 400 rows, NOT 6000!)

// Query 3: Populates 'attachments' onto the EXACT SAME managed Post instances already in 1st-level cache!
em.createQuery(
        "SELECT p FROM Post p LEFT JOIN FETCH p.attachments WHERE p.id IN :ids", Post.class)
    .setParameter("ids", postIds)
    .getResultList();
// Now every Post in 'posts' has BOTH comments and attachments initialized in 3 tiny queries with ZERO Cartesian product!
```
*(Note: In **Hibernate 6**, `DISTINCT` in JPQL is no longer unnecessarily passed to SQL on entity `JOIN FETCH` queries—Hibernate 6 deduplicates parent entity references automatically in memory without forcing redundant SQL `SELECT DISTINCT` sorting!)*

**Watch out.** In tests, prevent undetected N+1 regressions deterministically using **`datasource-proxy` / QuickPerf `@ExpectSelect(2)`** or Hibernate `Statistics.getPrepareStatementCount()` assertions! Catching N+1 automatically in CI beats firefighting slow production queries every time.

**See also:** [HB1.3](#hb1-3) · [HB2.3](#hb2-3) · [HB3.2](#hb3-2)

**Read more:** [Fetching Strategies & Batch Fetching (Hibernate ORM 6.6 User Guide)](https://docs.jboss.org/hibernate/orm/6.6/userguide/html_single/Hibernate_User_Guide.html#fetching-strategies)

---

<a id="hb3-2"></a>

#### HB3.2 · ★★★ · Why are DTO Projections so much faster than fetching Entities for read endpoints, and how does Read-Only mode optimize the Persistence Context?

> **SHORT ANSWER**
>
> **Fetching full `@Entity` objects pulls every table column (breaking SQL covering-index scans), instantiates hydrated entity graphs, stores duplicate hydrated field snapshots inside the `PersistenceContext` for dirty checking, and executes an $O(N)$ dirty-check scan at flush time!** Querying directly into immutable Java `record` DTOs (`SELECT new com.app.OrderSummary(...)`) selects only needed columns (enabling DB **Index-Only Scans**), skips the Persistence Context completely, cuts heap allocation by >50%, and eliminates accidental lazy-loading traps.

**DETAILED ANSWER**

Even when you need full entities, marking the transaction/query **read-only** (`@Transactional(readOnly = true)` or `.setHint(HibernateHints.HINT_READ_ONLY, true)`) halves memory overhead by telling Hibernate **not** to store the loaded-state dirty-checking snapshot array (`EntityEntry.loadedState`) and never to scan those entities during `flush()`.

**Three Idiomatic Ways to Project DTOs in JPA / Hibernate 6**

```java
// Immutable Java Record DTO
public record OrderSummaryDto(Long orderId, String customerEmail, java.math.BigDecimal total) {}

public class ProjectionExamples {

    // 1. Standard JPQL Constructor Expression (Hibernate 6 allows unqualified Record name if imported via @Imported!)
    public List<OrderSummaryDto> findSummariesJpql(EntityManager em, String status) {
        return em.createQuery("""
                SELECT new com.example.OrderSummaryDto(o.id, c.email, o.total)
                FROM Order o
                JOIN o.customer c
                WHERE o.status = :status
                """, OrderSummaryDto.class)
            .setParameter("status", status)
            .getResultList();
    }

    // 2. Jakarta Persistence / Hibernate TupleTransformer (Great for hierarchical parent + child DTOs in 1 query!)
    public List<AuthorWithBooksDto> findHierarchicalDtos(org.hibernate.Session session) {
        Map<Long, AuthorWithBooksDto> map = new LinkedHashMap<>();
        session.createSelectionQuery("""
                SELECT a.id, a.name, b.id, b.title
                FROM Author a LEFT JOIN a.books b
                """, Object[].class)
            .setTupleTransformer((tuple, aliases) -> {
                Long authorId = (Long) tuple[0];
                AuthorWithBooksDto dto = map.computeIfAbsent(authorId,
                        id -> new AuthorWithBooksDto(id, (String) tuple[1], new ArrayList<>()));
                if (tuple[2] != null) {
                    dto.books().add(new BookBadgeDto((Long) tuple[2], (String) tuple[3]));
                }
                return dto;
            })
            .getResultList();
        return new ArrayList<>(map.values());
    }
}
```

**Database-Level Win: Index-Only Scans**
Suppose `orders` has 25 columns (including big `TEXT` shipping notes and `JSONB` metadata) and a composite index `CREATE INDEX idx_orders_status_total ON orders (status, id, total)`.
- `SELECT o FROM Order o WHERE o.status = 'OPEN'` $\rightarrow$ Must fetch all 25 columns, forcing random heap table page reads for every matching index entry!
- `SELECT new OrderTicket(o.id, o.total) FROM Order o WHERE o.status = 'OPEN'` $\rightarrow$ Every requested column lives right inside `idx_orders_status_total`, allowing PostgreSQL/MySQL to answer the query purely via an **Index-Only Scan** with **zero heap table I/O**!

**Watch out.** Use **Entities for write commands** (where rich domain invariants, `@Version` optimistic locking, cascades, and dirty checking earn their keep—a lite CQRS split within the same DB) and **Record DTO Projections for read queries**!

**See also:** [HB1.1](#hb1-1) · [HB3.1](#hb3-1) · [HB6.1](#hb6-1)

**Read more:** [DTO Projections & TupleTransformer (Hibernate ORM 6.6 User Guide)](https://docs.jboss.org/hibernate/orm/6.6/userguide/html_single/Hibernate_User_Guide.html#fetching-dto-projection)

---

<a id="hb3-3"></a>

#### HB3.3 · ★★★ · How do you configure high-throughput JDBC batching in Hibernate, and why do JPQL Bulk Updates (`UPDATE`/`DELETE`) corrupt the 1st-level cache?

> **SHORT ANSWER**
>
> **Enable `hibernate.jdbc.batch_size` (e.g., `30`–`50`) along with `hibernate.order_inserts=true` and `hibernate.order_updates=true` (so interleaved parent/child inserts group together into homogeneous `PreparedStatement` batches!), avoid `GenerationType.IDENTITY`, and flush/clear the `EntityManager` every $N$ items (or use `StatelessSession`) to prevent `OutOfMemoryError`.** For JPQL bulk `UPDATE`/`DELETE` queries (`CriteriaUpdate` / `@Modifying`), SQL executes directly against the DB **completely bypassing the Persistence Context** (and skipping `@Version` checks or cascades unless explicitly coded!), leaving already-loaded managed entities stale unless you clear the context!

**DETAILED ANSWER**

Many developers set `hibernate.jdbc.batch_size=50`, look at their SQL logs, and wonder why batching still shoots 1 statement per network roundtrip!

**1. Why `order_inserts` and `order_updates` Are Mandatory for Parent-Child Graphs**
Suppose you persist 50 `Order` entities, each cascading 2 `OrderItem` children:
- *Without `order_inserts=true`:* Hibernate queues `INSERT orders`, `INSERT order_items`, `INSERT order_items`, `INSERT orders`, `INSERT order_items`... Because JDBC `PreparedStatement.addBatch()` can only batch identical consecutive SQL strings, switching from `orders` to `order_items` closes each batch after **1 `Order` and 2 `OrderItem`s** (100 batches instead of 2)!
- *With `order_inserts=true` and `order_updates=true`:* Hibernate sorts the `ActionQueue` by entity table! It sends **1 JDBC batch of 50 `Order` inserts** followed by **2 JDBC batches of 50 `OrderItem` inserts** (3 network roundtrips instead of 150!).
- *(PostgreSQL driver tip: Add `?reWriteBatchedInserts=true` to the Postgres JDBC URL so the driver rewrites 50 batched `INSERT INTO t VALUES (?)` calls into a single multi-row `INSERT INTO t VALUES (?), (?), ...` packet—often a 3–5x additional speedup!)*

```java
// Bounded-memory chunked batch insert loop (or use sessionFactory.openStatelessSession()!)
void importRecords(EntityManager em, List<RawRow> rows) {
    int batchSize = 50;
    for (int i = 0; i < rows.size(); i++) {
        em.persist(toEntity(rows.get(i)));
        if (i > 0 && i % batchSize == 0) {
            em.flush(); // Sends JDBC batch to DB
            em.clear(); // CRITICAL: Evicts 50 entities + snapshots from 1st-level cache so heap stays flat!
        }
    }
}
```
*(Alternative: Hibernate's **`StatelessSession`** has **no 1st-level cache**, no dirty checking, and no 2nd-level cache interaction—offering near-raw JDBC streaming throughput while still letting you map entity classes!)*

**2. Bulk JPQL `UPDATE` / `DELETE` & Persistence Context Desynchronization**
```java
Order order = em.find(Order.class, 10L); // order.getStatus() == PENDING (cached in 1st-level cache!)

em.createQuery("UPDATE Order o SET o.status = 'EXPIRED' WHERE o.createdAt < :cutoff")
  .setParameter("cutoff", cutoff)
  .executeUpdate(); // Runs direct SQL UPDATE on DB! Does NOT update 'order' in memory, nor bump @Version unless 'SET o.version = o.version + 1'!

Order sameRef = em.find(Order.class, 10L);
// TRAP: sameRef.getStatus() is STILL 'PENDING' because em.find() hit the 1st-level cache!
```
**Rule:** Always execute bulk DML **at the very start of a transaction** (before loading any entities into the `PersistenceContext`), OR flush pending changes *before* the bulk query and call **`em.clear()`** immediately *after* (`@Modifying(flushAutomatically = true, clearAutomatically = true)` in Spring Data JPA)!

**Watch out.** Notice that bulk JPQL `UPDATE Order o SET o.status = 'EXPIRED'` **does NOT increment `@Version` automatically** unless you write **`UPDATE VERSIONED Order o SET ...`** (HQL `VERSIONED` keyword!) or `SET o.version = o.version + 1`, and `DELETE FROM Order o WHERE ...` **does NOT trigger JPA `CascadeType.REMOVE`** on child collections (unless foreign keys have DB-level `ON DELETE CASCADE`)!

**See also:** [HB1.1](#hb1-1) · [HB2.1](#hb2-1) · [HB3.4](#hb3-4)

**Read more:** [Batching & Bulk DML Operations (Hibernate ORM 6.6 User Guide)](https://docs.jboss.org/hibernate/orm/6.6/userguide/html_single/Hibernate_User_Guide.html#batch)

---

<a id="hb3-4"></a>

#### HB3.4 · ★★ · Explain Hibernate's Second-Level Cache (L2) vs Query Cache, Concurrency Strategies, and why L2 Cache often slows apps down when misused.

> **SHORT ANSWER**
>
> **The First-Level (L1) cache is mandatory, per-`Session`, and stores live Entity object instances; the Second-Level (L2) cache is optional, shared across the `SessionFactory` (via Ehcache/Caffeine locally or Redis/Hazelcast distributed), and stores *disassembled column value arrays* keyed by `@Id`—NOT live entity instances!** Furthermore, L2 Entity Cache **only accelerates lookups by `@Id`** (`em.find` or lazy association traversal), **never arbitrary `WHERE` queries** unless the separate **Query Cache** is enabled (which stores lists of matching `@Id`s and invalidates aggressively on *any* write to that table, turning write-heavy tables into thrashing bottlenecks!).

**DETAILED ANSWER**

Understanding what L2 actually stores—and how Query Cache invalidation works—prevents catastrophic cache thrashing in production.

**1. How L2 Entity Cache & Collection Cache Actually Work**
- Why doesn't L2 store live `Customer` Java instances? Because if Thread 1 and Thread 2 shared the same mutable `Customer` reference across two concurrent `Session`s, Thread 1 calling `customer.setBalance(0)` before rolling back would corrupt Thread 2's active transaction!
- Instead, L2 stores a **`CacheEntry` (dehydrated `Object[]` of primitive/value state)**. Each `Session` hydrates its own private `Customer` instance from that array in nanoseconds without hitting the database.
- **L2 Collection Cache trap:** Caching `@Cacheable` on `Author` and `@Cache` on `Author.books` caches *only the list of Book IDs* `[101, 102, 103]` inside the collection region! If `Book` itself is **not** also `@Cacheable` in the L2 entity cache, traversing `author.getBooks()` causes a **cache-induced N+1 disaster**: 1 L2 cache hit for the IDs `[101, 102, 103]` followed by 3 individual SQL `SELECT * FROM book WHERE id = ?` queries!

**2. The Four `CacheConcurrencyStrategy` Modes**
- **`READ_ONLY`:** Fastest (zero locking overhead); throws an exception if you ever attempt to update the entity. Ideal for immutable reference data (countries, ISO currencies, tax codes).
- **`NONSTRICT_READ_WRITE`:** Evicts entry after transaction commits; brief window of eventual consistency where concurrent reads might see slightly stale data, zero distributed locking.
- **`READ_WRITE`:** Uses soft locks (timestamped markers during commit) to prevent concurrent transactions from re-caching uncommitted/stale DB snapshots after an update. Standard safe choice for read-mostly mutable entities (e.g., 95%+ reads, <5% writes).
- **`TRANSACTIONAL`:** Full JTA XA 2-phase commit cache integration (rarely used in modern microservices).

**3. Why Query Cache + `TimestampsCache` Fails on Write-Heavy Tables**
When you cache `SELECT p FROM Product p WHERE p.category = 'BOOKS'` with `.setHint(HibernateHints.HINT_CACHEABLE, true)`:
1. Query Cache stores: `QueryKey("...category='BOOKS'") -> [id=1, id=5, id=9]` plus the cache write timestamp `T1`.
2. Hibernate maintains an internal **`UpdateTimestampsCache`** region storing the last modification timestamp per table (`products -> T2`).
3. If **any single `INSERT`, `UPDATE`, or `DELETE` touches *any* row in `products`** (even an unrelated `'ELECTRONICS'` item!), `products` timestamp bumps to `T2 > T1` $\rightarrow$ **every single cached query referencing `products` immediately invalidates and misses!** On a table receiving 20 writes/second, the Query Cache achieves a ~0% hit rate while adding synchronization + serialization overhead on every single read and write!

**Watch out.** In an interview, state clearly: *"I restrict Hibernate L2 Cache strictly to immutable or read-mostly reference data (`>95%` read ratio, looked up by `@Id` or `@NaturalId`), never enable Query Cache on frequently mutated tables, and often prefer explicit application-layer caching of immutable DTO projections ([SP8.1]) for complex read aggregations."*

**See also:** [HB1.1](#hb1-1) · [HB3.2](#hb3-2)

**Read more:** [Second-Level Caching (Hibernate ORM 6.6 User Guide)](https://docs.jboss.org/hibernate/orm/6.6/userguide/html_single/Hibernate_User_Guide.html#caching)

---

<a id="hb4"></a>

## HB4 · Locking and concurrency (★★★ Must have)

<a id="hb4-1"></a>

#### HB4.1 · ★★★ · Explain Optimistic Locking (`@Version`), `OPTIMISTIC_FORCE_INCREMENT`, and versionless `@OptimisticLocking(type = DIRTY | ALL)`.

> **SHORT ANSWER**
>
> **`@Version` prevents Lost Updates without holding database row locks during read/think time: Hibernate appends `WHERE id = ? AND version = ?` while incrementing `version = version + 1` on `UPDATE`/`DELETE`, throwing `OptimisticLockException` if `0` rows match.** Use `LockModeType.OPTIMISTIC_FORCE_INCREMENT` on an aggregate root when modifying *child* entities (or verifying invariants across read entities) must bump the *parent's* `@Version` even though no column on the parent table changed! For legacy tables where DBAs forbid adding a `version` column, `@OptimisticLocking(type = OptimisticLockType.DIRTY)` + `@DynamicUpdate` checks old values of modified columns (`WHERE id = ? AND balance = 100`).

**DETAILED ANSWER**

Examine three nuanced scenarios beyond basic `@Version` updates:

**1. Why `READ_COMMITTED` Needs `@Version` (Lost Update)**
Tx A reads `Seat(id=7, bookedBy=null, version=1)`. Tx B reads the same `Seat(id=7, bookedBy=null, version=1)`.
- Without `@Version`, Tx A updates `bookedBy='Alice'` and commits; Tx B updates `bookedBy='Bob'` and commits—silently overwriting Alice's ticket (**Lost Update**)!
- With `@Version`, Tx B runs `UPDATE seats SET booked_by='Bob', version=2 WHERE id=7 AND version=1` $\rightarrow$ `0 rows affected` $\rightarrow$ `OptimisticLockException` rolls back Tx B!

**2. Aggregate Root Invariant Problem (`OPTIMISTIC_FORCE_INCREMENT`)**
Suppose business rule says: *"Total sum of `OrderItem` amounts on an `Order` cannot exceed customer's $1,000 credit limit."*
- Tx A loads `Order(id=1, version=1)` (current items total $600) and inserts a new `OrderItem($350)`. Notice **no column on the `orders` parent row was modified**—only a child row was `INSERT`ed into `order_items`!
- Concurrently, Tx B loads `Order(id=1, version=1)` (still sees $600!) and inserts a different `OrderItem($350)`.
- Both transactions succeed in inserting into `order_items` without colliding on any row—violating the $1,000 invariant ($600 + $350 + $350 = $1,300, known as **Write Skew**)!
- **Fix:** Lock the aggregate root with **`em.lock(order, LockModeType.OPTIMISTIC_FORCE_INCREMENT)`**! Even though `orders` has zero dirty columns, Hibernate forces `UPDATE orders SET version = 2 WHERE id = 1 AND version = 1` at flush time, serializing concurrent invariant modifications on the `Order` root!

```java
@Entity
@OptimisticLocking(type = OptimisticLockType.DIRTY) // Legacy schema alternative when NO @Version column exists!
@DynamicUpdate // Required with DIRTY: generates UPDATE only for modified columns + old values in WHERE!
public class LegacyAccount {
    @Id private Long id;
    private java.math.BigDecimal balance;
    private String phone;
    // If Tx A changes 'phone' while Tx B changes 'balance', BOTH succeed cleanly without conflict!
    // SQL for Tx B: UPDATE legacy_account SET balance = 60 WHERE id = 1 AND balance = 100
}
```

**Watch out.** What happens if you catch `OptimisticLockException` inside the *same* Persistence Context and try to save again? **Never reuse an `EntityManager` / `Session` after ANY JPA exception!** Per the JPA specification, any runtime persistence exception leaves the `PersistenceContext` in an undefined/corrupted state (and marks the transaction `rollbackOnly`). Always let the transaction roll back completely and retry in a **fresh transaction + fresh `EntityManager`**!

**See also:** [HB1.1](#hb1-1) · [HB4.2](#hb4-2) · [HB4.3](#hb4-3)

**Read more:** [Optimistic Locking (Hibernate ORM 6.6 User Guide)](https://docs.jboss.org/hibernate/orm/6.6/userguide/html_single/Hibernate_User_Guide.html#locking-optimistic)

---

<a id="hb4-2"></a>

#### HB4.2 · ★★★ · Compare Pessimistic Lock Modes (`PESSIMISTIC_READ`, `PESSIMISTIC_WRITE`, `PESSIMISTIC_FORCE_INCREMENT`), `NOWAIT` / `SKIP LOCKED`, and deadlock prevention.

> **SHORT ANSWER**
>
> **`PESSIMISTIC_READ` acquires a shared row lock (`SELECT ... FOR SHARE` in Postgres/MySQL 8: lets other readers share, blocks writers), `PESSIMISTIC_WRITE` acquires an exclusive row lock (`SELECT ... FOR UPDATE`: blocks conflicting locks immediately on read), and `PESSIMISTIC_FORCE_INCREMENT` combines `FOR UPDATE` with bumping `@Version` (so non-locking optimistic transactions also detect the change!).** Prevent connection-pool hangs with lock timeouts (`UPGRADE_SKIPLOCKED` / `FOR UPDATE SKIP LOCKED` for job queues, or `jakarta.persistence.lock.timeout = 0` for `NOWAIT`), and prevent deadlocks by **always acquiring multiple row locks in deterministic sorted ID order**.

**DETAILED ANSWER**

Pessimistic locking moves conflict detection from **commit time** to **read time** at the database engine level, holding locks until the current DB transaction commits or rolls back.

**1. Timeout & Queueing Semantics (`jakarta.persistence.lock.timeout` / Hibernate `LockOptions`)**
- **Positive milliseconds (e.g., `"2000"`):** Waits up to 2 seconds for the row lock; throws `PessimisticLockException` / `LockTimeoutException` if still locked.
- **`0` (`LockOptions.NO_WAIT` $\rightarrow$ `SELECT ... FOR UPDATE NOWAIT`):** Fails **instantly** if another transaction holds the lock instead of blocking a HikariCP connection!
- **`-2` (`LockOptions.SKIP_LOCKED` $\rightarrow$ `SELECT ... FOR UPDATE SKIP LOCKED`):** Skips any rows currently locked by other worker pods and returns the next available unlocked rows! This turns PostgreSQL/MySQL 8/Oracle into a rock-solid **concurrent work queue / Outbox poller** across 20 microservice pods with zero contention!

```java
// 1. Concurrent multi-pod Outbox / Task Poller using SKIP LOCKED (Hibernate 6 / JPA)
public List<OutboxEvent> claimNextBatch(EntityManager em, int batchSize) {
    return em.createQuery(
            "SELECT e FROM OutboxEvent e WHERE e.processed = false ORDER BY e.createdAt",
            OutboxEvent.class)
        .setMaxResults(batchSize)
        .setLockMode(LockModeType.PESSIMISTIC_WRITE)
        .setHint("jakarta.persistence.lock.timeout", org.hibernate.LockOptions.SKIP_LOCKED) // -2 -> FOR UPDATE SKIP LOCKED!
        .getResultList();
}

// 2. Deadlock-free money transfer between two accounts (Deterministic lock ordering!)
public void transfer(EntityManager em, Long fromId, Long toId, java.math.BigDecimal amount) {
    Long firstLockId  = Math.min(fromId, toId);
    Long secondLockId = Math.max(fromId, toId);

    // Both Tx(A->B) and Tx(B->A) lock the smaller ID first -> circular wait is mathematically impossible!
    Account first  = em.find(Account.class, firstLockId,  LockModeType.PESSIMISTIC_WRITE);
    Account second = em.find(Account.class, secondLockId, LockModeType.PESSIMISTIC_WRITE);

    Account sender   = fromId.equals(firstLockId) ? first : second;
    Account receiver = fromId.equals(firstLockId) ? second : first;
    sender.debit(amount);
    receiver.credit(amount);
}
```

**Watch out.** Watch out for a classic **1st-Level Cache + Pessimistic Lock bug**: If earlier in the *same* transaction you loaded `Account a = em.find(Account.class, 1L)` *without* a lock (snapshot `balance = 100` cached in L1!), and 50ms later another transaction updated and committed `balance = 40` in the DB, calling `em.lock(a, LockModeType.PESSIMISTIC_WRITE)` locks the DB row (`FOR UPDATE`), **but does NOT refresh `a`'s in-memory Java fields** (`a.getBalance()` still reads stale `100` from L1)! Call **`em.refresh(a, LockModeType.PESSIMISTIC_WRITE)`** if the entity was already loaded in the session prior to acquiring the pessimistic lock!

**See also:** [HB1.1](#hb1-1) · [HB4.1](#hb4-1) · [HB4.3](#hb4-3)

**Read more:** [Pessimistic Locking & Lock Timeouts (Hibernate ORM 6.6 User Guide)](https://docs.jboss.org/hibernate/orm/6.6/userguide/html_single/Hibernate_User_Guide.html#locking-pessimistic)

---

<a id="hb4-3"></a>

#### HB4.3 · ★★★ · How do Database Isolation Levels (`READ COMMITTED`, `REPEATABLE READ`, `SERIALIZABLE`) interact with Hibernate's First-Level Cache?

> **SHORT ANSWER**
>
> **Even when your database runs at `READ COMMITTED` (the default in PostgreSQL, Oracle, and SQL Server), Hibernate's 1st-level cache enforces *entity-level repeatable reads* for any entity already loaded by `@Id` in the current `Session` (`em.find(Account.class, 1L)` returns the cached object instead of newly committed DB data)—while JPQL queries (`SELECT a.balance FROM Account a`) still see newly committed rows!** Furthermore, neither `READ COMMITTED` nor PostgreSQL's Snapshot `REPEATABLE READ` prevents **Write Skew** across disjoint rows unless you promote the invariant via `OPTIMISTIC_FORCE_INCREMENT` / `SELECT FOR UPDATE` on a parent row or run at `SERIALIZABLE`.

**DETAILED ANSWER**

Interviewers love asking how SQL anomalies behave when an ORM sits between your Java code and PostgreSQL vs MySQL InnoDB:

| Isolation Level | Dirty Read | Non-Repeatable Read | Phantom Read | Lost Update (Single Row) | Write Skew (Multi-Row Invariant) |
|---|---|---|---|---|---|
| **`READ COMMITTED`** *(Postgres / Oracle / MSSQL default)* | Prevented | Possible in SQL *(masked for `em.find` cached in L1!)* | Possible | **Possible!** *(Requires `@Version`, `FOR UPDATE`, or atomic `SET x = x - 1`)* | **Possible!** |
| **`REPEATABLE READ`** *(MySQL InnoDB default; Postgres MVCC Snapshot)* | Prevented | Prevented | Prevented in Postgres MVCC *(InnoDB uses gap locks on locking reads)* | **Prevented in Postgres** *(throws `40001` serialization error on concurrent update!)*; **POSSIBLE in MySQL InnoDB!** *(InnoDB non-locking `SELECT` reads snapshot, then `UPDATE` uses latest committed current read!)* | **Possible in both!** |
| **`SERIALIZABLE`** *(Postgres SSI; InnoDB locks)* | Prevented | Prevented | Prevented | Prevented | **Prevented!** *(Must retry `40001` failures!)* |

**Crucial Production Difference: PostgreSQL vs MySQL InnoDB at `REPEATABLE READ`!**
- **PostgreSQL `REPEATABLE READ` (First-Updater-Wins Snapshot Isolation):** If Tx A and Tx B both start snapshots seeing `balance = 100`, Tx A updates to `60` and commits, then when Tx B tries `UPDATE account SET balance = 50 WHERE id = 1`, PostgreSQL detects the concurrent modification automatically and aborts Tx B with `ERROR: could not serialize access due to concurrent update (SQLState 40001)`—even *without* `@Version`!
- **MySQL InnoDB `REPEATABLE READ`:** Non-locking `SELECT` reads from the consistent undo snapshot (`100`), **but `UPDATE` performs a "current read" on the latest committed row** and blindly overwrites `60` with `50` (**Lost Update still happens in MySQL `REPEATABLE READ` unless you use `@Version` or `SELECT ... FOR UPDATE`**)!

**Hibernate Connection Pool Optimization (`connection.provider_disables_autocommit`)**
By default, HikariCP resets `autoCommit = true` and Spring's `JpaTransactionManager` calls `connection.setAutoCommit(false)` right at the start of `@Transactional` (even before executing any query!). Setting:
1. `spring.datasource.hikari.auto-commit=false`
2. `spring.jpa.properties.hibernate.connection.provider_disables_autocommit=true`
lets Hibernate **delay acquiring a physical JDBC connection from HikariCP** until the very first actual SQL statement runs inside `@Transactional`—dramatically shortening connection checkout hold times!

**Watch out.** Calling out that **MySQL InnoDB's default `REPEATABLE READ` still suffers Lost Updates without `@Version` or `FOR UPDATE`** (because `UPDATE` switches from snapshot read to current read), whereas **PostgreSQL `REPEATABLE READ` aborts concurrent updates automatically**, is an elite database/JPA distinction.

**See also:** [HB1.1](#hb1-1) · [HB4.1](#hb4-1) · [HB4.2](#hb4-2)

**Read more:** [Transactions, Concurrency & provider_disables_autocommit (Hibernate ORM User Guide)](https://docs.jboss.org/hibernate/orm/6.6/userguide/html_single/Hibernate_User_Guide.html#transactions)

---

<a id="hb5"></a>

## HB5 · Envers, soft delete and multi-tenancy (★★ Should have)

<a id="hb5-1"></a>

#### HB5.1 · ★★ · How does Hibernate Envers (`@Audited`) capture entity change history compared to JPA Entity Listeners (`@PrePersist` / `@PreUpdate`) or DB triggers?

> **SHORT ANSWER**
>
> **JPA `@EntityListeners` (and Spring Data's `@CreatedDate` / `@LastModifiedBy`) only overwrite *in-place metadata columns* on the main row, keeping zero historical versions.** Hibernate **Envers (`@Audited`)** hooks into Hibernate's internal event system inside the **exact same ACID DB transaction** to insert immutable historical snapshots into shadow `*_AUD` tables tied to a global `REVINFO` revision transaction table (capturing `ADD`, `MOD`, and `DEL` revisions plus custom user/trace metadata). Use ValidityAuditStrategy (`REVEND` column) when historical point-in-time queries must be fast!

**DETAILED ANSWER**

Regulated fintech, healthcare, and enterprise platforms frequently must answer: *"What did Contract `#842` and its clauses look like at 14:32 UTC on Nov 12, and which user changed it?"*

**How Envers Organizes Audit Tables**
1. **`REVINFO` table:** 1 row per committing transaction (`REV` sequence ID, `REVTSTMP` epoch ms, plus custom columns like `actor_user_id`, `trace_id` via a custom `@RevisionEntity` + `RevisionListener`).
2. **`{table}_AUD` shadow tables:** Mirrors all `@Audited` columns of the entity (skip transient/PII/blobs via `@NotAudited`), adding:
   - `REV` (Composite PK with entity `id`)
   - `REVTYPE` (`0 = ADD`, `1 = MOD`, `2 = DEL`)

```java
@Entity
@Audited // Automatically tracks INSERT, UPDATE, DELETE into contract_AUD inside the same transaction!
public class Contract {
    @Id @GeneratedValue private Long id;
    private java.math.BigDecimal creditLimit;
    private String status;

    @NotAudited // Exclude high-churn non-compliance fields to avoid noisy _AUD rows!
    private java.time.Instant lastViewedAt;
}

// Querying point-in-time history via AuditReader:
public Contract getContractAsOf(EntityManager em, Long contractId, java.time.Instant pointInTime) {
    org.hibernate.envers.AuditReader reader = org.hibernate.envers.AuditReaderFactory.get(em);
    Number rev = reader.getRevisionNumberForDate(java.util.Date.from(pointInTime));
    return reader.find(Contract.class, contractId, rev);
}
```

**`DefaultAuditStrategy` vs `ValidityAuditStrategy` (Crucial Performance Choice!)**
- **`DefaultAuditStrategy`:** Only inserts into `*_AUD` (`append-only`). Fast writes, **slow point-in-time reads** (requires a correlated `MAX(REV) <= :targetRev` subquery on every historical lookup!).
- **`ValidityAuditStrategy` (`org.hibernate.envers.audit_strategy = ValidityAuditStrategy`):** Adds a **`REVEND`** column to `*_AUD`! Updating an entity sets `REVEND = currentRev` on the previous audit row and inserts the new row with `REVEND = NULL`. Point-in-time queries turn into an ultra-fast indexed range check: `WHERE id = ? AND REV <= :targetRev AND (REVEND > :targetRev OR REVEND IS NULL)`!

**Watch out.** Just like bulk DML bypasses L1/L2 caches ([HB3.3](#hb3-3)), **bulk JPQL `UPDATE` / `DELETE` statements and external raw SQL scripts completely bypass Hibernate Envers event listeners**! If compliance requires capturing *even DBA SQL scripts or bulk updates*, pair or replace Envers with PostgreSQL triggers / Debezium WAL CDC.

**See also:** [HB3.3](#hb3-3) · [HB5.2](#hb5-2)

**Read more:** [Envers Auditing & ValidityAuditStrategy (Hibernate ORM 6.6 User Guide)](https://docs.jboss.org/hibernate/orm/6.6/userguide/html_single/Hibernate_User_Guide.html#envers)

---

<a id="hb5-2"></a>

#### HB5.2 · ★★ · How does Hibernate 6.4+'s built-in `@SoftDelete` improve over legacy `@SQLDelete` + `@Where`, and what traps remain with Unique Constraints and Foreign Keys?

> **SHORT ANSWER**
>
> **Hibernate 6.4 introduced native `@SoftDelete`, replacing brittle two-annotation hacks (`@SQLDelete` + deprecated `@Where` / `@SQLRestriction`) with a single annotation that intercepts `em.remove()` into an `UPDATE ... SET deleted = true`, automatically filters soft-deleted rows across `em.find()`, JPQL, lazy collections, and `@ManyToMany` join tables, and requires no boolean `deleted` field cluttering your Java domain model!** Two relational traps still remain with *any* soft-delete design: **standard `UNIQUE(email)` constraints block re-registering a soft-deleted user** (fix with a PostgreSQL **partial unique index** `WHERE deleted = false`), and **eager/not-found `@ManyToOne` pointers to a soft-deleted target entity break referential assumptions**.

**DETAILED ANSWER**

Before Hibernate 6.4, developers combined `@SQLDelete(sql = "UPDATE users SET deleted = true WHERE id = ?")` with `@Where(clause = "deleted = false")` (renamed `@SQLRestriction` in 6.3). That legacy pattern forgot `@Version` optimistic checks inside raw SQL strings unless manually hardcoded (`AND version = ?`), and completely failed to soft-delete `@ElementCollection` or `@ManyToMany` join-table rows!

**1. Modern Hibernate 6.4+ `@SoftDelete`**
```java
import jakarta.persistence.*;
import org.hibernate.annotations.SoftDelete;
import org.hibernate.annotations.SoftDeleteType;
import org.hibernate.type.YesNoConverter;

@Entity
@Table(name = "customers")
// Option A: Boolean flag (default column 'deleted', or 'active' with SoftDeleteType.ACTIVE!)
// Option B: Timestamp (strategy = SoftDeleteType.TIMESTAMP, columnName = "deleted_at") in newer 6.5+!
@SoftDelete(columnName = "deleted", converter = YesNoConverter.class)
public class Customer {
    @Id @GeneratedValue private Long id;
    private String email;

    // Can even put @SoftDelete directly on @ManyToMany or @ElementCollection join tables!
    @ManyToMany
    @SoftDelete
    private java.util.Set<Role> roles = new java.util.HashSet<>();
}
```
When you call `em.remove(customer)`, Hibernate automatically generates `UPDATE customers SET deleted = 'Y' WHERE id = ?` (respecting `@Version` if present!) and appends `AND c1_0.deleted = 'N'` to `em.find()`, JPQL queries, and association loads! *(Note: Raw `createNativeQuery` still queries actual SQL tables directly unless you filter `deleted = 'N'` yourself!)*

**2. The Three Production Traps of Soft Delete**
1. **Unique Constraints Blocking Re-registration:** Alice (`alice@example.com`) deletes her account (`deleted = 'Y'`), then signs up again next month. A standard `ALTER TABLE customers ADD CONSTRAINT uq_email UNIQUE (email)` **rejects her signup** because the soft-deleted row still occupies `'alice@example.com'`!
   - **PostgreSQL / SQL Server Fix (Partial Unique Index):**
     ```sql
     CREATE UNIQUE INDEX uq_customers_active_email ON customers (email) WHERE deleted = 'N';
     ```
   - **MySQL 8 Fix** (lacks `WHERE` on unique indexes): Include `deleted_at` timestamp (defaulting to `'1970-01-01 00:00:00'` when active) or generated virtual column `(CASE WHEN deleted = 'N' THEN email ELSE NULL END)` in the `UNIQUE` index (since SQL `UNIQUE` allows multiple `NULL`s!).
2. **Dangling `@ManyToOne` References:** Historical `Invoice` `#500` references `Customer` `#12`, who later soft-deletes. Loading `Invoice` and initializing `invoice.getCustomer()` executes `SELECT ... FROM customers WHERE id = 12 AND deleted = 'N'`, returning **0 rows** and throwing **`EntityNotFoundException`**! For historical/immutable audit references (`Invoice` $\rightarrow$ `Customer`), consider separating account deactivation (`status = DEACTIVATED` business state) from physical/ORM-level `@SoftDelete`, or archiving via Envers / history tables!
3. **GDPR "Right to Erasure":** Soft-deleting PII does **not** satisfy GDPR erasure requests—you must either physically delete, crypto-shred, or anonymize PII columns (`email = 'anon-' || id`) upon retention expiry.

**Watch out.** Bringing up **partial unique indexes (`WHERE deleted = false`)** and **historical `Invoice -> soft-deleted Customer` `EntityNotFoundException`s** immediately proves you've actually operated soft-delete systems in production rather than just reading tutorials.

**See also:** [HB5.1](#hb5-1) · [HB5.3](#hb5-3)

**Read more:** [Soft Deletes (Hibernate ORM 6.6 User Guide)](https://docs.jboss.org/hibernate/orm/6.6/userguide/html_single/Hibernate_User_Guide.html#soft-delete)

---

<a id="hb5-3"></a>

#### HB5.3 · ★★ · Compare the three SaaS Multi-Tenancy strategies in Hibernate 6 (`DATABASE`, `SCHEMA`, and `@TenantId` Discriminator + PostgreSQL RLS).

> **SHORT ANSWER**
>
> **Separate Database per tenant offers maximal physical isolation and per-tenant backup/restore at highest infrastructure cost; Separate Schema per tenant shares one DB instance/pool via `MultiTenantConnectionProvider` (`SET search_path`) at the cost of migrating thousands of schemas during deployments; and Shared Table Discriminator (`@TenantId` in Hibernate 6) scales cleanly to 100,000+ tenants with 1 Flyway migration!** With `@TenantId`, always pair Hibernate's ORM-level `WHERE tenant_id = ?` injection with **PostgreSQL Row-Level Security (RLS)** as defense-in-depth so even a buggy native SQL query can never leak cross-tenant data!

**DETAILED ANSWER**

Hibernate 6 elevated **Discriminator Multi-Tenancy (`@TenantId`)** into a first-class feature wired directly to `CurrentTenantIdentifierResolver<String>`:

| Dimension | Separate Database | Separate Schema | Shared Table (`@TenantId` Discriminator) |
|---|---|---|---|
| **Hibernate Hook** | `MultiTenantConnectionProvider` routes to tenant `DataSource` | `MultiTenantConnectionProvider` runs `SET search_path TO tenant_x` | **`@TenantId` field** + `CurrentTenantIdentifierResolver` |
| **Tenant Scale** | 10s – low 100s (Enterprise tiers) | 100s – ~1,000 (DDL migrations slow down at 5,000 schemas!) | **10,000s – Millions** (B2B SaaS standard) |
| **L2 Cache Safety** | Isolated per `SessionFactory` / key | Hibernate prefixes tenant ID onto L2 keys | Hibernate prefixes tenant ID onto L2 keys automatically |
| **Main Risk** | Connection pool proliferation | Flyway migration time ($O(\text{tenants})$) | Cross-tenant data leak on native SQL if DB RLS isn't enabled! |

**Implementing `@TenantId` + Defense-in-Depth PostgreSQL RLS**

```java
@MappedSuperclass
public abstract class TenantAwareEntity {
    @TenantId // Hibernate 6 auto-populates on INSERT and auto-appends 'WHERE tenant_id = ?' on JPQL & find()!
    @Column(name = "tenant_id", nullable = false, updatable = false)
    private String tenantId;
}

@Component
public class SecurityContextTenantResolver implements org.hibernate.context.spi.CurrentTenantIdentifierResolver<String> {
    @Override
    public String resolveCurrentTenantIdentifier() {
        return TenantContext.getRequiredTenantId(); // Populated from verified JWT claim in SecurityFilterChain!
    }
    @Override
    public boolean validateExistingCurrentSessions() { return true; }
}
```
- **Caveat of `@TenantId` alone:** In Hibernate 6, `@TenantId` automatically filters `SELECT`, `UPDATE`, and `DELETE` generated by JPQL/Criteria and `em.find()` (when Hibernate 6.4+ / tenant-aware find or RLS is active—note earlier 6.x versions didn't filter `em.find(Class, id)` by `@TenantId` unless checked or via RLS, and **raw `createNativeQuery` is NEVER modified by `@TenantId`**!).
- **Defense-in-Depth with PostgreSQL Row-Level Security (RLS):**
  Execute `SELECT set_config('app.current_tenant', ?, true)` when checking out the transaction connection (`SET LOCAL`), and enable `CREATE POLICY tenant_isolation ON invoices USING (tenant_id = current_setting('app.current_tenant'));` in Postgres! Even if a developer writes `em.createNativeQuery("SELECT * FROM invoices")` forgetting the `WHERE` clause, PostgreSQL enforces zero cross-tenant leakage at the storage engine layer!

**Watch out.** Always remember **Composite Indexes** on `@TenantId` tables! Every index on a shared multi-tenant table should generally lead with `tenant_id` (e.g., `CREATE INDEX idx_invoices_tenant_status ON invoices (tenant_id, status, created_at DESC)`) so each tenant's queries scan only their tight contiguous B-Tree slice!

**See also:** [HB3.4](#hb3-4) · [HB5.2](#hb5-2)

**Read more:** [Multi-Tenancy & @TenantId (Hibernate ORM 6.6 User Guide)](https://docs.jboss.org/hibernate/orm/6.6/userguide/html_single/Hibernate_User_Guide.html#multitenancy)

---

<a id="hb6"></a>

## HB6 · Beyond Hibernate (★ Good to have)

<a id="hb6-1"></a>

#### HB6.1 · ★ · When should you combine or replace JPA/Hibernate with jOOQ, Spring Data JDBC, or `JdbcClient`—and can Hibernate and jOOQ share one transaction?

> **SHORT ANSWER**
>
> **JPA/Hibernate excels at OLTP write-side Domain-Driven Design aggregates (dirty checking, optimistic locking, cascading state graphs), whereas jOOQ excels at complex, type-safe compile-time SQL (CTEs, window functions, `UPSERT`s, multi-join analytical reporting) where fighting JPQL/ORM impedance hurts productivity.** Yes—Hibernate and jOOQ (or Spring 6.1's `JdbcClient`) cleanly **share the exact same physical JDBC Connection and `@Transactional` boundary** via Spring's `DataSourceTransactionManager` / `JpaTransactionManager`! Just call `em.flush()` before running a jOOQ read/write if uncommitted managed entity mutations exist in Hibernate's L1 cache.

**DETAILED ANSWER**

Senior architects don't treat "ORM vs SQL" as an all-or-nothing religious war—they apply a **CQRS-lite split inside the same module and database**:

| Tool | Sweet Spot | What You Give Up |
|---|---|---|
| **JPA / Hibernate 6** | Rich mutable domain aggregates, `@Version` optimistic locking, Envers auditing, standard CRUD. | Complex analytical SQL (`WITH RECURSIVE`, `LATERAL` joins, `ON CONFLICT DO UPDATE`), invisible lazy-loading surprises if undisciplined. |
| **jOOQ** | Compile-time type-safe Java DSL generated directly from your Flyway DB schema! Zero reflection surprises, full native Postgres/Oracle SQL power. | No automatic dirty checking or unit-of-work graph persistence (you write explicit `INSERT`/`UPDATE` statements). |
| **Spring Data JDBC** | DDD Aggregate Roots *without* lazy loading, *without* L1 cache/dirty checking, and *without* session lifecycle traps (saves full aggregate explicitly on `save()`). | No automatic partial-column dirty checking, smaller ecosystem than JPA. |
| **Spring `JdbcClient`** *(Spring 6.1+)* | Lightweight fluent wrapper over `NamedParameterJdbcTemplate` mapping rows straight into Java `record`s with zero extra dependencies! | Runtime SQL strings (not compile-time checked against schema unless tested via Testcontainers). |

```java
@Service
public class OrderAnalyticsService {
    private final EntityManager em;
    private final org.jooq.DSLContext dsl; // Auto-configured by spring-boot-starter-jooq sharing the SAME DataSource!

    public OrderAnalyticsService(EntityManager em, org.jooq.DSLContext dsl) {
        this.em = em;
        this.dsl = dsl;
    }

    @Transactional
    public RegionalRankDto placeOrderAndComputeLiveRank(Order newOrder) {
        em.persist(newOrder);
        em.flush(); // CRITICAL: Flush Hibernate's write-behind buffer so jOOQ sees 'newOrder' on the shared JDBC connection!

        // jOOQ executes type-safe SQL Window Function on the exact same uncommitted DB transaction!
        return dsl.select(
                ORDERS.REGION,
                org.jooq.impl.DSL.rank().over(
                    org.jooq.impl.DSL.partitionBy(ORDERS.REGION).orderBy(ORDERS.TOTAL.desc())).as("rank"))
            .from(ORDERS)
            .where(ORDERS.ID.eq(newOrder.getId()))
            .fetchOneInto(RegionalRankDto.class);
    }
}
```

**Watch out.** Highlighting the **`em.flush()` bridge** when mixing Hibernate writes and jOOQ / `JdbcClient` queries inside a single `@Transactional` method shows you understand *why* Hibernate buffers writes in memory while jOOQ talks directly to the underlying `TransactionSynchronizationManager`-bound JDBC `Connection`!

**See also:** [HB1.2](#hb1-2) · [HB3.2](#hb3-2) · [HB6.2](#hb6-2)

**Read more:** [Using jOOQ with JPA / Hibernate](https://www.jooq.org/doc/latest/manual/sql-execution/alternative-execution-models/using-jooq-with-jpa/)

---

<a id="hb6-2"></a>

#### HB6.2 · ★ · What changed in Jakarta Persistence 3.2 / Hibernate 6 & 7 (`StatelessSession` upgrades, `@JdbcTypeCode(SqlTypes.JSON)`, Jakarta Data Repositories, Virtual Threads)?

> **SHORT ANSWER**
>
> **Modern Hibernate 6.x (and Jakarta Persistence 3.2 / Hibernate 7) modernized five big areas: native `@JdbcTypeCode(SqlTypes.JSON)` mapping straight to Jackson/JSONB without third-party `vladmihalcea/hypersistence-utils` types, unified AST-based SQM query parsing (auto-deduplicating entity `JOIN FETCH`es without SQL `DISTINCT`), enhanced `StatelessSession` (`upsert`), compile-time Metamodel / Jakarta Data `@Repository` generation via annotation processors, and Virtual Thread friendliness (replacing internal `synchronized` blocks with `ReentrantLock` to avoid carrier thread pinning).**

**DETAILED ANSWER**

Dropping concrete Hibernate 6 / Jakarta Persistence 3.2 advancements in an interview immediately signals active, up-to-date engineering experience:

1. **First-Class JSON / JSONB Support (`@JdbcTypeCode(SqlTypes.JSON)`):**
   Previously, mapping a Java POJO/`record`/`Map` to a PostgreSQL `jsonb` or MySQL `json` column required external `hibernate-types` libraries. In Hibernate 6+, it is built right in (delegating directly to Jackson or JSON-B on your classpath!) and even supports JSON path functions in HQL:
   ```java
   @Entity
   public class Product {
       @Id @GeneratedValue private Long id;

       @JdbcTypeCode(org.hibernate.type.SqlTypes.JSON) // Maps directly to PostgreSQL 'jsonb'!
       private ProductSpecs specs;
   }
   public record ProductSpecs(int weightGrams, java.util.List<String> certifications) {}
   ```
2. **Positional JDBC Parameter Binding in Hibernate 6:**
   Hibernate 5 hydrated entities from JDBC `ResultSet`s by **column alias String lookup** (`rs.getLong("id1_0_0_")`), spending measurable CPU hashing strings on wide rows. Hibernate 6 switched internal `ResultSet` reading to **1-based integer column index position** (`rs.getLong(1)`), cutting CPU allocation and speeding up high-volume result hydration!
3. **`StatelessSession.upsert(...)` & Jakarta Data (`@Repository` at Compile Time):**
   Hibernate 6.3+ added clean `statelessSession.upsert(detachedEntity)` generating SQL `MERGE` / `ON CONFLICT DO UPDATE`, plus compile-time annotation processor repositories (`hibernate-jpamodelgen` / **Jakarta Data 1.0**) that validate HQL syntax **at `javac` compile time** instead of crashing at runtime startup!
4. **R2DBC / Hibernate Reactive vs Virtual Threads + Standard JDBC/Hibernate:**
   Because standard JDBC is blocking, reactive WebFlux apps needed **R2DBC** (which intentionally refuses to be a full ORM with lazy-loading proxies because hidden blocking network calls inside a getter violate reactive streams!) or **Hibernate Reactive** (backed by Vert.x non-blocking DB clients returning `Uni<T>`). With **Java 21+ Virtual Threads**, standard imperative Hibernate ORM over JDBC scales smoothly to high I/O concurrency without rewriting domain code in `Mono`/`Uni` chains—provided HikariCP pool sizing and query latency are kept tight!

**Watch out.** Never put business columns you frequently index, filter, or join across inside a `@JdbcTypeCode(SqlTypes.JSON)` blob just to avoid writing a Flyway `ALTER TABLE` migration! Keep relational keys, foreign keys, and hot filter predicates as proper typed SQL columns, reserving `jsonb` for genuinely semi-structured/extensible attributes (indexed selectively via PostgreSQL GIN indexes when needed).

**See also:** [HB3.2](#hb3-2) · [HB3.3](#hb3-3) · [HB6.1](#hb6-1)

**Read more:** [JSON Mapping & Migration Guides (Hibernate ORM 6.6 User Guide)](https://docs.jboss.org/hibernate/orm/6.6/userguide/html_single/Hibernate_User_Guide.html#basic-mapping-json)

---

<a id="hbq"></a>

## HBQ · Self-check quiz (★★ Should have)

Test your mastery with 8 real-world production debugging drills. Answer each scenario out loud before checking the short and detailed explanations!

---

<a id="hbq-1"></a>

#### HBQ.1 · ★★★ · Scenario: Inside a `@Transactional` method (WITHOUT `readOnly = true`), you load `User u = em.find(User.class, 1L)`, call `u.setEmail("temp-masked@example.com")` solely to mask the email before passing `u` to a PDF generator, and NEVER call `em.persist(u)` or `repo.save(u)`. Next day, User #1 complains they cannot log in because their DB email became `temp-masked@example.com`! Why?

> **SHORT ANSWER**
>
> **`u` is a `Managed` entity inside an active read-write Persistence Context!** At transaction commit, Hibernate automatically flushes and runs **Dirty Checking**, spots `u.email` differing from its loaded snapshot, and executes `UPDATE users SET email = 'temp-masked@example.com' WHERE id = 1`—even though you never called `save()`!

**DETAILED ANSWER**

Never mutate a `Managed` entity in-place for presentation/formatting! Instead, map to an immutable `record` DTO projection (best), mark read-only flows `@Transactional(readOnly = true)` (which disables dirty-checking snapshots in Hibernate), or call `em.detach(u)` before making transient in-memory mutations.

**See also:** [HB1.1](#hb1-1) · [HB3.2](#hb3-2)

---

<a id="hbq-2"></a>

#### HBQ.2 · ★★★ · Scenario: `Employee` has `@Column(unique = true) String badgeNumber`. In one `@Transactional` method, you call `em.remove(oldEmployee)` (who had badge `"B-99"`) and immediately call `em.persist(new Employee("B-99"))`. Transaction commit crashes with `ConstraintViolationException: duplicate key value violates unique constraint`! Why didn't `remove()` free `"B-99"` first?

> **SHORT ANSWER**
>
> **During `flush()`, Hibernate's `ActionQueue` executes SQL actions in a fixed type order—NOT the chronological order of your Java calls—running all `INSERT`s (`Step 1`) BEFORE all `DELETE`s (`Step 6`)!**

**DETAILED ANSWER**

When `INSERT INTO employee (badge_number) VALUES ('B-99')` runs first, `oldEmployee`'s row is still sitting in the table waiting for Step 6's `DELETE`! Fix this by calling **`em.flush()`** immediately after `em.remove(oldEmployee)` (forcing the `DELETE` out to the DB first) before calling `em.persist(newEmployee)`—or in PostgreSQL, declaring constraints `DEFERRABLE INITIALLY DEFERRED` if cross-row swaps are routine.

**See also:** [HB1.2](#hb1-2)

---

<a id="hbq-3"></a>

#### HBQ.3 · ★★★ · Scenario: You configured `spring.jpa.properties.hibernate.jdbc.batch_size=50`, `order_inserts=true`, and loop over 5,000 `MetricPoint` entities calling `em.persist(p)`. Yet database monitoring shows 5,000 individual unbatched `INSERT` roundtrips taking 14 seconds! What single annotation on `MetricPoint` is the most likely culprit?

> **SHORT ANSWER**
>
> **`@Id @GeneratedValue(strategy = GenerationType.IDENTITY)`!** Because `IDENTITY` auto-increment values are generated by the database *during* insertion, Hibernate must execute each `INSERT` synchronously inside `em.persist()` to learn the entity's primary key—completely disabling transactional write-behind and JDBC batching!

**DETAILED ANSWER**

Switch `@GeneratedValue` to **`GenerationType.SEQUENCE`** (with `allocationSize = 50` matching `INCREMENT BY 50` on the DB sequence) or a client-generated **UUIDv7**, and remember to call `em.flush(); em.clear();` every 50 items so the 1st-level cache doesn't grow unbounded across large imports.

**See also:** [HB2.1](#hb2-1) · [HB3.3](#hb3-3)

---

<a id="hbq-4"></a>

#### HBQ.4 · ★★★ · Scenario: You noticed `@ManyToOne Customer customer` on `Order` was causing extra queries, so a teammate verified it says `@ManyToOne(fetch = FetchType.EAGER) Customer customer`. Yet running `em.createQuery("SELECT o FROM Order o WHERE o.status = 'SHIPPED'")` returning 200 orders across 200 distinct customers STILL fires 201 SQL `SELECT` queries! Why didn't `EAGER` join them?

> **SHORT ANSWER**
>
> **`FetchType.EAGER` tells *when* the association must be loaded (before returning from `getResultList()`), NOT *how*!** While `em.find()` generates a `LEFT JOIN` for `EAGER` associations, a JPQL query without `JOIN FETCH` executes `SELECT * FROM orders` first and then immediately loops over the 200 results firing 200 individual `SELECT * FROM customers WHERE id = ?` queries!

**DETAILED ANSWER**

Even worse, with `FetchType.EAGER` you pay those 200 extra `SELECT`s on *every* JPQL query touching `Order`, even when the caller doesn't use `Customer` at all! Always mark `@ManyToOne(fetch = FetchType.LAZY)`, and opt into single-query joins explicitly per use-case via `JOIN FETCH o.customer`, `@EntityGraph`, or DTO projections.

**See also:** [HB1.3](#hb1-3) · [HB3.1](#hb3-1)

---

<a id="hbq-5"></a>

#### HBQ.5 · ★★ · Scenario: `Article` has `@ManyToMany List<Tag> tags = new ArrayList<>()` with 12 tags attached. A user clicks "X" to remove 1 tag (`article.getTags().remove(tagToRemove)`). Looking at SQL logs, Hibernate deletes ALL 12 rows from `article_tags` and executes 11 `INSERT`s! How do you turn that into 1 single `DELETE` statement?

> **SHORT ANSWER**
>
> **Change `List<Tag>` to `Set<Tag> tags = new HashSet<>()` (making sure `Tag` implements proper `equals()` and `hashCode()`)!**

**DETAILED ANSWER**

An unindexed `List` on `@ManyToMany` maps to a Hibernate **`PersistentBag`** (unordered collection allowing duplicates without an `@OrderColumn` primary key), forcing Hibernate to wipe all join rows for `article_id` and re-insert remaining elements to preserve bag semantics. Switching to `Set<Tag>` maps to `PersistentSet`, matching the join table's composite primary key `(article_id, tag_id)` and emitting a single `DELETE FROM article_tags WHERE article_id = ? AND tag_id = ?`.

**See also:** [HB1.4](#hb1-4) · [HB2.3](#hb2-3)

---

<a id="hbq-6"></a>

#### HBQ.6 · ★★★ · Scenario: Your MySQL 8 InnoDB database runs at its default `REPEATABLE READ` isolation level. Two concurrent threads read `Coupon(id=5, remainingUses=1)` (which has NO `@Version` field), both check `if (coupon.getRemainingUses() > 0)`, decrement to `0`, and commit. Both transactions succeed with ZERO errors—redeeming a single-use coupon TWICE! Why didn't `REPEATABLE READ` stop this?

> **SHORT ANSWER**
>
> **In MySQL InnoDB's `REPEATABLE READ`, plain `SELECT` uses an MVCC snapshot read (both threads see `remainingUses = 1`), whereas `UPDATE` switches to a "current read" on the latest committed row without checking whether the column changed since the transaction's snapshot started—allowing a classic Lost Update!**

**DETAILED ANSWER**

*(Note: PostgreSQL's `REPEATABLE READ` *would* have thrown `SQLState 40001` here, though PostgreSQL defaults to `READ COMMITTED` where Lost Updates also occur without protection!)* Prevent Lost Updates across **all** RDBMS engines by adding `@Version` (Optimistic Locking), locking on read via `LockModeType.PESSIMISTIC_WRITE` (`SELECT ... FOR UPDATE`), or executing an atomic conditional SQL update (`UPDATE Coupon c SET c.remainingUses = c.remainingUses - 1 WHERE c.id = :id AND c.remainingUses > 0` checking `updatedRows == 1`).

**See also:** [HB4.1](#hb4-1) · [HB4.2](#hb4-2) · [HB4.3](#hb4-3)

---

<a id="hbq-7"></a>

#### HBQ.7 · ★★ · Scenario: Inside one `@Transactional` method, you load `Subscription sub = em.find(Subscription.class, 9L)` (`sub.isActive()` is `true`), run `em.createQuery("UPDATE Subscription s SET s.active = false WHERE s.expiresAt < CURRENT_TIMESTAMP").executeUpdate()` (which updates row #9 in the DB), and later pass `em.find(Subscription.class, 9L)` to a billing helper. Why does the billing helper still charge the expired subscription?

> **SHORT ANSWER**
>
> **Bulk JPQL `UPDATE` statements execute SQL directly against the database, completely bypassing Hibernate's 1st-level cache (`PersistenceContext`)!** The second `em.find(Subscription.class, 9L)` hits the L1 identity map and returns the stale in-memory `sub` instance where `active` is still `true`!

**DETAILED ANSWER**

Even riskier: if anything later modifies another field on `sub` before transaction commit, Hibernate's dirty checking can even flush `active = true` back over the database row! Always execute bulk JPQL DML before loading entities, or call `em.flush()` before and **`em.clear()`** (or `em.refresh(sub)`) immediately after `executeUpdate()`.

**See also:** [HB1.1](#hb1-1) · [HB3.3](#hb3-3)

---

<a id="hbq-8"></a>

#### HBQ.8 · ★★ · Scenario: You added `@SoftDelete` to `User` (`@Column(unique = true) String username`). Testing account deletion works great (`UPDATE users SET deleted = true`), until QA tries creating a new user with the same `username` `"ankit"` as a previously deleted account—crashing with a database `UniqueConstraint` violation! How do you fix the schema cleanly in PostgreSQL vs MySQL?

> **SHORT ANSWER**
>
> **Standard SQL `UNIQUE(username)` enforces uniqueness across *all* physical rows in the table regardless of `deleted = true/false`!** In PostgreSQL (or SQL Server), replace the table `UNIQUE` constraint with a **partial unique index**: `CREATE UNIQUE INDEX uq_users_active_username ON users (username) WHERE deleted = false;`.

**DETAILED ANSWER**

Because MySQL does not support partial `WHERE` clauses on unique indexes, on MySQL 8 either store `deleted_at BIGINT NOT NULL DEFAULT 0` (setting `deleted_at = UNIX_TIMESTAMP()` or entity `id` on soft-delete) with composite `UNIQUE (username, deleted_at)`, or index a generated virtual column `active_username VARCHAR(255) AS (IF(deleted = 0, username, NULL)) UNIQUE` (taking advantage of standard SQL allowing multiple `(username = NULL)` entries in a `UNIQUE` index!).

**See also:** [HB5.2](#hb5-2)