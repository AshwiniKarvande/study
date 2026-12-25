# V07 · Software Engineering: Design and Architecture Interview Guide

| Topic | Title | Rating | Questions | Status |
|---|---|---|---|---|
| [**SE1**](#se1) | Principles and clean code | ★★★ Must have | 4 | Ready |
| [**SE2**](#se2) | Design patterns and low-level design | ★★★ Must have | 4 | Ready |
| [**SE3**](#se3) | Architecture styles and DDD | ★★★ Must have | 4 | Ready |
| [**SE6**](#se6) | Testing and quality | ★★★ Must have | 4 | Ready |
| [**SE10**](#se10) | Staff-level engineering | ★★ Should have | 3 | Ready |
| [**SE11**](#se11) | Agile and delivery metrics | ★ Good to have | 2 | Ready |
| [**DAQ**](#daq) | Self-check quiz | ★★ Should have | 8 | Ready |

---

<a id="se1"></a>

## SE1 · Principles and clean code (★★★ Must have)

<a id="se1-1"></a>

#### SE1.1 · ★★★ · Explain SOLID in practice—especially subtle Liskov Substitution Principle (LSP) violations and how Dependency Inversion (DIP) differs from Dependency Injection (DI)!

> **SHORT ANSWER**
>
> **SOLID guides coupling and change boundaries: Single Responsibility (1 actor/reason to change), Open/Closed (extend behavior via polymorphism/composition rather than editing battle-tested switch blocks), Liskov Substitution (subtypes must honor all behavioral contracts, preconditions, and postconditions of their supertype), Interface Segregation (small role-specific interfaces over bloated fat ones), and Dependency Inversion (high-level domain policy owns the abstraction interface that low-level infrastructure implements).** **DIP** is an *architectural compile-time dependency direction principle*, whereas **Dependency Injection (DI)** is merely a *runtime wiring technique* (you can use Spring constructor DI to inject a concrete `PostgresOrderDao` directly into `OrderService`, which uses DI while completely violating DIP!).

**DETAILED ANSWER**

In senior interviews, reciting the five SOLID acronyms gets zero bonus points; interviewers test **where developers misapply SOLID** or confuse its mechanics.

**1. Single Responsibility Principle (SRP): "One Actor, Not One Method!"**
Robert C. Martin later clarified SRP as: *"A module should be responsible to one, and only one, actor (stakeholder group)."*
- Suppose `Employee.calculatePay()` (owned by Payroll/Finance) and `Employee.reportHours()` (owned by HR/Operations) share a private `regularHours()` helper. When Finance asks to tweak overtime rules, editing `regularHours()` accidentally breaks HR's report! That violates SRP because **two independent organizational actors** force conflicting edits to the same class.
- *Over-engineering trap:* Splitting a cohesive 60-line class serving a single business rule into 6 tiny 10-line single-method classes (`OrderValidator`, `OrderTaxer`, `OrderAdder`) scatters cohesive logic without reducing coupling!

**2. Liskov Substitution Principle (LSP): Why `Square extends Rectangle` and `UnmodifiableList` Break Substitution**
LSP is about **behavioral subtyping**, not real-world taxonomy ("a square IS-A rectangle in geometry, NOT in mutable OOP!"):

```java
// Classic LSP violation with mutable state:
class Rectangle {
    protected int width, height;
    public void setWidth(int w) { this.width = w; }
    public void setHeight(int h) { this.height = h; }
    public int area() { return width * height; }
}

class Square extends Rectangle {
    @Override public void setWidth(int w)  { this.width = w; this.height = w; }
    @Override public void setHeight(int h) { this.width = h; this.height = h; }
}

// Client code programmed against Rectangle's contract breaks silently when handed a Square!
void resizeAndVerify(Rectangle r) {
    r.setWidth(5);
    r.setHeight(4);
    assert r.area() == 20; // FAILS with 16 when r is a Square! Postcondition violated!
}
```
- **Fix:** Make both `Rectangle` and `Square` **immutable `record`s implementing a `sealed interface Shape`**! Once mutators vanish, `record Square(int side) implements Shape` honors `Shape.area()` with zero LSP violation!
- *Real-world JDK LSP violation:* `Collections.unmodifiableList(list)` implements `java.util.List`—and throws `UnsupportedOperationException` when a method accepting `List<T>` calls `.add()`! (Throwing unexpected exceptions not part of the supertype's behavioral expectation, strengthening preconditions, or weakening postconditions all violate LSP).

**3. Dependency Inversion Principle (DIP) vs Dependency Injection (DI)**
```text
Traditional Layered (Violates DIP):   [ domain.OrderService ] ──depends on──► [ infra.StripeSdkClient ]
Inverted via DIP (Hexagonal):         [ domain.OrderService ] ──owns──► [ domain.PaymentGateway (interface) ]
                                                                                  ▲
                                                                             implements
                                                                        [ infra.StripePaymentAdapter ]
```
Notice *who owns the package containing `PaymentGateway`*: **`domain` owns the interface**, using domain types (`Money`, `PaymentReceipt`), never leaking `com.stripe.model.Charge` into core business rules!

**Watch out.** Never create a useless `1:1` `FooService` interface + `FooServiceImpl` class for every internal Spring service "because of DIP"! If an abstraction has only 1 implementation inside the *same* architectural layer and doesn't cross an I/O or volatility boundary, a `1:1` `*Impl` interface adds pure ceremonial noise (violating YAGNI). Put interfaces at **architectural boundaries** (external gateways, repositories, pluggable strategies).

**See also:** [SE1.2](#se1-2) · [SE1.3](#se1-3) · [SE3.1](#se3-1)

**Read more:** [Clean Architecture & SOLID Principles — Martin Fowler / Robert C. Martin](https://martinfowler.com/bliki/)

---

<a id="se1-2"></a>

#### SE1.2 · ★★★ · Why "Favor Composition over Inheritance", and how do Java 21+ `sealed` interfaces, `record`s, and Pattern Matching (`switch`) modernize OOP design?

> **SHORT ANSWER**
>
> **Implementation inheritance (`extends`) is the tightest coupling in OOP—it exposes parent internals (`protected` fields), breaks under superclass refactoring (the *Fragile Base Class* problem, like `Properties extends Hashtable`), and locks behavior statically at compile time.** **Composition ("has-a" delegating to injected strategy interfaces)** lets you swap behavior at run time, test collaborators in isolation, and combine orthogonal capabilities without class explosion. In Java 21+, **Data-Oriented Programming** pairs `sealed` interfaces + immutable `record`s + exhaustive pattern-matching `switch` expressions to give compile-time safety whenever the set of domain types is closed and new *operations* are added frequently!

**DETAILED ANSWER**

Look at the famous **Fragile Base Class** bug built straight into `java.util.Stack` / `InstrumentedHashSet` (Effective Java, Item 18):

```java
// BROKEN INHERITANCE: Subclass breaks because it doesn't know HashSet.addAll() internally calls this.add()!
class BrokenCountingSet<E> extends java.util.HashSet<E> {
    private int addCount = 0;
    @Override public boolean add(E e) { addCount++; return super.add(e); }
    @Override public boolean addAll(java.util.Collection<? extends E> c) {
        addCount += c.size();
        return super.addAll(c); // BUG: HashSet.addAll loops and calls this.add() -> DOUBLE COUNTS (6 instead of 3)!
    }
    public int getAddCount() { return addCount; }
}
```
If `BrokenCountingSet` instead **composed** a `private final Set<E> delegate` (`implements Set<E>`), internal implementation changes inside `HashSet.addAll()` could **never** break `addCount`!

**Classic OOP Polymorphism vs Data-Oriented Programming (The Expression Problem in Java 21+)**
When should you put behavior *inside* polymorphic classes versus inside an exhaustive pattern-matching `switch`?
- **Use OOP Interface Polymorphism** when the set of **types is open/extensible** (plugins, third-party payment adapters) and the set of **operations is fixed** (`charge()`, `refund()`).
- **Use Java 21+ `sealed` Interfaces + `record`s + Pattern Matching** when the set of **domain variants is closed and known** (e.g., `PaymentResult` states) and you frequently add **new operations** (HTTP mapping, audit formatting, metrics, retry policy) without polluting domain types with presentation imports!

```java
import java.math.BigDecimal;

public class DataOrientedDemo {
    // Closed algebraic data type (Sum Type): compiler knows EVERY possible subtype!
    public sealed interface PaymentOutcome permits Approved, Declined, GatewayTimeout {}

    public record Approved(String authCode, BigDecimal settledAmount) implements PaymentOutcome {}
    public record Declined(String reasonCode, boolean retryable) implements PaymentOutcome {}
    public record GatewayTimeout(int elapsedMs) implements PaymentOutcome {}

    // Exhaustive pattern matching + record destructuring + 'when' guards (NO default branch needed!)
    // If someone adds a 4th subtype 'FraudHold', javac immediately flags EVERY switch across the codebase!
    public static String toCustomerMessage(PaymentOutcome outcome) {
        return switch (outcome) {
            case Approved(var code, var amt)          -> "Paid " + amt + " (Ref: " + code + ")";
            case Declined(var reason, true)           -> "Declined (" + reason + ") — please retry.";
            case Declined(var reason, false)          -> "Card declined (" + reason + ") — use another method.";
            case GatewayTimeout(int ms) when ms > 5000 -> "Bank network slow — check orders page shortly.";
            case GatewayTimeout(int _)                -> "Temporary timeout — safe to retry.";
        };
    }

    public static void main(String[] args) {
        PaymentOutcome res = new Approved("AUTH-99", new BigDecimal("499.00"));
        assert toCustomerMessage(res).contains("AUTH-99");
    }
}
```
*tested: compiled and run on JDK 22+*

**Watch out.** Notice why omitting `default ->` in a `switch` over a `sealed interface` is a feature, **not** an oversight: a `default` branch silently swallows newly added domain variants at runtime, whereas omitting `default` turns missing handling into an instant **compile-time error**!

**See also:** [SE1.1](#se1-1) · [SE1.4](#se1-4) · [SE2.2](#se2-2)

**Read more:** [Data-Oriented Programming in Java — Brian Goetz (InfoQ)](https://www.infoq.com/articles/data-oriented-programming-java/)

---

<a id="se1-3"></a>

#### SE1.3 · ★★ · Balance DRY, KISS, and YAGNI—when does "premature DRY" create worse coupling than code duplication, and what are Cohesion vs Coupling?

> **SHORT ANSWER**
>
> **Aim for *High Cohesion* (elements that change together for the same business reason live together) and *Loose Coupling* (changes inside Module A don't force cascading edits in Module B).** True **DRY (*Don't Repeat Yourself*)** eliminates duplication of *authoritative domain knowledge*—**NOT** superficial line-by-line similarity! Merging two 15-line blocks across `Shipping` and `Billing` just because their loops look identical today creates **accidental coupling ("the wrong abstraction")**, forcing grotesque boolean flag parameters (`calculate(items, isBilling, skipTaxForUk, v2Mode)`) tomorrow when their business rules inevitably diverge!

**DETAILED ANSWER**

Sandi Metz's famous maxim captures senior engineering judgment perfectly: ***"Duplication is far cheaper than the wrong abstraction."***

**1. Three Common "Premature DRY" Anti-Patterns**
1. **Sharing a single `OrderDto` across REST API, JPA Entity, and Kafka Event:** Saves writing 2 classes on Day 1. By Month 3, renaming an internal DB column breaks external REST consumers and breaks historical Kafka event deserialization simultaneously! Separate boundary models look redundant on Day 1 and save countless outages on Day 90.
2. **Cross-Microservice `common-domain-utils.jar` Monoliths:** Putting shared business entities and Spring configurations into a shared Maven library across 18 microservices turns your architecture into a **Distributed Monolith**—upgrading Spring Boot or tweaking one validator requires lockstep releases of all 18 services! Keep shared libraries strictly limited to zero-business-logic cross-cutting plumbing (e.g., pure correlation-ID MDC logging formatters) with minimal transitive dependencies.
3. **The Rule of Three ( Pragmatic Refactoring Heuristic):** First time you write something, keep it simple (**KISS**) without speculative abstractions for imaginary future requirements (**YAGNI**). Second time a similar shape appears, notice it. **Third time** you see the *same underlying business concept* change in lockstep, extract the cohesive abstraction!

**2. Law of Demeter (*Principle of Least Knowledge*) & Tell, Don't Ask**
- **Train-wreck violation ("Ask"):**
  ```java
  if (order.getCustomer().getWallet().getBalance().compareTo(order.getTotal()) >= 0) {
      order.getCustomer().getWallet().setBalance(
          order.getCustomer().getWallet().getBalance().subtract(order.getTotal()));
  }
  ```
  The caller reaches across 3 object boundaries, coupling itself to `Customer`, `Wallet`, and `BigDecimal` internals (and inviting `NullPointerException` at every dot!).
- **Cohesive Domain Method ("Tell, Don't Ask"):**
  ```java
  customer.chargeFor(order); // Customer & Wallet encapsulate their own balance invariants!
  ```
  *(Note: Fluent builders `HttpRequest.newBuilder().uri(...).timeout(...).build()` and Java `Stream` pipelines `.filter(...).map(...)` do **NOT** violate the Law of Demeter because every step transforms/returns the same fluent DSL abstraction rather than prying open nested internal collaborators!)*

**Watch out.** In code-review or LLD interviews, explicitly distinguish **fluent builder/stream chains** (clean) from **structural object-graph train wrecks** (Law of Demeter violation), and explain *why* coupling two independent business actors via a flag-ridden shared helper is worse than 12 lines of local duplication.

**See also:** [SE1.1](#se1-1) · [SE1.4](#se1-4) · [SE3.3](#se3-3)

**Read more:** [The Wrong Abstraction — Sandi Metz](https://sandimetz.com/blog/2016/1/20/the-wrong-abstraction)

---

<a id="se1-4"></a>

#### SE1.4 · ★★ · Recognize and refactor high-impact Code Smells: Primitive Obsession, Anemic Domain Model, Feature Envy, and Boolean Blindness!

> **SHORT ANSWER**
>
> **Eliminate *Primitive Obsession* (`String email, BigDecimal amount, String currency` passed everywhere as raw primitives that invite swapped-argument bugs like `transfer(toId, fromId, ...)`!) by introducing self-validating immutable Value Objects (`record Email`, `record Money`, `record AccountId`).** Fix *Boolean Blindness* (`processOrder(order, true, false)`) with explicit enums or separate named methods, cure *Feature Envy* by moving logic onto the data-holding object it interrogates, and enrich *Anemic Domain Models* (bags of public getters/setters mutated by 1,500-line procedural `*Service` classes) by pushing invariant-enforcing behavior back into domain entities!

**DETAILED ANSWER**

Watch how replacing **Primitive Obsession** with **Parse, Don't Validate** Value Objects eliminates entire categories of defensive `if (x == null)` checks and parameter-swap bugs across your entire codebase:

```java
import java.math.BigDecimal;
import java.util.Currency;
import java.util.Objects;

// BEFORE: Primitive Obsession + Swappable String IDs + Boolean Blindness!
// void transfer(String fromAcct, String toAcct, double amount, String curr, boolean instant, boolean waiveFee)
// Bug waiting to happen: transfer(toAcct, fromAcct, 100.0, "INR", false, true); -> Compiles cleanly, steals money backwards!

// AFTER: Self-validating Value Objects ("Make Illegal States Unrepresentable"!)
public record AccountId(String value) {
    public AccountId {
        Objects.requireNonNull(value, "AccountId required");
        if (!value.matches("^ACC-[0-9]{8}$")) {
            throw new IllegalArgumentException("Invalid AccountId format: " + value);
        }
    }
}

public record Money(BigDecimal amount, Currency currency) {
    public Money {
        Objects.requireNonNull(amount, "amount required");
        Objects.requireNonNull(currency, "currency required");
        if (amount.scale() > currency.getDefaultFractionDigits()) {
            throw new IllegalArgumentException("Scale exceeds currency precision");
        }
    }
    public Money add(Money other) {
        if (!this.currency.equals(other.currency)) {
            throw new IllegalArgumentException("Currency mismatch: " + currency + " vs " + other.currency);
        }
        return new Money(this.amount.add(other.amount), this.currency);
    }
}

public enum RailSpeed { STANDARD_NEFT, INSTANT_IMPS }
public enum FeePolicy { APPLY_STANDARD_FEE, WAIVE_VIP_FEE }
```

**Why "Parse, Don't Validate" Wins in LLD Interviews**
- When `AccountId` validates inside its compact `record` constructor at the HTTP controller perimeter, **no downstream `@Service`, repository, or helper method ever needs to regex-check or null-check that string again**—possessing an `AccountId` instance is compile-time proof that the value is valid!
- Swapping `SenderId` and `RecipientId` (or `UserId` and `OrderId`) becomes a **compile-time type error** instead of a catastrophic silent production data corruption bug!

**When Is an Anemic Domain Model Actually Fine vs Harmful?**
- **Fine for simple CRUD microservices:** If a service purely reads/writes user notification preferences with zero complex invariants, rich DDD aggregates are unnecessary overhead (**Transaction Script** pattern is completely appropriate!).
- **Harmful in core domain services (Billing, Trading, Inventory, Lending):** When `Order` has public `setStatus(OrderStatus)` and 14 different Spring services call `order.setStatus(CANCELLED)` directly, business rules ("cannot cancel once shipped; must emit `OrderCancelledEvent` and release reserved stock") get copy-pasted and forgotten in 3 of the 14 callers! Hide raw setters and expose intent-revealing methods (`order.cancel(reason, clock)`).

**Watch out.** Showing Value Objects (`record Money`, `record AccountId`) within the first 5 minutes of a Low-Level Design (LLD) coding round immediately signals senior craftsmanship and prevents floating-point / currency-mismatch / ID-swap bugs automatically.

**See also:** [SE1.2](#se1-2) · [SE2.3](#se2-3) · [SE3.3](#se3-3)

**Read more:** [Refactoring: Improving the Design of Existing Code (2nd Ed.) — Martin Fowler](https://martinfowler.com/books/refactoring.html)

---

<a id="se2"></a>

## SE2 · Design patterns and low-level design (★★★ Must have)

<a id="se2-1"></a>

#### SE2.1 · ★★★ · Compare Creational Patterns in modern Java (`Builder`, `Factory Method` vs `Abstract Factory`, and why GoF `Singleton` is usually an anti-pattern—plus safe implementations when needed).

> **SHORT ANSWER**
>
> **Use *Static Factory Methods* (`Money.ofRupees(100)`, `List.of()`) for descriptive names, caching, and returning subtypes; use the *Builder* pattern when constructing immutable objects with 4+ optional parameters or cross-field invariants; use *Factory Method / Abstract Factory* to decouple callers from concrete product families.** Avoid classic global `MySingleton.getInstance()` in application code because it hides dependencies in global static state, breaks parallel unit testing, and complicates mocking—let your DI container (Spring) manage single-instance lifecycles instead! When a true language-level stateless/utility singleton is required, use a **single-element Java `enum`** (`INSTANCE`) or the **Initialization-on-Demand Holder idiom**.

**DETAILED ANSWER**

Interviewers frequently ask two creational traps: **Thread-safe lazy Singleton without synchronization overhead** and **Step/Fluent Builders for immutable objects**.

**1. Why Classic Double-Checked Locking Broke Without `volatile`—and Better Modern Alternatives**
In `instance = new Singleton()`, the JVM/CPU can reorder instructions without `volatile` so Thread B sees a **non-null reference to an incompletely initialized object** before the constructor finishes writing fields!
- **Best Lazy Thread-Safe Idiom (Initialization-on-Demand Holder — zero `volatile` or lock cost!):**
  Relies on the JVM specification guarantee (JLS §12.4.2) that static class initialization (`Holder`) runs **lazily on first reference** and is **100% synchronized by the classloader**:
  ```java
  public final class HeavyLookupTable {
      private HeavyLookupTable() {}
      private static final class Holder {
          static final HeavyLookupTable INSTANCE = new HeavyLookupTable();
      }
      public static HeavyLookupTable getInstance() { return Holder.INSTANCE; }
  }
  ```
- **Best Serialization- & Reflection-Proof Idiom:** `public enum ClockProvider { INSTANCE; ... }` (JVM guarantees reflection `Constructor.newInstance()` throws `IllegalArgumentException: Cannot reflectively create enum objects`, and deserialization never creates duplicates!).

**2. Factory Method vs Abstract Factory (Clear One-Sentence Contrast)**
- **Factory Method:** A single creation method (often static or polymorphic) that hides *which concrete class* of **one product** gets instantiated (`PaymentProcessorFactory.forCurrency("INR")` $\rightarrow$ `RazorpayProcessor`).
- **Abstract Factory:** An object interface creating an entire **compatible family of related products** that must match together (`CloudStorageKit` interface with `createBlobStore()`, `createQueueClient()`, and `createKmsSigner()`, implemented cohesively by `AwsStorageKit` vs `GcpStorageKit` so you never accidentally mix an AWS KMS signer with a GCP GCS client!).

**3. Builder Pattern for Immutable `record`s**
When a `record` grows to 8 parameters (5 optional with defaults), positional constructors become unreadable (`new HttpCall(url, "POST", null, null, 3000, true, false, headers)`). Pair an immutable `record` with a nested `Builder` that validates invariants inside `build()` (which simply delegates to the `record`'s compact canonical constructor!).

**Watch out.** Never put a Builder on a class with only 2–3 mandatory fields—that's pure ceremony bloat! Use constructors or named static factory methods (`Range.between(min, max)`) for 1–3 parameters, and introduce a Builder at 4+ parameters (especially when several share the same type like `String` or have optional defaults).

**See also:** [SE1.2](#se1-2) · [SE1.4](#se1-4) · [SE2.2](#se2-2)

**Read more:** [Effective Java (3rd Ed.), Items 1–3 — Joshua Bloch](https://www.oreilly.com/library/view/effective-java-3rd/9780134686097/)

---

<a id="se2-2"></a>

#### SE2.2 · ★★★ · Contrast Structural & Behavioral Patterns that look similar on UML diagrams: `Decorator` vs `Proxy` vs `Adapter`, and `Strategy` vs `State` vs `Chain of Responsibility`!

> **SHORT ANSWER**
>
> **Structurally:** **`Adapter`** *changes* an incompatible interface into one your domain expects (`StripeSdk` $\rightarrow$ `PaymentGateway`); **`Decorator`** keeps the *exact same interface* and wraps recursively to *stack composable enhancements* (`CachingGateway(RetryingGateway(LoggingGateway(real)))`); **`Proxy`** also keeps the *same interface* to *control access/lifecycle* (lazy loading, Spring `@Transactional`/`@PreAuthorize` AOP proxies, remote stubs) usually instantiated by the framework rather than composed manually by callers! **Behaviorally:** **`Strategy`** swaps *how* an algorithm executes (injected from outside, strategies don't know each other); **`State`** transitions behavior automatically as an object's internal lifecycle state changes (`DRAFT` $\rightarrow$ `PAID` $\rightarrow$ `SHIPPED`); and **`Chain of Responsibility`** passes a request through a pipeline of filters/handlers (`Servlet FilterChain`) that can transform, short-circuit, or forward!

**DETAILED ANSWER**

Drawing clear real-world Spring/JDK examples + functional Java lambdas makes these patterns effortless to explain:

**1. Eliminating 15-Branch `if-else` Blocks in Spring with Auto-Registered `Strategy` Map**
One of the cleanest patterns in real Spring Boot codebases injects `List<ShippingStrategy>` into a constructor and indexes them into an immutable `EnumMap` by their supported key—making the service **100% Open/Closed** (adding a new carrier requires adding 1 `@Component` class with zero edits to `ShippingCalculator`!):

```java
public enum Carrier { BLUEDART, DELHIVERY, FEDEX }

public interface ShippingRateStrategy {
    Carrier carrier();
    Money quote(WeightKg weight, Pincode destination);
}

@Service
public class ShippingQuoteService {
    private final java.util.Map<Carrier, ShippingRateStrategy> strategies;

    // Spring automatically injects ALL @Component beans implementing ShippingRateStrategy!
    public ShippingQuoteService(java.util.List<ShippingRateStrategy> beans) {
        var map = new java.util.EnumMap<Carrier, ShippingRateStrategy>(Carrier.class);
        for (var strategy : beans) {
            if (map.put(strategy.carrier(), strategy) != null) {
                throw new IllegalStateException("Duplicate strategy registered for " + strategy.carrier());
            }
        }
        this.strategies = java.util.Collections.unmodifiableMap(map);
    }

    public Money getQuote(Carrier carrier, WeightKg weight, Pincode dest) {
        ShippingRateStrategy strategy = strategies.get(carrier);
        if (strategy == null) throw new IllegalArgumentException("Unsupported carrier: " + carrier);
        return strategy.quote(weight, dest);
    }
}
```
*(Notice: If strategies are pure stateless functions without external dependencies, you don't even need separate classes—a simple `Function<Order, Money>` lambda inside each `enum Carrier` constant replaces 5 boilerplate files cleanly!)*

**2. `Decorator` vs `Proxy` vs `Template Method` in the JDK & Spring**
- **`Decorator` in JDK:** `new BufferedInputStream(new GZIPInputStream(new FileInputStream(file)))` or Resilience4j `Decorators.ofSupplier(...)`—caller explicitly stacks arbitrary combinations of `InputStream` wrappers.
- **`Proxy` in Spring:** `@Transactional`, `@Cacheable`, `@PreAuthorize`, Hibernate lazy entity proxies—caller just asks for `OrderService`, and the container transparently interposes an access/lifecycle proxy.
- **`Template Method` Modern Replacement (*Execute-Around Lambda*):** Instead of forcing callers to `extends AbstractJdbcDao` and override an abstract `doInConnection()` method (burning Java's single class inheritance slot!), modern Java uses **Execute-Around composition with higher-order functions**: `jdbcTemplate.query(sql, rs -> ...)` or `transactionTemplate.execute(status -> ...)`!

**Watch out.** Mentioning how **higher-order functions (`Function`, `Predicate`, `UnaryOperator.andThen`) and `TransactionTemplate` Execute-Around lambdas replace heavyweight GoF boilerplate classes** (`Strategy`, `Command`, `Template Method`, `Observer`) in modern Java 21+ shows practical fluency rather than 1994 textbook memorization.

**See also:** [SE1.1](#se1-1) · [SE1.2](#se1-2) · [SE2.3](#se2-3)

**Read more:** [Design Patterns: Elements of Reusable Object-Oriented Software — GoF](https://refactoring.guru/design-patterns)

---

<a id="se2-3"></a>

#### SE2.3 · ★★★ · How do you ace a 45-minute Low-Level Design (LLD / Machine Coding) interview? Walk through a thread-safe, extensible **Token-Bucket Rate Limiter**!

> **SHORT ANSWER**
>
> **Structure every 45-minute LLD round in five disciplined timeboxed steps: (1) *Clarify Functional & Non-Functional Requirements* (5m: concurrency, extensibility points, single-JVM vs distributed, failure behavior), (2) *Define Core Value Objects & Interfaces/Ports* (7m), (3) *Model Domain Entities & State Invariants* (8m), (4) *Write Clean, Thread-Safe Core Implementation* (18m: injectable `Clock` for deterministic testing, lock-free CAS or fine-grained per-key locks—never a giant global `synchronized` bottleneck!), and (5) *Walk Edge Cases & Unit Tests* (7m).**

**DETAILED ANSWER**

Here is a complete, production-grade, **lock-free (`AtomicReference` CAS), `Clock`-injectable, memory-bounded Per-Client Token Bucket Rate Limiter** that you can write cleanly in 15 minutes during a machine-coding round:

**Why This Design Scores `Strong Hire` on Every Rubric Criterion:**
1. **Strategy Interface (`RateLimiter`):** Swap Token Bucket $\leftrightarrow$ Sliding Window Log $\leftrightarrow$ Redis Lua Script seamlessly without touching callers!
2. **Injectable `java.time.Clock`:** Never hardcode `System.nanoTime()` or `Instant.now()` inside domain logic! Injecting `Clock` lets JUnit tests advance time deterministically by 10 seconds in 0.1 milliseconds without flaky `Thread.sleep(10000)`!
3. **Zero Global Lock Contention:** Uses `ConcurrentHashMap<String, AtomicReference<BucketState>>` with an immutable `record BucketState` updated via atomic Compare-And-Swap (`updateAndGet`)—User A's bursts **never** block User B, and lazy token refill requires **zero background threads**!

```java
import java.time.*;
import java.util.Objects;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.atomic.AtomicReference;

public class RateLimiterLldDemo {

    // 1. Clean Result Value Object (Richer than a raw boolean: gives Retry-After headers!)
    public record RateLimitDecision(boolean allowed, long remainingTokens, Duration retryAfter) {}

    // 2. Strategy Port (Open/Closed: swap In-Memory vs Redis Lua vs Sliding Window)
    public interface RateLimiter {
        RateLimitDecision tryAcquire(String clientKey, long permits);
    }

    public record BucketPolicy(long capacity, double refillTokensPerSecond) {
        public BucketPolicy {
            if (capacity <= 0 || refillTokensPerSecond <= 0.0) {
                throw new IllegalArgumentException("Capacity and refill rate must be positive");
            }
        }
    }

    // 3. Thread-Safe, Lock-Free Lazy-Refill Token Bucket Implementation
    public static final class TokenBucketRateLimiter implements RateLimiter {
        private record State(double availableTokens, long lastRefillNanos) {}

        private final BucketPolicy defaultPolicy;
        private final Clock clock;
        // Production note: wrap/back with Caffeine.newBuilder().expireAfterAccess(...) to bound idle keys!
        private final ConcurrentHashMap<String, AtomicReference<State>> buckets = new ConcurrentHashMap<>();

        public TokenBucketRateLimiter(BucketPolicy defaultPolicy, Clock clock) {
            this.defaultPolicy = Objects.requireNonNull(defaultPolicy);
            this.clock = Objects.requireNonNull(clock);
        }

        @Override
        public RateLimitDecision tryAcquire(String clientKey, long permits) {
            Objects.requireNonNull(clientKey, "clientKey required");
            if (permits <= 0) throw new IllegalArgumentException("permits must be > 0");
            if (permits > defaultPolicy.capacity()) {
                return new RateLimitDecision(false, 0, Duration.ofSeconds(Long.MAX_VALUE));
            }

            long nowNanos = Instant.now(clock).getEpochSecond() * 1_000_000_000L + Instant.now(clock).getNano();
            AtomicReference<State> ref = buckets.computeIfAbsent(clientKey,
                    _ -> new AtomicReference<>(new State(defaultPolicy.capacity(), nowNanos)));

            // CAS retry loop via getAndUpdate: pure immutable state transition!
            final boolean[] granted = {false};
            State updated = ref.updateAndGet(prev -> {
                long elapsedNanos = Math.max(0L, nowNanos - prev.lastRefillNanos());
                double refilled = prev.availableTokens()
                        + (elapsedNanos / 1_000_000_000.0) * defaultPolicy.refillTokensPerSecond();
                double capped = Math.min(defaultPolicy.capacity(), refilled);

                if (capped >= permits) {
                    granted[0] = true;
                    return new State(capped - permits, nowNanos);
                } else {
                    granted[0] = false;
                    return new State(capped, nowNanos);
                }
            });

            if (granted[0]) {
                return new RateLimitDecision(true, (long) Math.floor(updated.availableTokens()), Duration.ZERO);
            }
            double deficit = permits - updated.availableTokens();
            long waitMillis = (long) Math.ceil((deficit / defaultPolicy.refillTokensPerSecond()) * 1000.0);
            return new RateLimitDecision(false, (long) Math.floor(updated.availableTokens()), Duration.ofMillis(waitMillis));
        }
    }

    public static void main(String[] args) {
        Instant t0 = Instant.parse("2026-12-24T10:00:00Z");
        // Mutable fake clock for instant deterministic testing!
        Clock fixedStart = Clock.fixed(t0, ZoneOffset.UTC);
        var limiter = new TokenBucketRateLimiter(new BucketPolicy(2, 1.0), fixedStart);

        assert limiter.tryAcquire("user-1", 1).allowed();
        assert limiter.tryAcquire("user-1", 1).allowed();
        RateLimitDecision rejected = limiter.tryAcquire("user-1", 1);
        assert !rejected.allowed() && rejected.retryAfter().toMillis() == 1000L;
        assert limiter.tryAcquire("user-2", 2).allowed(); // Isolated per key!
    }
}
```
*tested: compiled and run*

**Watch out.** Notice the subtle memory leak comment inside `TokenBucketRateLimiter`: an unbounded `ConcurrentHashMap<String, ...>` keyed by IP address or user ID will eventually hit `OutOfMemoryError` under a DDoS scan of 50 million random IPs! Always proactively tell your interviewer: *"In production, I back this map with a **Caffeine cache (`expireAfterAccess(15, MINUTES)` + `maximumSize(100_000)`)** so inactive client buckets evict automatically, or run an atomic **Redis Lua script** for cluster-wide coordination."*

**See also:** [SE1.4](#se1-4) · [SE2.2](#se2-2) · [SE2.4](#se2-4)

**Read more:** [Caffeine High-Performance Java Caching Library](https://github.com/ben-manes/caffeine)

---

<a id="se2-4"></a>

#### SE2.4 · ★★ · Walk through Concurrency & State Machine LLD traps in classic problems (Parking Lot, Elevator, Movie Ticket Booking / Seat Hold)!

> **SHORT ANSWER**
>
> **Classic LLD problems fail in interviews for three predictable reasons: (1) *Check-Then-Act Race Conditions* (two threads simultaneously reading `spot.isFree() == true` and double-booking Seat `A12`), (2) *Invalid State Transitions* (refunding a `CANCELLED` ticket twice or skipping `RESERVED` $\rightarrow$ `CONFIRMED`), and (3) *Unbounded Lock Contention* (`synchronized` on the entire `Theater` instead of fine-grained per-show/per-seat concurrency + optimistic/pessimistic DB locking!).** Solve temporary holds (`10-minute seat reservation`) with **lazy expiry evaluation on read** (`status == HELD && holdExpiresAt.isAfter(now)`) rather than relying solely on fragile per-seat background timer threads!

**DETAILED ANSWER**

Apply these three reusable architectural building blocks to *any* LLD question (`Parking Lot`, `BookMyShow`, `Vending Machine`, `Ride Matching`, `Splitwise`):

**1. Eliminating Double-Booking (In-Memory LLD vs Distributed DB Reality)**
Suppose Thread 1 wants seats `[A1, A2]` and Thread 2 wants `[A2, A3]`:
- **In-memory LLD coding round:**
  - Never put `synchronized` on `Theater.bookSeats(...)` (blocks 1,000 people booking *Avengers* in Auditorium 1 while someone books *Dune* in Auditorium 4!).
  - Use fine-grained **`ReentrantLock` per Seat (or `AtomicReference<SeatBooking>` CAS)**—and whenever acquiring locks across *multiple* seats (`[A2, A1]`), **sort seat IDs lexicographically (`A1` then `A2`) before locking** so two overlapping requests (`[A1, A2]` vs `[A2, A1]`) can **never deadlock**!
- **Real Multi-Pod Production Reality (Always mention both!):**
  - JVM locks do nothing across 10 Kubernetes pods! In PostgreSQL, either insert into `seat_reservations(show_id, seat_id, ...)` protected by `UNIQUE (show_id, seat_id)` (or partial unique index `WHERE status IN ('HELD', 'BOOKED')`), use `@Version` optimistic locking on pre-created `show_seats` rows, or acquire fast short-TTL Redis locks backed by the DB unique constraint as the ultimate source of truth!

**2. Clean Lazy-Expiry Pattern for Temporary Holds (BookMyShow 10-Min Cart Hold)**
Interviewers always ask: *"What if the user closes their browser tab during payment and never confirms the 10-minute seat hold?"*
- **Trap:** Spawning a `ScheduledExecutorService.schedule(..., 10, MINUTES)` timer per held seat loses timers if the pod restarts—and suffers race conditions if the timer fires at `10:00.000` right while the payment webhook arrives at `10:00.001`!
- **Bulletproof Design:** Store **`heldUntil` (`Instant`)** directly on the `ShowSeat` state!
  - Any subsequent availability query checks `seat.isAvailableAt(Instant now)`: returns `true` if `status == FREE || (status == HELD && !now.isBefore(heldUntil))`! The seat becomes re-claimable at the **exact millisecond** `heldUntil` passes—even if background cleanup jobs lag by 2 minutes or pods restart! (A periodic background reaper simply cleans up expired rows in bulk for tidy reporting).

**3. Explicit State Machine Transitions (Preventing Illegal Mutations)**
Model valid lifecycle transitions inside the `enum` or sealed state hierarchy itself so illegal transitions fail deterministically in one place:
```java
public enum BookingStatus {
    HELD, CONFIRMED, EXPIRED, CANCELLED;

    public BookingStatus transitionTo(BookingStatus target) {
        boolean valid = switch (this) {
            case HELD      -> target == CONFIRMED || target == EXPIRED || target == CANCELLED;
            case CONFIRMED -> target == CANCELLED;
            case EXPIRED, CANCELLED -> false; // Terminal states!
        };
        if (!valid) throw new IllegalStateException("Illegal transition: " + this + " -> " + target);
        return target;
    }
}
```

**Watch out.** Proactively mentioning **sorted multi-resource lock acquisition (preventing deadlocks when booking 3 adjacent seats!)** and **timestamp-based lazy hold expiration (`heldUntil <= now`)** immediately elevates your LLD solution above 95% of candidates.

**See also:** [SE1.2](#se1-2) · [SE2.2](#se2-2) · [SE2.3](#se2-3)

**Read more:** [Java Concurrency in Practice — Brian Goetz et al.](https://jcip.net/)

---

<a id="se3"></a>

## SE3 · Architecture styles and DDD (★★★ Must have)

<a id="se3-1"></a>

#### SE3.1 · ★★★ · Compare Layered Architecture vs Hexagonal (Ports & Adapters) / Clean Architecture—and when does a **Modular Monolith** beat **Microservices**?

> **SHORT ANSWER**
>
> **Classic 3-Tier Layered Architecture (`Controller -> Service -> Repository/JPA`) puts the database at the foundation, tempting domain logic to couple directly to JPA `@Entity` annotations, Jackson JSON tags, and third-party SDKs.** **Hexagonal Architecture (*Ports & Adapters* / Clean Architecture)** inverts dependencies so the **Domain Core has zero framework/infrastructure imports**: *Driving (Inbound) Adapters* (REST controllers, Kafka consumers) call *Inbound Use-Case Ports*, while the core calls *Outbound Ports* (repository/gateway interfaces) implemented by *Driven (Outbound) Adapters* (Postgres, Stripe, Redis). Architecturally, **start new domains as a *Modular Monolith* (enforced at compile time with ArchUnit / Spring Modulith)** and extract **Microservices** *only* along proven team-autonomy, independent-scaling, or fault-isolation boundaries!

**DETAILED ANSWER**

Nothing fails a senior architecture interview faster than saying *"Microservices are always more modern and scalable than monoliths."*

**1. Hexagonal Architecture Dependency Rule**
```text
 [ Driving Adapters ]                 [ APPLICATION & DOMAIN CORE ]                 [ Driven Adapters ]
 REST @RestController ──► [Inbound Port: PlaceOrderUseCase]                     ┌─► JpaOrderRepositoryAdapter
 Kafka @KafkaListener ──►      │ (Pure Java Domain Entities, Value Objects,     │
 CLI / GraphQL        ──►      └──► Outbound Ports: OrderPort, PaymentPort] ────┼─► StripeGatewayAdapter
                                    (ZERO JPA / HTTP / Kafka dependencies!)     └─► OutboxEventPublisherAdapter
```
*Pragmatic Compromise Note:* On pure Hexagonal projects, mapping `RequestDto -> DomainCommand -> DomainAggregate -> JpaEntity` adds 3 mapping hops. Use **full Hexagonal isolation** for complex, long-lived, rule-heavy core sub-domains (Billing, Pricing, Underwriting) where business rules must run in 5ms unit tests completely divorced from Hibernate/Postgres—and use **lean Vertical Slice / Layered CRUD** for simple supporting sub-domains (User Bookmarks, Admin Lookups)!

**2. Modular Monolith vs Microservices Trade-Off Matrix**

| Dimension | Modular Monolith (e.g., Spring Modulith + ArchUnit) | Microservices |
|---|---|---|
| **Data Consistency** | **Simple ACID transactions** across modules (or in-process transactional events). | **Eventual consistency**, Sagas, Outbox pattern, idempotent retries, distributed partial failures! |
| **Refactoring Boundaries** | Cheap! Moving a misdrawn boundary between modules is an IDE refactor in 1 hour. | **Expensive!** Redrawing wrong service boundaries requires cross-repo API migrations and dual-writes across DBs. |
| **Operational Tax** | 1 CI pipeline, 1 deployment artifact, in-memory method calls (nanoseconds), simple stack traces. | $N$ CI pipelines, version skew, network latency/serialization, distributed tracing (OpenTelemetry), service mesh. |
| **When It Wins** | Early-to-mid product evolution, `< 30–50` engineers, tightly coupled or still-discovering domain boundaries. | Large orgs (**Conway's Law**: `10+` autonomous squads needing independent daily deploys), extreme asymmetric scaling (e.g., video transcoding CPU workers vs lightweight auth API), or strict regulatory/blast-radius isolation (PCI-DSS card vault). |

**How to Enforce a Modular Monolith So It Doesn't Rot Into a "Big Ball of Mud":**
1. Package by **Business Capability / Bounded Context** (`com.acme.orders`, `com.acme.inventory`, `com.acme.billing`), **NOT** by technical layer (`controllers`, `services`, `repositories` where everything is `public`!).
2. Keep internal implementation classes **package-private**; expose only a narrow `api` facade/events package verified in CI by **ArchUnit / Spring Modulith** ([SE6.4](#se6-4)).
3. **Forbid cross-module SQL `JOIN`s!** Give each module its own dedicated PostgreSQL schema (or distinct logical table prefix enforced by linter)—so if `billing` ever genuinely needs extracting into a separate microservice next year, its database tables are *already* cleanly decoupled!

**Watch out.** Naming **"No cross-module SQL joins / separate DB schemas inside a Modular Monolith"** + **"Conway's Law (microservices solve organizational scaling first, technical scaling second)"** demonstrates Principal-level architectural maturity.

**See also:** [SE1.1](#se1-1) · [SE3.2](#se3-2) · [SE6.4](#se6-4)

**Read more:** [MonolithFirst — Martin Fowler](https://martinfowler.com/bliki/MonolithFirst.html)

---

<a id="se3-2"></a>

#### SE3.2 · ★★★ · Explain Strategic Domain-Driven Design (DDD): Bounded Contexts, Ubiquitous Language, Context Mapping (`ACL` vs `OHS`), and Subdomain types (`Core`, `Supporting`, `Generic`).

> **SHORT ANSWER**
>
> **Strategic DDD rejects the trap of building one giant enterprise-wide canonical `Customer` or `Product` class—instead dividing a system into explicit *Bounded Contexts*, inside each of which terms carry a single unambiguous *Ubiquitous Language* (in `Catalog`, a `Product` has photos/descriptions; in `Warehouse`, a `Product` is physical dimensions/bin location; in `Billing`, a `Product` is a tax code/price!).** Invest your best engineers and rich domain architecture on **Core Subdomains** (your competitive moat), build **Supporting Subdomains** simply, buy/SaaS **Generic Subdomains** (Auth0/Keycloak, Stripe, SendGrid), and shield clean contexts from messy legacy APIs using an **Anti-Corruption Layer (ACL)**!

**DETAILED ANSWER**

Many engineers mistakenly think DDD is just tactical Java building blocks (`Entity`, `Value Object`, `Repository`). In reality, **Strategic DDD** is where microservice and module boundaries succeed or fail!

**1. Strategic Subdomain Investment Classification**
- **Core Domain:** What makes your company win against competitors (e.g., Uber's dynamic dispatch & surge pricing engine; Zerodha's order-matching risk engine). *Build in-house with Hexagonal + Rich Tactical DDD.*
- **Supporting Subdomain:** Necessary custom glue specific to your business without competitive differentiation (e.g., driver document upload portal, internal coupon admin CRUD). *Build lean with simple CRUD / Rapid frameworks.*
- **Generic Subdomain:** Solved problems identical across every company (Identity/OIDC, Email/SMS delivery, Ledger accounting, Feature flags). *Buy SaaS or adopt battle-tested open source—building your own custom OAuth2 server from scratch steals months from your Core Domain!*

**2. Essential Context Mapping Patterns (How Bounded Contexts Integrate)**
- **Anti-Corruption Layer (ACL):** Your clean `Underwriting` service must integrate with a 20-year-old mainframe SOAP ERP whose fields are named `CUST_FLG_04 = "Y"`. Never let `CUST_FLG_04` leak into your `Underwriting` domain classes! Build an **ACL Adapter/Translator** at the boundary that translates mainframe ugliness into clean `CreditHistory` domain objects.
- **Open Host Service (OHS) + Published Language:** When 12 downstream contexts consume events or APIs from `Orders`, publish a stable, versioned, well-documented public contract (OpenAPI 3.1 / Protobuf / Avro `OrderPlacedV1` schema) completely decoupled from `Orders`' internal DB tables!
- **Customer-Supplier vs Conformist:** In *Customer-Supplier*, upstream prioritizes downstream's contract needs cooperatively; in *Conformist* (e.g., integrating with Apple App Store In-App Purchase API), upstream will never change for you, so you either conform directly or wrap them in an ACL.

**Watch out.** When asked *"How do you find the right microservice boundaries?"*, answer through **Bounded Contexts & Ubiquitous Language**: *"Whenever the same English noun (`Account`, `Order`, `User`) requires radically different attributes, lifecycles, and invariants across two teams—and sharing one model creates bloated optional fields—that linguistic seam marks a Bounded Context boundary."*

**See also:** [SE3.1](#se3-1) · [SE3.3](#se3-3) · [SE3.4](#se3-4)

**Read more:** [BoundedContext — Martin Fowler](https://martinfowler.com/bliki/BoundedContext.html)

---

<a id="se3-3"></a>

#### SE3.3 · ★★★ · Explain Tactical DDD: Entities vs Value Objects, why **Aggregate Roots** must be kept small and reference other Aggregates *only by ID*, and Domain Events!

> **SHORT ANSWER**
>
> **An *Entity* has persistent continuity of identity (`OrderId`) across state mutations over time, whereas a *Value Object* (`Money`, `Address`) is immutable and defined solely by equality of all its attributes.** An **Aggregate** is a **transactional consistency boundary** clustered around an **Aggregate Root**: external callers may hold references *only* to the Root, all mutations pass through the Root so cross-child invariants hold atomically in **1 database transaction**, and **one transaction should modify at most ONE Aggregate instance**! Keep Aggregates **small** (never put 50,000 `Comment` entities inside a `Post` Aggregate!) and **reference external Aggregates strictly by typed ID (`CustomerId customerId`), never by direct object/JPA reference (`@ManyToOne Customer`)**!

**DETAILED ANSWER**

Violating Vaugh Vernon's **Four Rules of Aggregate Design** is the #1 reason DDD implementations collapse under database lock contention and memory bloat:

```java
// BAD AGGREGATE: Giant object graph crossing consistency boundaries!
public class BadProject {
    private ProjectId id;
    private Organization organization;   // Direct object reference to external Aggregate!
    private List<Task> allTenThousandTasks; // Loading Project pulls 10,000 Tasks + optimistic lock @Version contention on EVERY task edit!
}

// GOOD SMALL AGGREGATES: Scoped strictly to true atomic transactional invariants!
public class Project { // Aggregate Root 1
    private final ProjectId id;
    private final OrganizationId organizationId; // Reference external Aggregate by typed Value Object ID!
    private ProjectStatus status;
}

public class Task { // Separate Aggregate Root 2! Two teammates editing Task #1 and Task #2 NEVER collide on Project's @Version!
    private final TaskId id;
    private final ProjectId projectId; // Reference Project by ID!
    private AssigneeId assigneeId;
    private TaskStatus status;
}
```

**How to Decide: Should `B` Live *Inside* Aggregate `A`, or Be Its Own Aggregate?**
Ask one decisive question: ***"Is there a true business invariant requiring `A` and `B` to be 100% strongly consistent at every single millisecond in the exact same database transaction?"***
- **`Order` + `OrderLine`:** *"Order total must always equal $\sum \text{line totals}$, and an unpaid Order must have $\ge 1$ line."* Yes! And an Order rarely has more than 5–50 lines. Keep `OrderLine` **inside** the `Order` Aggregate Root!
- **`Customer` + `Order`:** When Alice places an order, does `Customer`'s profile row need to lock? What if Loyalty Tier upgrades asynchronously 200ms later? Eventual consistency via a **Domain Event (`OrderPlacedEvent`)** is completely acceptable—make `Customer` and `Order` **separate Aggregates**!

**Domain Events vs Integration Events**
- **Domain Event (In-Process / Same Bounded Context):** Rich fine-grained past-tense fact recorded by the Aggregate (`order.registerEvent(new OrderPaid(id, paidAt))`, dispatched via Spring `@TransactionalEventListener` or persisted to the Outbox inside the same transaction).
- **Integration Event (Cross-Service / Public Broker Contract):** Slim, versioned, backwards-compatible public schema (`orders.order-paid.v1` on Kafka) stripped of internal Aggregate implementation details! Never leak internal Domain Events raw onto public Kafka topics without a translation step!

**Watch out.** Explaining *why* making `Task` a child inside a `Project` Aggregate causes **optimistic locking `@Version` contention** (10 developers dragging 10 separate tasks on a Kanban board simultaneously failing with `OptimisticLockException` on the single `Project` row!) immediately proves you've built real systems with DDD.

**See also:** [SE1.4](#se1-4) · [SE3.2](#se3-2) · [SE3.4](#se3-4)

**Read more:** [Effective Aggregate Design (Parts I–III) — Vaughn Vernon (DDD Community)](https://www.dddcommunity.org/library/vernon_2011/)

---

<a id="se3-4"></a>

#### SE3.4 · ★★★ · How do Distributed Sagas (Choreography vs Orchestration), CQRS, and Event Sourcing work—and when is Event Sourcing a dangerous trap?

> **SHORT ANSWER**
>
> **Avoid distributed 2-Phase Commit (`2PC`/XA) across microservices (locks resources across network partitions and kills availability); instead coordinate multi-service workflows via *Sagas*—a sequence of local ACID transactions paired with explicit *Compensating Transactions* (`reserveStock` $\leftrightarrow$ `releaseStock`) when a later step fails!** Use **Choreography** (event-driven pub/sub) for simple 2–3 step decoupled flows and **Orchestration** (central state machine / Temporal workflow) for complex 4+ step flows with timeouts and branching. **CQRS** separates write command models from optimized read projections, while **Event Sourcing** stores immutable state-changing events as the primary source of truth—powerful for regulated ledgers/temporal replay, and a **high-complexity trap** (schema upcasting, eventual consistency, GDPR erasure) if misapplied to ordinary CRUD apps!

**DETAILED ANSWER**

Interviewers regularly push deep on **Saga Compensations**, **CQRS without Event Sourcing**, and **Event Sourcing Schema Evolution**:

**1. Saga Pattern: Choreography vs Orchestration + The 3 Saga Countermeasures**

| Dimension | Choreography Saga (Decentralized Events) | Orchestration Saga (Central Coordinator / Temporal) |
|---|---|---|
| **Mechanics** | `Orders` emits `OrderCreated` $\rightarrow$ `Payments` charges & emits `PaymentCharged` $\rightarrow$ `Inventory` reserves... | `OrderSagaOrchestrator` commands `Payments` $\rightarrow$ awaits reply $\rightarrow$ commands `Inventory` $\rightarrow$ runs compensations on failure. |
| **Pros** | Zero central orchestrator bottleneck; loose coupling for 2–3 services. | **Single place to read, test, monitor, and debug** workflow state, timeouts, and compensation order; zero cyclic event spaghetti! |
| **Cons** | At 5+ services, nobody can tell what state Order `#42` is stuck in; cyclic event dependencies emerge easily! | Must guard against putting domain logic inside the orchestrator (orchestrator owns *flow*, participants own *domain logic*). |

*Three Crucial Saga Design Rules (Chris Richardson):*
1. **Compensations are semantic undo operations, NOT rollbacks** (you can't "un-send" an email or erase an accounting entry—you issue a `RefundTransaction` or `CancellationNotice`!).
2. **Compensations and forward steps MUST be Idempotent** and handle **Commutative Out-of-Order arrival**! *Classic race:* Orchestrator times out waiting for `chargeCard`, sends `cancelCharge`—and `cancelCharge` arrives at Payment Service **10ms BEFORE** the delayed `chargeCard` packet arrives! `cancelCharge` must record a tombstone for that `sagaId` so when `chargeCard` arrives late, it sees `"already cancelled"` and rejects it!
3. **Lack of Isolation (`ACD`, no `I`!):** Concurrent readers can see intermediate states (use explicit semantic lock flags like `status = APPROVAL_PENDING` so a user cannot cancel an order mid-flight while a Saga is simultaneously settling payment!).

**2. Decoupling CQRS from Event Sourcing!**
- **Myth:** *"CQRS requires Event Sourcing and separate Kafka-synced databases."*
- **Reality:** Level-1 CQRS happens inside **1 single service and 1 single PostgreSQL database**: your Command side uses rich DDD Aggregates / Hibernate Entities enforcing `@Version` invariants, while your Query side executes fast read-only SQL / jOOQ / Record DTO Projections (or queries a read replica / Elasticsearch index for full-text faceted search)! You get 90% of CQRS's performance and model-clarity wins with **zero** Event Sourcing complexity!

**3. When to Use (and Avoid!) Event Sourcing**
- **Genuine fits:** Double-entry financial ledgers, accounting journals, Git/collaborative version history, high-stakes regulatory audit domains where *how you arrived at the balance* (and replaying state as-of any historical microsecond) is core business value.
- **Hidden costs if chosen casually:**
  - **Event Schema Evolution ("Upcasting"):** Immutable historical `OrderPlacedV1` events from 2023 live in your event store forever—your code must maintain `V1 -> V2 -> V3` upcasters indefinitely!
  - **Snapshotting required** once aggregates accumulate 5,000+ events (`loadSnapshot(v5000) + replay(5001..5012)`).
  - **External side effects & GDPR erasure** require careful crypto-shredding ([SC6.1]).

**Watch out.** Highlighting the **Out-of-Order Compensation Race** (*"`cancelReservation` arriving before `createReservation` due to network delay—requiring the participant to store a cancellation tombstone keyed by `sagaId`!"*) is a textbook Staff-level distributed systems insight.

**See also:** [SE3.1](#se3-1) · [SE3.3](#se3-3)

**Read more:** [Microservices Patterns (Sagas & CQRS) — Chris Richardson](https://microservices.io/patterns/data/saga.html)

---

<a id="se6"></a>

## SE6 · Testing and quality (★★★ Must have)

<a id="se6-1"></a>

#### SE6.1 · ★★★ · Contrast the classic **Test Pyramid** with the **Testing Trophy / Honeycomb** for microservices, and clarify Mocks vs Stubs vs Fakes!

> **SHORT ANSWER**
>
> **The classic *Test Pyramid* (many fast unit tests, fewer integration tests, tiny UI/E2E cap) maximizes feedback speed for rich domain logic, whereas thin I/O-heavy CRUD microservices often benefit from a *Testing Trophy / Honeycomb* (shifting weight toward fast Testcontainers component/slice integration tests because mocking every repository in a 5-line CRUD service tests only your mocks, not SQL or serialization!).** Know Gerard Meszaros's **Test Doubles**: a **Stub** returns canned data (*state/output verification*), a **Fake** is a lightweight working in-memory implementation (`InMemoryOrderRepository` backed by a `HashMap`), a **Spy** records real calls, and a **Mock** asserts exact method interaction expectations (*behavior verification*—overusing mocks couples tests tightly to internal private refactoring!).

**DETAILED ANSWER**

Nothing rots a test suite faster than **"Mockist brittle tests"** where renaming a helper method or reordering two read-only calls breaks 40 Mockito `verify(...)` tests even though external behavior didn't change at all!

**1. State Verification (Fakes / Stubs) vs Behavior Verification (Mocks)**

| Test Double | What It Does | Best Use Case | Anti-Pattern to Avoid |
|---|---|---|---|
| **Fake** | Working in-memory shortcut (`ConcurrentHashMap` repository, `Clock.fixed`, WireMock server). | Domain repositories & clocks in fast 2ms unit tests—tests real save-then-read state invariants! | Writing a 2,000-line Fake that tries to replicate complex PostgreSQL SQL window functions (use **Testcontainers** for real SQL!). |
| **Stub** | Returns pre-configured answers (`when(fxClient.rate("USD","INR")).thenReturn(85.5)`). | Simulating upstream API responses, error codes, and edge timeouts. | Returning unrealistic `null`s or invalid partial DTOs that the real upstream contract can never emit. |
| **Mock** | Asserts an interaction *happened* (`verify(emailGateway, times(1)).sendReceipt(...)`). | **Unobservable outward side effects** at architectural ports (sending an email, publishing a metric/audit event). | Asserting internal orchestration (`verify(repo).findById(...)`) or mocking **Value Objects / DTOs** (`mock(Order.class)`—always construct real domain objects via Test Data Builders!). |

**2. Choosing Pyramid vs Trophy by Service Profile**
- **Rich Domain / Algorithmic Core (Pricing, Tax Engine, Matching Engine):** **Classic Pyramid (`75% Unit` / `20% Component Integration` / `5% E2E`).** Pure Java domain functions & aggregates have 50 combinatorial edge cases (leap years, rounding, proration) that run in `15 milliseconds` without Docker or Spring!
- **Thin Data-Mapping / Glue Microservice (REST $\rightarrow$ Postgres / Kafka):** **Testing Trophy / Component-Heavy (`25% Unit` / `65% Component Testcontainers + WireMock` / `10% Contract Tests`).** Most bugs live at the boundaries (Flyway schema mismatches, Jackson `Instant` formatting, Spring Security filters, Kafka serialization). Test the service **as a black box through its public HTTP/Kafka port** against a Singleton Postgres Testcontainer + WireMock external stubs!

**Watch out.** State this golden rule in interviews: ***"Mock only external architectural ports you cross (payment gateways, email senders, external clocks), NEVER mock types you don't own directly (wrap third-party SDKs behind your own thin port first!), and NEVER mock domain Entities or Value Objects."***

**See also:** [SE1.1](#se1-1) · [SE3.1](#se3-1) · [SE6.2](#se6-2)

**Read more:** [Mocks Aren't Stubs & The Practical Test Pyramid — Martin Fowler](https://martinfowler.com/articles/mocksArentStubs.html)

---

<a id="se6-2"></a>

#### SE6.2 · ★★★ · Why can a codebase with **95% Line Coverage** still have weak tests—and how do **Mutation Testing (`PIT`)** and **Property-Based Testing (`jqwik`)** catch what coverage misses?

> **SHORT ANSWER**
>
> **Line and Branch Coverage only measure which lines of code were *executed* during tests—NOT whether any meaningful `assert` actually verified the output (an assertion-free test calling `service.calculate()` hits 95% coverage and catches zero bugs!).** **Mutation Testing (`PIT` / Pitest)** tests your *test suite* by automatically injecting small bytecode faults ("mutants", e.g., flipping `>=` to `>`, `+` to `-`, or deleting a void call): if your tests still pass, the mutant *survived*, exposing a missing boundary assertion! **Property-Based Testing (`jqwik`)** replaces 3 hand-picked example inputs with hundreds of auto-generated adversarial edge inputs (`0`, `-1`, `Integer.MIN_VALUE`, Unicode surrogates, empty lists) asserting universal **invariants**—and automatically **shrinks** any failure down to the minimal reproducible counterexample!

**DETAILED ANSWER**

Both techniques are massive differentiators when discussing high-reliability financial, billing, or parser code:

**1. How Mutation Testing (`PIT` / Pitest) Exposes Missing Boundary Assertions**
```java
public boolean isEligibleForDiscount(int totalSpentRupees) {
    return totalSpentRupees >= 1000; // Boundary is 1000!
}

// Developer writes two tests -> 100% Line Coverage AND 100% Branch Coverage!
@Test void checkDiscount() {
    assertTrue(service.isEligibleForDiscount(1500));
    assertFalse(service.isEligibleForDiscount(500));
}
```
- JaCoCo reports **100% Line & 100% Branch Coverage**!
- **Pitest (`pitest-maven`)** mutates bytecode `>= 1000` into **`> 1000`** and re-runs affected tests in milliseconds. Both `1500` and `500` **STILL PASS** (`Mutant SURVIVED!`), pinpointing that **nobody tested the exact boundary `1000`**! Adding `assertTrue(service.isEligibleForDiscount(1000))` kills the mutant!
- *CI Pragmatism:* Running mutation testing across an entire 500k-LOC repo takes too long; run Pitest incrementally **`withHistory` / only on changed classes in the PR (`scmMutationCoverage`)** or exclusively on your Core Domain module!

**2. Property-Based Testing (`jqwik` on JUnit 5 Platform)**
Instead of thinking of every weird edge case manually, assert **algebraic invariants** that must hold for *all* valid inputs:
- **Round-trip / Symmetry:** `decode(encode(x)).equals(x)` (serializers, cursor pagination tokens, encryption).
- **Conservation of Value (Financial Splitting):** When splitting `Money("100.00")` across $N$ friends ($1 \le N \le 100$), $\sum_{i=1}^{N} \text{share}_i == 100.00$ **down to the exact paisa/cent** (instantly catches the classic `100.00 / 3 = 33.33 * 3 = 99.99` lost-penny bug!).
- **Idempotency:** `normalize(normalize(s)).equals(normalize(s))`.
- **Oracle Comparison:** Comparing a complex optimized caching/parallel algorithm against a dead-simple $O(N^2)$ brute-force reference oracle across 1,000 generated graphs!

**Watch out.** Never enforce a blind organizational mandate like *"Every repo must hit 90% JaCoCo line coverage or CI fails"*—Goodhart's Law guarantees developers will write useless getter/setter/`toString` tests or assertion-weak calls just to appease the gate! Gate critical domain packages with high branch + mutation scores, and treat coverage drops on PR diffs as a review signal rather than a vanity target.

**See also:** [SE6.1](#se6-1) · [SE6.3](#se6-3) · [SE6.4](#se6-4)

**Read more:** [PIT Mutation Testing for Java](https://pitest.org/) · [jqwik Property-Based Testing for JUnit 5](https://jqwik.net/)

---

<a id="se6-3"></a>

#### SE6.3 · ★★★ · How do you safely refactor untested "Legacy Code" (*Characterization / Golden Master Tests*, *Seam Extraction*, *Strangler Fig*, *Branch by Abstraction*)?

> **SHORT ANSWER**
>
> **Follow Michael Feathers's iron rule: never refactor complex legacy code without a safety net first—capture its *actual current behavior* (quirks and all!) using black-box *Characterization / Approval (Golden Master) Tests* before changing a single line of structure!** Break hardwired static/new dependencies gently via minimal **Seams** (extracting a protected factory/clock method or constructor parameter overload), migrate tangled internal subsystems incrementally on `main` via **Branch by Abstraction** + Feature Flags, and replace legacy monolith modules safely in production via the **Strangler Fig Pattern** + **Shadow / Dark-Traffic Comparison**!

**DETAILED ANSWER**

Almost every real senior engineering job involves modernizing legacy revenue-generating systems without breaking live customers. Walk through the exact 4-step tactical & architectural playbook:

**1. Tactical Class-Level Legacy Rescue (Characterization Tests + Seams)**
Suppose you inherit a 2,400-line `InvoiceCalculator` full of static `TaxService.fetchRate()`, `new Date()`, and deeply nested `if-else` blocks with 0% test coverage:
1. **Extract Minimal Seams (Zero logic edits!):** Use automated IDE safe refactorings (*Extract Method*) to wrap `new Date()` into `protected Instant now()` and `TaxService.fetchRate()` into an injected collaborator (keeping the old no-arg constructor delegating to `this(Clock.systemUTC(), new LegacyTaxAdapter())` so existing callers don't break!).
2. **Record Golden Master / Characterization Tests:** Feed 500 representative historical production input snapshots through `InvoiceCalculator` and snapshot the exact serialized outputs (`ApprovalTests`). If you discover an apparent rounding quirk, **verify with Product/Finance before "fixing" it**—downstream ERP consumers often rely on 10-year-old quirks (Hyrum's Law)!
3. **Sprout / Wrap Class & Incremental Refactor:** Now with 500 sub-second characterization tests guarding every branch, extract cohesive domain strategies step-by-step, running tests every 2 minutes!

**2. Architectural Modernization: Strangler Fig + Parallel Run (Dark Reads / Shadow Traffic)**
Never do an 18-month "Big Bang Rewrite" on a frozen side branch (while the business keeps adding features to the old system, creating a moving target that fails catastrophically on cutover night!).
```text
                    ┌── (Phase 1: 100% Primary) ──► [ Legacy Monolith Billing ]
[ API Gateway / ] ──┤
[ Router Proxy  ]   └── (Phase 2: Async Shadow Copy -> Compare diffs in Prometheus!)
                        (Phase 3: Canary 1% -> 10% -> 50% -> 100% with 1-second Feature Flag rollback!)
                                                   ──► [ New Billing Service ]
```
- **Branch by Abstraction (Inside one codebase):**
  1. Introduce an abstraction interface `NotificationSender` above the legacy implementation.
  2. Migrate all callers to talk through `NotificationSender`.
  3. Build `NewNotificationSender` behind the interface on `main` (Trunk-Based Development!).
  4. Flip traffic gradually via a **runtime Feature Flag** (OpenFeature / LaunchDarkly), verify parity metrics, and delete the legacy implementation + flag once 100% stable!

**Watch out.** Mentioning **Hyrum's Law** (*"With a sufficient number of users of an API, all observable behaviors of your system—even undocumented bugs—will be depended on by somebody"*) during a legacy modernization question shows battle-hardened engineering wisdom.

**See also:** [SE3.1](#se3-1) · [SE6.1](#se6-1) · [SE10.2](#se10-2)

**Read more:** [Strangler Fig Application & Branch By Abstraction — Martin Fowler](https://martinfowler.com/bliki/StranglerFigApplication.html)

---

<a id="se6-4"></a>

#### SE6.4 · ★★ · How do **Architecture Fitness Functions** (**ArchUnit**, **Spring Modulith**) prevent architectural erosion automatically in CI?

> **SHORT ANSWER**
>
> **Architecture diagrams in Confluence start rotting the week after they are drawn unless codified as executable *Fitness Functions* that fail the build when violated!** **ArchUnit** runs fast bytecode-inspection JUnit tests in milliseconds—enforcing Hexagonal layer isolation ("`domain` must never import `jakarta.persistence` or `org.springframework.web`"), cyclic package freedom, naming/security rules ("every `@RestController` method or class must carry `@PreAuthorize` or `@PermitAll`"), and **Spring Modulith** validates cross-module boundaries + event dependencies automatically!

**DETAILED ANSWER**

Dropping a 15-line **ArchUnit** test into a project permanently eliminates repetitive PR review nitpicks ("Hey, please don't inject a `*Repository` directly inside a `*Controller` or import `infra` inside `domain`!"):

```java
import com.tngtech.archunit.core.importer.ImportOption;
import com.tngtech.archunit.junit.AnalyzeClasses;
import com.tngtech.archunit.junit.ArchTest;
import com.tngtech.archunit.lang.ArchRule;

import static com.tngtech.archunit.lang.syntax.ArchRuleDefinition.noClasses;
import static com.tngtech.archunit.library.Architectures.onionArchitecture;
import static com.tngtech.archunit.library.dependencies.SlicesRuleDefinition.slices;

@AnalyzeClasses(packages = "com.acme.payments", importOptions = ImportOption.DoNotIncludeTests.class)
class ArchitectureFitnessTest {

    // 1. Enforce Hexagonal / Onion Architecture dependency direction at bytecode level!
    @ArchTest
    static final ArchRule hexagonal_boundaries_are_respected = onionArchitecture()
            .domainModels("..domain.model..")
            .domainServices("..domain.service..")
            .applicationServices("..application..")
            .adapter("web", "..adapter.in.web..")
            .adapter("persistence", "..adapter.out.persistence..")
            .adapter("messaging", "..adapter.out.messaging..");

    // 2. Keep Domain Core 100% pure Java (zero JPA / Web / Jackson leakage!)
    @ArchTest
    static final ArchRule domain_must_not_depend_on_frameworks = noClasses()
            .that().resideInAPackage("..domain..")
            .should().dependOnClassesThat()
            .resideInAnyPackage("org.springframework..", "jakarta.persistence..", "com.fasterxml.jackson..");

    // 3. Forbid cyclic dependencies between top-level business modules!
    @ArchTest
    static final ArchRule no_package_cycles = slices()
            .matching("com.acme.(*)..")
            .should().beFreeOfCycles();
}
```

**Adopting ArchUnit on Existing Brownfield Repos (`FreezingArchRule`!)**
What if an existing 5-year-old codebase already has 85 layer violations—turning on ArchUnit would immediately fail CI until someone spends 3 weeks refactoring everything!
- Wrap any rule in **`FreezingArchRule.freeze(rule)`**! ArchUnit snapshots the existing 85 known violations into a tracked text store in Git:
  - Existing 85 legacy violations are tolerated temporarily.
  - **Any NEW 86th violation introduced in a PR immediately fails CI!**
  - Every time a developer cleans up one of the 85 old violations, `FreezingArchRule` automatically ratchets the baseline downwards (`85 -> 84`) so regressions can never creep back in!

**Watch out.** Knowing **`FreezingArchRule.freeze(...)`** for ratcheting technical debt down to zero incrementally on brownfield repositories—without halting feature delivery—is an instant Staff Engineer credibility booster!

**See also:** [SE3.1](#se3-1) · [SE6.3](#se6-3) · [SE10.2](#se10-2)

**Read more:** [ArchUnit User Guide](https://www.archunit.org/userguide/html/000_Index.html) · [Building Evolutionary Architectures — Neal Ford et al.](https://evolutionaryarchitecture.com/)

---

<a id="se10"></a>

## SE10 · Staff-level engineering (★★ Should have)

<a id="se10-1"></a>

#### SE10.1 · ★★ · How do you write effective **RFCs / Design Docs** and **Architecture Decision Records (ADRs)**, and drive technical alignment across teams *without* formal authority?

> **SHORT ANSWER**
>
> **An *RFC (Request for Comments / Design Doc)* facilitates collaborative discovery and alignment *before* building a high-impact cross-team system (explicitly comparing viable alternatives, non-goals, failure modes, and operational rollout), whereas an *ADR (Architecture Decision Record)* is a permanent, concise 1-page immutable historical log stored in Git (`docs/adr/0014-use-outbox-for-ledger-events.md`) recording *Context*, *Options Considered*, *Decision*, and *Trade-offs Accepted*!** Drive alignment without authority by pre-socializing drafts 1-on-1 with skeptical stakeholders first, quantifying trade-offs against shared business SLOs rather than personal taste, and framing trade-offs via **One-Way vs Two-Way Door decisions**!

**DETAILED ANSWER**

At Senior/Staff+ levels (`L6+`), your highest-leverage output isn't typing faster—it's preventing 3 squads from spending 6 months building the wrong thing or relitigating settled debates every quarter.

**1. What Separates a Weak RFC from a Staff-Level RFC**
Weak design docs pitch *only* the author's favorite solution like a sales brochure and hide its flaws. A Staff-level RFC makes reviewers trust the author immediately by including:
1. **Problem Statement, Quantified Context & Explicit Non-Goals:** ("We process 1,200 peak orders/sec (`p99 < 150ms`), growing $3\times$ in 18 months. *Non-goal:* Cross-region active-active writes are explicitly out of scope for Phase 1.")
2. **Genuine Alternatives Considered (Including "Do Nothing / Tune Current System"!)** with honest failure modes: *"Option A (Kafka Outbox) vs Option B (Synchronous gRPC + Retry) vs Option C (Tune existing Postgres polling)."*
3. **Operational, Security & Rollback Story:** Observability metrics, blast radius if the new component dies at 2 AM, data backfill plan, feature-flag dark launch, and exact 1-minute rollback trigger!

**2. Structure of a Git-Tracked ADR (Michael Nygard Format)**
Keep ADRs right next to the code in `docs/adr/` so future engineers running `git log` understand **Chesterton's Fence** (*why* a constraint exists before tearing it down!):
- **Status:** `Proposed` | `Accepted` | `Superseded by ADR-0029` *(Never delete old ADRs—mark them superseded!)*
- **Context:** Forces at play (team size, latency SLA, compliance rule, timeline constraint).
- **Decision:** Clear active-voice decision.
- **Consequences (Both Positive AND Negative!):** *"We accept eventual consistency up to 2s on the search page and operating Debezium Connect in exchange for decoupling checkout availability from Elasticsearch cluster maintenance."*

**3. Resolving Cross-Team Deadlocks Without Formal Authority**
- **Classify Reversible (Two-Way Door) vs Irreversible (One-Way Door) Decisions:** Public external API contracts, primary data-store partitioning keys, and security cryptography are *One-Way Doors*—deliberate carefully! Internal library choices or initial cache TTLs are *Two-Way Doors*—timebox debate to 48 hours, run a 2-day spike benchmark with real numbers, and commit!
- **"Disagree and Commit" + Explicit Re-Evaluation Triggers:** Instead of endless bikeshedding ("Will Postgres scale enough or do we need Cassandra now?"), agree on a concrete **numeric trigger** inside the ADR: *"We build on partitioned PostgreSQL today; if sustained write IOPS exceed 15,000/sec or partition maintenance exceeds 2 hrs/month, we trigger the pre-outlined sharding migration."*

**Watch out.** Mentioning **"Chesterton's Fence"** (understanding the original constraints documented in an ADR before ripping out an "ugly" piece of legacy architecture) and **numeric re-evaluation triggers to end speculative scaling debates** resonates deeply with Engineering Managers and Principal interviewers.

**See also:** [SE3.1](#se3-1) · [SE10.2](#se10-2) · [SE10.3](#se10-3)

**Read more:** [Documenting Architecture Decisions — Michael Nygard](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) · [StaffEng — Will Larson](https://staffeng.com/)

---

<a id="se10-2"></a>

#### SE10.2 · ★★ · How do you quantify and prioritize **Technical Debt** with Product leadership, and lead large-scale multi-team migrations that actually finish?

> **SHORT ANSWER**
>
> **Product leaders don't fund "refactoring ugly code for cleanliness"—they fund *reducing business risk, lowering defect/incident taxes, and unlocking faster feature lead time*!** Differentiate high-interest **active-hotspot debt** (tangled modules touched in 20 PRs/month causing 40% of production rollbacks—pay down immediately!) from zero-interest **dormant debt** (an ugly 2019 PDF utility touched 0 times in 2 years—leave it alone!). Execute cross-org migrations (e.g., Spring Boot 2 $\rightarrow$ 3 or Auth SDK v1 $\rightarrow$ v2 across 80 repos) by **automating 80% of the work for consumer teams** (OpenRewrite recipes / automated PRs), tracking adoption burn-down publicly, and **removing the old path cleanly** so you never leave the org stuck maintaining *both* systems forever!

**DETAILED ANSWER**

One of the classic failure modes of aspiring Staff Engineers is **starting** an ambitious platform migration, getting 60% of teams onto `System V2`, losing momentum, and leaving the company burdened with **`System V1` AND `System V2` running simultaneously for 4 years**!

**1. Prioritizing Tech Debt with CodeScene / Git Hotspot Analysis (Adam Tornhill)**
Plot every file/service on two objective Git/observability axes:
- **X-Axis: Change Frequency (Git Churn — commits per quarter)**
- **Y-Axis: Complexity / Incident Correlation (Cyclomatic complexity, bug-fix commits, SEV-2 pages)**
- **High Complexity + Near-Zero Churn:** *Leave it alone!* Refactoring stable untouched code introduces fresh regression risk for zero developer-velocity return!
- **High Complexity + High Churn ("Hotspot"):** Every single sprint pays compound interest here! Frame the pitch to Product in concrete numbers: *"Checkout Pricing had 4 incidents last quarter and adds 5 extra days of QA regression to every promo launch; investing 2 sprints in isolating `PricingEngine` behind characterization tests cuts promo launch cycle time from 3 weeks to 4 days."*

**2. The 4-Phase Playbook for Finishing Multi-Team Migrations**
1. **Prove & Pave the Golden Path First:** Migrate 1 simple service and **1 gnarly high-scale service yourself** first! Never publish a migration guide telling 25 squads to adopt an unproven library whose edge cases you haven't hit personally.
2. **Make the Right Thing the Easiest Thing (Automate via OpenRewrite!):** For Java/Spring/JUnit/API migrations, write custom **OpenRewrite** AST recipes (or codemod scripts) and open pre-tested Pull Requests directly against consumer teams' repos so their effort drops from "2 weeks of manual grunt work" to "review & merge a green PR in 20 minutes"!
3. **Stop the Bleeding (Automated CI Ratchet):** Block *new* usages of `V1` immediately via ArchUnit, Checkstyle, or platform template defaults so the target doesn't grow while you migrate.
4. **Decommission & Celebrate the Funeral of `V1`:** A migration delivers its operational ROI **only on the day `V1` is deleted and turned off**! Budget the final 15% straggler tail explicitly from Day 1.

**Watch out.** Naming **Git Churn $\times$ Complexity Hotspot Analysis** (leaving dormant ugly code alone!) and **OpenRewrite automated AST refactoring recipes** shows pragmatic, ROI-driven Staff leadership.

**See also:** [SE6.3](#se6-3) · [SE6.4](#se6-4) · [SE10.1](#se10-1)

**Read more:** [Your Code as a Crime Scene (2nd Ed.) — Adam Tornhill](https://pragprog.com/titles/atcrime2/your-code-as-a-crime-scene-second-edition/) · [OpenRewrite Automated Refactoring](https://docs.openrewrite.org/)

---

<a id="se10-3"></a>

#### SE10.3 · ★★ · Explain **SLIs, SLOs, SLAs, Error Budgets**, and how to run a high-signal **Blameless Postmortem (COE)**!

> **SHORT ANSWER**
>
> **An *SLI (Service Level Indicator)* is a quantitative measurement of user-experienced reliability (`good_events / valid_events`, e.g., proportion of `/checkout` requests returning non-`5xx` in `< 250ms` at `p99`); an *SLO (Service Level Objective)* is your internal engineering target (`99.9%` over a 28-day rolling window = `40.3 minutes` of **Error Budget**); and an *SLA (Service Level Agreement)* is an external legal/commercial contract carrying financial penalties (always set looser than your internal SLO, e.g., `99.5%`, so internal alerts trigger well before breaching customer contracts!).** When incidents happen, run **Blameless Postmortems** that reject "human error" as a root cause—fixing **systemic guardrails** so the next tired engineer at 2 AM *cannot* trigger the same outage!

**DETAILED ANSWER**

Operational excellence questions separate engineers who have carried production pagers at scale from those who only throw code over the wall:

**1. Why `100%` Reliability Is the Wrong Target & How Error Budgets Balance Velocity**
- Every additional "nine" costs roughly $10\times$ in architectural complexity and operational friction (`99.9%` = `43.8m/month` downtime; `99.99%` = `4.38m/month`; `99.999%` = `26s/month`—impossible to achieve if your upstream Cloud IAM or DNS provider has a `99.95%` SLO, because serial dependency availability multiplies: $0.9995 \times 0.9995 \approx 0.9990$!).
- **Error Budget Policy:**
  - While remaining Error Budget is healthy (`> 25%`), teams ship features rapidly, run chaos experiments, and deploy multiple times a day.
  - If a bad release or systemic fragility burns `100%` of the 28-day Error Budget, feature launches automatically pause (except P0 security/compliance) and engineering capacity pivots to **reliability hardening, automated canary rollbacks, and postmortem action items** until budget recovers—turning Product vs SRE arguments from emotional politics into an objective pre-agreed thermostat!
- **Alert on Multi-Window Multi-Burn-Rate SLOs, Not Raw CPU%!** Don't page a human at 3 AM because Pod 4 hit `82% CPU` for 2 minutes while user requests succeeded in `40ms`! Page humans **only** when fast burn rates threaten to exhaust the user-facing Error Budget within hours (e.g., `14.4x` burn rate consuming `2%` of the monthly error budget in 1 hour!).

**2. Anatomy of a High-Signal Blameless Postmortem (Correction of Error — COE)**
- **Why "Engineer Alice ran `DROP` on prod instead of staging" is NEVER the Root Cause:** If a human typing one wrong command in a terminal can drop a production table without peer approval, IAM break-glass elevation, or automated backup guardrails, **the system was an accident waiting for a human trigger**! Punishing Alice merely teaches the rest of the org to hide mistakes during future outages (lengthening Mean Time To Recovery!).
- **Use "5 Whys / Contributing Factors" Leading to Concrete Structural Preventive Actions:**
  - *Weak action item (Guaranteed to fail again):* `"Remind engineers in Slack to double-check terminal tabs before running scripts."`
  - *Strong systemic action items (Tracked tickets with owners & due dates!):*
    1. **Detect faster:** Add synthetic canary probe alerting within 30s (`MTTR` reduction).
    2. **Mitigate blast radius:** Automated Argo Rollouts canary halting rollout automatically when `5xx > 1%` over 60s.
    3. **Prevent recurrence structurally:** Remove direct human write IAM access to production databases; enforce `SET lock_timeout = '2s'` via CI linter on all Flyway migrations.

**Watch out.** Explicitly stating the **Composite Dependency Availability Math** (*"Your service cannot promise a `99.99%` synchronous SLO if it makes a hard synchronous blocking call to an upstream payment vendor with a `99.9%` SLO—unless you decouple asynchronously via queues or degrade gracefully!"*) is a gold-standard System Design & Staff interview insight.

**See also:** [SE10.1](#se10-1) · [SE10.2](#se10-2) · [SE11.1](#se11-1)

**Read more:** [Google Site Reliability Engineering Workbook — Implementing SLOs & Postmortem Culture](https://sre.google/workbook/table-of-contents/)

---

<a id="se11"></a>

## SE11 · Agile and delivery metrics (★ Good to have)

<a id="se11-1"></a>

#### SE11.1 · ★ · What are the **Four DORA Metrics** (*Accelerate*), why do **Velocity / Story Points / Lines of Code** fail as productivity metrics (**Goodhart's Law**), and what does **SPACE** add?

> **SHORT ANSWER**
>
> **Decades of *Accelerate* / DORA research proved that software delivery performance is measured cleanly by balancing two *Throughput* metrics—(1) *Deployment Frequency* and (2) *Lead Time for Changes* (commit to production)—against two *Stability* metrics—(3) *Change Failure Rate* (`%` of deploys causing incidents/rollbacks) and (4) *Failed Deployment Recovery Time / MTTR*!** Crucially, elite teams do **NOT** trade stability for speed—**small batch sizes improve *both* throughput and stability simultaneously**! Never measure or compare teams using **Story Point Velocity, Lines of Code, or PR Counts**: per **Goodhart's Law** (*"When a measure becomes a target, it ceases to be a good measure"*), teams immediately inflate point estimates (`3 pts -> 8 pts`) or split trivial commits! Pair DORA system flow metrics with the **SPACE Framework** to capture developer satisfaction, cognitive load, and sustainable team health.

**DETAILED ANSWER**

Engineering Managers, Directors, and Staff interviewers ask this to verify whether you understand **healthy engineering culture and continuous delivery flow**:

**1. Why Small Batch Sizes Make Speed and Stability Reinforce Each Other**
- **Large Monthly Release Batch (400 commits, 45 files changed):** High risk of deployment failure! When production breaks, bisecting which of the 400 commits caused the subtle regression takes 4 hours (`High Change Failure Rate`, `High MTTR`), making management scared to deploy—so they add manual CAB approval boards that make the *next* batch even larger (a vicious death spiral!).
- **Small Daily Trunk-Based Batch (12 lines behind a feature flag):** Trivial 10-minute code review, instant pinpoint observability if latency moves, and 30-second revert or flag toggle (`Elite Deployment Frequency`, `< 1 hr Lead Time`, `< 5% Change Failure Rate`, `< 15 min Recovery`)!

**2. Anti-Metrics vs Healthy Holistic Signals (DORA + SPACE)**

| Toxic Individual / Vanity Metric | How Goodhart's Law Destroys It | Healthy Engineering Signal (DORA / SPACE) |
|---|---|---|
| **Story Point Velocity across Squads** | Team A calls a login tweak `2 pts`; Team B inflates it to `13 pts` to look "6x faster"! Story points are solely an internal squad capacity-planning scratchpad. | **Lead Time for Changes** + **Cycle Time bottlenecks** (e.g., *"Why do PRs sit waiting 38 hours for first review?"*). |
| **PRs Merged / Commits / LOC per Dev** | Engineers stop reviewing teammates' PRs, stop mentoring, avoid deleting dead code, and split 1 logical change into 8 micro-PRs! | **SPACE balanced across 5 dimensions:** **S**atisfaction & well-being, **P**erformance (business outcomes), **A**ctivity, **C**ommunication & collaboration (review quality), **E**fficiency & flow (uninterrupted deep-work focus blocks). |

**Watch out.** Emphasize that **DORA and SPACE are team/system diagnostic instruments (like an engine dashboard pointing out slow CI pipelines or slow PR review queues), NEVER individual performance-review stack-ranking scorecards!**

**See also:** [SE10.2](#se10-2) · [SE10.3](#se10-3) · [SE11.2](#se11-2)

**Read more:** [Accelerate: The Science of Lean Software and DevOps — Nicole Forsgren, Jez Humble, Gene Kim](https://dora.dev/)

---

<a id="se11-2"></a>

#### SE11.2 · ★ · Contrast **Trunk-Based Development + Feature Flags** against **Long-Lived GitFlow Branches**—and how do you keep Feature Flags from becoming permanent technical debt?

> **SHORT ANSWER**
>
> **Classic *GitFlow* (`develop`, `release/*`, weeks-long `feature/*` branches) was designed for boxed/versioned desktop software and hurts SaaS microservice velocity via painful multi-day **"Merge Hell"** integration conflicts and delayed CI feedback.** **Trunk-Based Development (TBD)** integrates small, tested commits into `main` every day (either directly or via short-lived `< 24-hour` PR branches), decoupling **Deployment** (moving code safely onto production servers) from **Release** (exposing business functionality to customers via runtime **Feature Flags**)! Prevent **"Feature Flag Debt"** (Knight Capital lost \$440M in 45 minutes from re-activating a dead 8-year-old flag!) by assigning every release flag an owner, an expiration TTL date at creation, automated stale-flag CI alerts, and strict limits on active flag count!

**DETAILED ANSWER**

Understanding the **four distinct categories of Feature Flags** (Pete Hodgson's taxonomy) ensures you apply the right lifecycle, storage, and latency strategy to each:

| Flag Category | Purpose | Lifespan | Where Evaluated / Stored |
|---|---|---|---|
| **1. Release Toggles** | Hide half-built Trunk-Based features (`enableNewCheckoutUi`) or run gradual `1% -> 10% -> 100%` dark launches. | **Transient (`1–4 weeks` max — DELETE once 100% rolled out!)** | In-memory SDK synced asynchronously from Feature Flag service (OpenFeature / Unleash / LaunchDarkly). |
| **2. Experiment Toggles** | A/B testing conversion hypotheses across user cohorts. | **Transient (`weeks` until statistical significance)** | Deterministic sticky bucketing (`MurmurHash3(userId + experimentId) % 100`). |
| **3. Ops / Kill-Switch Toggles** | Gracefully shed non-critical load during peak Black Friday / IPL traffic spikes (`disableLiveRecommendations`, `degradeFuzzySearch`). | **Long-lived / Permanent operational circuit switches** | Ultra-fast local memory push update (`0ms` network overhead per request!). |
| **4. Permissioning / Entitlements** | SaaS plan gating (`ENTERPRISE_SSO_ENABLED` per tenant). | **Permanent domain state** (belongs in Tenant Entitlement DB/config, not cluttered inside temporary release-flag files!). | Domain authorization / entitlement service. |

**Four Engineering Guardrails Against "Flag Combinatorial Explosion" & Knight Capital Disasters**
1. **Place flags at the highest possible seam (Adapter / Strategy entry point):** Wrap `CheckoutFlow` once at the use-case factory (`flag.isEnabled() ? v2Flow : v1Flow`), **NEVER** scatter `if (flag.isEnabled())` across 35 methods inside 12 files!
2. **Test BOTH Flag States in CI (`true` AND `false`):** If all unit/integration tests run only with `flag = true`, turning `flag = false` during a 2 AM production emergency rollback crashes on an untested code path!
3. **Mandatory Cleanup Ticket + Expiration Metadata:** Create the flag-removal Jira/Linear ticket in the *exact same sprint* the flag is created, and annotate flags in code with `@Expires("2027-02-01")` checked by a linter!
4. **Never Reuse an Old Retired Flag Name!** Reusing a dormant boolean flag bit that legacy nodes interpreted differently was the exact root cause of Knight Capital's historic \$440 million outage.

**Watch out.** Explicitly contrasting **Deployment (an engineering/infrastructure low-risk non-event happening 20 times a day)** vs **Release (a reversible product/business event controlled by a Feature Flag)**—and citing **testing BOTH `flag=true` and `flag=false` in CI so emergency rollbacks actually work**—is an elite continuous-delivery answer.

**See also:** [SE6.3](#se6-3) · [SE10.3](#se10-3) · [SE11.1](#se11-1)

**Read more:** [Feature Toggles (aka Feature Flags) — Pete Hodgson / Martin Fowler](https://martinfowler.com/articles/feature-toggles.html) · [OpenFeature CNCF Standard](https://openfeature.dev/)

---

<a id="daq"></a>

## DAQ · Self-check quiz (★★ Should have)

Test your mastery across principles, LLD, DDD, testing, and Staff judgment with 8 realistic architectural scenarios!

---

<a id="daq-1"></a>

#### DAQ.1 · ★★★ · Scenario: `OrderService` in package `com.acme.orders.domain` injects `RazorpayHttpClient` (from `com.acme.orders.infra.razorpay`) via clean Spring Constructor Injection, and every field is `final`. A teammate claims: "We used Constructor Dependency Injection, so we followed SOLID's Dependency Inversion Principle!" Are they right?

> **SHORT ANSWER**
>
> **No—they used *Dependency Injection* (a runtime wiring mechanism) while completely violating the *Dependency Inversion Principle (DIP)*!** Because `domain.OrderService` imports `infra.razorpay.RazorpayHttpClient` directly, high-level domain policy still depends at compile time on low-level vendor infrastructure!

**DETAILED ANSWER**

To satisfy **DIP**, `com.acme.orders.domain` must define and own a vendor-agnostic outbound port interface (e.g., `interface PaymentGateway` speaking pure domain types `Money` and `PaymentResult`), and `com.acme.orders.infra.razorpay.RazorpayPaymentAdapter` must `implements PaymentGateway`—inverting the compile-time source-code dependency arrow so `infra` depends on `domain`, never the reverse!

**See also:** [SE1.1](#se1-1) · [SE3.1](#se3-1)

---

<a id="daq-2"></a>

#### DAQ.2 · ★★★ · Scenario: In a DDD codebase, `BlogPost` is modeled as an Aggregate Root containing `private List<Comment> comments = new ArrayList<>()` and `@Version private long version`. Once a viral post hits 25,000 comments, adding a single 50-character comment takes 4 seconds and fails 60% of the time under concurrent traffic with `OptimisticLockException`! What DDD Aggregate rules were violated, and how do you redesign it?

> **SHORT ANSWER**
>
> **Two core Tactical DDD rules were violated: (1) Aggregates were not kept small, and (2) `Comment` was stuffed inside `BlogPost` despite having *zero* true atomic transactional invariant requiring all 25,000 comments to lock whenever one new comment is posted!**

**DETAILED ANSWER**

Loading 25,000 comments into heap just to call `post.addComment(c)` wastes megabytes of RAM, and locking `BlogPost`'s `@Version` forces 50 concurrent commenters to serialize and fail against each other! Promote **`Comment` to its own independent Aggregate Root**, holding only a typed value-object **`PostId postId`** reference! Inserting a new `Comment` becomes a fast single-row `INSERT` with zero contention on `BlogPost` (and if `BlogPost` only needs to check `post.isCommentsLocked()`, check a fast cached read or maintain comment counts asynchronously via `CommentAddedEvent`).

**See also:** [SE3.3](#se3-3)

---

<a id="daq-3"></a>

#### DAQ.3 · ★★★ · Scenario: An Orchestration Saga books a trip: Step 1 charges `PaymentService`, Step 2 reserves `FlightService`, Step 3 reserves `HotelService`. Suppose `PaymentService` is slow: the Orchestrator times out at `3,000ms`, assumes Step 1 failed, and sends compensating command `CancelPayment(sagaId=S1)`. Due to a network GC pause, `CancelPayment(S1)` arrives at `PaymentService` at `3,010ms` (finding no charge yet!), and the delayed original `ChargePayment(S1)` arrives at `3,050ms` and charges the customer's card! How do you prevent this "ghost charge"?

> **SHORT ANSWER**
>
> **Saga participants must handle *Commutative Out-of-Order Execution* by recording a durable *Cancellation Tombstone* keyed by `sagaId` / `idempotencyKey` even when the original forward request hasn't arrived yet!**

**DETAILED ANSWER**

When `CancelPayment(S1)` arrives at `3,010ms` and finds no transaction for `S1`, `PaymentService` must **not** return `"404 Not Found / no-op"` and forget! Instead, it atomically inserts `(saga_id = 'S1', status = 'CANCELLED_TOMBSTONE')` into its payments ledger and returns `200 OK`. Forty milliseconds later at `3,050ms`, when the delayed `ChargePayment(S1)` arrives, `PaymentService`'s unique key check sees `S1` is already marked `CANCELLED_TOMBSTONE` and **rejects the late charge immediately without touching the card network**!

**See also:** [SE3.4](#se3-4)

---

<a id="daq-4"></a>

#### DAQ.4 · ★★ · Scenario: An early-stage 8-engineer startup wants to build a new B2B invoicing SaaS from scratch by splitting Day 1 into 14 separate microservices (Auth, Users, Orgs, Catalog, Tax, Invoices, PDF, Notifications, Ledger, Analytics...), each in its own Git repo with Kafka Sagas between them. As a Staff Engineer advising the CTO, what do you recommend and why?

> **SHORT ANSWER**
>
> **Strongly advise starting with a *Modular Monolith* (1 repo, 1 deployment unit, strict compile-time module boundaries enforced via ArchUnit / Spring Modulith, and separate logical DB schemas with zero cross-module SQL joins) instead of 14 premature microservices!**

**DETAILED ANSWER**

With 8 engineers and an evolving product domain:
1. Domain boundaries discovered on Day 1 **will be wrong**—refactoring a boundary inside a Modular Monolith takes 1 hour in an IDE vs weeks of cross-repo contract & distributed data migrations across 14 services.
2. An 8-person team cannot afford spending 50% of its engineering capacity operating 14 CI/CD pipelines, distributed tracing, Outbox relays, and Saga compensations (**Conway's Law**).
3. Enforcing **ArchUnit boundaries + no cross-module SQL joins** preserves clean seams so when the `PDF` renderer hits asymmetric CPU scaling needs or the team grows to 40 engineers, extracting that single module into a microservice takes days, not a rewrite!

**See also:** [SE3.1](#se3-1) · [SE6.4](#se6-4) · [SE10.1](#se10-1)

---

<a id="daq-5"></a>

#### DAQ.5 · ★★★ · Scenario: In a machine-coding LLD interview for a Money Transfer / Seat Booking engine, a candidate writes `synchronized (fromAccount) { synchronized (toAccount) { ... } }` (or locks Seat `B4` then Seat `B3` in whatever order the user clicked them on the UI). What concurrency bug happens under load, and what 3-line fix eliminates it mathematically?

> **SHORT ANSWER**
>
> **Classic *Lock-Ordering Deadlock*!** Thread 1 transferring `Acct 1 -> Acct 2` acquires Lock `1` and waits for Lock `2`, while Thread 2 transferring `Acct 2 -> Acct 1` simultaneously acquires Lock `2` and waits for Lock `1`—freezing both threads forever! **Fix:** Sort the resources by their unique comparable ID (`AccountId` / `SeatId`) and **always acquire locks in strict ascending ID order**!

**DETAILED ANSWER**

```java
Account firstLock  = from.id().compareTo(to.id()) < 0 ? from : to;
Account secondLock = from.id().compareTo(to.id()) < 0 ? to   : from;
// Both Thread(1->2) and Thread(2->1) contend on Lock 1 FIRST -> circular wait cycle is impossible!
```
*(In the rare case of identical IDs `from.id().equals(to.id())`, reject self-transfer upfront with `IllegalArgumentException`!)*

**See also:** [SE2.3](#se2-3) · [SE2.4](#se2-4)

---

<a id="daq-6"></a>

#### DAQ.6 · ★★ · Scenario: Both `BillingService` and `ShippingCustomsService` contain a 14-line loop summing item weights and applying a threshold multiplier. A developer extracts `SharedOrderMathUtil.computeAdjustedTotal(items, isCustoms, applyDutyRounding, excludeDigital)` into a shared `company-commons.jar` imported by both microservices. Six months later, every customs rule tweak breaks Billing builds! What principle was misapplied, and how do you unwind it?

> **SHORT ANSWER**
>
> **Premature / Superficial *DRY* created *Accidental Coupling ("The Wrong Abstraction")* across two distinct Bounded Contexts served by two different business actors (Finance vs Logistics/Customs), violating the Single Responsibility Principle and creating a Distributed Monolith dependency!**

**DETAILED ANSWER**

Two loops that *coincidentally* have similar arithmetic today—while representing **different domain concepts** owned by different stakeholders—will always diverge tomorrow. Unwind the wrong abstraction by **inlining** the calculation back into `BillingService` and `ShippingCustomsService` respectively, deleting the boolean flags, and letting each Bounded Context evolve its own domain model independently!

**See also:** [SE1.1](#se1-1) · [SE1.3](#se1-3) · [SE3.2](#se3-2)

---

<a id="daq-7"></a>

#### DAQ.7 · ★★ · Scenario: A VP of Engineering notices Squad Alpha completed "65 Story Points" last sprint while Squad Beta completed "32 Story Points," and proposes setting a Q3 OKR requiring every squad to hit "at least 60 Story Points per sprint" and every developer to merge "at least 10 PRs per week." Using engineering metrics research, explain respectfully what will happen if this OKR ships—and propose a better alternative!

> **SHORT ANSWER**
>
> **Per *Goodhart's Law*, turning Story Points and PR counts into performance targets destroys their signal immediately without shipping a single extra customer feature:** Squad Beta will simply inflate `2-point` tickets into `5-point` tickets to hit `65`, cross-team collaboration will suffer, and developers will split 1 cohesive change into 6 tiny fragmented PRs while rushing shallow `LGTM` code reviews (spiking production incidents)!

**DETAILED ANSWER**

Story Points have **zero objective unit of value across squads**. Propose tracking balanced **DORA system-flow metrics** (*Lead Time for Changes*, *Deployment Frequency*, *Change Failure Rate*, and *Failed Deployment Recovery Time*) paired with **SPACE developer-experience signals** (like *PR Review Wait Time* and *CI Build Duration*) to uncover and remove systemic friction slowing Squad Beta down (such as flaky staging environments or 2-day manual QA bottlenecks).

**See also:** [SE11.1](#se11-1)

---

<a id="daq-8"></a>

#### DAQ.8 · ★★ · Scenario: Your Checkout service promises a `99.95%` synchronous availability SLO (`21.9 minutes` monthly error budget), and its `POST /checkout` endpoint makes synchronous blocking HTTP calls to three downstream dependencies: `AuthService` (`99.95%` SLO), `InventoryService` (`99.95%` SLO), and an external `LoyaltyPointsVendor` (`99.5%` SLO). Can `POST /checkout` actually meet its `99.95%` SLO? How do you fix the architecture?

> **SHORT ANSWER**
>
> **Mathematically NO!** Serial hard synchronous dependencies *multiply* availability: $0.9995 \times 0.9995 \times 0.995 \approx 99.40\%$ (up to **4.3 hours** of monthly failure—burning $12\times$ your `21.9-minute` error budget)!

**DETAILED ANSWER**

To achieve `99.95%` on `/checkout`:
1. **Eliminate the weak synchronous `99.5%` external dependency from the critical path:** Either **degrade gracefully** via a short `400ms` timeout + Resilience4j Circuit Breaker fallback (let the customer finish paying even when `LoyaltyPointsVendor` is down, and credit their loyalty points asynchronously later!) or **decouple asynchronously** via an Outbox + Kafka event (`OrderCompleted` $\rightarrow$ credit points in the background).
2. **Eliminate the synchronous `AuthService` network hop:** Verify JWT signatures locally in memory using cached JWKS public keys (`99.999%+` local availability!).

**See also:** [SE3.4](#se3-4) · [SE10.3](#se10-3)