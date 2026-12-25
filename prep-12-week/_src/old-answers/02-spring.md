# 8.2 Spring and persistence

## 1. How does Spring Boot decide which beans to auto-configure?

> `@SpringBootApplication` includes `@EnableAutoConfiguration`. Boot loads every auto-configuration class listed in `META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports` in the jars on the classpath, then keeps only those whose **`@Conditional...` checks pass** (class present, property set, no bean of that type already defined).
> Your own beans win because auto-configured beans are `@ConditionalOnMissingBean`. Use `--debug` or the Actuator `conditions` endpoint to see why something did or did not apply.

**Step by step**
1. `@SpringBootApplication` = `@Configuration` + `@ComponentScan` + `@EnableAutoConfiguration`.
2. An import selector reads the `.imports` files from every jar (each starter ships its own). This replaced `spring.factories` for auto-configuration.
3. Each candidate class carries conditions, evaluated while the configuration is parsed:
   - `@ConditionalOnClass` (a library is on the classpath, such as `DataSource`)
   - `@ConditionalOnMissingBean` (back off if the application defined its own)
   - `@ConditionalOnProperty` (a feature flag in `application.yml`)
   - `@ConditionalOnWebApplication` and others
4. Ordering uses `@AutoConfiguration(before = ..., after = ...)`.
5. In **Spring Boot 4** the old single `spring-boot-autoconfigure` jar was split into focused modules, each with its own auto-configuration and starter. The mechanism is unchanged.

**Debugging**
- Run with `--debug` (or `debug=true`) to print the *conditions evaluation report*: positive matches, negative matches with reasons, and exclusions.
- Exclude one with `@SpringBootApplication(exclude = X.class)` or `spring.autoconfigure.exclude`.

EXAMPLE: Defining your own `ObjectMapper` bean makes Boot's Jackson auto-configuration back off, because its bean method is `@ConditionalOnMissingBean`. Where Boot offers a customizer hook, use that instead so you keep the rest of the defaults.

```java
@AutoConfiguration
@ConditionalOnClass(DataSource.class)
public class MyAuditAutoConfiguration {
    @Bean
    @ConditionalOnMissingBean
    AuditService auditService() { return new DefaultAuditService(); }
}
```

## 2. Why does `@Transactional` not apply on a private method or a self-call?

> Spring implements `@Transactional` with a **proxy** that wraps the bean and starts or commits the transaction around the call. A call from **outside** goes through the proxy. A call from **inside** the class (`this.method()`) bypasses it, and **private** methods cannot be intercepted by a proxy, so no transaction starts.
> **Fix:** move the method to another bean, use `TransactionTemplate`, or use AspectJ weaving.

**How it works.** Spring creates a JDK dynamic proxy (when the bean implements an interface) or a CGLIB subclass. The proxy runs the `TransactionInterceptor`, then calls the real object. Code inside the real object calls `this`, which is the target and not the proxy.

**What is and is not intercepted**
- `public` methods called from another bean: yes.
- Self-invocation, `this.save()`: no.
- `private` methods: no. (Spring 6 and later also support `protected` and package-visible methods with class-based proxies, but not private ones.)
- `final` methods or classes with CGLIB: cannot be overridden, so no.

**Fixes (best first)**
1. Move the transactional method to a separate bean and inject it.
2. Use `TransactionTemplate` for an explicit boundary inside one class.
3. Inject a self-reference (for example `@Lazy` on a `self` field). This works but hides the design smell.
4. Switch to AspectJ mode (`@EnableTransactionManagement(mode = ASPECTJ)`), which weaves the code into the class itself.

EXAMPLE:

```java
@Service
class OrderService {
    public void placeOrder(Order o) {
        validate(o);
        saveAndAudit(o);              // self-call: NO transaction here
    }
    @Transactional
    public void saveAndAudit(Order o) { ... }
}

// Fix: explicit boundary
@Service
class OrderService {
    private final TransactionTemplate tx;
    public void placeOrder(Order o) {
        validate(o);
        tx.executeWithoutResult(status -> saveAndAudit(o));
    }
}
```

## 3. Give one use each for `REQUIRED`, `REQUIRES_NEW` and `NESTED`.

> **`REQUIRED`** (default): join the current transaction, or start one. *Use for ordinary service methods.*
> **`REQUIRES_NEW`**: suspend the current transaction and run in a new, independent one. *Use for an audit record that must survive a rollback of the outer work.*
> **`NESTED`**: a savepoint inside the current transaction. *Use for an optional step that you can roll back alone and then carry on.*

| Propagation | Behaviour | Example | Watch out |
|---|---|---|---|
| `REQUIRED` | Joins or creates | `placeOrder` calls `reserveStock` and both commit or roll back together | An inner failure marks the whole transaction rollback-only |
| `REQUIRES_NEW` | Always a new physical transaction on a second connection | Write a "payment attempted" audit row even if the order later rolls back | Needs a second connection. With a small pool and all threads in this state, you can deadlock. The inner commit is not undone by an outer rollback |
| `NESTED` | Savepoint in the same transaction | Try to apply a loyalty bonus. If it fails, roll back to the savepoint and still place the order | Works with JDBC savepoints only. With JPA the persistence context is not rolled back with the savepoint |

Others: `SUPPORTS`, `MANDATORY` (must already be in one, else error), `NOT_SUPPORTED`, `NEVER`.

EXAMPLE:

```java
@Transactional                                   // REQUIRED
public void placeOrder(Order o) {
    orders.save(o);
    audit.record("ORDER_ATTEMPT", o.getId());    // survives even if placeOrder rolls back
    ...
}

@Service class AuditService {
    @Transactional(propagation = Propagation.REQUIRES_NEW)
    public void record(String type, Long id) { auditRepo.save(new AuditEntry(type, id)); }
}
```

## 4. Which exceptions roll a transaction back by default?

> **Unchecked exceptions** (`RuntimeException` and its subclasses) and **`Error`s** roll back. **Checked exceptions commit**, unless you add `rollbackFor`.
> Also remember: catching the exception inside the method hides it from the proxy, so the transaction commits.

**Rules**
- `RuntimeException` or `Error` leaving the transactional method: rollback.
- Checked `Exception` such as `IOException`: **commit** by default. This follows the EJB convention that checked exceptions are business conditions.
- Change it with `@Transactional(rollbackFor = Exception.class)` or `noRollbackFor`.
- The exception must **propagate out through the proxy**. If you `catch` and log it, the transaction commits.
- If an inner `REQUIRED` method throws and the outer method catches it, the transaction was already marked rollback-only, and the outer commit fails with `UnexpectedRollbackException`.
- `TransactionAspectSupport.currentTransactionStatus().setRollbackOnly()` forces a rollback without throwing.

EXAMPLE:

```java
@Transactional
public void pay(Order o) throws PaymentException {      // PaymentException is checked
    ledger.debit(o);
    gateway.charge(o);                                  // throws PaymentException
}   // commits the debit! Fix: @Transactional(rollbackFor = PaymentException.class)

@Transactional
public void import(List<Row> rows) {
    for (Row r : rows) {
        try { repo.save(convert(r)); }
        catch (Exception e) { log.warn("bad row", e); }  // swallowed: no rollback
    }
}
```

## 5. How do you run a side effect only after commit, and what if the side effect fails?

> Publish an event inside the transaction and handle it with **`@TransactionalEventListener(phase = AFTER_COMMIT)`**. The side effect runs only if the commit succeeded.
> If it then fails, **the data is already committed and the failure is not rolled back**. For anything that must not be lost, write an **outbox** row in the same transaction and let a relay deliver it with retries, with idempotent consumers.

**Why after commit.** Doing the side effect inside the transaction has two bad outcomes: the effect happens and then the transaction rolls back (phantom event), or another system reacts before your data is visible and reads stale state. Moving the work to after commit fixes both. This is the idea behind your own post-commit fix for the race in parallel entitlement processing.

**Mechanics**
- Call `ApplicationEventPublisher.publishEvent(new OrderPlaced(id))` inside the `@Transactional` method.
- The listener runs after the commit, on the same thread, by default. Add `@Async` if it should not delay the caller.
- If the listener needs the database, give it its own transaction with `REQUIRES_NEW`. The original one is already finished.
- If the listener throws, the caller does not see it. Log and alert, or retry.

**Choosing a level of safety**
| Need | Approach |
|---|---|
| Best effort (cache eviction, notification email) | `AFTER_COMMIT` listener plus retry and logging |
| Must not be lost (events to other services) | Transactional outbox, relay with retries, idempotent consumer |

EXAMPLE:

```java
@Transactional
public void placeOrder(Order o) {
    orders.save(o);
    events.publishEvent(new OrderPlaced(o.getId()));    // not delivered yet
}

@Component
class OrderPlacedHandler {
    @TransactionalEventListener(phase = TransactionPhase.AFTER_COMMIT)
    void on(OrderPlaced e) { search.index(e.orderId()); }   // runs only if the commit succeeded
}
```

## 6. How do you detect and fix N+1 queries, and what does each fix cost?

> **N+1:** one query loads N parents, then lazy loading fires one more query per parent.
> **Detect** by logging or counting SQL statements (Hibernate statistics, a datasource proxy, a test that asserts the query count, or repeated near-identical queries in a trace).
> **Fix** with a fetch join or `@EntityGraph` (one query, but pagination and multiple collections are awkward), batch fetching (`@BatchSize`, one `IN` query per batch), or a DTO projection (the cleanest for read models).

**Detect**
- Turn on `hibernate.generate_statistics` and log the statement count per request, or use a datasource proxy (datasource-proxy, p6spy).
- Write a test that asserts the number of statements for a use case. It fails when someone adds a lazy access.
- In production, look for a trace with dozens of identical `SELECT ... WHERE order_id = ?` spans.

**Fixes and their costs**
| Fix | What it does | Cost |
|---|---|---|
| `JOIN FETCH` or `@EntityGraph` | One query with a join | Large joined result with repeated parent rows. A collection fetch cannot be paged in SQL (Hibernate pages in memory and warns). Only one `List` can be fetched this way |
| `@BatchSize` or `default_batch_fetch_size` | Loads children for N parents in `IN (...)` batches | Still `1 + N/batch` queries, but pagination-safe and easy to add |
| `SUBSELECT` fetch | One extra query with a subselect | Re-runs the parent query inside, and loads all children |
| DTO projection | Selects only the columns the screen needs | A separate query and mapping to write, with no managed entity |
| Make associations `LAZY` | Stops accidental eager loading | Does not fix N+1 by itself, it only makes it visible |

EXAMPLE: Orders with their items.

```java
// N+1: 1 query for orders, then 1 per order for items
List<Order> orders = repo.findAll();
orders.forEach(o -> o.getItems().size());

// Fix 1: fetch join (2 -> 1 statements)
@Query("select distinct o from Order o join fetch o.items where o.status = :s")
List<Order> findWithItems(@Param("s") Status s);

// Fix 2: entity graph
@EntityGraph(attributePaths = "items")
List<Order> findByStatus(Status s);

// Fix 3: DTO projection (best for read-only screens)
@Query("select new com.acme.OrderRow(o.id, o.status, count(i)) "
     + "from Order o left join o.items i group by o.id, o.status")
List<OrderRow> summaries();
```

## 7. When do you choose optimistic or pessimistic locking?

> **Optimistic** (`@Version`): assume conflicts are rare. The `UPDATE` includes `WHERE version = ?`. If it hits 0 rows, someone else changed it first, so you retry or report a conflict. No locks held, so it scales and suits web edits with human think time.
> **Pessimistic** (`SELECT ... FOR UPDATE`): lock the row up front when conflicts are likely or a retry is expensive (hot counters, work queues). It costs waiting, deadlock risk and a held connection.

**Optimistic locking**
- Add a `@Version` column. Hibernate adds `AND version = ?` to updates and increments it.
- A failure raises `OptimisticLockingFailureException`. Retry the whole unit of work, or show the user "this record changed".
- Best for low contention and for long gaps between read and write (a user editing a form).

**Pessimistic locking**
- `@Lock(LockModeType.PESSIMISTIC_WRITE)` issues `SELECT ... FOR UPDATE`. Add `NOWAIT` or `SKIP LOCKED` hints for queues.
- Best for high contention on the same row and short critical sections.
- Rules: keep the transaction short, lock rows in a consistent order to avoid deadlocks, and set a lock timeout.

**Often better than either: an atomic conditional update**, which needs no read first.

EXAMPLE:

```java
@Entity class Account { @Id Long id; long balance; @Version long version; }

// Optimistic: concurrent edits fail instead of overwriting each other
// UPDATE account SET balance=?, version=version+1 WHERE id=? AND version=?

// Pessimistic
@Lock(LockModeType.PESSIMISTIC_WRITE)
@Query("select a from Account a where a.id = :id")
Account lockById(Long id);

// Atomic conditional update (stock cannot go negative, no locks held across a round trip)
@Modifying
@Query("update Stock s set s.qty = s.qty - :n where s.sku = :sku and s.qty >= :n")
int take(String sku, int n);          // 0 rows updated = out of stock
```

## 8. What do the first-level cache, dirty checking and flush modes do?

> **First-level cache** = the persistence context: within one transaction each entity is loaded once and the same instance is returned.
> **Dirty checking:** at flush time Hibernate compares each managed entity to the snapshot taken when it was loaded and issues `UPDATE`s for the changes, so a `save()` call is not needed for managed entities.
> **Flush mode** decides *when* SQL is sent: `AUTO` (default: before queries that could be affected and at commit), `COMMIT`, or `MANUAL`.

**Details**
- **Identity map.** `em.find(Order.class, 1)` twice in one transaction runs one `SELECT` and returns the same object. It is scoped to the `EntityManager`, not shared between threads or requests.
- **Dirty checking.** Hibernate keeps a copy of each loaded entity's state. At flush it diffs them. That costs memory and CPU for large result sets. Use `readOnly = true` (skips snapshots and flushing), DTO projections, or `StatelessSession` for big reads and batch work.
- **Flush is not commit.** A flush sends SQL inside the open transaction. The commit makes it permanent. `AUTO` flushes before a JPQL query so that the query sees your pending changes.
- **Batch loops.** Call `flush()` then `clear()` every N rows so the context does not grow without bound.
- **Order of SQL** is inserts, updates, deletes, which is not always the order of your calls.

EXAMPLE:

```java
@Transactional
void rename(long id, String newName) {
    Customer c = repo.findById(id).orElseThrow();   // SELECT, entity becomes managed
    c.setName(newName);                              // no save() needed
}                                  // flush at commit: UPDATE customer SET name=? WHERE id=?

// Batch insert without exhausting memory
for (int i = 0; i < rows.size(); i++) {
    em.persist(rows.get(i));
    if (i % 500 == 0) { em.flush(); em.clear(); }
}
```

## 9. Why is open-session-in-view a problem?

> Open-session-in-view (OSIV, on by default in Spring Boot as `spring.jpa.open-in-view=true`) keeps the `EntityManager` open for the **whole web request**, including JSON serialisation. Lazy loading then works in controllers and views, which **hides N+1 queries, runs queries outside any transaction, and can hold connection resources longer than needed**.
> **Fix:** set it to `false`, load what you need in the service layer (fetch join, entity graph, DTO) and return DTOs.

**Problems**
- **Hidden N+1.** A lazy collection touched during serialisation fires a query per row, long after the service method ended. Nobody notices in code review.
- **No transaction boundary.** Those late queries run in auto-commit mode. The data can be inconsistent with what the service saw.
- **Connection and pool pressure.** The request can keep database resources busy while slow work (serialisation, calls to other services) runs.
- **Layering leak.** Controllers start depending on lazy entity graphs. Turning OSIV off later breaks them with `LazyInitializationException`.

**What to do instead:** disable OSIV, let each use case load exactly what it returns, map to DTOs inside the transaction (or use projections), and cover it with a query-count test. Boot already logs a startup warning because of this.

EXAMPLE:

```properties
spring.jpa.open-in-view=false
```

```java
@Transactional(readOnly = true)
public OrderDto get(long id) {
    Order o = orders.findWithItemsById(id).orElseThrow();   // fetch join or entity graph
    return OrderDto.from(o);                                // map before the transaction ends
}
```

## 10. What goes wrong with mutable state in a singleton bean?

> Spring beans are **singletons by default and shared by every request thread**. An instance field that is changed per request causes **race conditions and data leaking between users**, plus visibility bugs.
> **Fix:** keep beans stateless (pass state as arguments), or use thread-safe structures for deliberate shared state. Use request scope or explicit parameters for per-request data.

**Typical bugs**
- Storing the current user, tenant or request data in a field. Two concurrent requests overwrite each other, and one user sees another user's data.
- A shared `SimpleDateFormat`, `StringBuilder`, `ArrayList` or `HashMap` field that is not thread-safe.
- Lazy initialisation without synchronisation, or check-then-act on a counter.
- Caches without eviction or size limits (a memory leak).

**Fixes**
- Make beans stateless and immutable. Configuration should be injected `final` fields.
- If you need shared state, use `ConcurrentHashMap`, `AtomicLong`, `LongAdder`, or a documented lock.
- For per-request data, pass it as a method argument or use a request-scoped bean through a scoped proxy.
- Use `ThreadLocal` or `ScopedValue` only for true cross-cutting context (tenant, trace ID), and clear it in a `finally` block.

EXAMPLE: This looks fine in a single-threaded test and fails under load.

```java
@Service
class PricingService {
    private Customer current;                       // shared by all threads
    BigDecimal price(Customer c, Item i) {
        this.current = c;                           // thread B overwrites it here
        return discountFor(current).apply(i);       // thread A now prices with B's discount
    }
}
// Fix: no field; pass the customer through the call.
```

## 11. How does a resource server validate a JWT?

> The `BearerTokenAuthenticationFilter` takes the token from `Authorization: Bearer ...`, and a `JwtDecoder` checks the **signature** (using the issuer's public key from the JWKS endpoint, found by `kid`), the **algorithm**, and the claims **`exp`, `nbf`, `iss`** (and **`aud`, which you must add**). A converter then turns scopes or roles into authorities for authorisation.
> Invalid token: 401. Valid token without enough rights: 403.

**Flow**
1. Extract the bearer token from the header.
2. Parse the JWT and select the key by `kid` from the cached JWK Set (`jwk-set-uri`, or discovered through `issuer-uri`). Refresh the keys when an unknown `kid` appears, so key rotation works.
3. Verify the signature with an allowed algorithm (for example RS256). Never accept `alg: none`.
4. Validate claims: `exp` and `nbf` with a small clock skew (default 60 s), `iss` equals the configured issuer, and **`aud` contains your API**. Spring does not check the audience by default.
5. Convert claims to `GrantedAuthority` (`scope` becomes `SCOPE_x`, or map a custom roles claim).
6. Authorise: URL rules, `@PreAuthorize`, and **object-level checks** in the service (does this caller own this order?).

**Limits:** a self-contained JWT cannot be revoked before it expires, so keep lifetimes short or use opaque tokens with introspection if you need instant revocation. This connects to your own JWS and PKI work (signature verification, key IDs, rotation).

EXAMPLE:

```java
@Bean
SecurityFilterChain api(HttpSecurity http) throws Exception {
    return http
        .authorizeHttpRequests(a -> a
            .requestMatchers("/actuator/health/**").permitAll()
            .anyRequest().authenticated())
        .oauth2ResourceServer(o -> o.jwt(Customizer.withDefaults()))
        .sessionManagement(s -> s.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
        .build();
}
// With Boot's defaults, one property is enough:
// spring.security.oauth2.resourceserver.jwt.issuer-uri: https://login.example.com/realms/shop
// To add the audience check, define the decoder yourself:

@Bean
JwtDecoder jwtDecoder(@Value("${app.security.issuer}") String issuer,
                      @Value("${app.security.jwk-set-uri}") String jwkSetUri) {
    NimbusJwtDecoder decoder = NimbusJwtDecoder.withJwkSetUri(jwkSetUri).build();
    OAuth2TokenValidator<Jwt> audience = jwt -> jwt.getAudience().contains("orders-api")
        ? OAuth2TokenValidatorResult.success()
        : OAuth2TokenValidatorResult.failure(new OAuth2Error("invalid_token", "wrong audience", null));
    decoder.setJwtValidator(new DelegatingOAuth2TokenValidator<>(
        JwtValidators.createDefaultWithIssuer(issuer), audience));
    return decoder;
}
```

## 12. When do you use `@SpringBootTest`, a slice test, or Testcontainers?

> **Unit test** (no Spring) for logic. **Slice test** (`@WebMvcTest`, `@DataJpaTest`, `@JsonTest`) for one layer, fast. **`@SpringBootTest`** for a few end-to-end wiring checks, since it loads the whole context and is slow. **Testcontainers** whenever the test needs the *real* dependency (PostgreSQL, Kafka), which catches SQL dialect, migration and transaction problems that H2 and mocks hide.

| Test | Loads | Use for | Cost |
|---|---|---|---|
| Plain JUnit and Mockito | Nothing | Business logic | Milliseconds |
| `@WebMvcTest` | Controllers, advice, security, JSON | Status codes, validation, JSON shape, auth rules (mock the services with `@MockitoBean`) | Fast |
| `@DataJpaTest` | JPA and repositories | Queries, mappings, constraints, with a real database from Testcontainers | Medium |
| `@SpringBootTest` | Full context | One or two end-to-end happy paths, wiring, configuration | Slow |
| Testcontainers | A real service in Docker | PostgreSQL, Kafka, Redis behaviour | Seconds to start. Share containers across tests |

**Practical rules**
- Keep a pyramid: many unit tests, some slices, few full-context tests.
- Use `@ServiceConnection` (Boot 3.1 and later) so Testcontainers configures the datasource without manual properties. Do not replace the database with H2 when you use PostgreSQL features.
- Spring caches contexts. Tests with the same configuration reuse them. Avoid `@DirtiesContext`.
- Stub external HTTP services with WireMock.
- Since Boot 4, `@MockBean` is gone. Use `@MockitoBean`.

EXAMPLE:

```java
@DataJpaTest
@AutoConfigureTestDatabase(replace = Replace.NONE)
@Testcontainers
class OrderRepositoryTest {
    @Container @ServiceConnection
    static PostgreSQLContainer<?> pg = new PostgreSQLContainer<>("postgres:17");

    @Autowired OrderRepository repo;

    @Test void findsOpenOrdersByTenant() { ... }   // runs your real Liquibase schema and SQL
}
```

## 13. How do you change a schema with no downtime using Liquibase?

> Use **expand and contract**. During a rolling deploy the old and new app versions run at the same time, so every migration must work with *both*. **Expand** (add the new nullable column or table), deploy code that writes both and reads the new one, **backfill** in small batches, then **contract** (drop the old column) in a later release.
> Run migrations as a **separate step** before the rollout, and use Postgres-safe operations (`CREATE INDEX CONCURRENTLY`, `NOT VALID` constraints, a `lock_timeout`).

**Steps for "rename `phone` to `mobile`"**
1. **Expand:** add `mobile` as nullable. Old code still works.
2. **Deploy v2:** writes to both columns and reads `mobile` falling back to `phone`.
3. **Backfill:** copy old values in batches (for example 10,000 rows per transaction), throttled, and re-runnable.
4. **Switch:** v3 reads and writes only `mobile`.
5. **Contract:** a later changeset drops `phone`, once no running version uses it.

**Liquibase practice**
- A changeSet is immutable after it has been applied (checksums). Add a new one instead of editing.
- Run Liquibase from a Helm pre-upgrade hook Job or an init container, not inside every replica at startup. Liquibase's lock table prevents concurrent runs, but waiting replicas still fail their startup probes.
- Write `rollback` blocks where you can. For destructive steps, rely on backups and forward fixes.
- Use `runInTransaction="false"` for statements that cannot run in a transaction (concurrent index creation).

**PostgreSQL specifics:** adding a nullable column or a column with a constant default is fast on modern versions. Add foreign keys and checks as `NOT VALID`, then `VALIDATE CONSTRAINT` separately. Set `lock_timeout` so a migration waits briefly instead of queuing behind a long transaction and blocking all traffic.

EXAMPLE:

```xml
<changeSet id="2026-12-21-add-mobile" author="team">
    <addColumn tableName="customer"><column name="mobile" type="varchar(32)"/></addColumn>
</changeSet>

<changeSet id="2026-12-21-idx-mobile" author="team" runInTransaction="false">
    <sql>CREATE INDEX CONCURRENTLY idx_customer_mobile ON customer (mobile)</sql>
</changeSet>
```

## 14. What causes connection pool exhaustion, and what are the symptoms?

> **Causes:** connections held too long (slow queries, long transactions, remote calls inside a transaction, open-session-in-view), **leaks** (not returned), a pool smaller than the concurrency, `REQUIRES_NEW` taking a second connection while holding the first, or replicas × pool size exceeding the database limit.
> **Symptoms:** latency rises while CPU stays low, threads wait in `getConnection`, `Connection is not available, request timed out after 30000ms`, pending connections in metrics.

**Why it happens**
- **Long transactions.** An HTTP call to another service inside `@Transactional` keeps a connection while it waits.
- **Slow or unindexed queries,** and N+1 under load.
- **Leaks.** Code that gets a connection through plain JDBC and never closes it, or a stream not closed.
- **Self-deadlock with `REQUIRES_NEW`.** Every thread holds one connection and waits for another. When all of them do it, nobody can proceed.
- **Mismatch.** 10,000 virtual threads or 200 request threads against a pool of 10 (Hikari's default). Several pods multiply this against the database's `max_connections`.

**Symptoms and evidence**
- `HikariPool-1 - Connection is not available, request timed out after 30000ms`.
- Metrics: `hikaricp.connections.active` equals max, `hikaricp.connections.pending` above 0, acquire time rising.
- A thread dump shows many threads in `HikariPool.getConnection`.
- In PostgreSQL, `pg_stat_activity` shows sessions `idle in transaction`.

**Fixes**
- Keep transactions short, and move remote calls outside them.
- Set timeouts: statement timeout and `idle_in_transaction_session_timeout` in the database, and `leakDetectionThreshold` in Hikari.
- Size the pool deliberately. A small pool (about 10 per instance) is usually better than a big one. Use PgBouncer when you have many instances.
- Avoid `REQUIRES_NEW` in hot paths. Tune the slow queries. Add a bulkhead for expensive endpoints.

EXAMPLE:

```java
@Transactional
public void ship(long orderId) {
    Order o = repo.findById(orderId).orElseThrow();
    carrierApi.book(o);          // 3-second HTTP call while holding a DB connection
    o.markShipped();
}
// Fix: call the carrier first (or after), and keep the transaction to the two DB statements.
```

## 15. What in Spring Boot 4 affects a migration from 3.x?

> Boot 4 is built on **Spring Framework 7** with a **Jakarta EE 11** baseline, makes **Jackson 3** the default, **splits auto-configuration and starters into smaller modules**, removes `@MockBean`/`@SpyBean` in favour of `@MockitoBean`/`@MockitoSpyBean`, drops Undertow, and adopts **JSpecify** null-safety annotations.
> New features include **API versioning** and **declarative HTTP clients**. Upgrade to the latest 3.5.x first, clear the deprecation warnings, then move.

**What breaks or needs work**
- **Jackson 3.** Packages move to `tools.jackson` (annotations stay `com.fasterxml.jackson.annotation`). Custom modules, serialisers and `ObjectMapper` code need changes.
- **Modular starters.** Some starter names changed (for example web became `spring-boot-starter-webmvc`) and test support is split per technology. Classic starters exist to ease the transition.
- **Jakarta EE 11 stack.** Servlet 6.1, Tomcat 11, Hibernate ORM 7, Hibernate Validator 9, and Spring Security 7. Check third-party libraries for compatibility.
- **Testing.** `@MockBean` and `@SpyBean` are removed. Some `@AutoConfigure...` annotations moved. Testcontainers 2 renamed some modules.
- **Removed deprecated APIs** from 3.x, and Undertow support.
- **Null-safety.** JSpecify annotations replace Spring's own, which can show up as new compiler or NullAway warnings.

**What you gain:** API versioning in Spring MVC, `@ImportHttpServices` with `@HttpExchange` clients, `RestTestClient`, core resilience annotations (`@Retryable`, `@ConcurrencyLimit`), and an OpenTelemetry starter.

**Migration steps:** go to the latest 3.5.x, fix deprecations, add `spring-boot-properties-migrator`, try an OpenRewrite upgrade recipe, move to Boot 4 using classic starters first if needed, then modernise.

WATCH: These are the 4.0 changes as I know them. Boot 4.1 and 4.2 added more, so check the official migration guide linked in Day 5 before you quote details.

SAY: "Our service already builds on Spring Boot 4.2, so I know the new baseline. For a 3.x service I would move to the latest 3.5 first, clear the deprecations, and then deal with Jackson 3, the test annotations and the starters, in that order."
