# V01 · Java

**Language, collections, concurrency, JVM and modern Java**

Interview preparation programme · V01 · prepared 23 December 2026 · 9 topics · 135 questions

## How to use this volume

Every topic has four parts. **Notes** give the mental model and the facts a question assumes, and end in a cheat sheet. **Questions** each have a short answer to say aloud and a detailed answer with the reasoning. **Practice** has hands-on exercises. **Further reading** lists external sources.

Every topic and every question carries a rating that tells you how deep to prepare:

| Rating | Label | How deep to prepare |
|---|---|---|
| ★★★ | Must have | Asked in most senior interviews, or the base for everything else. Prepare in depth: understand the detailed answer, be able to code or draw it, and say the short answer aloud without notes. |
| ★★ | Should have | Asked often, or a likely follow-up. Know the short answer cold and the main trade-offs; skim the detailed answer. |
| ★ | Good to have | A differentiator or an occasional deep dive. Read once and remember the short answer; go deeper only if the job posting or your résumé points there. |

**Study paths.** Must have only: read the ★★★ questions (listed below). Standard: ★★★ and ★★. Everything: all questions in order. When time is short, drop the ★ items first.

**Short and detailed answers.** The short answer is the version to say first. It stands alone and is what you revise from. In the Word file it is a serif font in an amber box; in the Markdown file it is the only block quote labelled SHORT ANSWER. The detailed answer follows with the reasoning, trade-offs and examples. Callouts mark a worked **Example**, a **Watch out** (a trap or common mistake) and **Sample wording** (words to say aloud).

**Code.** Blocks marked *tested* were compiled and run before this document was built, so they work as printed. Fragments are not marked.

**Links.** External links were opened when the document was written. A site that blocks automated checks is marked in the build report; if one fails later, search for the page title.

<a id="contents"></a>

## Contents

| Topic | Title | Rating | Questions |
|---|---|---|---|
| [JV1](#jv1) | Language core and OOP traps | ★★★ Must have | 16 |
| [JV2](#jv2) | Collections and streams | ★★★ Must have | 15 |
| [JV3](#jv3) | Concurrency | ★★★ Must have | 21 |
| [JV4](#jv4) | JVM and performance | ★★★ Must have | 12 |
| [JV5](#jv5) | Java 17 to 25 | ★★★ Must have | 9 |
| [JV6](#jv6) | I/O, time, reflection and serialisation | ★★ Should have | 7 |
| [JV7](#jv7) | Build and test tooling | ★★ Should have | 5 |
| [JV8](#jv8) | Java coding katas | ★ Good to have | 30 |
| [JVQ](#jvq) | Self-check quiz | ★★ Should have | 20 |

## Questions by rating

#### ★★★ Must have: 60 questions

- [JV1.1](#jv1-1) What is the equals/hashCode contract, and what breaks if you override only one of them?
- [JV1.3](#jv1-3) How do you design an immutable class in Java, and why do you need defensive copies?
- [JV1.4](#jv1-4) Why is String immutable, what is the string pool, and what does new String("a") == "a" return?
- [JV1.7](#jv1-7) When do you choose an interface over an abstract class, and how does Java resolve the diamond problem with de…
- [JV1.9](#jv1-9) What is type erasure, and what are its practical consequences?
- [JV1.11](#jv1-11) Checked or unchecked exceptions? How do you design custom exceptions and translate them between layers?
- [JV2.1](#jv2-1) When would you use ArrayList and when LinkedList?
- [JV2.2](#jv2-2) How does HashMap resize, what are load factor and initial capacity, and how do you presize it?
- [JV2.3](#jv2-3) How does HashMap handle collisions?
- [JV2.4](#jv2-4) What breaks when a HashMap key is mutable?
- [JV2.7](#jv2-7) What are fail-fast and weakly consistent iterators, and why do you get ConcurrentModificationException?
- [JV2.8](#jv2-8) What is the difference between Comparable and Comparator, and what is the contract?
- [JV2.10](#jv2-10) How do streams work: lazy evaluation, intermediate and terminal operations, short-circuiting?
- [JV2.11](#jv2-11) Which collectors do you use most: groupingBy, partitioningBy, toMap, teeing?
- [JV2.12](#jv2-12) When do parallel streams hurt?
- [JV3.2](#jv3-2) What does the Java Memory Model guarantee for volatile, and what does it not guarantee?
- [JV3.3](#jv3-3) What does happens-before mean, which rules create it, and why do compilers and CPUs reorder code?
- [JV3.6](#jv3-6) When would you choose synchronized, ReentrantLock or StampedLock?
- [JV3.7](#jv3-7) How do atomic classes and CAS work, what is the ABA problem, and when is LongAdder better than AtomicLong?
- [JV3.8](#jv3-8) What is safe publication, and how does immutability help?
- [JV3.9](#jv3-9) What is a deadlock, how do you detect it, and how do you prevent it?
- [JV3.10](#jv3-10) How does ThreadPoolExecutor work, and how do you size a pool?
- [JV3.11](#jv3-11) How do Future and CompletableFuture differ, and how do you compose, handle errors and set timeouts?
- [JV3.14](#jv3-14) How do you build a producer-consumer pipeline with a BlockingQueue?
- [JV3.15](#jv3-15) How does ConcurrentHashMap stay thread-safe, and what can go wrong inside computeIfAbsent?
- [JV3.17](#jv3-17) How are virtual threads scheduled, what is pinning, and when should you not use them?
- [JV4.1](#jv4-1) What are the JVM memory areas and what lives where?
- [JV4.2](#jv4-2) How do G1 and ZGC differ, and how do you diagnose long pauses?
- [JV4.3](#jv4-3) How do you find a memory leak in production?
- [JV4.4](#jv4-4) How do container memory and CPU limits affect the JVM?
- [JV4.7](#jv4-7) How do you investigate a slow service or high CPU with JFR, thread dumps and profilers?
- [JV5.1](#jv5-1) What problems do records, sealed types and pattern matching solve? Show an exhaustive switch.
- [JV5.2](#jv5-2) How does pattern matching work for instanceof and switch?
- [JV5.3](#jv5-3) What changed in your daily code between Java 8 and Java 21 or 25?
- [JV5.4](#jv5-4) How do you choose a Java version for production, and what does LTS mean?
- [JV5.6](#jv5-6) What breaks when you migrate from Java 8 or 11 to 17, 21 or 25, and how do you do it safely?
- [JV6.1](#jv6-1) How do you handle money in Java, and what are the BigDecimal pitfalls?
- [JV6.2](#jv6-2) What is the difference between Instant, LocalDateTime, ZonedDateTime and OffsetDateTime, and what are the DST…
- [JV7.1](#jv7-1) How do Maven and Gradle resolve dependency versions, and how do you diagnose a conflict?
- [JV7.3](#jv7-3) JUnit 5 or TestNG: how do they differ?
- [JV7.4](#jv7-4) How do you use Mockito well: mock, spy, strict stubs, and when not to mock?
- [JV8.5](#jv8-5) LRU cache with LinkedHashMap: build a fixed-size cache whose get and put run in O(1) and that removes the lea…
- [JV8.7](#jv8-7) Multi-field Comparator with nulls and ties: sort people by last name, then first name, then age (oldest first…
- [JV8.15](#jv8-15) Expression evaluator with a sealed interface, records and a switch expression: model arithmetic as a closed t…
- [JV8.19](#jv8-19) CompletableFuture fan-out and fan-in with a timeout and a fallback: call three services in parallel and still…
- [JV8.20](#jv8-20) Retry with exponential backoff and jitter as a reusable wrapper: retry a flaky call, wait longer each time, a…
- [JV8.23](#jv8-23) A memoizer with ConcurrentHashMap that computes each value once: cache an expensive function safely under man…
- [JVQ.1](#jvq-1) What is the contract between equals and hashCode?
- [JVQ.3](#jvq-3) Is Java pass-by-value or pass-by-reference?
- [JVQ.6](#jvq-6) What are the default capacity and load factor of a HashMap, and when does it resize?
- [JVQ.7](#jvq-7) What happens if a HashMap key is mutated after insertion?
- [JVQ.8](#jvq-8) How do you remove items from a list while iterating?
- [JVQ.11](#jvq-11) What does volatile guarantee, and what does it not?
- [JVQ.12](#jvq-12) In which order does a ThreadPoolExecutor use its threads and queue?
- [JVQ.13](#jvq-13) What is the difference between thenApply and thenCompose?
- [JVQ.14](#jvq-14) How many virtual threads should you use, and how do you limit concurrency?
- [JVQ.15](#jvq-15) What are the four conditions of a deadlock, and what is the usual fix?
- [JVQ.16](#jvq-16) The heap after each full GC keeps growing. What does that mean and what do you do?
- [JVQ.18](#jvq-18) Which Java releases are LTS, and what are the final versus preview features?
- [JVQ.19](#jvq-19) How do you handle money in Java?

#### ★★ Should have: 59 questions

- [JV1.5](#jv1-5) Is Java pass-by-value or pass-by-reference? Show it with an object.
- [JV1.6](#jv1-6) In what order does Java initialise statics, fields, instance blocks and constructors, and why is calling an o…
- [JV1.8](#jv1-8) Why do people say "favour composition over inheritance", and what is the fragile base class problem?
- [JV1.10](#jv1-10) What do ? extends and ? super mean (PECS), and why is List\<String> not a List\<Object>?
- [JV1.12](#jv1-12) How does try-with-resources work, what are suppressed exceptions, and what traps does finally have?
- [JV1.13](#jv1-13) Why does Integer a = 127, b = 127 give a == b but 128 does not, and what else can go wrong with boxing?
- [JV1.16](#jv1-16) What is the difference between overloading and overriding, and how does Java choose among overloads?
- [JV2.5](#jv2-5) How do you build an LRU cache with LinkedHashMap?
- [JV2.6](#jv2-6) How do you choose between HashMap, LinkedHashMap and TreeMap?
- [JV2.9](#jv2-9) What is the difference between List.of, Collections.unmodifiableList and List.copyOf?
- [JV2.13](#jv2-13) How should you use Optional, and what should you avoid?
- [JV2.14](#jv2-14) Why use ArrayDeque instead of Stack or LinkedList, and how does PriorityQueue work?
- [JV3.1](#jv3-1) What are the Java thread states, and how do Thread, Runnable and Callable differ?
- [JV3.5](#jv3-5) How does synchronized work (monitor, reentrancy, what it locks), and why must wait() be called in a loop?
- [JV3.12](#jv3-12) Which executor does CompletableFuture use by default, and why does that matter?
- [JV3.13](#jv3-13) How do CountDownLatch, CyclicBarrier, Semaphore and Phaser differ?
- [JV3.16](#jv3-16) What is a ThreadLocal, how does it leak in thread pools, and what replaces it?
- [JV3.19](#jv3-19) How should you handle interrupts and cancel work properly?
- [JV3.20](#jv3-20) What are the ForkJoinPool and work stealing, and what does Amdahl's law say about parallel speed-up?
- [JV3.21](#jv3-21) How do you find and test a race condition?
- [JV4.5](#jv4-5) How does the JIT compiler work, and why does a benchmark need warm-up?
- [JV4.6](#jv4-6) How do class loaders work, and what is the difference between ClassNotFoundException and NoClassDefFoundError?
- [JV4.8](#jv4-8) What kinds of OutOfMemoryError exist and what do you do for each?
- [JV4.9](#jv4-9) What are strong, soft, weak and phantom references, and when do you use them?
- [JV4.10](#jv4-10) How do you reduce start-up time and footprint: CDS, AppCDS and native image?
- [JV4.11](#jv4-11) What do compact object headers and the other recent memory features change?
- [JV4.12](#jv4-12) Why are hand-written Java benchmarks wrong, and what is JMH?
- [JV5.5](#jv5-5) What do virtual threads, scoped values, stream gatherers and structured concurrency look like today (final or…
- [JV5.7](#jv5-7) What are text blocks, var and switch expressions, and what are the style rules?
- [JV5.8](#jv5-8) What do flexible constructor bodies and compact source files (Java 25) change?
- [JV6.3](#jv6-3) What is NIO.2 and how do Path and Files differ from java.io.File?
- [JV6.4](#jv6-4) What are the charset pitfalls when converting bytes and text?
- [JV6.5](#jv6-5) What are reflection, annotations and dynamic proxies used for, and what do they cost?
- [JV6.6](#jv6-6) Why is Java deserialisation dangerous, and what do you use instead?
- [JV7.2](#jv7-2) What are the main differences between Maven and Gradle, and when would you choose each?
- [JV7.5](#jv7-5) What do quality gates and coverage tell you, and what do they not?
- [JV8.1](#jv8-1) Top 10 most frequent words with streams: count the words of a text and return the ten most frequent ones, ign…
- [JV8.2](#jv8-2) Group employees by department with the average salary and the top earner: for each department compute the ave…
- [JV8.6](#jv8-6) Immutable value class with equals, hashCode and toString, then the record version: write a class whose instan…
- [JV8.8](#jv8-8) Parse and aggregate CSV lines without a library (handle quoted commas simply): sum an amount column per categ…
- [JV8.11](#jv8-11) Split a bill without losing cents (BigDecimal): divide an amount among n people so that the shares add up exa…
- [JV8.12](#jv8-12) Generic max with bounded types: write one method that returns the largest element of any collection of compar…
- [JV8.14](#jv8-14) Builder with validation producing an immutable object: build an Order that cannot be changed and cannot exist…
- [JV8.16](#jv8-16) Thread-safe counter three ways: make a counter correct under eight threads with synchronized, AtomicLong and…
- [JV8.17](#jv8-17) Two-stage pipeline with BlockingQueue and a stop signal: parse strings in one thread and square the numbers i…
- [JV8.18](#jv8-18) Parallel sum with a ForkJoin RecursiveTask and with a parallel stream: add up two million numbers and compare…
- [JV8.21](#jv8-21) Money transfer without deadlock: move money between two accounts from two threads in opposite directions usin…
- [JV8.22](#jv8-22) Ten thousand blocking tasks on virtual threads and on a fixed pool: run the same work both ways and check the…
- [JV8.24](#jv8-24) A thread-safe event bus with listener failure isolation: publish events to listeners and let one broken liste…
- [JV8.26](#jv8-26) A delayed-task scheduler with DelayQueue: run tasks in the order of their due time, not of insertion
- [JV8.27](#jv8-27) Read a large file lazily with Files.lines and try-with-resources: count the error lines of a 100,000-line log…
- [JV8.30](#jv8-30) A tiny dependency-injection container with reflection and an annotation: create objects through constructor i…
- [JVQ.2](#jvq-2) Why is String immutable, and what is the string pool?
- [JVQ.4](#jvq-4) Why can Integer a == Integer b be true for 100 and false for 1000?
- [JVQ.5](#jvq-5) What is the difference between checked and unchecked exceptions?
- [JVQ.9](#jvq-9) Why is comparing with a - b in a comparator wrong?
- [JVQ.10](#jvq-10) What happens when Collectors.toMap meets a duplicate key?
- [JVQ.17](#jvq-17) What is the difference between ClassNotFoundException and NoClassDefFoundError?
- [JVQ.20](#jvq-20) How does Maven choose a version when two dependencies need different ones, and how do you find out?

#### ★ Good to have: 16 questions

- [JV1.2](#jv1-2) Should equals use getClass() or instanceof, and how do records change this?
- [JV1.14](#jv1-14) What do inner, nested and anonymous classes capture, why must captured variables be effectively final, and ho…
- [JV1.15](#jv1-15) Why is an enum the best way to write a singleton, and what else are enums good for?
- [JV2.15](#jv2-15) What are sequenced collections (Java 21)?
- [JV3.4](#jv3-4) What is false sharing, and how do you avoid it?
- [JV3.18](#jv3-18) What are structured concurrency and scoped values, and what is their status?
- [JV5.9](#jv5-9) What do Java 26 and 27 add that matters to a backend engineer?
- [JV6.7](#jv6-7) What are ServiceLoader and the Java module system (JPMS) used for?
- [JV8.3](#jv8-3) Flatten nested lists, distinct, sorted, limited (flatMap): from a list of lists of integers return the k smal…
- [JV8.4](#jv8-4) Partition numbers into primes and non-primes with summary statistics: split the numbers 1 to N into primes an…
- [JV8.9](#jv8-9) Business days between two dates with java.time: count the Monday-to-Friday days in a date range, optionally s…
- [JV8.10](#jv8-10) Convert a meeting time across time zones including a DST edge: show a meeting scheduled in Amsterdam in other…
- [JV8.13](#jv8-13) A custom Iterable and Iterator used in a for-each: make a Range class you can loop over, with a step
- [JV8.25](#jv8-25) A simple object pool with Semaphore: lend at most N reusable objects to many threads
- [JV8.28](#jv8-28) Text wrap and justify with StringBuilder: break text into lines of a given width and spread the spaces
- [JV8.29](#jv8-29) Base64 and hex encoding with a round trip: encode bytes as text, decode them back, and know the URL-safe vari…

---

<a id="jv1"></a>

## JV1 · Language core and OOP traps

[↑ Contents](#contents)

**★★★ Must have.** **How deep to prepare.** Asked in almost every Java interview, often as trap questions. Know the short answers cold and be able to code the equals, initialisation-order, generics and exception examples from memory.

<a id="jv1-notes"></a>

### Notes

Core Java questions test whether you know who decides what. The compiler decides overloads, generics and constant folding. The JVM decides overriding and class initialisation at run time. You decide equality, copying and closing. Nearly every trap in this topic is a wrong guess about one of these three.

#### Identity, equality and immutability

- `==` compares references for objects and values for primitives. `equals` compares logical value only if the class overrides it; the default is identity.
- `hashCode` must agree with `equals`: equal objects, equal hash codes. A hash table uses the hash code to pick a bucket and `equals` to match a key inside it.
- `final` freezes a variable, not the object behind it. Real immutability needs private final fields, no mutators and defensive copies of mutable inputs and outputs.
- `String` is immutable and pooled. Literals and constant expressions are interned. `new String("a")` is not.
- Pass-by-value: a method gets a copy of the argument. For an object, the copy is a reference.

#### Who decides: compiler or JVM

| Question | Decided by | Based on |
|---|---|---|
| Which overload is called | compiler, at compile time | the declared (static) argument types |
| Which override runs | JVM, at run time | the actual class of the receiver |
| Is a generic call type-safe | compiler, then erased | the declared type arguments |
| Which field is read | compiler | the declared type (fields are hidden, not overridden) |
| Is `"a" + "b"` one pooled string | compiler | a constant expression, folded and interned |

#### Construction and inheritance

- Class initialisation happens once, superclass first. Each `new` then runs: default values, `super(...)`, this class's field initialisers and instance blocks in source order, then the constructor body.
- Java does not change method dispatch during construction, so an override called from a superclass constructor sees default values (`null`, `0`). Since Java 25 a constructor may run code before `super(...)`, but that code must not use `this`, apart from assigning fields that have no initialiser.
- An interface gives a type without state. If two inherited defaults clash, a class method wins, then the more specific interface. Otherwise you override and choose with `A.super.m()`.
- Inheritance couples a subclass to the parent's implementation. Prefer composition and forwarding unless the parent is designed and documented for extension.

#### Generics

Generics are a compile-time check. The compiler replaces type parameters with their bounds, inserts casts and generates bridge methods. Generics are invariant and erased. Arrays are covariant and reified. Use `? extends T` to read and `? super T` to write (PECS).

#### Exceptions

- Checked exceptions (`Exception` but not `RuntimeException`) must be caught or declared. Unchecked ones (`RuntimeException`, `Error`) need not be.
- try-with-resources closes resources in reverse order and records failures from `close()` as suppressed exceptions on the primary one.
- `finally` runs on normal and exceptional exits, but not if the JVM stops. A `return` or `throw` inside it replaces the original outcome.

**Example.** A superclass constructor calls `init()`. The subclass overrides `init()` and reads a field that it initialises in its own declaration. The field is still `null` when the override runs.

```java
class Base { Base() { init(); } void init() { } }
class Sub extends Base {
    private String name = "sub";
    @Override void init() { System.out.println(name); }   // prints null
}
```

**Watch out.** `assertEquals` passes for a class that overrides only `equals`. Only a hash-based collection shows the missing `hashCode`, so put the object in a `HashSet` in the test.

**Cheat sheet**

- Equal objects must have equal hash codes. Unequal objects may collide. Override both methods or neither.
- `final` is shallow. Copy mutable inputs and outputs, or use `List.copyOf`.
- `new String("a") == "a"` is false. Literals and constant expressions are interned; compare with `equals`.
- Java is pass-by-value. For objects the value is a reference, so you can mutate the object but not rebind the caller's variable.
- Initialisation order: statics once, then `super(...)`, field initialisers and instance blocks, then the constructor body.
- Never call an overridable method from a constructor. Java 25 allows assigning fields before `super(...)`.
- Interface defaults: the class wins, then the most specific interface, otherwise override and call `A.super.m()`.
- Erasure means no `new T()`, no `new T[n]`, no `instanceof List<String>`, no `List<int>`.
- PECS: producer extends, consumer super. Generics are invariant, arrays are covariant.
- Use checked exceptions only for recoverable conditions. Translate at layer boundaries and keep the cause.
- try-with-resources closes in reverse order. A failing `close()` becomes a suppressed exception.
- Never `return` or `throw` from `finally`.
- The Integer cache covers -128 to 127. Compare boxed values with `equals`. Unboxing `null` throws.
- Overloads are chosen at compile time (strict, then boxing, then varargs). Overrides are chosen at run time.
- A single-constant enum is the safest singleton. Use `EnumMap` and `EnumSet` for enum keys.

<a id="jv1-questions"></a>

### Questions

- [JV1.1](#jv1-1) ★★★ What is the equals/hashCode contract, and what breaks if you override only one of them?
- [JV1.2](#jv1-2) ★ Should equals use getClass() or instanceof, and how do records change this?
- [JV1.3](#jv1-3) ★★★ How do you design an immutable class in Java, and why do you need defensive copies?
- [JV1.4](#jv1-4) ★★★ Why is String immutable, what is the string pool, and what does new String("a") == "a" return?
- [JV1.5](#jv1-5) ★★ Is Java pass-by-value or pass-by-reference? Show it with an object.
- [JV1.6](#jv1-6) ★★ In what order does Java initialise statics, fields, instance blocks and constructors, and why is calling an o…
- [JV1.7](#jv1-7) ★★★ When do you choose an interface over an abstract class, and how does Java resolve the diamond problem with de…
- [JV1.8](#jv1-8) ★★ Why do people say "favour composition over inheritance", and what is the fragile base class problem?
- [JV1.9](#jv1-9) ★★★ What is type erasure, and what are its practical consequences?
- [JV1.10](#jv1-10) ★★ What do ? extends and ? super mean (PECS), and why is List\<String> not a List\<Object>?
- [JV1.11](#jv1-11) ★★★ Checked or unchecked exceptions? How do you design custom exceptions and translate them between layers?
- [JV1.12](#jv1-12) ★★ How does try-with-resources work, what are suppressed exceptions, and what traps does finally have?
- [JV1.13](#jv1-13) ★★ Why does Integer a = 127, b = 127 give a == b but 128 does not, and what else can go wrong with boxing?
- [JV1.14](#jv1-14) ★ What do inner, nested and anonymous classes capture, why must captured variables be effectively final, and ho…
- [JV1.15](#jv1-15) ★ Why is an enum the best way to write a singleton, and what else are enums good for?
- [JV1.16](#jv1-16) ★★ What is the difference between overloading and overriding, and how does Java choose among overloads?

---

<a id="jv1-1"></a>

#### JV1.1 · ★★★ · What is the equals/hashCode contract, and what breaks if you override only one of them?

> **SHORT ANSWER**
>
> **Equal objects must have equal hash codes, so override both or neither.** `equals` must be reflexive, symmetric, transitive, consistent, and `false` for `null`. If you override only `equals`, equal objects usually get different hash codes, so `HashSet.contains` and `HashMap.get` miss them. If you override only `hashCode`, the bucket is found but `equals` still says "different". Build both from the same fields.

**DETAILED ANSWER**

The `Object` Javadoc sets the rules. `equals` is an equivalence relation on non-null references. It is reflexive (`x.equals(x)`), symmetric (`x.equals(y)` exactly when `y.equals(x)`), transitive, and consistent: the answer does not change while the compared state does not change. `x.equals(null)` is `false`. For `hashCode`: it returns the same value on repeated calls in one run while the compared state is unchanged, and equal objects must return equal values. Unequal objects may share a hash code (a collision), but fewer collisions make hash tables faster. The value does not have to be the same in the next JVM run.

**Why one method alone is a bug**

A hash table works in two steps. The hash code picks a bucket, then `equals` compares keys inside that bucket.

- Only `equals` overridden: `Object.hashCode` is based on identity, so two equal objects have different hash codes and land in different buckets. `contains` never reaches `equals`, and a `HashSet` can hold both "equal" objects.
- Only `hashCode` overridden: the lookup reaches the right bucket, but `equals` is still identity. The key is not found unless it is the same instance.

**How to write them**

- Use the same fields in both. `hashCode` may use fewer fields than `equals`, never more.
- `Objects.equals` handles `null` fields. `Objects.hash(a, b)` builds a hash, but it allocates a varargs array and boxes primitives, so avoid it in hot paths.
- Compare `double` and `float` fields with `Double.compare` and `Float.compare`, so `NaN` and `-0.0` behave. Use `Arrays.equals` and `Arrays.hashCode` for array fields.
- A constant `hashCode` is legal but turns the table into a list. Never do it.
- If a field that feeds `hashCode` changes after the object became a map key, the entry is lost. The collections topic covers that failure in detail.
- For plain data carriers, prefer a record or generated code.

**Example.** `EqualsOnly` below behaves like a value in `assertEquals`, but a `HashSet` treats two equal instances as different objects. `Both` fixes it.

```java
import java.util.HashSet;
import java.util.Objects;
import java.util.Set;

public class Main {
    static final class EqualsOnly {
        final int x, y;
        EqualsOnly(int x, int y) { this.x = x; this.y = y; }
        @Override public boolean equals(Object o) {
            return o instanceof EqualsOnly p && p.x == x && p.y == y;
        }
    }
    static final class Both {
        final int x, y;
        Both(int x, int y) { this.x = x; this.y = y; }
        @Override public boolean equals(Object o) {
            return o instanceof Both p && p.x == x && p.y == y;
        }
        @Override public int hashCode() { return Objects.hash(x, y); }
    }
    public static void main(String[] args) {
        assert new EqualsOnly(1, 2).equals(new EqualsOnly(1, 2));
        Set<EqualsOnly> broken = new HashSet<>();
        broken.add(new EqualsOnly(1, 2));
        assert !broken.contains(new EqualsOnly(1, 2));   // identity hash codes differ
        broken.add(new EqualsOnly(1, 2));
        assert broken.size() == 2;                       // "duplicates" in a Set

        Set<Both> good = new HashSet<>();
        good.add(new Both(1, 2));
        assert good.contains(new Both(1, 2));
        good.add(new Both(1, 2));
        assert good.size() == 1;
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- Can two different objects have the same hash code? Yes. Collisions are normal and allowed. Only equal objects must have equal hash codes.
- Is `Objects.hash` fine everywhere? It is fine in most code. In a hot path, combine the field hashes by hand (`31 * h + field.hashCode()`) to avoid the array and boxing.
- What if `equals` compares a field that `hashCode` ignores? That is legal, because equal objects still have equal hash codes. The opposite is a bug.

**Watch out.** A test with `assertEquals` passes without `hashCode`. Add a test that puts the object into a `HashSet` and looks it up.

**Sample wording.** "Equal objects must produce equal hash codes. Hash tables find the bucket with the hash code, then confirm with equals, so overriding only one breaks lookups."

**See also:** [JV1.2](#jv1-2) · [JV1.3](#jv1-3)

**Read more:** [Object (Java SE 25 API)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Object.html)

---

<a id="jv1-2"></a>

#### JV1.2 · ★ · Should equals use getClass() or instanceof, and how do records change this?

> **SHORT ANSWER**
>
> **It is a design choice: `instanceof` lets a subclass equal its parent, `getClass()` does not.** With `instanceof`, a subclass that adds state cannot keep `equals` both symmetric and transitive. With `getClass()` the contract holds, but substitution breaks: a proxy or an anonymous subclass never equals the real object. Avoid the problem with final classes, composition, or records, whose `equals` is generated from all components.

**DETAILED ANSWER**

Here are the two common shapes of the type check.

```java
// instanceof: any subtype of Point can be equal
return o instanceof Point p && x == p.x && y == p.y;
// getClass: only the exact same class can be equal
return o != null && getClass() == o.getClass() && x == ((Point) o).x && y == ((Point) o).y;
```

**The problem with state in subclasses.** A `ColorPoint` adds a `color` to `Point`. If `ColorPoint.equals` insists on another `ColorPoint`, then `point.equals(colorPoint)` is `true` but `colorPoint.equals(point)` is `false`. That breaks symmetry. If `ColorPoint.equals` ignores the colour when it meets a plain `Point`, symmetry returns but transitivity breaks: a red point equals the plain point, the plain point equals a blue point, but red does not equal blue. You cannot extend a concrete class with a new value field and keep the equals contract. This is Joshua Bloch's well-known result in Effective Java, Item 10.

**What to choose**

- Use `instanceof` with a final class (or a final `equals`) when equality is defined by the supertype. `List` works this way: an `ArrayList` can equal a `LinkedList` with the same elements, because `List.equals` is specified for every `List`.
- Use `getClass()` when subclasses may add state and the exact type is part of the identity. The price is broken substitution. A subclass that a framework creates at run time (a lazy-loading proxy from an ORM, a CGLIB proxy, a mock, or an anonymous subclass from double-brace initialisation) is never equal to the base type. This is a real source of bugs with JPA entities.
- Best of all, make the class `final`, or use composition: a `ColorPoint` that has a `Point`.

**Records.** A record is implicitly final, so the question goes away. Its generated `equals` returns `true` when the other object is an instance of the same record class and every component is equal. References are compared with `Objects.equals`, primitives with the wrapper's `compare` method. `hashCode` is consistent with that, but the exact formula is unspecified. Two catches: equality is shallow, so an array component compares by identity, and a mutable component makes the record mutable in practice. You may override `equals` in a record, but you must then keep the contract yourself.

```java
import java.util.Arrays;

public class Main {
    static class Point {
        final int x, y;
        Point(int x, int y) { this.x = x; this.y = y; }
        @Override public boolean equals(Object o) {
            return o instanceof Point p && p.x == x && p.y == y;
        }
        @Override public int hashCode() { return 31 * x + y; }
    }
    static class ColorPoint extends Point {
        final String color;
        ColorPoint(int x, int y, String color) { super(x, y); this.color = color; }
        @Override public boolean equals(Object o) {
            return o instanceof ColorPoint c && super.equals(o) && c.color.equals(color);
        }
        @Override public int hashCode() { return 31 * super.hashCode() + color.hashCode(); }
    }
    record Pair(int a, String b) { }
    record Tagged(int[] values) { }

    public static void main(String[] args) {
        Point plain = new Point(1, 2);
        ColorPoint red = new ColorPoint(1, 2, "red");
        assert plain.equals(red);              // Point looks only at x and y
        assert !red.equals(plain);             // ColorPoint demands a ColorPoint: not symmetric
        assert new Pair(1, "x").equals(new Pair(1, "x"));
        assert new Pair(1, "x").hashCode() == new Pair(1, "x").hashCode();
        int[] data = {1, 2};
        assert new Tagged(data).equals(new Tagged(data));           // same array instance
        assert !new Tagged(data).equals(new Tagged(data.clone()));  // arrays compare by identity
        assert Arrays.equals(data, data.clone());
    }
}
```
*tested: compiled and run*

**Watch out.** In an interview, name the trade-off and say which one you pick and why. "I use `instanceof` on final classes and records, and I avoid inheriting value state."

**See also:** [JV1.1](#jv1-1) · [JV1.8](#jv1-8)

**Read more:** [Record (Java SE 25 API)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Record.html)

---

<a id="jv1-3"></a>

#### JV1.3 · ★★★ · How do you design an immutable class in Java, and why do you need defensive copies?

> **SHORT ANSWER**
>
> **Make the class `final`, the fields `private final`, add no setters, and copy every mutable object that enters or leaves the class.** `final` only freezes the reference, not the object it points to, so a stored `List` or `Date` can still change from outside. Copy in the constructor, and return an immutable copy or view from getters. Immutable objects are thread-safe and safe as map keys. The price is extra allocation.

**DETAILED ANSWER**

An object is immutable when its state cannot change after construction. Oracle's tutorial gives a short recipe.

1. Make the class `final`, or give it a private constructor and static factories, so nobody can override methods and add mutation.
2. Make all fields `private` and `final`.
3. Provide no setters or other mutators.
4. Copy mutable objects that arrive through the constructor, and copy or wrap mutable objects that leave through getters.
5. Do not let `this` escape from the constructor.

**Why `final` is not enough.** A `final` field cannot be assigned again, but the object it refers to can still change (JLS 4.12.4). A class with `private final List<String> tags` is mutable if that list is shared. Arrays and `java.util.Date` are mutable too. Use `clone()` for arrays, and prefer `Instant` or `LocalDate` to `Date`.

**Defensive copies.** Copy at both boundaries.

- In the constructor, so the caller does not keep a handle: `this.tags = List.copyOf(tags)`. `List.copyOf` (Java 10) returns an unmodifiable list and rejects `null` elements.
- In getters, return an immutable collection or a copy. `Collections.unmodifiableList(list)` only wraps the list. It is a read-only view, so later changes to the underlying list show through. Combine a view with a copy.
- Validate the copy, not the original. Otherwise another thread can change the original between your check and your copy.

**Records.** A record is shallowly immutable: its fields cannot be assigned again, but a `List` component is still shared. Copy in a compact constructor.

```java
record Order(String id, List<String> lines) {
    Order { lines = List.copyOf(lines); }
}
```

**Why bother.** Immutable objects need no locks to share between threads, as long as all fields are final and `this` does not escape. They are safe as `HashMap` keys, easy to cache and reuse, and a failed update cannot leave them half changed. The price is one new object per change. Use a builder or "wither" methods (`withName(...)`) for large objects. The tutorial notes that the cost of creating objects is often overestimated.

```java
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class Main {
    static final class Leaky {
        private final List<String> tags;
        Leaky(List<String> tags) { this.tags = tags; }      // keeps the caller's list
        List<String> tags() { return tags; }                // hands out its own list
    }
    static final class Safe {
        private final List<String> tags;
        Safe(List<String> tags) { this.tags = List.copyOf(tags); }   // immutable copy
        List<String> tags() { return tags; }
    }
    public static void main(String[] args) {
        List<String> input = new ArrayList<>(List.of("a", "b"));
        Leaky leaky = new Leaky(input);
        Safe safe = new Safe(input);
        input.add("c");                              // the caller changes its own list
        assert leaky.tags().size() == 3;             // the "immutable" object changed
        assert safe.tags().size() == 2;
        leaky.tags().clear();                        // and any caller can empty it
        assert leaky.tags().isEmpty();
        try {
            safe.tags().add("x");
            assert false : "unreachable";
        } catch (UnsupportedOperationException expected) {
            System.out.println("the copy rejects changes");
        }
        List<String> view = Collections.unmodifiableList(input);
        input.add("d");
        assert view.contains("d");                   // a view shows later changes
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- Is `String` immutable in every sense? Its characters and length never change. The JDK caches the hash code inside the object, which callers cannot observe.
- How do you "change" an immutable object? Create a modified copy with a constructor, a builder, or a `withX` method.
- Does a class with only final fields count as immutable? Not if a field refers to a mutable object that is shared.

**Watch out.** A getter that returns the internal list or array undoes everything. Look for `return items;` in code review.

**See also:** [JV1.4](#jv1-4) · [JV1.5](#jv1-5)

**Read more:** [A Strategy for Defining Immutable Objects](https://docs.oracle.com/javase/tutorial/essential/concurrency/imstrat.html) · [List (Java SE 25 API)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/List.html)

---

<a id="jv1-4"></a>

#### JV1.4 · ★★★ · Why is String immutable, what is the string pool, and what does new String("a") == "a" return?

> **SHORT ANSWER**
>
> **`String` is immutable, so it can be pooled, cached, shared between threads and used as a map key. `new String("a") == "a"` is `false`.** Literals and compile-time constants are interned in the string pool, so equal literals are one object. `new String("a")` always creates a separate object, so `==` compares two references. Compare strings with `equals`. Use `StringBuilder` when you build text in a loop.

**DETAILED ANSWER**

**Why immutable.** A string used as a class name, file path, URL or SQL text cannot change after a security check. Strings are safe to share between threads without locks. The hash code can be cached inside the object, which makes strings fast map keys. And the JVM can share one instance among equal literals.

**The pool.** The JLS says that string literals, and strings that are values of constant expressions, are interned: there is one shared instance per distinct value.

- `"hello" == "hello"` is `true`.
- `"hel" + "lo" == "hello"` is `true`, because javac folds a constant expression. The same holds when the parts are `final` variables with constant initialisers.
- `new String("hello") == "hello"` is `false`, because `new` always creates a fresh object.
- `half + "lo"`, where `half` is an ordinary variable, creates a new object at run time.
- `s.intern()` returns the pooled instance. `s.intern() == t.intern()` exactly when `s.equals(t)`.

So `==` on strings is almost always a bug. Use `equals`, or `Objects.equals` if `null` is possible.

**Is intern() useful?** Rarely. It can save memory if you hold millions of equal, long-lived strings, but the pool is a hash table with its own cost. G1 can also deduplicate strings by itself (`-XX:+UseStringDeduplication`, JEP 192). Measure before you intern.

**Building strings**

- A single expression such as `a + b + c` is fine. Since Java 9, javac compiles it to an `invokedynamic` call (JEP 280), so the JVM can choose an efficient strategy.
- In a loop, `s += x` creates a new string and copies all earlier characters on each pass, which is O(n squared). Use one `StringBuilder`. It is fast and not thread-safe. `StringBuffer` is the old synchronised version and is rarely needed.
- For collections, use `String.join` or `Collectors.joining`.
- Since Java 9, strings that contain only Latin-1 characters use one byte per character internally (compact strings, JEP 254). Your code does not change.

```java
public class Main {
    public static void main(String[] args) {
        String a = "hello";
        String b = "hello";
        String c = new String("hello");
        assert a == b;                       // the same pooled literal
        assert a != c;                       // a new object on the heap
        assert a.equals(c);
        assert a == c.intern();              // intern returns the pooled instance
        String half = "hel";
        assert a != half + "lo";             // computed at run time: a new object
        final String constHalf = "hel";
        assert a == constHalf + "lo";        // constant expression: folded by javac
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < 3; i++) sb.append(i).append(',');
        assert sb.toString().equals("0,1,2,");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- What does `intern()` do, and when would you use it? It returns the canonical pooled instance. Use it rarely, only after measuring a real memory problem.
- Is `s1 + s2` always a new object? Yes, unless both sides are constant expressions, which javac folds into one pooled string.
- Why `char[]` for passwords? You can overwrite a `char[]` after use. A `String` cannot be wiped and stays in memory until it is collected.

**Sample wording.** "Strings are immutable, so literals can be pooled and shared. `new String` bypasses the pool, so `==` is false. I always use equals."

**See also:** [JV1.3](#jv1-3) · [JV1.13](#jv1-13)

**Read more:** [String (Java SE 25 API)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/String.html) · [JEP 280: Indify String Concatenation](https://openjdk.org/jeps/280)

---

<a id="jv1-5"></a>

#### JV1.5 · ★★ · Is Java pass-by-value or pass-by-reference? Show it with an object.

> **SHORT ANSWER**
>
> **Java is always pass-by-value.** A method receives a copy of the argument. For an object, that copy is a copy of the reference. So the method can change the object and the caller sees it, but assigning a new object to the parameter changes only the local copy. That is why you cannot write a `swap(a, b)` method for two variables.

**DETAILED ANSWER**

When you call `f(x)`, Java copies the value of `x` into the parameter. There is no other mode.

- For a primitive, the value is the number itself, so the method works on a private copy.
- For an object, `x` holds a reference. That reference is what gets copied. The caller's variable and the parameter now point at the same object.

This gives two effects, and the program below shows both. First, the method can follow the reference and change the object. The caller sees this. Second, the method can assign a new object to its parameter. This changes only the local copy, so the caller sees nothing. The second effect is what separates pass-by-value from pass-by-reference. In a language with real references, such as C++ with `T&`, the parameter is an alias of the caller's variable, so a `swap` function works. Java has no such alias.

The confusion has two sources. People see the first effect and conclude "by reference". And immutable types such as `String` and `Integer` hide the first effect, because "changing" them creates a new object, so they seem to behave like primitives.

Practical consequences:

- Return the new value instead of expecting the callee to update your variable.
- If you need several results, return a small record.
- The callee holds a live handle to your mutable object. That is why defensive copies matter at API boundaries.

```java
public class Main {
    static void mutate(StringBuilder sb) { sb.append(" world"); }          // changes the shared object
    static void reassign(StringBuilder sb) { sb = new StringBuilder("x"); } // changes only the copy
    static void swap(StringBuilder a, StringBuilder b) {
        StringBuilder tmp = a; a = b; b = tmp;                              // swaps two local copies
    }
    static void increment(int n) { n++; }
    static void fill(int[] array) { array[0] = 99; }                        // arrays are objects too

    public static void main(String[] args) {
        StringBuilder text = new StringBuilder("hello");
        mutate(text);
        assert text.toString().equals("hello world");
        reassign(text);
        assert text.toString().equals("hello world");     // unchanged by the reassignment
        StringBuilder a = new StringBuilder("A"), b = new StringBuilder("B");
        swap(a, b);
        assert a.toString().equals("A") && b.toString().equals("B");
        int count = 1;
        increment(count);
        assert count == 1;
        int[] numbers = {1, 2, 3};
        fill(numbers);
        assert numbers[0] == 99;
        String s = "x";
        s.concat("y");                                    // returns a new string, s is unchanged
        assert s.equals("x");
    }
}
```
*tested: compiled and run*

**Sample wording.** "Java is always pass-by-value. With objects, the value that is copied is the reference."

**Watch out.** Do not answer "primitives by value, objects by reference". Interviewers listen for the exact point: the reference itself is passed by value.

**See also:** [JV1.3](#jv1-3)

**Read more:** [Passing Information to a Method (Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/javaOO/arguments.html)

---

<a id="jv1-6"></a>

#### JV1.6 · ★★ · In what order does Java initialise statics, fields, instance blocks and constructors, and why is calling an overridable method from a constructor a bug?

> **SHORT ANSWER**
>
> **Statics run once when the class is initialised, superclass first. For each `new`, fields get default values, then the superclass constructor runs, then this class's field initialisers and instance blocks, then the constructor body.** So a superclass constructor that calls an overridable method runs the subclass override before the subclass fields are set, and it sees `null` or `0`. Call only `private`, `final` or `static` methods from constructors.

**DETAILED ANSWER**

**Class initialisation** (JLS 12.4) happens once per class, the first time the class is needed: a `new`, a static method call, or use of a non-constant static field. The superclass is initialised first. Static field initialisers and `static { }` blocks run in source order.

**Object creation** (JLS 12.5) follows these steps.

1. Memory is allocated and every field gets its default value (`0`, `false`, `null`).
2. The constructor starts with the superclass constructor (`super(...)`, explicit or implicit). That constructor follows the same steps.
3. This class's field initialisers and instance initialiser blocks run, in source order.
4. The rest of the constructor body runs.

**The bug.** Unlike C++, Java does not change method dispatch while an object is being built. The JLS states this explicitly. If a superclass constructor calls an overridable method, the subclass version runs while the subclass fields are still at step 1, so it reads `null` or `0`. Even a `final` field can be seen with its default value. A field initialiser can also overwrite what the early call did, because it runs after `super(...)` returns.

**Fixes.** Do not call overridable methods from constructors. Methods that are `private`, `final` or `static` are safe. Alternatively use a factory method plus an `init()` step, pass data through constructor parameters, or make the class `final`.

**Java 25.** Flexible constructor bodies (JEP 513, final in Java 25) allow statements before `super(...)`. That code must not use `this`, with one exception: it may assign fields that are declared in the same class and have no initialiser. In the program, `Fixed` assigns `name` before `super()`, so the override sees the real value. The feature also lets a constructor validate its arguments before calling the superclass. Use it only when your runtime is Java 25 or newer.

```java
import java.util.ArrayList;
import java.util.List;

public class Main {
    static final List<String> LOG = new ArrayList<>();

    static class Parent {
        static { LOG.add("Parent static"); }
        { LOG.add("Parent instance block"); }
        Parent() { LOG.add("Parent constructor"); describe(); }
        void describe() { }
    }
    static class Child extends Parent {
        static { LOG.add("Child static"); }
        private String name = "child";
        { LOG.add("Child instance block"); }
        Child() { LOG.add("Child constructor"); }
        @Override void describe() { LOG.add("describe sees name=" + name); }
    }
    static class Fixed extends Parent {
        private final String name;            // blank final: no initialiser
        Fixed(String name) {
            this.name = name;                 // Java 25: allowed before super(...)
            super();
        }
        @Override void describe() { LOG.add("describe sees name=" + name); }
    }
    public static void main(String[] args) {
        new Child();
        assert LOG.equals(List.of("Parent static", "Child static", "Parent instance block",
            "Parent constructor", "describe sees name=null", "Child instance block",
            "Child constructor")) : LOG;
        LOG.clear();
        new Fixed("fixed");
        assert LOG.equals(List.of("Parent instance block", "Parent constructor",
            "describe sees name=fixed")) : LOG;
    }
}
```
*tested: compiled and run*

**Watch out.** A `private final String name = "child";` is a constant variable, and javac inlines its value. An override would then see the right value by accident. Use a non-constant initialiser when you test this trap.

**See also:** [JV1.8](#jv1-8) · [JV1.16](#jv1-16)

**Read more:** [JLS 12.5: Creation of New Class Instances](https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.5) · [JEP 513: Flexible Constructor Bodies](https://openjdk.org/jeps/513)

---

<a id="jv1-7"></a>

#### JV1.7 · ★★★ · When do you choose an interface over an abstract class, and how does Java resolve the diamond problem with default methods?

> **SHORT ANSWER**
>
> **Use an interface for a capability or contract. Use an abstract class when subclasses share state or constructor logic.** Since Java 8 interfaces can have `default` and `static` methods, and since Java 9 `private` ones, but never instance fields. A class can implement many interfaces but extend one class. If two defaults clash, the class must override and can pick one with `A.super.m()`. A method from a class always beats an interface default.

**DETAILED ANSWER**

| Feature | Interface | Abstract class |
|---|---|---|
| Instance fields (state) | No, only constants | Yes |
| Constructors | No | Yes |
| How many a class can use | Many | One |
| Method bodies | `default`, `static`, `private` | Any |
| Member access | Public (private since Java 9) | Any level |

**Choose by purpose.** An interface describes a role (`Comparable`, `Runnable`) or a contract between modules. Use an abstract class when subclasses share fields, need common constructor logic, or follow a template method (an algorithm skeleton that calls abstract steps). Often the best design uses both: an interface for the contract and an optional skeletal abstract class, as `List` and `AbstractList` do. Interfaces are easier to mock, easier to implement with lambdas and easier to evolve in public APIs.

**What default methods are for.** Java 8 added them so a published interface can grow without breaking existing implementors. `Collection.stream()`, `List.sort(...)` and `Map.getOrDefault(...)` are defaults. Static interface methods hold helpers, and private ones let defaults share code. A default method has no instance state: it can only call the interface's other methods. It also cannot redefine `equals`, `hashCode` or `toString`; that is a compile-time error (JLS 9.2).

**The diamond problem.** In C++ the diamond duplicates state. Java interfaces have no state, so the only conflict is which behaviour to inherit. The rules:

1. A method inherited from a class wins over any interface default ("class wins").
2. Otherwise the most specific interface wins: a sub-interface's default overrides its parent's.
3. Otherwise the compiler reports an error, and the class must override the method. It can call a parent's version explicitly with `Walker.super.move()`.

```java
public class Main {
    interface Walker { default String move() { return "walk"; } }
    interface Swimmer { default String move() { return "swim"; } }
    interface Runner extends Walker { @Override default String move() { return "run"; } }

    static class Duck implements Walker, Swimmer {          // must override: unrelated defaults
        @Override public String move() { return Walker.super.move() + "+" + Swimmer.super.move(); }
    }
    static class Base { public String move() { return "base"; } }
    static class Robot extends Base implements Walker { }   // the class method wins
    static class Sprinter implements Walker, Runner { }     // the more specific interface wins
    // static class Bad implements Walker, Swimmer { }      // does not compile: unrelated defaults

    public static void main(String[] args) {
        assert new Duck().move().equals("walk+swim");
        assert new Robot().move().equals("base");
        assert new Sprinter().move().equals("run");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- When would you still choose an abstract class? When subclasses share fields or constructor logic, when you need `protected` hooks, or when some methods must stay `final`.
- Why can an interface not provide a default `equals`? Every class inherits `Object.equals`, and the class always wins, so such a default could never run. The compiler forbids it.
- Can a functional interface have default methods? Yes, as long as exactly one abstract method remains.

**Watch out.** Adding a default method to a widely used interface can still clash with a method in someone's class or with another interface. Add defaults carefully.

**See also:** [JV1.8](#jv1-8) · [JV1.16](#jv1-16)

**Read more:** [Default Methods (Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/IandI/defaultmethods.html) · [JLS 9.4.1.3: Inheriting Methods with Override-Equivalent Signatures](https://docs.oracle.com/javase/specs/jls/se25/html/jls-9.html#jls-9.4.1.3)

---

<a id="jv1-8"></a>

#### JV1.8 · ★★ · Why do people say "favour composition over inheritance", and what is the fragile base class problem?

> **SHORT ANSWER**
>
> **Inheritance couples a subclass to the implementation details of its superclass, so a harmless change in the parent can break the child.** Composition keeps the other object in a private field and forwards calls, so it depends only on the public contract. Inherit only for a true is-a relationship in a class that is designed and documented for extension. Otherwise delegate, and make your own classes `final`.

**DETAILED ANSWER**

**The problem.** A subclass depends on how its superclass works inside, not only on what it promises. `CountingSet` below overrides `add` and `addAll` to count insertions. It looks right, but the inherited `addAll` calls `add` for every element, so three elements are counted twice and `added` is 6. The `AbstractCollection` documentation describes this self-use, but `HashSet` makes no promise about it. If you "fix" the subclass by dropping its `addAll` override, it works only until the JDK changes the implementation.

Other forms of the same fragility:

- The parent adds a method that clashes with one in your subclass.
- The parent changes which overridable methods it calls, or in what order.
- The parent exposes `protected` fields, and the subclass relies on their exact behaviour.
- The subclass breaks an invariant that the parent's other methods assume.

A change that is safe for the parent's own callers can break its subclasses. That is what "fragile" means.

**Composition and delegation.** Hold the other object in a private field and forward calls to it. The wrapper depends only on the public contract, so internal changes in the wrapped class cannot break it. You can swap the wrapped object, wrap any implementation of an interface, and stack behaviours (the decorator pattern). The cost is forwarding code, which an IDE can generate, and the wrapper is not a subtype of the wrapped class.

**When inheritance is fine**

- A true is-a relationship in a class that is designed and documented for extension, with its self-use documented: `AbstractList` and `HttpServlet` are examples.
- Closed hierarchies that you control, such as sealed types.
- Otherwise make classes `final`. Effective Java puts it as "design and document for inheritance, or else prohibit it".

```java
import java.util.Collection;
import java.util.HashSet;
import java.util.List;
import java.util.Set;

public class Main {
    static class CountingSet<E> extends HashSet<E> {                // inheritance
        int added;
        @Override public boolean add(E e) { added++; return super.add(e); }
        @Override public boolean addAll(Collection<? extends E> c) {
            added += c.size();
            return super.addAll(c);              // the inherited addAll calls add() again
        }
    }
    static class CountingSetByDelegation<E> {                      // composition
        private final Set<E> inner = new HashSet<>();
        int added;
        boolean add(E e) { added++; return inner.add(e); }
        boolean addAll(Collection<? extends E> c) {
            boolean changed = false;
            for (E e : c) changed |= add(e);
            return changed;
        }
        int size() { return inner.size(); }
    }
    public static void main(String[] args) {
        CountingSet<String> a = new CountingSet<>();
        a.addAll(List.of("x", "y", "z"));
        assert a.size() == 3;
        assert a.added == 6;                     // three elements counted twice
        CountingSetByDelegation<String> b = new CountingSetByDelegation<>();
        b.addAll(List.of("x", "y", "z"));
        assert b.size() == 3 && b.added == 3;
    }
}
```
*tested: compiled and run*

**Watch out.** Do not say "never use inheritance". Say that you use it for designed extension points and prefer delegation for reuse.

**See also:** [JV1.6](#jv1-6) · [JV1.7](#jv1-7)

**Read more:** [AbstractCollection (Java SE 25 API)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/AbstractCollection.html) · [Object-Oriented Programming (dev.java)](https://dev.java/learn/language/oop/)

---

<a id="jv1-9"></a>

#### JV1.9 · ★★★ · What is type erasure, and what are its practical consequences?

> **SHORT ANSWER**
>
> **The compiler checks generics and then erases them: at run time `List<String>` and `List<Integer>` are both plain `List`, and casts appear where you read elements.** So you cannot write `new T()`, `new T[n]`, `instanceof List<String>` or `List<int>`. An unchecked cast can plant a wrong object that fails later with a `ClassCastException`, far from the mistake. Frameworks recover generic types from subclasses or fields through reflection.

**DETAILED ANSWER**

**What erasure does.** The Oracle tutorial lists three steps. javac replaces each type parameter with its bound, or with `Object` if it has none. It inserts casts where generic values are used. And it generates bridge methods so that overriding still works. No new class is created per parameterisation, so generics cost nothing at run time. Erasure also keeps generic code compatible with class files from before Java 5. The price is that type arguments are not available at run time.

**Consequences**

| Restriction | Why | Workaround |
|---|---|---|
| `new T()` | `T` is gone at run time | pass a `Supplier<T>` or a `Class<T>` |
| `new T[n]` or `new List<String>[n]` | arrays check element types at run time | `List<List<String>>`, `Array.newInstance`, or an `IntFunction<T[]>` |
| `obj instanceof List<String>` | only `List` exists | `instanceof List<?>` and check the elements |
| `List<int>` | type arguments must be reference types | `List<Integer>` or `IntStream` |
| `f(List<String>)` and `f(List<Integer>)` | the same erasure | give the methods different names |
| a generic `Exception` subclass | `catch` could not tell them apart | use a plain exception with a field |

**Heap pollution.** A raw type or an unchecked cast can put the wrong object into a generic collection, and the compiler only warns. The failure appears later, at a cast that javac inserted where you read the element. That is far from the real bug. Treat unchecked warnings as bugs, and suppress one only with a comment that says why it is safe.

**Bounds.** `<T extends Comparable<? super T>>` erases to `Comparable`. With several bounds, the first one is used.

**Type tokens.** Reflection can still read the generic information that javac stores for declarations: field types, method signatures and `extends` clauses. An anonymous subclass such as `new TypeToken<List<String>>() { }` records its type argument in its superclass signature. Jackson's `TypeReference` and Spring's `ParameterizedTypeReference` work this way. The type of a local variable is never available.

**Bridge methods.** `Money implements Comparable<Money>` declares `compareTo(Money)`. javac also generates a synthetic `compareTo(Object)` that casts and calls it, so the interface contract is met at the bytecode level. The program finds it with `isBridge()`.

```java
import java.lang.reflect.Method;
import java.lang.reflect.ParameterizedType;
import java.lang.reflect.Type;
import java.util.ArrayList;
import java.util.List;

public class Main {
    static abstract class TypeToken<T> {                 // anonymous subclasses keep T
        final Type type =
            ((ParameterizedType) getClass().getGenericSuperclass()).getActualTypeArguments()[0];
    }
    static class Money implements Comparable<Money> {
        final long cents;
        Money(long cents) { this.cents = cents; }
        @Override public int compareTo(Money other) { return Long.compare(cents, other.cents); }
    }
    @SuppressWarnings({"unchecked", "rawtypes"})
    static void pollute(List<String> strings) {
        ((List) strings).add(42);                        // compiles with a warning only
    }
    public static void main(String[] args) {
        assert new ArrayList<String>().getClass() == new ArrayList<Integer>().getClass();
        List<String> names = new ArrayList<>();
        pollute(names);                                  // no error here
        assert names.size() == 1;
        try {
            String first = names.get(0);                 // the inserted cast fails here
            assert false : "unreachable " + first;
        } catch (ClassCastException expected) {
            System.out.println("ClassCastException far from pollute()");
        }
        TypeToken<List<String>> token = new TypeToken<>() { };
        assert token.type.toString().equals("java.util.List<java.lang.String>");
        boolean bridge = false;
        for (Method m : Money.class.getDeclaredMethods()) {
            if (m.isBridge() && m.getName().equals("compareTo")) bridge = true;
        }
        assert bridge;                                   // compareTo(Object) was generated
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- How does Jackson know the element type of a `List<Order>`? From the generic signature of a field or method, or from a type-token subclass. Plain `List.class` carries no element type.
- Why can you not create `new T[n]`? Arrays check their element type at run time, and `T` has been erased. Use `Array.newInstance(clazz, n)`, an `IntFunction<T[]>`, or a `List<T>`.
- What is a bridge method? A synthetic method that javac adds so a generic override still matches the erased signature.

**Sample wording.** "Generics are checked at compile time and erased afterwards, so at run time a `List<String>` is just a `List`."

**See also:** [JV1.10](#jv1-10)

**Read more:** [Type Erasure (Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/generics/erasure.html) · [Restrictions on Generics (Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/generics/restrictions.html)

---

<a id="jv1-10"></a>

#### JV1.10 · ★★ · What do `? extends` and `? super` mean (PECS), and why is List\<String> not a List\<Object>?

> **SHORT ANSWER**
>
> **Generics are invariant: `List<String>` is not a `List<Object>`, because otherwise you could add an `Integer` through the `List<Object>` view.** Wildcards restore flexibility. `? extends T` is a producer: you can read `T`s but not add. `? super T` is a consumer: you can add `T`s but read only `Object`. PECS means Producer Extends, Consumer Super. Arrays are covariant instead and fail at run time with `ArrayStoreException`.

**DETAILED ANSWER**

**Invariance.** Suppose `List<String>` were a `List<Object>`. Then `List<Object> o = strings; o.add(42);` would compile, and the original `List<String>` would hold an `Integer`. So the compiler refuses. The two types are unrelated, and their common supertype is `List<?>`. Arrays took the other route. `String[]` is an `Object[]`, so the same trick compiles and fails at run time with `ArrayStoreException`. Generics move that check to compile time.

**Wildcards give the flexibility back**

| Type | You can read | You can add |
|---|---|---|
| `List<? extends Number>` | `Number` | nothing (except `null`) |
| `List<? super Integer>` | `Object` | `Integer` and its subtypes |
| `List<?>` | `Object` | nothing (except `null`) |
| `List<Number>` | `Number` | `Number` and its subtypes |

**PECS.** If a parameter produces values that you read, use `? extends T`. If it consumes values that you write, use `? super T`. In `copy(dest, src)`, `src` produces and `dest` consumes. JDK examples: `Collections.copy(List<? super T>, List<? extends T>)`, `Comparator<? super T>` in `List.sort`, and `Function<? super T, ? extends R>` in `Stream.map`. If a parameter does both, use the exact type without a wildcard. Do not use a wildcard in a return type, because it forces every caller to deal with it. This is Oracle's own guideline.

**Why `? super` matters in bounds.** `<T extends Comparable<? super T>>` lets a subclass be sorted with a comparison that its parent defines. Without `? super`, a class that extends a `Comparable` parent could not be passed to a generic sort method.

```java
import java.util.ArrayList;
import java.util.List;

public class Main {
    static double sum(List<? extends Number> numbers) {         // producer: we only read
        double total = 0;
        for (Number n : numbers) total += n.doubleValue();
        return total;
    }
    static void fill(List<? super Integer> sink, int count) {   // consumer: we only write
        for (int i = 0; i < count; i++) sink.add(i);
    }
    static <T> void copy(List<? super T> dest, List<? extends T> src) {
        for (T item : src) dest.add(item);
    }
    public static void main(String[] args) {
        List<Integer> ints = new ArrayList<>(List.of(1, 2, 3));
        List<Double> doubles = List.of(0.5, 0.5);
        assert sum(ints) == 6.0 && sum(doubles) == 1.0;
        List<Number> numbers = new ArrayList<>();
        List<Object> objects = new ArrayList<>();
        fill(numbers, 2);
        fill(objects, 1);
        copy(numbers, ints);
        copy(numbers, doubles);
        assert numbers.size() == 7 : numbers;
        // List<Number> n = ints;                    // does not compile: generics are invariant
        // List<? extends Number> ro = ints; ro.add(1);   // does not compile: cannot add
        Object[] array = new String[1];              // arrays are covariant ...
        try {
            array[0] = 42;                           // ... so the mistake shows up at run time
            assert false : "unreachable";
        } catch (ArrayStoreException expected) {
            System.out.println("ArrayStoreException");
        }
    }
}
```
*tested: compiled and run*

**Watch out.** `List<? extends Number>` is not strictly read-only. You can still call `clear()` or remove through the iterator. You just cannot add a new element.

**See also:** [JV1.9](#jv1-9)

**Read more:** [Guidelines for Wildcard Use (Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/generics/wildcardGuidelines.html) · [Wildcards and Subtyping (Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/generics/subtyping.html)

---

<a id="jv1-11"></a>

#### JV1.11 · ★★★ · Checked or unchecked exceptions? How do you design custom exceptions and translate them between layers?

> **SHORT ANSWER**
>
> **Use checked exceptions only when the caller can realistically recover. Use unchecked ones for programming errors and for failures the caller cannot fix.** Most modern code, including Spring and Hibernate, uses unchecked exceptions because checked ones leak implementation details and do not work with lambdas. Keep a small domain hierarchy with a message and a `cause`. At layer boundaries, translate low-level exceptions into domain ones and keep the original as the cause.

**DETAILED ANSWER**

**The mechanics.** `Throwable` has two branches. `Error` (for example `OutOfMemoryError`) is for failures that ordinary code should not try to handle. `Exception` is for the rest. Everything under `Exception` is checked, so the compiler forces you to catch it or declare it with `throws`, except `RuntimeException` and its subclasses, which are unchecked (JLS 11.1.1).

**A usable guideline**

- Programming errors (a null argument, a bad index, a violated precondition, an illegal state): unchecked. The caller cannot fix a bug at run time, so a forced `catch` helps nobody.
- A recoverable condition where you want every caller to decide (a payment was declined, a file chosen by the user is missing): checked is defensible.
- Everything else in application code (database down, remote call failed, configuration missing): unchecked, handled once at a boundary, where you map it to a response or a retry.

Checked exceptions have real costs. Every layer must declare or wrap them. They leak implementation types, such as `SQLException` in a service interface. Adding one to a method breaks all callers. And they do not work with lambdas, because the standard functional interfaces declare no exceptions. That is why Spring translates `SQLException` into the unchecked `DataAccessException` hierarchy.

**Custom exceptions**

- Extend `RuntimeException` (or `Exception` if it is truly checked). Offer a constructor with a message and one with a message plus a `cause`.
- Name the failure, not the layer: `OrderNotFoundException`, not `ServiceException`. Keep the hierarchy small: one base type per module and a few subclasses that callers want to tell apart.
- Add fields that help handling, such as an id or an error code. Do not put secrets or personal data in the message.
- Do not use exceptions for normal control flow. Creating one captures a stack trace, which is slow.

**Translation and chaining.** At a layer boundary, catch the low-level exception and throw one that fits the layer's abstraction. Pass the original as the cause, as the program shows. The caller then sees `OrderNotFoundException` instead of `SQLException`, and the log still shows the whole chain. Log or rethrow, not both: log once, at the boundary that finally handles the failure. Inside a lambda, wrap a checked exception (`UncheckedIOException` exists for `IOException`).

```java
public class Main {
    static class OrderNotFoundException extends RuntimeException {
        final long orderId;
        OrderNotFoundException(long orderId, Throwable cause) {
            super("Order " + orderId + " not found", cause);
            this.orderId = orderId;
        }
    }
    static String loadFromDatabase(long id) throws java.sql.SQLException {
        throw new java.sql.SQLException("no row", "02000");
    }
    static String findOrder(long id) {
        try {
            return loadFromDatabase(id);
        } catch (java.sql.SQLException e) {
            throw new OrderNotFoundException(id, e);        // translate, keep the cause
        }
    }
    public static void main(String[] args) {
        try {
            findOrder(7);
            assert false : "unreachable";
        } catch (OrderNotFoundException e) {
            assert e.orderId == 7;
            assert e.getCause() instanceof java.sql.SQLException;
            assert e.getMessage().equals("Order 7 not found");
        }
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- Why did Spring and Hibernate choose unchecked exceptions? Persistence failures are rarely recoverable at the call site. Checked ones would force `throws` clauses through every layer and leak the persistence technology.
- What do you do with a checked exception inside a stream lambda? Wrap it in an unchecked one (for example `UncheckedIOException`), or move the call into a helper method that wraps it.
- Where do you log exceptions? Once, at the boundary that finally handles them, such as a REST exception handler. Not in every layer.

**Watch out.** Never write an empty `catch`. If you catch `InterruptedException` and do not rethrow it, restore the flag with `Thread.currentThread().interrupt()`.

**See also:** [JV1.12](#jv1-12)

**Read more:** [Unchecked Exceptions: The Controversy (Java Tutorials)](https://docs.oracle.com/javase/tutorial/essential/exceptions/runtime.html) · [Consistent Exception Hierarchy (Spring Framework)](https://docs.spring.io/spring-framework/reference/data-access/dao.html)

---

<a id="jv1-12"></a>

#### JV1.12 · ★★ · How does try-with-resources work, what are suppressed exceptions, and what traps does finally have?

> **SHORT ANSWER**
>
> **try-with-resources closes every `AutoCloseable` automatically, in reverse order of declaration, even when the body throws.** If both the body and `close()` throw, the body's exception wins and the `close()` exception is attached with `addSuppressed`. In a plain `finally`, a `return` or `throw` replaces the original result or exception, so never return from `finally`.

**DETAILED ANSWER**

**try-with-resources.** You declare resources in parentheses after `try`. The JLS rules:

- Resources open from left to right and close in reverse order, after the body and before any `catch` or `finally` block runs.
- If opening a resource throws, the resources that are already open are closed.
- A `null` resource is skipped.
- Since Java 9 you can name an existing `final` or effectively final variable: `try (r1; r2) { ... }`.

**Suppressed exceptions.** If the body throws and `close()` also throws, only one exception can propagate. The body's exception wins. The `close()` exception is attached to it with `addSuppressed` and can be read with `getSuppressed()`. The program shows two resources whose `close()` fails: both failures are suppressed, in closing order. The old `try { ... } finally { r.close(); }` pattern did the opposite. An exception from `close()` replaced the real one, and you debugged the symptom instead of the cause.

**Traps in plain `finally`**

- `return` in `finally` replaces the returned value and discards any exception in flight. javac warns about this with `-Xlint:finally`.
- A `throw` in `finally` masks the original exception.
- The value to return is fixed before `finally` runs. `finally { x = 99; }` does not change a returned `int`, but it does change a returned mutable object.
- `finally` does not run if the JVM exits (`System.exit`, a crash) or the thread never leaves an endless loop.
- Do not close resources by hand when try-with-resources fits.

```java
import java.util.ArrayList;
import java.util.List;

public class Main {
    static final List<String> LOG = new ArrayList<>();

    static class Res implements AutoCloseable {
        final String name;
        Res(String name) { this.name = name; LOG.add("open " + name); }
        @Override public void close() {
            LOG.add("close " + name);
            throw new IllegalStateException("close failed: " + name);
        }
    }
    @SuppressWarnings("finally")
    static int trap() {
        try {
            throw new RuntimeException("lost");
        } finally {
            return 2;                          // swallows the exception
        }
    }
    public static void main(String[] args) {
        try (Res a = new Res("a"); Res b = new Res("b")) {
            throw new IllegalArgumentException("body failed");
        } catch (IllegalArgumentException e) {
            assert e.getMessage().equals("body failed");
            assert e.getSuppressed().length == 2;
            assert e.getSuppressed()[0].getMessage().equals("close failed: b");
        }
        assert LOG.equals(List.of("open a", "open b", "close b", "close a")) : LOG;
        assert trap() == 2;
    }
}
```
*tested: compiled and run*

**Watch out.** Resources opened in the declaration are closed before the `catch` block runs. You cannot use them inside `catch`.

**See also:** [JV1.11](#jv1-11)

**Read more:** [The try-with-resources Statement (Java Tutorials)](https://docs.oracle.com/javase/tutorial/essential/exceptions/tryResourceClose.html) · [Throwable (Java SE 25 API)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Throwable.html)

---

<a id="jv1-13"></a>

#### JV1.13 · ★★ · Why does Integer a = 127, b = 127 give a == b but 128 does not, and what else can go wrong with boxing?

> **SHORT ANSWER**
>
> **`Integer.valueOf` caches the values -128 to 127, so autoboxing returns the same object for small numbers and a new object for larger ones.** `==` on two `Integer` references compares identity, so use `equals` for boxed values. Other traps: unboxing a `null` throws `NullPointerException`, and boxing inside hot loops creates garbage.

**DETAILED ANSWER**

**What happens.** Autoboxing turns `Integer a = 127` into `Integer.valueOf(127)`. `valueOf` keeps a cache of `Integer` objects for -128 to 127, so two boxings of 127 return the same object. For 128 a new object is created each time. The JLS guarantees identical objects for -128 to 127, for `true` and `false`, and for chars up to `\u007f`. Outside that range it promises nothing, and a JVM may cache more. `Long`, `Short`, `Byte` and `Character` have similar caches. Compare boxed values with `equals`.

**Other boxing traps**

- Unboxing `null` throws `NullPointerException`. `int n = map.get(key)` fails if the key is missing. Check for `null`, or use `getOrDefault`.
- The conditional operator can unbox. In `flag ? boxedInteger : 0` the operands are `Integer` and `int`, so the result type is `int`, and a `null` is unboxed. Use `Integer.valueOf(0)` to keep both sides boxed.
- `Long.equals(Integer)` is `false`. `Long one = 1L; one.equals(1)` is `false`, because the literal `1` boxes to `Integer`.
- `==` between an `Integer` and an `int` unboxes the `Integer`, so `c == 128` works. Mixed code like this hides the difference, so avoid it.
- `new Integer(5)` is deprecated since Java 9. Use `valueOf` or autoboxing.
- Performance: a boxed value is an object, about 16 bytes for an `Integer` on a typical 64-bit JVM, and a `List<Integer>` stores references to these objects. A `Long total` updated in a loop allocates on almost every pass. Use primitives, `IntStream`, or a primitive-collection library in hot paths.

```java
import java.util.HashMap;
import java.util.Map;

public class Main {
    public static void main(String[] args) {
        Integer a = 127, b = 127;
        Integer c = 128, d = 128;
        assert a == b;                       // both come from the cache (-128 to 127)
        assert c != d;                       // two objects (default JVM settings)
        assert c.equals(d);
        assert c == 128;                     // a primitive on one side: unboxed numeric compare
        Long one = 1L;
        assert !one.equals(1);               // the literal 1 is boxed to Integer, not Long
        assert one.equals(1L);

        Map<String, Integer> stock = new HashMap<>();
        try {
            int count = stock.get("apple");  // unboxes null
            assert false : "unreachable " + count;
        } catch (NullPointerException expected) {
            System.out.println("NullPointerException from unboxing");
        }
        Integer missing = null;
        boolean flag = true;
        try {
            Integer result = flag ? missing : 0;     // Integer and int: the type is int
            assert false : "unreachable " + result;
        } catch (NullPointerException expected) {
            System.out.println("NullPointerException from the conditional operator");
        }
        Integer safe = flag ? missing : Integer.valueOf(0);   // both boxed: no unboxing
        assert safe == null;
    }
}
```
*tested: compiled and run*

**Watch out.** Say "with default settings" when you claim `128 == 128` is false. The JLS only guarantees the cache for -128 to 127.

**See also:** [JV1.4](#jv1-4) · [JV1.16](#jv1-16)

**Read more:** [JLS 5.1.7: Boxing Conversion](https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.7) · [Autoboxing and Unboxing (Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/data/autoboxing.html)

---

<a id="jv1-14"></a>

#### JV1.14 · ★ · What do inner, nested and anonymous classes capture, why must captured variables be effectively final, and how can an inner class leak memory?

> **SHORT ANSWER**
>
> **A static nested class is just a namespaced class. An inner (non-static) class holds a hidden reference to its outer instance.** Local classes, anonymous classes and lambdas can use local variables only if they are final or effectively final, because they capture copies. The hidden outer reference can keep a large object alive: a long-lived callback written as an inner or anonymous class leaks its outer instance. Prefer static nested classes, or lambdas that do not use `this`.

**DETAILED ANSWER**

**Four kinds**

- A *static nested class* is an ordinary class placed inside another for naming and access. It has no outer instance. Builders and `Map.Entry` are examples.
- An *inner class* (a non-static member class) belongs to an instance of the outer class and can read its fields. You create it with `outer.new Inner()`.
- A *local class* is declared inside a method.
- An *anonymous class* is a local class without a name, written in place: `new Runnable() { ... }`.

**Capturing variables.** Local and anonymous classes, and lambdas, may use local variables of the enclosing method only if those are `final` or effectively final (assigned once and never changed). The captured value is copied, so a variable that kept changing would diverge from its copy. The JLS gives the reason: capturing a changing variable would likely cause concurrency problems. Typical workarounds for a counter are `AtomicInteger` or a one-element array, but a different design is usually better. In an anonymous class `this` is the anonymous object. In a lambda `this` is the enclosing instance.

**The hidden reference.** An inner or anonymous class created in an instance context gets a synthetic field, usually named `this$0`, that holds the outer instance. If the inner object outlives the outer one, the outer object and everything it references cannot be collected. Classic cases are listeners, callbacks passed to long-lived executors, and objects stored in static caches. Since JDK 18, javac leaves the field out when the inner class never uses the outer instance. A class that does use it, a serialisable inner class, and code from older compilers still carry it. A lambda captures `this` only when it uses it. Double-brace initialisation (`new ArrayList<>() {{ add("a"); }}`) creates an anonymous subclass with the hidden reference, so use `List.of(...)` instead.

**Rules of thumb.** Make nested classes `static` unless they need the outer instance. Keep long-lived callbacks free of outer references. Unregister listeners.

```java
import java.lang.reflect.Field;
import java.util.function.Supplier;

public class Main {
    private final byte[] payload = new byte[1024];
    class Inner { int size() { return payload.length; } }     // uses the outer instance
    static class Nested { int size() { return 0; } }          // has no outer instance

    static boolean hasOuterReference(Class<?> c) {
        for (Field f : c.getDeclaredFields()) {
            if (f.getType() == Main.class && f.isSynthetic()) return true;
        }
        return false;
    }
    public static void main(String[] args) {
        assert hasOuterReference(Inner.class);
        assert !hasOuterReference(Nested.class);
        Main outer = new Main();
        Main.Inner inner = outer.new Inner();
        assert inner.size() == 1024;
        int base = 10;                        // effectively final: never reassigned
        Supplier<Integer> s = () -> base + 1;
        assert s.get() == 11;
        // base++;                            // would break the capture: does not compile
    }
}
```
*tested: compiled and run*

**Watch out.** "Effectively final" means the variable is never reassigned. It does not mean the object behind it is immutable.

**See also:** [JV1.6](#jv1-6)

**Read more:** [Nested Classes (Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/javaOO/nested.html) · [JLS 15.27.2: Lambda Body](https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.27.2)

---

<a id="jv1-15"></a>

#### JV1.15 · ★ · Why is an enum the best way to write a singleton, and what else are enums good for?

> **SHORT ANSWER**
>
> **An enum is a fixed set of instances, created once by the JVM, even under serialisation and reflection.** That makes a single-constant enum the safest singleton. Constants can carry fields and their own method bodies, which replaces `switch` on a type code. Use `EnumMap` and `EnumSet` for enum keys: they are array and bit-vector based, fast, and iterate in declaration order.

**DETAILED ANSWER**

**What an enum is.** An enum is a class with a fixed set of instances, created when the class is initialised. Its constructor is implicitly private, and `new` is a compile-time error. Enums extend `java.lang.Enum`, so they cannot extend another class, but they can implement interfaces. Compare with `==`. `values()` returns a new array on every call, so cache it in hot code. `valueOf` throws `IllegalArgumentException` for an unknown name. `ordinal()` changes when you reorder constants, so never store it. In JPA use `@Enumerated(EnumType.STRING)`.

**Singleton.** Write `enum Registry { INSTANCE; ... }`. Class initialisation is thread-safe. Serialisation keeps a single instance, because enum constants are serialised by name. Reflection cannot create a second instance: `Constructor.newInstance` throws `IllegalArgumentException` for enums. That is why Effective Java recommends it. The limits: it cannot extend a class, it is created when the enum class is first used, and it is hard to replace in tests. In Spring applications let the container manage singleton beans instead.

**Behaviour per constant.** Constants can have fields set through the constructor, or a body per constant that implements an abstract method, as `Op` does in the program. This replaces `switch` on a type code, and adding a constant forces you to implement the method. A `switch` expression over an enum without `default` must cover every constant, so adding a constant breaks the build where you forgot it. A `default` branch hides that safety net.

**EnumMap and EnumSet.** `EnumMap` is backed by an array indexed by ordinal. `EnumSet` is a bit vector. Both are compact and fast, iterate in declaration order, and are the standard replacements for `HashMap<MyEnum, V>` and for `int` bit flags.

```java
import java.lang.reflect.Constructor;
import java.util.EnumMap;
import java.util.EnumSet;
import java.util.Map;

public class Main {
    enum Op {
        ADD("+") { int apply(int a, int b) { return a + b; } },
        MUL("*") { int apply(int a, int b) { return a * b; } };
        final String symbol;
        Op(String symbol) { this.symbol = symbol; }
        abstract int apply(int a, int b);
    }
    enum Registry { INSTANCE; int hits; int hit() { return ++hits; } }
    enum Day { MON, TUE, WED, THU, FRI, SAT, SUN }

    public static void main(String[] args) throws Exception {
        assert Op.ADD.apply(2, 3) == 5 && Op.MUL.apply(2, 3) == 6;
        assert Op.valueOf("MUL").symbol.equals("*");
        assert Registry.INSTANCE.hit() == 1 && Registry.INSTANCE.hit() == 2;
        Constructor<Registry> ctor = Registry.class.getDeclaredConstructor(String.class, int.class);
        ctor.setAccessible(true);
        try {
            ctor.newInstance("COPY", 1);
            assert false : "unreachable";
        } catch (IllegalArgumentException expected) {
            System.out.println(expected.getMessage());
        }
        Map<Day, Integer> hours = new EnumMap<>(Day.class);
        hours.put(Day.FRI, 6);
        hours.put(Day.MON, 8);
        assert hours.keySet().iterator().next() == Day.MON;    // declaration order
        EnumSet<Day> weekend = EnumSet.of(Day.SAT, Day.SUN);
        assert EnumSet.complementOf(weekend).size() == 5;
        assert Day.values() != Day.values();                   // a fresh array each call
    }
}
```
*tested: compiled and run*

**Watch out.** Keep enum state immutable. A mutable field in an enum is global mutable state shared by the whole JVM.

**Read more:** [Enum Types (Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/javaOO/enum.html) · [EnumSet (Java SE 25 API)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/EnumSet.html)

---

<a id="jv1-16"></a>

#### JV1.16 · ★★ · What is the difference between overloading and overriding, and how does Java choose among overloads?

> **SHORT ANSWER**
>
> **Overloading is chosen by the compiler from the declared argument types. Overriding is chosen at run time from the actual class of the object.** Overloads with the same name and different parameters are separate methods, so `print(Object)` is called for a variable declared as `Object` even if it holds a `String`. Overload resolution tries exact and widening matches first, then boxing, and varargs last. Static, private and final methods and fields are never overridden.

**DETAILED ANSWER**

| Aspect | Overloading | Overriding |
|---|---|---|
| Signature | same name, different parameters | same name and parameter types |
| Chosen | at compile time | at run time |
| Chosen from | declared types of the arguments | actual class of the receiver |
| Return type | free | same, or a covariant subtype |
| Checked exceptions | free | not broader than the parent's |

**Overriding rules.** Always write `@Override`, so a typo becomes a compile error. An override may not reduce visibility. `static` methods are hidden, not overridden, and `private` and `final` methods cannot be overridden. Fields are hidden too: `a.name` uses the declared type of `a`, not the object's class.

**Overload resolution** (JLS 15.12.2) runs in three phases. It stops at the first phase that finds an applicable method, then picks the most specific one.

1. Strict: widening and subtyping only, no boxing and no varargs.
2. Loose: boxing and unboxing are allowed.
3. Variable arity: varargs methods are considered.

Consequences you can predict:

- `f(5)` with `f(long)` and `f(Integer)` calls `f(long)`: widening in phase 1 beats boxing in phase 2.
- `g(null)` with `g(Object)` and `g(String)` calls `g(String)`, the most specific. With `g(String)` and `g(Integer)` the call is ambiguous and does not compile.
- A varargs method is used only if nothing else fits. Declaring `m(Object...)` next to `m(Object)` can change which method `m(null)` calls.
- `list.remove(1)` on a `List<Integer>` removes the element at index 1, because `remove(int)` wins in phase 1. To remove the value 1, write `list.remove(Integer.valueOf(1))`.

**Static dispatch has a consequence.** With `describe(Animal)` and `describe(Dog)`, the call `describe(a)` for a variable declared as `Animal` that holds a `Dog` runs `describe(Animal)`. Java does not dispatch on argument types at run time. The Visitor pattern exists to get around this.

```java
import java.util.ArrayList;
import java.util.List;

public class Main {
    static class Animal { String name = "animal"; String sound() { return "..."; } }
    static class Dog extends Animal { String name = "dog"; @Override String sound() { return "woof"; } }
    static String describe(Animal a) { return "animal"; }
    static String describe(Dog d) { return "dog"; }
    static String f(long x) { return "long"; }
    static String f(Integer x) { return "Integer"; }
    static String f(int... x) { return "varargs"; }
    static String g(Object o) { return "Object"; }
    static String g(String s) { return "String"; }

    public static void main(String[] args) {
        Animal a = new Dog();
        assert a.sound().equals("woof");            // overriding: the run-time class decides
        assert describe(a).equals("animal");        // overloading: the declared type decides
        assert a.name.equals("animal");             // fields are hidden, not overridden
        assert f(5).equals("long");                 // widening beats boxing
        assert f().equals("varargs");               // varargs only when nothing else fits
        assert g(null).equals("String");            // the most specific overload
        Object o = "text";
        assert g(o).equals("Object");               // declared type, not the actual type
        List<Integer> list = new ArrayList<>(List.of(10, 20, 30));
        list.remove(1);                             // remove(int index)
        assert list.equals(List.of(10, 30));
        list.remove(Integer.valueOf(10));           // remove(Object)
        assert list.equals(List.of(30));
    }
}
```
*tested: compiled and run*

**Watch out.** Mention that overload resolution ignores the return type and the run-time type of the arguments. Those two points are what interviewers test.

**See also:** [JV1.6](#jv1-6) · [JV1.13](#jv1-13)

**Read more:** [JLS 15.12.2: Determine Method Signature](https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2) · [Overriding and Hiding Methods (Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/IandI/override.html)

<a id="jv1-practice"></a>

### Practice

**Exercise 1: break equals and hashCode on purpose (30 minutes).**

1. Write `Money(long cents, String currency)` with `equals` only. Put two equal instances into a `HashSet` and a `HashMap` and print what `contains` and `get` return.
2. Add `hashCode` with `Objects.hash` and run again.
3. Add a subclass that adds a field and overrides `equals` with `instanceof`. Show that symmetry breaks. Then rewrite the base as a record and compare.

Done when: you can name the five properties of `equals` without notes and explain why the first version put "duplicates" into the set.

**Exercise 2: predict the output (25 minutes).**

1. Write three classes (grandparent, parent, child). Give each a static block, an instance block, a field initialiser that prints, and a constructor that prints. Let the parent constructor call an overridable method that the child overrides.
2. Write down the expected output before you run the program. Run it and fix every mismatch in your mental model.
3. Remove the bug in three ways: a `private` method, a factory method with `init()`, and (Java 25) assigning the field before `super(...)`.

Done when: your prediction matches the output twice in a row and you can state the order in one breath.

**Exercise 3: generics and exceptions lab (45 minutes).**

1. Write `static <T> void copy(List<? super T> dst, List<? extends T> src)` and call it with `List<Number>` and `List<Integer>`. Then change the signature to `List<T>` for both and see which calls stop compiling.
2. Prove erasure with reflection: print the classes of two lists with different type arguments, and read the generic superclass of an anonymous `TypeToken` subclass.
3. Write a resource whose `close()` throws. Use it in try-with-resources with a body that also throws and print `getSuppressed()`. Then rewrite it with `try`/`finally` and watch the body exception disappear.

Done when: you can explain PECS using your own `copy` method as the example, and say why `try`/`finally` loses the body exception.

<a id="jv1-reading"></a>

### Further reading

- [Object (Java SE 25 API)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Object.html) - the official equals and hashCode contract
- [Lesson: Generics (Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/generics/index.html) - bounded types, wildcards, erasure and the restrictions, with examples
- [JLS chapter 12: Execution](https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html) - exact rules for class initialisation and object creation
- [JEP 513: Flexible Constructor Bodies](https://openjdk.org/jeps/513) - Java 25 change to constructors and the overridable-method trap
- [A Strategy for Defining Immutable Objects](https://docs.oracle.com/javase/tutorial/essential/concurrency/imstrat.html) - Oracle's checklist for immutable classes
- [Default Methods (Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/IandI/defaultmethods.html) - interface evolution and conflict rules
- [Lesson: Exceptions (Java Tutorials)](https://docs.oracle.com/javase/tutorial/essential/exceptions/index.html) - checked and unchecked exceptions, chaining and try-with-resources
- [Object-Oriented Programming (dev.java)](https://dev.java/learn/language/oop/) - modern overview of classes, interfaces, records and inheritance

---

<a id="jv2"></a>

## JV2 · Collections and streams

[↑ Contents](#contents)

**★★★ Must have.** **How deep to prepare.** Asked in almost every Java interview, usually as HashMap internals plus a streams exercise. Know the cost of each collection, the HashMap details, the fail-fast rules and the main collectors without notes.

<a id="jv2-notes"></a>

### Notes

The Java Collections Framework has four families: `List` (ordered, indexed), `Set` (no duplicates), `Map` (key to value) and `Queue`/`Deque` (processing order). Most interview questions are one decision: which implementation, and what does it cost? Name the access pattern first (random access, insert in the middle, lookup by key, sorted iteration, FIFO or LIFO), then pick.

#### Choosing an implementation

| Need | Use | Cost to remember |
|---|---|---|
| Indexed list, append | `ArrayList` | get O(1), add at end O(1) amortised, insert in the middle O(n) |
| Stack or queue | `ArrayDeque` | O(1) at both ends, no nulls |
| Lookup by key | `HashMap` | O(1) on average, O(log n) worst case per bucket since Java 8 |
| Lookup plus insertion order or LRU | `LinkedHashMap` | like `HashMap`, plus a linked list |
| Sorted keys, range queries | `TreeMap` | O(log n) |
| Priority order | `PriorityQueue` | offer and poll O(log n), peek O(1) |
| Keys that are enum values | `EnumMap` | array lookup, very fast |
| Read-mostly list shared between threads | `CopyOnWriteArrayList` | every write copies the array |

#### Equality is the contract

Every hash-based collection relies on `equals` and `hashCode` being consistent, and every sorted one on `compareTo` or a `Comparator` being consistent. Most strange bugs (an entry that cannot be found, a `TreeSet` that drops an element) come from breaking that contract.

#### Streams in one paragraph

A stream is a lazy pipeline: a source, zero or more intermediate operations (`filter`, `map`, `flatMap`, `sorted`) and one terminal operation (`collect`, `count`, `forEach`). Nothing runs until the terminal operation. A stream can be used once. Use streams for transformations; use a loop when you need mutation, early exits with complex state, or checked exceptions.

#### Traps to remember

- A mutable key in a `HashMap` or `HashSet` is lost after you change it.
- Removing from a collection inside a for-each loop throws `ConcurrentModificationException`.
- `List.of(...)` rejects `null`; `Collections.unmodifiableList` is only a view.
- `Collectors.toMap` throws on duplicate keys unless you give a merge function.
- `parallel()` is not free: small data, boxing and blocking calls make it slower.

**Watch out.** "HashMap is O(1)" is only the average. Say "O(1) on average, and O(log n) in the worst case since Java 8 because long buckets become trees".

**Cheat sheet**

- `HashMap`: default capacity 16, load factor 0.75, capacity doubles when the size passes capacity times load factor.
- A bucket becomes a tree at 8 entries if the table has at least 64 buckets; with fewer it resizes instead.
- `equals` equal means `hashCode` equal. The reverse is not required.
- Never change a field used by `hashCode` while the object is a key.
- `ArrayList` beats `LinkedList` almost always: contiguous memory, no node objects.
- Use `ArrayDeque`, not `Stack` or `LinkedList`, for stacks and queues.
- Iterators of `ArrayList` and `HashMap` are fail-fast; `ConcurrentHashMap` iterators are weakly consistent.
- Remove while iterating with `Iterator.remove()` or `removeIf`.
- `Comparator.comparing(...).thenComparing(...)` replaces hand-written compare methods. Never compare with subtraction.
- `List.of`, `Set.of`, `Map.of` are immutable and null-hostile; `List.copyOf` takes a snapshot.
- Streams are lazy and single-use. Only the terminal operation starts work.
- `toMap` needs a merge function for duplicate keys; `groupingBy` takes a downstream collector.
- `Optional` is for return values, not for fields or parameters.
- Since Java 21, `List`, `Deque`, `LinkedHashSet` and `LinkedHashMap` have `getFirst`, `getLast` and `reversed()`.

<a id="jv2-questions"></a>

### Questions

- [JV2.1](#jv2-1) ★★★ When would you use ArrayList and when LinkedList?
- [JV2.2](#jv2-2) ★★★ How does HashMap resize, what are load factor and initial capacity, and how do you presize it?
- [JV2.3](#jv2-3) ★★★ How does HashMap handle collisions?
- [JV2.4](#jv2-4) ★★★ What breaks when a HashMap key is mutable?
- [JV2.5](#jv2-5) ★★ How do you build an LRU cache with LinkedHashMap?
- [JV2.6](#jv2-6) ★★ How do you choose between HashMap, LinkedHashMap and TreeMap?
- [JV2.7](#jv2-7) ★★★ What are fail-fast and weakly consistent iterators, and why do you get ConcurrentModificationException?
- [JV2.8](#jv2-8) ★★★ What is the difference between Comparable and Comparator, and what is the contract?
- [JV2.9](#jv2-9) ★★ What is the difference between List.of, Collections.unmodifiableList and List.copyOf?
- [JV2.10](#jv2-10) ★★★ How do streams work: lazy evaluation, intermediate and terminal operations, short-circuiting?
- [JV2.11](#jv2-11) ★★★ Which collectors do you use most: groupingBy, partitioningBy, toMap, teeing?
- [JV2.12](#jv2-12) ★★★ When do parallel streams hurt?
- [JV2.13](#jv2-13) ★★ How should you use Optional, and what should you avoid?
- [JV2.14](#jv2-14) ★★ Why use ArrayDeque instead of Stack or LinkedList, and how does PriorityQueue work?
- [JV2.15](#jv2-15) ★ What are sequenced collections (Java 21)?

---

<a id="jv2-1"></a>

#### JV2.1 · ★★★ · When would you use `ArrayList` and when `LinkedList`?

> **SHORT ANSWER**
>
> **Use `ArrayList` almost always.** Indexed access is O(1), appending is amortised O(1), and one contiguous array is friendly to the CPU cache.
>
> **`LinkedList` is O(1) to insert only after you already hold the position;** finding the position is O(n), every element is a separate node object, and traversal misses the cache. For queues use `ArrayDeque`.

**DETAILED ANSWER**

`ArrayList` keeps an `Object[]` and grows it by about 50% when it is full, so appends are amortised O(1). Inserting or removing in the middle shifts the elements after it: O(n), but with a very fast `System.arraycopy`. `LinkedList` links nodes with previous and next references. `list.add(i, x)` must first walk to index i, so the call is O(n) too, and each node costs an extra object (about 24 bytes) against about 4 bytes per slot in an array.

The one real use of `LinkedList` is an iterator that is already at the position and inserts or removes many times, and even then `ArrayDeque` or a different design usually wins in measurements.

| Operation | `ArrayList` | `LinkedList` |
|---|---|---|
| `get(i)` | O(1) | O(n) |
| add at the end | O(1) amortised | O(1) |
| add or remove at the front | O(n) | O(1) |
| insert in the middle by index | O(n) | O(n) to find, then O(1) |
| memory per element | small | node object plus two references |

**Follow-ups to expect**

- How does `ArrayList` grow? It allocates a bigger array (about 1.5 times) and copies. Pass an initial capacity if you know the size.
- What is the cost of `ArrayList.remove(0)`? O(n): every element shifts left.

**Watch out.** Saying "LinkedList is faster for insertion" without "once you hold the node" is the classic wrong answer.

**See also:** [JV2.14](#jv2-14)

**Read more:** [ArrayList Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ArrayList.html) · [Collections Framework Overview](https://docs.oracle.com/en/java/javase/25/core/java-collections-framework.html)

---

<a id="jv2-2"></a>

#### JV2.2 · ★★★ · How does `HashMap` resize, what are load factor and initial capacity, and how do you presize it?

> **SHORT ANSWER**
>
> **A `HashMap` starts with 16 buckets and doubles the table when the number of entries passes capacity × load factor (0.75 by default).** Doubling moves the entries into the new table, which costs O(n).
>
> **If you know the size, presize it:** `HashMap.newHashMap(expected)` (Java 19) or `new HashMap<>((int) (expected / 0.75f) + 1)`, to avoid repeated resizing.

**DETAILED ANSWER**

How a key finds its bucket: `hash = key.hashCode()` is spread (`h ^ (h >>> 16)`) so that high bits also matter, then the index is `hash & (capacity - 1)`. That is why the capacity is always a power of two. On a resize every entry is placed again, and each bucket splits into two: entries stay at the same index or move by exactly the old capacity.

The load factor trades memory for speed. A lower value gives fewer collisions and more memory. 0.75 is a good default: do not change it without measuring. The initial capacity is rounded up to a power of two.

A common mistake is `new HashMap<>(1000)` for 1000 entries. The threshold is 0.75 × 1024 = 768, so the map still resizes once. Use `HashMap.newHashMap(1000)`, which does the division for you.

```java
import java.util.HashMap;
import java.util.Map;

public class Main {
    public static void main(String[] args) {
        Map<Integer, String> presized = HashMap.newHashMap(1000);   // Java 19+: capacity computed from the expected size
        for (int i = 0; i < 1000; i++) {
            presized.put(i, "v" + i);
        }
        assert presized.size() == 1000 && presized.get(999).equals("v999");

        int expected = 1000;
        int capacity = (int) (expected / 0.75f) + 1;                  // the older formula
        assert capacity == 1334;                                      // the table will be 2048, so no resize happens
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- Why a power of two? So the index is a cheap bit mask instead of a modulo.
- Does a `HashMap` ever shrink? No. Create a new map if memory matters.

**Watch out.** Rehashing can pause a request in a latency-sensitive path. Presize caches and lookup tables at start-up.

**See also:** [JV2.3](#jv2-3) · [JV2.4](#jv2-4)

**Read more:** [HashMap Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/HashMap.html)

---

<a id="jv2-3"></a>

#### JV2.3 · ★★★ · How does `HashMap` handle collisions?

> **SHORT ANSWER**
>
> **Entries whose keys land in the same bucket form a chain.** Lookup goes to the bucket, then compares keys with `hashCode` and `equals` along the chain.
>
> **Since Java 8 a bucket with 8 or more entries becomes a red-black tree** (if the table has at least 64 buckets; otherwise the table resizes), so the worst case is O(log n), not O(n). The tree shrinks back at 6 entries.

**DETAILED ANSWER**

Different keys can share a bucket because the index uses only some bits of the hash, or because their hash codes are equal. The chain is a linked list of nodes. `get` computes the hash, finds the bucket and walks the chain: it first compares the stored hash, then uses `==` or `equals`.

A tree needs an order. If keys implement `Comparable` the tree uses it. Otherwise it falls back to class names and `System.identityHashCode`, and lookups in a big colliding bucket may have to scan. So a good `hashCode` still matters: with all hash codes equal, a map of n keys degrades to O(log n) per operation at best, and O(n) if the keys are not comparable.

The program uses a key class with a constant hash code. The map still works, only slowly.

```java
import java.util.HashMap;
import java.util.Map;

public class Main {
    record BadKey(int id) {
        @Override
        public int hashCode() {
            return 42;                                              // every key collides
        }
    }

    public static void main(String[] args) {
        Map<BadKey, Integer> map = new HashMap<>();
        for (int i = 0; i < 2_000; i++) {
            map.put(new BadKey(i), i);
        }
        assert map.size() == 2_000;
        assert map.get(new BadKey(1_234)) == 1_234;                  // correct, just slower than with a good hash
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- Can an attacker exploit collisions? Yes, hash-flooding; treeification limits the damage, and string hash codes are deterministic, so limit request sizes and parameter counts.
- Other approaches? Open addressing (linear probing) keeps entries in the table itself. `IdentityHashMap` uses it.

**Watch out.** Equal hash codes do not mean equal objects. `equals` decides.

**See also:** [JV2.2](#jv2-2) · [JV2.4](#jv2-4)

**Read more:** [HashMap source, treeification constants](https://github.com/openjdk/jdk/blob/jdk-25-ga/src/java.base/share/classes/java/util/HashMap.java)

---

<a id="jv2-4"></a>

#### JV2.4 · ★★★ · What breaks when a `HashMap` key is mutable?

> **SHORT ANSWER**
>
> **The entry becomes unreachable.** The map stored the key in the bucket for its old hash code. After a field used by `hashCode` changes, `get` looks in a different bucket and returns `null`, yet the entry is still there, still counted in `size()` and still shown when you iterate.
>
> Use immutable keys: `String`, boxed numbers, records of immutable parts.

**DETAILED ANSWER**

`put` computes the bucket once. Nothing tells the map when the key changes afterwards. The same applies to a `HashSet` element and to a `TreeMap` key whose ordering fields change (the tree is then corrupted). Removing the entry later also fails, so it can leak memory.

Fix it by not mutating keys. If you must change it, remove the entry first, change the key, and put it again. For entities with a database id, base `equals` and `hashCode` on the id, and beware of ids that are assigned only on save.

```java
import java.util.HashMap;
import java.util.Map;

public class Main {
    static final class Key {
        int id;

        Key(int id) {
            this.id = id;
        }

        @Override
        public boolean equals(Object o) {
            return o instanceof Key k && k.id == id;
        }

        @Override
        public int hashCode() {
            return Integer.hashCode(id);
        }
    }

    public static void main(String[] args) {
        Map<Key, String> map = new HashMap<>();
        Key key = new Key(1);
        map.put(key, "value");
        assert "value".equals(map.get(key));

        key.id = 2;                                                  // mutate the key after it is in the map
        assert map.get(key) == null;                                 // looked up in the wrong bucket
        assert map.get(new Key(1)) == null;                          // the old bucket holds a key that no longer equals
        assert map.size() == 1 && map.containsValue("value");        // the entry is still there, unreachable by key
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- Is a `List` a good key? Only if nobody changes it; prefer an immutable copy (`List.copyOf`).
- What about records as keys? Safe when all components are immutable.

**Watch out.** A class that lets callers change fields used in `hashCode` while it sits in a hash collection is a latent bug.

**See also:** [JV2.3](#jv2-3) · [JV2.8](#jv2-8)

**Read more:** [Object.hashCode contract](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Object.html)

---

<a id="jv2-5"></a>

#### JV2.5 · ★★ · How do you build an LRU cache with `LinkedHashMap`?

> **SHORT ANSWER**
>
> **Create the map with access order and override `removeEldestEntry`.** `new LinkedHashMap<>(16, 0.75f, true)` moves an entry to the end whenever it is read or written. When `removeEldestEntry` returns `true`, the oldest (least recently used) entry is dropped.
>
> It is not thread-safe: wrap it with `Collections.synchronizedMap` or use a library such as Caffeine.

**DETAILED ANSWER**

`LinkedHashMap` is a `HashMap` whose entries are also linked in a doubly linked list, in insertion order by default or access order if you ask. After each `put`, the map calls `removeEldestEntry(eldest)`: returning `true` removes it. All operations stay O(1).

```java
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

public class Main {
    static <K, V> Map<K, V> lru(int capacity) {
        return new LinkedHashMap<>(16, 0.75f, true) {
            @Override
            protected boolean removeEldestEntry(Map.Entry<K, V> eldest) {
                return size() > capacity;
            }
        };
    }

    public static void main(String[] args) {
        Map<String, Integer> cache = lru(2);
        cache.put("a", 1);
        cache.put("b", 2);
        cache.get("a");                                              // "a" is now the most recently used
        cache.put("c", 3);                                           // evicts "b"
        assert List.copyOf(cache.keySet()).equals(List.of("a", "c"));
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- Why does `get` change the structure? In access-order mode, a read moves the entry, so concurrent reads are not safe.
- How would you write it from scratch? A `HashMap` from key to node plus a doubly linked list, moving a node to the head on access (an algorithms question).

**Watch out.** In an interview, ask whether thread safety, TTL or statistics are needed. A plain LRU is rarely enough in production.

**See also:** [JV2.6](#jv2-6)

**Read more:** [LinkedHashMap Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/LinkedHashMap.html)

---

<a id="jv2-6"></a>

#### JV2.6 · ★★ · How do you choose between `HashMap`, `LinkedHashMap` and `TreeMap`?

> **SHORT ANSWER**
>
> **`HashMap` for plain lookup (fastest, no order). `LinkedHashMap` when you need insertion or access order. `TreeMap` when you need sorted keys or range queries** (`floorKey`, `ceilingKey`, `subMap`, `headMap`), at O(log n) per operation.
>
> The same split applies to sets: `HashSet`, `LinkedHashSet`, `TreeSet`.

**DETAILED ANSWER**

`TreeMap` is a red-black tree. It orders keys by `Comparable` or by the `Comparator` you give it, and it uses that ordering, not `equals`, to decide whether two keys are the same. A comparator that returns 0 for different objects makes the second one overwrite the first. It does not accept `null` keys with natural ordering.

`NavigableMap` operations are the reason to pick it: the nearest key below or above a value, the first and last entry, and views of a key range. `EnumMap` is the choice when keys are enum constants.

**Follow-ups to expect**

- Which one iterates fastest? `LinkedHashMap` and `HashMap` are about the same; `TreeMap` is slower.
- Is `HashMap` order stable? It is not specified and can change after a resize or between Java versions.

**Watch out.** A `TreeSet` with a comparator that is not consistent with `equals` silently drops elements.

**See also:** [JV2.8](#jv2-8)

**Read more:** [TreeMap Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/TreeMap.html) · [NavigableMap Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/NavigableMap.html)

---

<a id="jv2-7"></a>

#### JV2.7 · ★★★ · What are fail-fast and weakly consistent iterators, and why do you get `ConcurrentModificationException`?

> **SHORT ANSWER**
>
> **Iterators of `ArrayList`, `HashMap` and most classic collections are fail-fast.** The collection counts its structural changes (`modCount`); if the count differs from what the iterator expects, the next call throws `ConcurrentModificationException`. It is a best-effort bug detector, also for single-threaded code.
>
> **Remove during iteration with `iterator.remove()` or `removeIf`.** Concurrent collections have weakly consistent iterators that never throw and may or may not show later changes.

**DETAILED ANSWER**

The typical bug is `for (String s : list) { if (...) list.remove(s); }`. The enhanced for loop uses an iterator behind the scenes, and `list.remove` changes `modCount` behind its back. `Iterator.remove()` and `Collection.removeIf` update the expectation, so they are safe.

`ConcurrentHashMap`, `CopyOnWriteArrayList` and the other `java.util.concurrent` collections do not fail fast. `CopyOnWriteArrayList` iterates over a snapshot; `ConcurrentHashMap` iterators reflect the state at some point at or after their creation.

```java
import java.util.ArrayList;
import java.util.ConcurrentModificationException;
import java.util.Iterator;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<Integer> list = new ArrayList<>(List.of(1, 2, 3, 4, 5, 6));
        try {
            for (Integer n : list) {
                if (n == 2) {
                    list.remove(n);                                  // structural change during iteration
                }
            }
            throw new AssertionError("expected an exception");
        } catch (ConcurrentModificationException expected) {
            // the next call to next() noticed the change
        }

        List<Integer> a = new ArrayList<>(List.of(1, 2, 3, 4, 5, 6));
        for (Iterator<Integer> it = a.iterator(); it.hasNext(); ) {
            if (it.next() % 2 == 0) {
                it.remove();                                         // the safe way
            }
        }
        assert a.equals(List.of(1, 3, 5));

        List<Integer> b = new ArrayList<>(List.of(1, 2, 3, 4, 5, 6));
        b.removeIf(n -> n % 2 == 0);                                 // the shortest safe way
        assert b.equals(List.of(1, 3, 5));
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- Does removing the second-to-last element avoid the exception? Accidentally yes (the loop ends first), which is why such bugs hide in tests.
- Is fail-fast a thread-safety guarantee? No. It only helps detect misuse.

**Watch out.** Do not catch `ConcurrentModificationException` to "handle" it. Fix the iteration.

**See also:** [JV2.9](#jv2-9)

**Read more:** [ConcurrentModificationException Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ConcurrentModificationException.html)

---

<a id="jv2-8"></a>

#### JV2.8 · ★★★ · What is the difference between `Comparable` and `Comparator`, and what is the contract?

> **SHORT ANSWER**
>
> **`Comparable` is the natural order inside the class (`compareTo`). `Comparator` is an order you pass from outside,** so you can have many, and it works for classes you cannot change.
>
> **The contract:** antisymmetric, transitive, and ideally consistent with `equals` (`compare(a, b) == 0` iff `a.equals(b)`), because sorted collections use the order, not `equals`, to identify elements.

**DETAILED ANSWER**

Build comparators with the factory methods: `Comparator.comparing(Person::lastName).thenComparing(Person::firstName).thenComparingInt(Person::age).reversed()`. For nulls use `Comparator.nullsFirst(...)` or `nullsLast(...)`.

Never compare integers by subtraction (`a.x - b.x`): it overflows for large values and breaks the contract. Use `Integer.compare`. A broken comparator can make `Collections.sort` throw "Comparison method violates its general contract!".

```java
import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;
import java.util.TreeSet;

public class Main {
    record Person(String last, String first, Integer age) { }

    public static void main(String[] args) {
        List<Person> people = new ArrayList<>(List.of(
                new Person("Smith", "Ann", 30), new Person("Smith", "Ann", null),
                new Person("Jones", "Bob", 41), new Person("Smith", "Al", 25)));
        people.sort(Comparator.comparing(Person::last)
                .thenComparing(Person::first)
                .thenComparing(Person::age, Comparator.nullsLast(Comparator.reverseOrder())));   // oldest first, null last
        assert people.get(0).last().equals("Jones");
        assert people.get(1).first().equals("Al");
        assert people.get(2).age() == 30 && people.get(3).age() == null;

        int a = Integer.MAX_VALUE;
        int b = -1;
        assert a - b < 0;                                           // subtraction overflows: wrong sign
        assert Integer.compare(a, b) > 0;                           // correct

        TreeSet<String> set = new TreeSet<>(String.CASE_INSENSITIVE_ORDER);
        set.add("Java");
        set.add("JAVA");                                            // the comparator says equal: dropped
        assert set.size() == 1;
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- Which sort does `List.sort` use? A stable merge-based TimSort for objects.
- Can a comparator be inconsistent with `equals`? Yes, `BigDecimal` is the famous case (1.0 and 1.00), but then sorted sets behave differently from hash sets.

**Watch out.** Return `Integer.compare`, never `a - b`.

**See also:** [JV2.4](#jv2-4) · [JV2.6](#jv2-6)

**Read more:** [Comparator Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Comparator.html) · [Comparable Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Comparable.html)

---

<a id="jv2-9"></a>

#### JV2.9 · ★★ · What is the difference between `List.of`, `Collections.unmodifiableList` and `List.copyOf`?

> **SHORT ANSWER**
>
> **`List.of(...)` is a truly immutable list; it rejects `null` and has no backing list.** **`Collections.unmodifiableList(list)` is only a read-only view:** if someone changes the original list, the view changes too. **`List.copyOf(list)` is an immutable snapshot** (and returns the same object if it is already immutable).
>
> The same family exists for `Set.of`, `Map.of`, `Set.copyOf`, `Map.copyOf`.

**DETAILED ANSWER**

Use an immutable copy at a boundary: constructors and getters that hold or return a collection. A getter that returns `unmodifiableList(internal)` lets the caller see later changes, which is often a surprise. `Set.of` and `Map.of` also reject duplicate elements and keys, and their iteration order is deliberately unspecified. Streams offer `Stream.toList()` (Java 16) which returns an unmodifiable list that allows nulls.

```java
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<String> source = new ArrayList<>(List.of("a", "b"));
        List<String> view = Collections.unmodifiableList(source);
        List<String> snapshot = List.copyOf(source);
        source.add("c");
        assert view.size() == 3;                                     // the view follows the source
        assert snapshot.size() == 2;                                 // the snapshot does not
        try {
            snapshot.add("x");
            throw new AssertionError("immutable");
        } catch (UnsupportedOperationException expected) {
            // good
        }
        try {
            List.of("a", null);
            throw new AssertionError("null is rejected");
        } catch (NullPointerException expected) {
            // good
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- Is an immutable list of mutable objects immutable? Only shallowly.
- Why reject `null`? It avoids ambiguity and lets the implementation be compact and safe.

**Watch out.** `contains(null)` on `List.of(...)` throws `NullPointerException`.

**See also:** [JV2.7](#jv2-7)

**Read more:** [Immutable collections: List.of](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/List.html)

---

<a id="jv2-10"></a>

#### JV2.10 · ★★★ · How do streams work: lazy evaluation, intermediate and terminal operations, short-circuiting?

> **SHORT ANSWER**
>
> **A stream is a lazy pipeline.** Intermediate operations (`filter`, `map`, `sorted`) only describe the work; nothing runs until a terminal operation (`collect`, `count`, `findFirst`, `forEach`) pulls the elements through, one at a time.
>
> **Short-circuit operations (`limit`, `findFirst`, `anyMatch`) stop early.** A stream can be consumed only once, and `sorted` or `distinct` are stateful: they need to see many elements.

**DETAILED ANSWER**

Elements flow through the whole pipeline one by one (vertical processing), which is why `peek` shows interleaved output. Because of that, `filter(...).map(...).findFirst()` on a huge source may touch only a few elements. A stream built from a source does not copy it, and the source should not change while the stream runs.

The pipeline below shows laziness: the `peek` counter stays at 3 because `findFirst` stops as soon as it has a match.

```java
import java.util.List;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.stream.Stream;

public class Main {
    public static void main(String[] args) {
        AtomicInteger touched = new AtomicInteger();
        Stream<Integer> pipeline = List.of(1, 2, 3, 4, 5, 6).stream()
                .peek(x -> touched.incrementAndGet())
                .filter(x -> x % 3 == 0)
                .map(x -> x * 10);
        assert touched.get() == 0;                                   // nothing has run yet
        assert pipeline.findFirst().orElseThrow() == 30;
        assert touched.get() == 3;                                   // stopped after the first match

        Stream<Integer> once = Stream.of(1, 2);
        once.count();
        try {
            once.count();
            throw new AssertionError("a stream is single use");
        } catch (IllegalStateException expected) {
            // stream has already been operated upon or closed
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- Stream or loop? Streams for transformation and aggregation, loops for complex control flow, mutation and checked exceptions.
- What does `forEach` on a parallel stream guarantee? No order. Use `forEachOrdered` if you need it.
- Can lambdas have side effects? Avoid them: they must be non-interfering and, in parallel streams, stateless.

**Watch out.** Do not modify the source collection from inside the pipeline.

**See also:** [JV2.11](#jv2-11) · [JV2.12](#jv2-12)

**Read more:** [java.util.stream package summary](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/package-summary.html)

---

<a id="jv2-11"></a>

#### JV2.11 · ★★★ · Which collectors do you use most: `groupingBy`, `partitioningBy`, `toMap`, `teeing`?

> **SHORT ANSWER**
>
> **`groupingBy(classifier, downstream)` builds a `Map<K, List<T>>` (or any downstream result, such as `counting()` or `averagingInt`). `partitioningBy(predicate)` makes a map with the keys `true` and `false`. `toMap(key, value, merge)` builds a map, and throws `IllegalStateException` on a duplicate key unless you pass a merge function.** `teeing` runs two collectors over the same stream and combines the results.

**DETAILED ANSWER**

Downstream collectors are what make `groupingBy` powerful: `groupingBy(Order::customer, summingInt(Order::amount))`, or `groupingBy(Order::customer, mapping(Order::id, toList()))`. Pass a map factory to get a `TreeMap`: `groupingBy(f, TreeMap::new, counting())`. `toMap` produces a `HashMap` with no ordering guarantee; use the four-argument form for a `LinkedHashMap`. `Collectors.toList()` gives no promise about mutability; `stream.toList()` returns an unmodifiable list.

```java
import java.util.List;
import java.util.Map;
import java.util.stream.Collectors;

public class Main {
    record Order(String customer, int amount) { }

    public static void main(String[] args) {
        List<Order> orders = List.of(new Order("acme", 10), new Order("acme", 5), new Order("zed", 7));

        Map<String, Integer> total = orders.stream()
                .collect(Collectors.groupingBy(Order::customer, Collectors.summingInt(Order::amount)));
        assert total.get("acme") == 15 && total.get("zed") == 7;

        Map<Boolean, Long> bigOrSmall = orders.stream()
                .collect(Collectors.partitioningBy(o -> o.amount() >= 7, Collectors.counting()));
        assert bigOrSmall.get(true) == 2 && bigOrSmall.get(false) == 1;

        try {
            orders.stream().collect(Collectors.toMap(Order::customer, Order::amount));   // "acme" twice
            throw new AssertionError("duplicate key");
        } catch (IllegalStateException expected) {
            // Duplicate key acme
        }
        Map<String, Integer> merged = orders.stream()
                .collect(Collectors.toMap(Order::customer, Order::amount, Integer::sum));
        assert merged.equals(total);

        double average = orders.stream().collect(Collectors.teeing(
                Collectors.summingInt(Order::amount), Collectors.counting(), (sum, n) -> (double) sum / n));
        assert Math.abs(average - 22.0 / 3) < 1e-9;
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- How do you get the top item per group? `groupingBy(f, maxBy(comparator))` returns `Optional` values; `collectingAndThen` unwraps them.
- How do you count distinct values per group? `mapping(f, toSet())` then size, with `collectingAndThen`.
- `toMap` or `groupingBy`? `toMap` when each key is unique or you can merge; `groupingBy` when a key has several values.

**Watch out.** `toMap` also throws a `NullPointerException` on a null value.

**See also:** [JV2.10](#jv2-10) · [JV2.12](#jv2-12)

**Read more:** [Collectors Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

---

<a id="jv2-12"></a>

#### JV2.12 · ★★★ · When do parallel streams hurt?

> **SHORT ANSWER**
>
> **Parallel streams hurt on small data, cheap operations, boxed types, ordered or stateful operations, shared mutable state and blocking calls.** Splitting and merging cost more than the work. They all share the common `ForkJoinPool`, so one slow or blocking task stalls every other parallel stream and `CompletableFuture` in the JVM.
>
> Measure first. Use `parallel()` for large, CPU-bound, independent work on a good-to-split source (arrays, `ArrayList`, ranges).

**DETAILED ANSWER**

Reasons in detail. (1) *Overhead*: splitting, scheduling and combining outweigh a few microseconds of work per element. (2) *Source*: `ArrayList` and arrays split well; `LinkedList` and `Stream.iterate` do not. (3) *Boxing*: `Stream<Integer>` allocates; use `IntStream`. (4) *Ordering*: `limit`, `findFirst` and `sorted` on an ordered parallel stream need coordination; `unordered()` can help. (5) *Shared state*: adding to an `ArrayList` from `forEach` is a data race. Collect with `collect` instead, which merges per-thread containers safely. (6) *Blocking I/O* inside the pipeline occupies the shared common pool. (7) *Container CPU limits*: with one CPU there is nothing to parallelise.

```java
import java.util.List;
import java.util.stream.Collectors;
import java.util.stream.IntStream;

public class Main {
    public static void main(String[] args) {
        List<Integer> sequential = IntStream.range(0, 10_000).boxed().collect(Collectors.toList());
        List<Integer> parallel = IntStream.range(0, 10_000).parallel().boxed().collect(Collectors.toList());
        assert sequential.equals(parallel);                          // collect keeps encounter order and is thread-safe

        long sum = IntStream.rangeClosed(1, 1_000_000).parallel().asLongStream().sum();
        assert sum == 500_000_500_000L;                              // reduction with no shared state is safe
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- How do you give a parallel stream its own pool? Submit the whole pipeline to a custom `ForkJoinPool`; it works in practice but is not a documented guarantee.
- Parallel stream or `CompletableFuture`? Streams for CPU-bound data parallelism; futures and an I/O executor (or virtual threads) for blocking calls.

**Watch out.** "Just add `.parallel()`" is the wrong reflex. Benchmark with JMH on realistic data.

**See also:** [JV2.10](#jv2-10) · [JV2.11](#jv2-11)

**Read more:** [Parallelism (Java Tutorials)](https://docs.oracle.com/javase/tutorial/collections/streams/parallelism.html)

---

<a id="jv2-13"></a>

#### JV2.13 · ★★ · How should you use `Optional`, and what should you avoid?

> **SHORT ANSWER**
>
> **Use `Optional` as a return type for "there may be no result".** Chain with `map`, `flatMap`, `filter`, finish with `orElseThrow`, `orElseGet` or `ifPresentOrElse`.
>
> **Do not use it for fields, method parameters or collections** (return an empty collection), and do not call `get()` without checking. `orElse(x)` always evaluates `x`; use `orElseGet(() -> x)` for anything expensive.

**DETAILED ANSWER**

`Optional` makes absence visible in the type. It is not serialisable, and it adds an object, so it does not belong in entities or DTOs. `Optional.of(null)` throws; use `ofNullable`. The short `orElseThrow()` (Java 10) replaces `get()`.

**Follow-ups to expect**

- `orElse` or `orElseGet`? `orElse` builds its argument even when the value is present; `orElseGet` calls the supplier only when needed.
- Should a repository return `Optional`? Yes for single-result lookups. Spring Data does.

**Watch out.** `Optional<Optional<T>>` or `Optional<List<T>>` signals a design problem.

**See also:** [JV2.10](#jv2-10)

**Read more:** [Optional Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Optional.html)

---

<a id="jv2-14"></a>

#### JV2.14 · ★★ · Why use `ArrayDeque` instead of `Stack` or `LinkedList`, and how does `PriorityQueue` work?

> **SHORT ANSWER**
>
> **`ArrayDeque` is the default stack and queue:** O(1) at both ends, no per-element node, no synchronisation, but it forbids `null`. `Stack` and `Vector` are old synchronised classes. **`PriorityQueue` is a binary heap:** `offer` and `poll` are O(log n), `peek` is O(1), and iteration order is not sorted.
>
> Give `PriorityQueue` a comparator for custom order; it is not thread-safe (use `PriorityBlockingQueue`).

**DETAILED ANSWER**

Use `push`, `pop` and `peek` for a stack (`Deque` methods) and `offer`, `poll` for a queue. For the "k largest" pattern keep a min-heap of size k. A `PriorityQueue` does not support fast removal of an arbitrary element (O(n)), and elements with equal priority leave in no guaranteed order.

```java
import java.util.ArrayDeque;
import java.util.Comparator;
import java.util.Deque;
import java.util.PriorityQueue;

public class Main {
    public static void main(String[] args) {
        Deque<Integer> stack = new ArrayDeque<>();
        stack.push(1);
        stack.push(2);
        assert stack.pop() == 2;                                     // last in, first out

        PriorityQueue<Integer> minHeap = new PriorityQueue<>();
        PriorityQueue<Integer> maxHeap = new PriorityQueue<>(Comparator.reverseOrder());
        for (int x : new int[] {5, 1, 4, 2}) {
            minHeap.offer(x);
            maxHeap.offer(x);
        }
        assert minHeap.poll() == 1 && maxHeap.poll() == 5;
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- How do you get the three largest of a million numbers? A min-heap of size 3: O(n log 3).
- Is `PriorityQueue.toString()` sorted? No, it prints the heap array.

**Watch out.** `ArrayDeque.push(null)` throws `NullPointerException`.

**See also:** [JV2.1](#jv2-1)

**Read more:** [ArrayDeque Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ArrayDeque.html) · [PriorityQueue Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/PriorityQueue.html)

---

<a id="jv2-15"></a>

#### JV2.15 · ★ · What are sequenced collections (Java 21)?

> **SHORT ANSWER**
>
> **Java 21 added `SequencedCollection`, `SequencedSet` and `SequencedMap`** for collections with a defined encounter order. They give one API for the first and last element (`getFirst`, `getLast`, `addFirst`, `removeLast`) and a `reversed()` view. `List`, `Deque`, `LinkedHashSet`, `LinkedHashMap` and `SortedSet` implement them.

**DETAILED ANSWER**

Before Java 21 the "last element" of a list was `list.get(list.size() - 1)`, of a `LinkedHashSet` an iteration to the end, and of a `Deque` `getLast`. Now they share a method. `reversed()` is a view, not a copy. Unmodifiable lists throw on `addFirst` and similar calls.

```java
import java.util.LinkedHashSet;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<Integer> list = List.of(1, 2, 3);
        assert list.getFirst() == 1 && list.getLast() == 3;
        assert list.reversed().equals(List.of(3, 2, 1));
        LinkedHashSet<String> set = new LinkedHashSet<>(List.of("x", "y", "z"));
        assert set.getLast().equals("z");
        assert List.copyOf(set.reversed()).equals(List.of("z", "y", "x"));
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- Does `HashSet` implement it? No, it has no defined order.
- Compatibility? Existing code compiles; a custom class that already declares `reversed()` with a different return type can clash.

**Watch out.** `getFirst()` on an empty list throws `NoSuchElementException`.

**See also:** [JV2.1](#jv2-1)

**Read more:** [JEP 431: Sequenced Collections](https://openjdk.org/jeps/431)

<a id="jv2-practice"></a>

### Practice

**Exercise 1: break a HashMap on purpose (20 minutes).** Write a key class with a mutable field, put it in a `HashMap` and a `HashSet`, mutate it, and show what `get`, `contains`, `size` and iteration return. Then fix it with an immutable record. Done when you can explain each result from the bucket index.

**Exercise 2: top three per group (30 minutes).** Given a list of orders, print the three largest orders per customer using `groupingBy`, a downstream `collectingAndThen` and a size-3 `PriorityQueue`. Done when you can do it once with streams and once with plain loops and say which you prefer.

**Exercise 3: cost table from memory (15 minutes).** On paper, write the cost of get, add and remove for `ArrayList`, `LinkedList`, `ArrayDeque`, `HashMap`, `TreeMap`, `PriorityQueue`. Check with the Javadoc. Done when you have no mistakes twice in a row.

<a id="jv2-reading"></a>

### Further reading

- [Collections Framework Overview](https://docs.oracle.com/en/java/javase/25/core/java-collections-framework.html) - the official map of interfaces and implementations
- [Lesson: Collections (Java Tutorials)](https://docs.oracle.com/javase/tutorial/collections/index.html) - interfaces, implementations, algorithms and streams
- [java.util.stream package summary](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/package-summary.html) - laziness, non-interference and reduction rules
- [HashMap Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/HashMap.html) - capacity, load factor and the performance contract
- [JEP 431: Sequenced Collections](https://openjdk.org/jeps/431) - the Java 21 additions
- [Collectors Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html) - every collector with examples

---

<a id="jv3"></a>

## JV3 · Concurrency

[↑ Contents](#contents)

**★★★ Must have.** **How deep to prepare.** The most heavily probed Java topic in senior interviews: expect several questions with live follow-ups. Know the memory model, locks, thread pools, CompletableFuture and virtual threads in depth, and be able to code a producer-consumer pipeline.

<a id="jv3-notes"></a>

### Notes

Every concurrency bug comes from one of three problems. **Atomicity**: a read-modify-write is really several steps. **Visibility**: one thread does not see another thread's write. **Ordering**: the compiler or the CPU runs steps in a different order than you wrote them. Each tool in this topic fixes some of these problems. Name the problem first, then pick the tool.

#### What each tool gives you

| Tool | Atomic | Visible and ordered | Excludes others |
|---|---|---|---|
| `volatile` field | one read or one write | yes | no |
| `synchronized`, `Lock` | the whole block | yes | yes |
| `Atomic*`, `LongAdder` | one variable | yes | no, it is lock-free |
| `final` field | not needed | yes, after the constructor | not needed |
| Immutable object, or data kept in one thread | not needed | by safe publication | not needed |

#### The ladder of choices

Climb only as high as you must.

1. **Do not share.** Use local variables, or keep data inside one thread.
2. **Share immutable data.** Records and objects with only `final` fields need no lock if you publish them safely.
3. **Hand data over.** An executor or a `BlockingQueue` moves work between threads and gives you a happens-before edge.
4. **Use concurrent collections and atomics** for shared maps and counters.
5. **Use a lock** for an invariant that spans several fields. Start with `synchronized`.
6. **Use `volatile` or `VarHandle`** for flags and expert code only.

#### Choosing an executor

| Need | Use | Be careful about |
|---|---|---|
| CPU-bound tasks | Fixed pool, about one thread per core | Do not mix in blocking calls |
| Many blocking I/O tasks | One virtual thread per task, a `Semaphore` to limit | CPU-bound work gets no benefit |
| Bounded work with back-pressure | `ThreadPoolExecutor`, bounded queue, rejection policy | The queue of `newFixedThreadPool` is unbounded |
| Divide and conquer | `ForkJoinPool` | The common pool is shared by the whole JVM |
| Delayed or periodic work | `ScheduledThreadPoolExecutor` | One slow task delays the others |

#### Where Java 25 and later stand

These points were checked on openjdk.org and in the JDK 25 Javadoc.

- Virtual threads are final since Java 21. `synchronized` stopped pinning them in Java 24 (JEP 491).
- Scoped values are final in Java 25 (JEP 506).
- Structured concurrency is still a preview API: fifth preview in Java 25, sixth in 26, seventh in 27 (JEP 533).
- Since Java 25, `CompletableFuture` async methods without an executor always use the common pool.
- `Thread.stop()` always throws `UnsupportedOperationException`.

#### Traps to remember

- A test that passes proves little. Races depend on timing, on the CPU (x86 hides more than ARM) and on the JIT.
- An unbounded queue hides overload until memory runs out. An unbounded thread count does the same.
- A lock protects data, not code. Every access to the shared state must use the same lock.
- Blocking inside a pool that other tasks depend on can stall the whole pool, with no lock involved.

**Example.** Two threads each run `balance++` 100,000 times. The total is often well below 200,000, because `balance++` is read, add, write, and both threads can read the same value. Making the field `volatile` does not help, because visibility is not the problem. `AtomicLong`, `LongAdder` or `synchronized` fix it.

**Watch out.** Do not answer "it depends" to a concurrency question. Say which problem you are solving (atomicity, visibility, ordering, exclusion, limiting load) and then name the tool for it.

**Cheat sheet**

- A data race is two threads touching the same variable, at least one writing, with no happens-before edge between them.
- `volatile` gives visibility and ordering for one variable. It does not make `count++` atomic.
- Happens-before edges: monitor unlock to lock, volatile write to read, `start()`, `join()`, executor submit, `Future.get`, queue put to take, `countDown` to `await`.
- `synchronized` is reentrant and block-scoped. Since JDK 24 it no longer pins virtual threads.
- Call `wait()` in a `while` loop while holding the monitor, and prefer `notifyAll()`.
- `ThreadPoolExecutor` order: core threads first, then the queue, then extra threads up to the maximum, then rejection.
- `newFixedThreadPool` has an unbounded queue and `newCachedThreadPool` allows unbounded threads. Build a `ThreadPoolExecutor` with a bounded queue instead.
- Pool size: CPU-bound about the core count; I/O-bound cores × (1 + wait ÷ compute), capped by the downstream limit.
- Deadlock needs mutual exclusion, hold and wait, no preemption and circular wait. Break one of them, usually with a global lock order.
- `thenApply` is map, `thenCompose` is flatMap, `thenCombine` is zip. Give `*Async` methods your own executor and add `orTimeout`.
- `InterruptedException` clears the flag: rethrow it, or restore it with `Thread.currentThread().interrupt()`.
- In a pool, call `ThreadLocal.remove()` in `finally`. For request context prefer `ScopedValue` (final in Java 25).
- Virtual threads: one per task, never pooled, limit with a `Semaphore`, no time slicing for CPU loops.
- Structured concurrency is still a preview API in Java 27: do not build production code on it.
- Amdahl's law: speed-up is at most 1 ÷ ((1 − p) + p ÷ n). The serial part sets the ceiling.

<a id="jv3-questions"></a>

### Questions

- [JV3.1](#jv3-1) ★★ What are the Java thread states, and how do Thread, Runnable and Callable differ?
- [JV3.2](#jv3-2) ★★★ What does the Java Memory Model guarantee for volatile, and what does it not guarantee?
- [JV3.3](#jv3-3) ★★★ What does happens-before mean, which rules create it, and why do compilers and CPUs reorder code?
- [JV3.4](#jv3-4) ★ What is false sharing, and how do you avoid it?
- [JV3.5](#jv3-5) ★★ How does synchronized work (monitor, reentrancy, what it locks), and why must wait() be called in a loop?
- [JV3.6](#jv3-6) ★★★ When would you choose synchronized, ReentrantLock or StampedLock?
- [JV3.7](#jv3-7) ★★★ How do atomic classes and CAS work, what is the ABA problem, and when is LongAdder better than AtomicLong?
- [JV3.8](#jv3-8) ★★★ What is safe publication, and how does immutability help?
- [JV3.9](#jv3-9) ★★★ What is a deadlock, how do you detect it, and how do you prevent it?
- [JV3.10](#jv3-10) ★★★ How does ThreadPoolExecutor work, and how do you size a pool?
- [JV3.11](#jv3-11) ★★★ How do Future and CompletableFuture differ, and how do you compose, handle errors and set timeouts?
- [JV3.12](#jv3-12) ★★ Which executor does CompletableFuture use by default, and why does that matter?
- [JV3.13](#jv3-13) ★★ How do CountDownLatch, CyclicBarrier, Semaphore and Phaser differ?
- [JV3.14](#jv3-14) ★★★ How do you build a producer-consumer pipeline with a BlockingQueue?
- [JV3.15](#jv3-15) ★★★ How does ConcurrentHashMap stay thread-safe, and what can go wrong inside computeIfAbsent?
- [JV3.16](#jv3-16) ★★ What is a ThreadLocal, how does it leak in thread pools, and what replaces it?
- [JV3.17](#jv3-17) ★★★ How are virtual threads scheduled, what is pinning, and when should you not use them?
- [JV3.18](#jv3-18) ★ What are structured concurrency and scoped values, and what is their status?
- [JV3.19](#jv3-19) ★★ How should you handle interrupts and cancel work properly?
- [JV3.20](#jv3-20) ★★ What are the ForkJoinPool and work stealing, and what does Amdahl's law say about parallel speed-up?
- [JV3.21](#jv3-21) ★★ How do you find and test a race condition?

---

<a id="jv3-1"></a>

#### JV3.1 · ★★ · What are the Java thread states, and how do `Thread`, `Runnable` and `Callable` differ?

> **SHORT ANSWER**
>
> **A thread is `NEW`, `RUNNABLE`, `BLOCKED`, `WAITING`, `TIMED_WAITING` or `TERMINATED`.** `BLOCKED` means waiting to enter a `synchronized` block. `WAITING` and `TIMED_WAITING` mean waiting for another thread (`wait`, `join`, `park`, `sleep`).
>
> **`Runnable` is a task that returns nothing. `Callable` returns a value and may throw a checked exception.** `Thread` is only the worker that runs a task: give tasks to an executor instead of extending `Thread`.

**DETAILED ANSWER**

The states are JVM states, not operating-system states, and `getState()` is meant for monitoring. The state can change right after you read it, so never use it for control flow.

| State | Meaning | Typical cause |
|---|---|---|
| `NEW` | Created, `start()` not called yet | `new Thread(task)` |
| `RUNNABLE` | Running, or ready and waiting for a CPU | Also a thread inside a native call such as a socket read |
| `BLOCKED` | Waiting for a monitor lock | Entering a `synchronized` block that another thread holds |
| `WAITING` | Waiting with no time limit | `Object.wait()`, `Thread.join()`, `LockSupport.park()` |
| `TIMED_WAITING` | Waiting with a time limit | `sleep`, `wait(ms)`, `join(ms)`, `tryLock(timeout)` |
| `TERMINATED` | `run()` finished or threw | The thread cannot be started again |

`ReentrantLock`, `CountDownLatch`, `Condition.await` and `Future.get` all wait through `LockSupport.park()`, so a thread waiting for them is `WAITING`, not `BLOCKED`. Only `synchronized` gives `BLOCKED`. In a thread dump this tells you which kind of contention you have.

**Thread, Runnable and Callable**

- `Runnable.run()` returns `void` and cannot throw a checked exception.
- `Callable<V>.call()` returns a `V` and may throw `Exception`. You submit it to an `ExecutorService` and receive a `Future<V>`. `get()` returns the value, or throws `ExecutionException` with your exception as the cause.
- `Thread` is a worker. Extending it ties your task to one thread and prevents reuse. `start()` may be called once (a second call throws `IllegalThreadStateException`). Calling `run()` directly just runs the code on the current thread.
- `FutureTask` is both a `Runnable` and a `Future`. It is the bridge that executors use.
- Since Java 21 you can build threads with `Thread.ofPlatform()` and `Thread.ofVirtual()`, or call `Thread.startVirtualThread(task)`.

An uncaught exception ends only the thread it happens in. With `execute(Runnable)` the pool prints it and replaces the worker. With `submit(...)` the exception is stored in the `Future` and is silently lost if nobody calls `get()`.

**Example.** The program below drives threads into `BLOCKED`, `WAITING` and `TIMED_WAITING` and checks each state. It polls with a deadline, so it cannot hang. The `Callable` that throws an `IOException` shows how a checked exception reaches the caller.

```java
import java.io.IOException;
import java.util.concurrent.*;

public class Main {
    static void awaitState(Thread t, Thread.State want) throws InterruptedException {
        long deadline = System.nanoTime() + TimeUnit.SECONDS.toNanos(5);
        while (t.getState() != want) {
            if (System.nanoTime() > deadline) throw new AssertionError("never reached " + want);
            Thread.sleep(5);
        }
    }

    static Thread daemon(Runnable r) {
        Thread t = new Thread(r);
        t.setDaemon(true);
        return t;
    }

    public static void main(String[] args) throws Exception {
        Object monitor = new Object();
        Thread blocked = daemon(() -> { synchronized (monitor) { } });
        assert blocked.getState() == Thread.State.NEW;
        synchronized (monitor) {
            blocked.start();
            awaitState(blocked, Thread.State.BLOCKED);       // main owns the monitor
        }
        blocked.join(5000);
        assert blocked.getState() == Thread.State.TERMINATED;

        CountDownLatch never = new CountDownLatch(1);
        Thread waiting = daemon(() -> {
            try { never.await(); } catch (InterruptedException e) { /* leave */ }
        });
        waiting.start();
        awaitState(waiting, Thread.State.WAITING);           // park() without a timeout
        waiting.interrupt();

        Thread sleeping = daemon(() -> {
            try { Thread.sleep(60_000); } catch (InterruptedException e) { /* leave */ }
        });
        sleeping.start();
        awaitState(sleeping, Thread.State.TIMED_WAITING);    // sleep, or wait with a timeout
        sleeping.interrupt();

        try (ExecutorService pool = Executors.newSingleThreadExecutor()) {
            Future<Integer> ok = pool.submit(() -> 6 * 7);   // Callable: returns a value
            Future<Integer> bad = pool.submit(() -> { throw new IOException("disk"); });
            assert ok.get(5, TimeUnit.SECONDS) == 42;
            try {
                bad.get(5, TimeUnit.SECONDS);
                assert false;
            } catch (ExecutionException e) {
                assert e.getCause() instanceof IOException;  // a checked exception arrives here
            }
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Watch out.** `RUNNABLE` does not mean "using CPU". A thread blocked in a native socket read is reported as `RUNNABLE` in a thread dump. When you read a dump, look at the top stack frame, not only at the state.

**See also:** [JV3.5](#jv3-5) · [JV3.9](#jv3-9)

**Read more:** [Thread.State Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.State.html) · [Java Tutorials: Concurrency](https://docs.oracle.com/javase/tutorial/essential/concurrency/)

---

<a id="jv3-2"></a>

#### JV3.2 · ★★★ · What does the Java Memory Model guarantee for `volatile`, and what does it not guarantee?

> **SHORT ANSWER**
>
> **`volatile` guarantees visibility and ordering, not atomicity of compound actions.** A write to a volatile field happens-before every later read of it, so the reader sees the new value and everything the writer did before that write. Reads and writes of `long` and `double` also become atomic.
>
> It does not make `count++` or check-then-act atomic, and it gives no mutual exclusion. Use it for flags and for publishing. Use atomics or a lock for read-modify-write.

**DETAILED ANSWER**

Without `volatile`, a thread may keep a field in a register or a store buffer, and the compiler and CPU may reorder instructions. The JIT can even move a read out of a loop, so `while (!stop) { }` may spin forever when `stop` is a plain field. The Java Memory Model (JMM, JLS chapter 17) defines happens-before edges that say what one thread is guaranteed to see of another thread's actions.

**What `volatile` gives you**

- **Visibility.** Once thread A writes a volatile field, any thread that later reads it sees that value or a newer one.
- **Ordering.** Plain writes made before the volatile write are visible to a thread that reads the new value. A volatile write works like a release, and a volatile read like an acquire.
- **Atomic 64-bit access.** The JLS (17.7) allows a plain `long` or `double` to be written as two 32-bit halves. A volatile one is always atomic. Mainstream 64-bit JVMs rarely tear plain values, but the language does not promise it.

**What it does not give you**

- **Atomic read-modify-write.** `count++` is read, add, write. Two threads can both read 5 and both write 6.
- **Mutual exclusion.** Two threads can run the same block at the same time.
- **Consistency across fields, or inside the object.** A `volatile` reference makes only the reference volatile. A `volatile int[]` does not make the elements volatile. Use `AtomicIntegerArray` for that.

**Double-checked locking** for a lazy singleton needs the field to be `volatile`. Without it, another thread can see a non-null reference to an object whose fields it cannot see yet. The exception is an object whose fields are all `final`: the final-field rules (JLS 17.5) make that case safe.

**Example.** A stop flag is a correct use, because one thread writes and the others only read. A counter is a wrong use, because the update is a read-modify-write. The program prints how many updates the volatile counter lost, but asserts only what is always true.

```java
import java.util.concurrent.atomic.AtomicInteger;

public class Main {
    static class Worker implements Runnable {
        private volatile boolean running = true;        // one writer, many readers: correct use
        void stop() { running = false; }
        public void run() {
            while (running) Thread.onSpinWait();
        }
    }

    static volatile int volatileCount;                  // wrong tool for counting
    static final AtomicInteger atomicCount = new AtomicInteger();

    public static void main(String[] args) throws Exception {
        Worker w = new Worker();
        Thread t = new Thread(w);
        t.setDaemon(true);
        t.start();
        Thread.sleep(50);
        w.stop();                                       // the worker is guaranteed to see this
        t.join(5000);
        assert !t.isAlive();

        Thread[] threads = new Thread[4];
        for (int i = 0; i < threads.length; i++) {
            threads[i] = new Thread(() -> {
                for (int n = 0; n < 100_000; n++) {
                    volatileCount++;                    // read, add, write: three steps
                    atomicCount.incrementAndGet();      // one atomic step
                }
            });
            threads[i].setDaemon(true);
            threads[i].start();
        }
        for (Thread x : threads) x.join(20_000);
        assert atomicCount.get() == 400_000;            // always exact
        assert volatileCount <= 400_000;                // updates can be lost, never invented
        System.out.println("volatile=" + volatileCount + " atomic=" + atomicCount.get());
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- Is `volatile` enough for a counter? No. `count++` loses updates. Use `AtomicInteger`, `LongAdder` or a lock.
- Why does double-checked locking need `volatile`? Without it the reference can become visible before the fields of the new object, so a thread may use a half-built object.
- `volatile` or `synchronized`? `volatile` gives visibility and ordering for one variable and never blocks. `synchronized` also gives mutual exclusion and makes a group of actions atomic.

**Watch out.** `volatile` on a reference does not make the object thread-safe. If several threads change a `volatile List`, the list itself must be thread-safe.

**Sample wording.** "`volatile` fixes visibility and ordering, not atomicity. For a counter I would use `LongAdder` or `AtomicLong`."

**See also:** [JV3.3](#jv3-3) · [JV3.7](#jv3-7) · [JV3.8](#jv3-8)

**Read more:** [JLS 17.4 The Java Memory Model](https://docs.oracle.com/javase/specs/jls/se25/html/jls-17.html) · [Using JDK 9 Memory Order Modes (Doug Lea)](https://gee.cs.oswego.edu/dl/html/j9mm.html)

---

<a id="jv3-3"></a>

#### JV3.3 · ★★★ · What does happens-before mean, which rules create it, and why do compilers and CPUs reorder code?

> **SHORT ANSWER**
>
> **Happens-before is the memory model's visibility rule: if action A happens-before action B, then B sees everything A did.** Edges come from program order, monitor unlock then lock, volatile write then read, `Thread.start()`, `join()`, and the hand-offs in `java.util.concurrent` such as submit, `Future.get`, queue put and take.
>
> **Without an edge, a write and a read form a data race.** Compilers and CPUs may then reorder freely.

**DETAILED ANSWER**

The JLS (17.4.5) says that if A happens-before B, then A is visible to B and ordered before it. This is about visibility, not about the clock. Two actions can overlap in time and still have an edge, and two actions without an edge can be reordered even if A "ran first".

| Edge | What it guarantees |
|---|---|
| Program order | Each action in a thread happens-before the later actions of that thread |
| Monitor | Unlock happens-before every later lock of the same monitor |
| Volatile | A write happens-before every later read of that field |
| Thread start | `start()` happens-before every action in the new thread |
| Thread end | All actions of a thread happen-before another thread's successful `join()` |
| Interrupt | `interrupt()` happens-before the interrupted thread notices it |
| Transitivity | If A happens-before B and B happens-before C, then A happens-before C |
| Library hand-offs | Submit to an executor, then the task, then `Future.get`; `put` then `take`; `countDown` then `await`; `release` then `acquire` |

**Data race.** Two accesses to the same variable, at least one a write, with no happens-before edge between them. If a program has no data race, it behaves as if every action ran one after the other (sequential consistency). If it has a race, the JMM allows surprising results: stale values, or writes that other threads see in a different order.

**Why reordering happens**

- The JIT compiler may move, merge or hoist reads and writes when a single thread cannot tell the difference. Hoisting a read out of a loop is the classic case.
- A CPU keeps writes in a store buffer before they reach the cache, so a later read can complete before an earlier write is visible to other cores. Cores also see writes at different times.

The store-buffer example shows it. With plain fields, both threads can read 0, and real CPUs do produce this. If `x` and `y` are `volatile`, it is impossible.

```text
Thread 1:  x = 1;  r1 = y;      Thread 2:  y = 1;  r2 = x;
Plain fields: r1 == 0 and r2 == 0 is allowed. Volatile x and y: it is not.
```

**Piggybacking.** Because happens-before is transitive, a plain write made before a volatile write is visible to a thread that reads the new volatile value. The program shows this, plus the edges from `start()`, `join()` and an executor.

```java
import java.util.concurrent.*;

public class Main {
    static int data;                          // plain field: no volatile, no lock
    static volatile boolean ready;            // volatile flag
    static int result;                        // plain field, published by join()

    public static void main(String[] args) throws Exception {
        Thread reader = new Thread(() -> {
            long deadline = System.nanoTime() + 5_000_000_000L;
            while (!ready) {                  // volatile read
                if (System.nanoTime() > deadline) return;   // never hang the demo
                Thread.onSpinWait();
            }
            result = data + 1;                // data == 42 is guaranteed here
        });
        reader.setDaemon(true);
        reader.start();                       // start() happens-before the reader's actions
        data = 42;                            // plain write ...
        ready = true;                         // ... published by the volatile write
        reader.join(10_000);                  // reader's actions happen-before join() returns
        assert !reader.isAlive();
        assert result == 43;                  // visible with no further synchronisation

        // An executor hand-off is an edge too: submit, then the task, then Future.get
        int[] box = new int[1];
        try (ExecutorService pool = Executors.newSingleThreadExecutor()) {
            box[0] = 7;                                         // before submit()
            Future<Integer> f = pool.submit(() -> box[0] * 6);  // the task sees 7
            assert f.get(5, TimeUnit.SECONDS) == 42;
            Future<?> g = pool.submit(() -> { box[0] = 99; });  // write inside the task ...
            g.get(5, TimeUnit.SECONDS);
            assert box[0] == 99;                                // ... visible after get()
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- What is the difference between a data race and a race condition? A data race is a memory-model term: unordered conflicting accesses. A race condition is a logic bug that depends on timing. You can have one without the other.
- Does `synchronized` give visibility as well as exclusion? Yes. The unlock-then-lock edge makes everything done inside the block visible to the next thread that locks the same monitor.
- Is `Thread.sleep()` a happens-before edge? No. A test that sleeps and then "works" is only lucky.

**Watch out.** "I never saw it fail" is not evidence. x86 hides many races, ARM hardware (Apple silicon, AWS Graviton) is weaker, and the JIT only optimises hot code after warm-up. Adding `System.out.println` can even hide a race, because the stream takes a lock.

**See also:** [JV3.2](#jv3-2) · [JV3.8](#jv3-8) · [JV3.21](#jv3-21)

**Read more:** [JLS chapter 17: Threads and Locks](https://docs.oracle.com/javase/specs/jls/se25/html/jls-17.html) · [Memory Consistency Properties in java.util.concurrent](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/package-summary.html) · [Java Memory Model Pragmatics (Shipilev)](https://shipilev.net/blog/2014/jmm-pragmatics/)

---

<a id="jv3-4"></a>

#### JV3.4 · ★ · What is false sharing, and how do you avoid it?

> **SHORT ANSWER**
>
> **False sharing is when threads write to different variables that sit on the same CPU cache line, so the line bounces between cores.** The code is correct but slow, because every write invalidates the other core's copy.
>
> Keep hot variables that different threads write on separate cache lines: pad them, space array slots apart, keep state per thread (as `LongAdder` does), or use the JDK-internal `@Contended`.

**DETAILED ANSWER**

CPUs keep their caches coherent one cache line at a time. A line is commonly 64 bytes on x86. On an Apple silicon Mac, `sysctl hw.cachelinesize` reports 128. To write a variable, a core must own the whole line. If two threads write two different variables that share a line, the line moves back and forth between the cores. No data is shared, but the threads still slow each other down. True sharing means the threads touch the same variable, and padding cannot help there.

**Where it shows up**

- An array of per-thread counters or statistics, where thread `i` writes slot `i`.
- Two fields in one object that different threads write, such as the head and tail of a queue.
- Symptoms: throughput does not grow when you add threads, and CPU use is high. On Linux, `perf c2c` can show cache lines contended between cores.

**How to avoid it**

- Space the slots in an array apart, for example one slot every 16 `long`s (128 bytes).
- Keep per-thread state and combine it later. `LongAdder` does this, and its cells are padded with `@Contended`. `ConcurrentHashMap` pads its size counters the same way.
- `@Contended` is a JDK-internal annotation. For your own classes the JVM honours it only with `-XX:-RestrictContended`, so application code normally pads by hand.
- Do not rely on padding fields in a class: HotSpot may reorder fields. Arrays with spaced slots are more reliable.

The program increments two slots of an `AtomicLongArray` from two threads. Slots 0 and 1 share a cache line, and slots 0 and 32 do not. It prints both times and asserts only the final counts, because timing differs on every machine. On an Apple silicon laptop the adjacent case took about twice as long.

```java
import java.util.concurrent.atomic.AtomicLongArray;

public class Main {
    /** Two threads each increment their own slot; returns elapsed milliseconds. */
    static long run(int slotA, int slotB, int n) throws Exception {
        AtomicLongArray slots = new AtomicLongArray(64);
        Thread a = new Thread(() -> { for (int i = 0; i < n; i++) slots.incrementAndGet(slotA); });
        Thread b = new Thread(() -> { for (int i = 0; i < n; i++) slots.incrementAndGet(slotB); });
        a.setDaemon(true);
        b.setDaemon(true);
        long start = System.nanoTime();
        a.start();
        b.start();
        a.join(30_000);
        b.join(30_000);
        long ms = (System.nanoTime() - start) / 1_000_000;
        assert !a.isAlive() && !b.isAlive();
        assert slots.get(slotA) == n && slots.get(slotB) == n;     // results, not timing
        return ms;
    }

    public static void main(String[] args) throws Exception {
        run(0, 1, 1_000_000);                       // warm-up
        long adjacent = run(0, 1, 30_000_000);      // 8 bytes apart: same cache line
        long spaced = run(0, 32, 30_000_000);       // 256 bytes apart: different lines
        System.out.println("adjacent=" + adjacent + " ms, spaced=" + spaced + " ms");
    }
}
```
*tested: compiled and run*

**Watch out.** Measure before you pad (JMH, or a profiler). Padding costs memory, and it does nothing for contention on one shared variable.

**See also:** [JV3.7](#jv3-7)

**Read more:** [Striped64 source in OpenJDK (padding with @Contended)](https://github.com/openjdk/jdk/blob/jdk-25-ga/src/java.base/share/classes/java/util/concurrent/atomic/Striped64.java)

---

<a id="jv3-5"></a>

#### JV3.5 · ★★ · How does `synchronized` work (monitor, reentrancy, what it locks), and why must `wait()` be called in a loop?

> **SHORT ANSWER**
>
> **Every object has a monitor. `synchronized` takes it on entry and releases it on exit, even when an exception is thrown.** One thread holds it at a time, the same thread may enter again (reentrancy), and unlock-then-lock is a happens-before edge, so changes are visible.
>
> **Call `wait()` in a `while` loop that rechecks the condition**, because a thread can wake up spuriously or find that the condition changed again. Hold the monitor, and prefer `notifyAll()`.

**DETAILED ANSWER**

**What gets locked.** A `synchronized` instance method locks `this`. A `static synchronized` method locks the `Class` object. A block locks the object in the parentheses. These are different monitors, so an instance method and a static method do not exclude each other.

**Reentrancy.** The monitor remembers its owner and a hold count. A thread that already owns it can enter again without blocking. That is why a `synchronized` method can call another `synchronized` method of the same object, or `super.method()`, without deadlocking on itself.

**Classic mistakes**

- Locking on an object that changes, such as a field you later reassign, or on `new Object()` created per call. Nothing is excluded.
- Locking on a `String` literal or a boxed `Integer`. Other code may share the same object.
- Locking on `this` when outside code can also lock it. A private lock object is safer.

**wait and notify.** You must own the monitor, or you get `IllegalMonitorStateException`. `wait()` releases the monitor and joins the wait set. After it wakes up it must get the monitor back before it returns. A thread leaves the wait set because of `notify`, `notifyAll`, an interrupt, a timeout, or a spurious wake-up, which the JLS (17.2.1) permits. So always write `while (!condition) wait();`, and test the condition and call `wait` inside the same `synchronized` block. Otherwise a notification can arrive between the test and the wait and be lost.

`notify()` wakes one arbitrary waiter. If producers and consumers wait on the same monitor, it can wake the wrong kind, and nobody makes progress. `notifyAll()` is the safe default. A `ReentrantLock` with two `Condition` objects (`notFull`, `notEmpty`) avoids waking the wrong threads.

Since JDK 24 a virtual thread that waits in `wait()` or blocks to enter a monitor is unmounted (JEP 491). Before JDK 24 it kept its carrier thread. In new code, prefer a `BlockingQueue` over hand-written wait and notify.

**Example.** A bounded buffer with `wait` and `notifyAll`, the classic whiteboard exercise. The checks at the end show reentrancy and the exception for a thread that does not own the monitor.

```java
import java.util.ArrayDeque;

public class Main {
    static class Buffer<T> {
        private final ArrayDeque<T> items = new ArrayDeque<>();
        private final int capacity;

        Buffer(int capacity) { this.capacity = capacity; }

        synchronized void put(T item) throws InterruptedException {
            while (items.size() == capacity) wait();     // loop: re-check after every wake-up
            items.add(item);
            notifyAll();                                 // producers and consumers share one wait set
        }

        synchronized T take() throws InterruptedException {
            while (items.isEmpty()) wait();
            T item = items.remove();
            notifyAll();
            return item;
        }
    }

    public static void main(String[] args) throws Exception {
        Buffer<Integer> buffer = new Buffer<>(2);
        long[] sum = new long[1];
        Thread producer = new Thread(() -> {
            try {
                for (int i = 1; i <= 1000; i++) buffer.put(i);
                buffer.put(-1);                          // poison pill: no more items
            } catch (InterruptedException e) { Thread.currentThread().interrupt(); }
        });
        Thread consumer = new Thread(() -> {
            try {
                for (int v; (v = buffer.take()) != -1; ) sum[0] += v;
            } catch (InterruptedException e) { Thread.currentThread().interrupt(); }
        });
        producer.setDaemon(true);
        consumer.setDaemon(true);
        producer.start();
        consumer.start();
        producer.join(10_000);
        consumer.join(10_000);
        assert !producer.isAlive() && !consumer.isAlive();
        assert sum[0] == 500_500;                        // join() makes sum[0] visible

        Object lock = new Object();
        synchronized (lock) {
            synchronized (lock) { assert Thread.holdsLock(lock); }   // reentrant: no self-deadlock
            assert Thread.holdsLock(lock);               // still held after the inner block
        }
        assert !Thread.holdsLock(lock);
        try {
            lock.notify();                               // not the owner of the monitor
            assert false;
        } catch (IllegalMonitorStateException expected) { }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Watch out.** With `if` instead of `while`, the buffer breaks as soon as there are two consumers. Both wake up after one `notifyAll()`, the first takes the item, and the second calls `remove()` on an empty queue. The bug does not need a spurious wake-up.

**See also:** [JV3.6](#jv3-6) · [JV3.14](#jv3-14)

**Read more:** [JLS 17.2 Wait Sets and Notification](https://docs.oracle.com/javase/specs/jls/se25/html/jls-17.html) · [JEP 491: Synchronize Virtual Threads without Pinning](https://openjdk.org/jeps/491)

---

<a id="jv3-6"></a>

#### JV3.6 · ★★★ · When would you choose `synchronized`, `ReentrantLock` or `StampedLock`?

> **SHORT ANSWER**
>
> **`synchronized` by default.** It is simple, block-scoped, released automatically, and well optimised by the JVM.
>
> **`ReentrantLock`** when you need `tryLock` with a timeout, interruptible waiting, fairness, several `Condition`s, or locking that does not follow block structure.
>
> **`StampedLock`** for read-mostly data with short reads: an optimistic read takes no lock. It is not reentrant and has no conditions.
>
> Move away from `synchronized` only when you can name the feature you miss.

**DETAILED ANSWER**

Prefer higher-level tools first: immutable objects, `ConcurrentHashMap`, atomics and queues. Use a lock only for an invariant that spans several fields. Do not switch locks to gain speed. The JVM optimises `synchronized` heavily, so measure before you change anything.

| Feature | `synchronized` | `ReentrantLock` | `StampedLock` |
|---|---|---|---|
| Release | Automatic at block end | Manual, in `finally` | Manual, in `finally` |
| Reentrant | Yes | Yes | No: a second acquire by the same thread blocks itself |
| Timeout or interrupt | No | `tryLock(time)`, `lockInterruptibly()` | Timed and interruptible variants |
| Fairness | No | Optional, costs throughput | No |
| Conditions | One wait set (`wait`, `notify`) | Many `Condition` objects | None |
| Read and write modes | No | Separate `ReentrantReadWriteLock` | Built in, plus optimistic read |
| Virtual threads | Pinned while blocked on JDK 21 to 23, not since 24 | Parks, does not pin | Parks, does not pin |

**ReentrantLock details.** Put `lock()` before the `try`, and `unlock()` in `finally`. A fair lock grants the lock to the longest-waiting thread, which avoids starvation but can be much slower. A plain `tryLock()` ignores fairness and takes a free lock at once. `tryLock(timeout)` is the usual way to break the "hold and wait" condition of a deadlock.

**StampedLock details.** An optimistic read returns a stamp without taking a lock. You copy the fields into local variables, then call `validate(stamp)`. If a writer got in meanwhile, `validate` returns false: take a real read lock and read again. Until you validate, the values may be inconsistent, so do not act on them. The Javadoc calls the optimistic mode "inherently fragile" and says the class is for internal utilities. `ReentrantReadWriteLock` is simpler, but it cannot upgrade a read lock to a write lock.

**Example.** A point that is read often and moved rarely.

```java
class Point {
    private final StampedLock sl = new StampedLock();
    private double x, y;

    double distanceFromOrigin() {
        long stamp = sl.tryOptimisticRead();         // no lock is taken
        double cx = x, cy = y;                       // copy into locals first
        if (!sl.validate(stamp)) {                   // a writer got in: read again, safely
            stamp = sl.readLock();
            try { cx = x; cy = y; } finally { sl.unlockRead(stamp); }
        }
        return Math.hypot(cx, cy);
    }

    void move(double dx, double dy) {
        long stamp = sl.writeLock();
        try { x += dx; y += dy; } finally { sl.unlockWrite(stamp); }
    }
}
```

The program checks the features that `synchronized` lacks: a timed `tryLock` that gives up, reentrancy with a hold count, and an optimistic stamp that stops validating after a write.

```java
import java.util.concurrent.*;
import java.util.concurrent.locks.*;

public class Main {
    static double value = 1.0;

    public static void main(String[] args) throws Exception {
        ReentrantLock lock = new ReentrantLock();
        CountDownLatch held = new CountDownLatch(1);
        CountDownLatch release = new CountDownLatch(1);
        Thread holder = new Thread(() -> {
            lock.lock();
            try {
                held.countDown();
                release.await();                         // keep the lock until told to leave
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
            } finally {
                lock.unlock();                           // always in finally
            }
        });
        holder.setDaemon(true);
        holder.start();
        assert held.await(5, TimeUnit.SECONDS);
        assert !lock.tryLock(100, TimeUnit.MILLISECONDS);    // timed attempt gives up
        release.countDown();
        holder.join(5000);

        assert lock.tryLock(5, TimeUnit.SECONDS);            // free now
        lock.lock();                                         // reentrant: same thread again
        assert lock.getHoldCount() == 2 && lock.isHeldByCurrentThread();
        lock.unlock();
        lock.unlock();
        assert !lock.isLocked();

        StampedLock sl = new StampedLock();
        long stamp = sl.tryOptimisticRead();                 // no lock is taken
        double copy = value;                                 // copy into a local first
        assert sl.validate(stamp);                           // nobody wrote: the copy is consistent
        long w = sl.writeLock();
        value = 2.0;
        sl.unlockWrite(w);
        assert !sl.validate(stamp);                          // a writer got in: discard the copy
        assert copy == 1.0 && value == 2.0;
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- Is `ReentrantLock` faster than `synchronized`? Not by default. They perform alike in most programs. Choose by features.
- Why must `unlock()` be in `finally`? If the code throws, the lock would stay held forever. `synchronized` releases itself, so it cannot have this bug.
- When would you use a read-write lock? When reads are many, long and common, and writes are rare. Often an immutable snapshot behind a `volatile` reference is simpler.

**Watch out.** With `ReentrantLock` and `StampedLock`, a missing `unlock` in a `finally` block is the classic bug. With `StampedLock`, calling a method that locks again on the same thread is a self-deadlock, because it is not reentrant.

**See also:** [JV3.5](#jv3-5) · [JV3.9](#jv3-9) · [JV3.17](#jv3-17)

**Read more:** [ReentrantLock Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/locks/ReentrantLock.html) · [StampedLock Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/locks/StampedLock.html)

---

<a id="jv3-7"></a>

#### JV3.7 · ★★★ · How do atomic classes and CAS work, what is the ABA problem, and when is `LongAdder` better than `AtomicLong`?

> **SHORT ANSWER**
>
> **An atomic class does a read-modify-write with one hardware compare-and-swap (CAS) instruction.** `compareAndSet(expected, new)` changes the value only if it still equals `expected`, so you loop until it succeeds. No lock is held, so no thread can block the others.
>
> **CAS compares values, not history (ABA), and a hot `AtomicLong` makes every thread retry.** Use a stamp for ABA, and `LongAdder` for a counter that many threads increment.

**DETAILED ANSWER**

A CAS loop reads the current value, computes the new one, and tries to swap. If another thread changed the value in between, the swap fails and you start again. That is lock-free: some thread always makes progress, and a thread that is paused holds nothing. `AtomicInteger.incrementAndGet()` is exactly this loop, or a single `lock xadd` instruction on x86.

**The ABA problem.** CAS only checks "is it still A?". If another thread changed A to B and back to A, the CAS succeeds, although the state moved on. For a plain counter that is harmless. For a lock-free stack or a pointer it can corrupt the structure, because the node you remember may have been popped, reused and pushed back. Fix it by adding a version: `AtomicStampedReference` pairs the reference with an `int` stamp, and `AtomicMarkableReference` pairs it with a boolean. Garbage collection already removes the worst form of ABA (a freed address reused), which is why it is rare in Java.

**`AtomicLong` or `LongAdder`.** Under heavy contention every `AtomicLong` update retries on the same cache line, and throughput drops. `LongAdder` keeps several cells, spreads threads over them and adds them up in `sum()`. Updates scale much better. The price: `sum()` is not an atomic snapshot (updates during the call may or may not be counted), and you cannot get the value and update it in one step. Use `LongAdder` for metrics and statistics. Use `AtomicLong` when you need the exact value as part of the logic, for example to generate unique ids or to compare-and-set.

| Class | Use it for |
|---|---|
| `AtomicInteger`, `AtomicLong` | exact counters, ids, CAS on a number |
| `LongAdder`, `DoubleAdder` | high-contention statistics, read rarely |
| `LongAccumulator` | the same with your own function, such as max |
| `AtomicReference` | swap an immutable object (copy on write) |
| `AtomicStampedReference` | CAS that must detect A to B to A |
| `VarHandle` | expert use: memory-order modes (acquire, release, opaque) |

**Example.** The program shows the CAS loop, the ABA problem (the plain reference cannot see the change, the stamped one can), and four threads that count 400,000 times with both counters.

```java
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;

public class Main {
    public static void main(String[] args) throws Exception {
        AtomicInteger counter = new AtomicInteger();
        int old;
        do {
            old = counter.get();
        } while (!counter.compareAndSet(old, old + 5));        // the CAS loop
        assert counter.get() == 5;

        AtomicReference<String> ref = new AtomicReference<>("A");
        String seen = ref.get();
        ref.set("B");
        ref.set("A");                                          // another thread: A -> B -> A
        assert ref.compareAndSet(seen, "C");                   // ABA: the CAS cannot tell, so it succeeds

        AtomicStampedReference<String> stamped = new AtomicStampedReference<>("A", 0);
        int[] stampHolder = new int[1];
        String seenValue = stamped.get(stampHolder);
        int seenStamp = stampHolder[0];
        stamped.set("B", seenStamp + 1);
        stamped.set("A", seenStamp + 2);
        assert !stamped.compareAndSet(seenValue, "C", seenStamp, seenStamp + 1);   // the stamp changed

        LongAdder adder = new LongAdder();
        AtomicLong exact = new AtomicLong();
        ExecutorService ex = Executors.newFixedThreadPool(4);
        try {
            CountDownLatch done = new CountDownLatch(4);
            for (int t = 0; t < 4; t++) {
                ex.execute(() -> {
                    for (int i = 0; i < 100_000; i++) {
                        adder.increment();
                        exact.incrementAndGet();
                    }
                    done.countDown();
                });
            }
            assert done.await(20, TimeUnit.SECONDS);
        } finally {
            ex.shutdown();
        }
        assert adder.sum() == 400_000L && exact.get() == 400_000L;
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- Is CAS always faster than a lock? No. Under heavy contention a CAS loop can spin and waste CPU, and a lock lets waiting threads sleep. Measure.
- Why does `LongAdder.sum()` not give an exact snapshot? Cells are read one by one while other threads keep adding.
- Are two atomic variables updated together atomic? No. Each update is atomic on its own. Put both values in one immutable object behind one `AtomicReference`, or use a lock.

**Watch out.** `if (counter.get() < max) counter.incrementAndGet();` is a race: the check and the update are two steps. Use `updateAndGet` or a CAS loop that includes the check.

**See also:** [JV3.2](#jv3-2) · [JV3.4](#jv3-4) · [JV3.8](#jv3-8)

**Read more:** [java.util.concurrent.atomic package](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/atomic/package-summary.html) · [LongAdder Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/atomic/LongAdder.html)

---

<a id="jv3-8"></a>

#### JV3.8 · ★★★ · What is safe publication, and how does immutability help?

> **SHORT ANSWER**
>
> **Safe publication means another thread sees a fully built object.** Hand it over through a happens-before edge: a `static` initialiser, a `volatile` or atomic field, a lock, a concurrent collection or queue, or a `final` field. Otherwise another thread may see the reference but stale or default field values.
>
> **An immutable object (all fields `final`, no `this` escape) is safe even without an edge, and it never needs a lock.**

**DETAILED ANSWER**

Without an edge, the compiler and the CPU may make the reference visible before the writes to the object's fields. A reader can then see `null` or `0` in a field that the constructor set. This is a data race, and the JMM allows it.

**Safe ways to publish**

1. Put the object in a `static` field with an initialiser. Class initialisation is thread-safe: the lazy "holder class" idiom uses this.
2. Write it to a `volatile` field or an `AtomicReference`.
3. Write it while holding a lock that the reader also takes.
4. Put it in a concurrent collection, a `BlockingQueue`, or hand it to an `Executor`.
5. Store it in a `final` field of an object that is itself built correctly.

**Why `final` fields are special.** The JLS (17.5) gives a `final` field a freeze at the end of the constructor: any thread that sees the object reference also sees the final fields as they were set, and everything reachable from them. That works only if `this` does not escape during construction (for example by registering a listener or starting a thread in the constructor).

**Immutable objects.** Make the class `final` (or use a `record`), make all fields `final`, copy mutable inputs (defensive copies) and never hand out internal mutable state. Such objects can be shared freely, so many concurrency problems disappear. The usual pattern for configuration is a copy on write: build a new immutable snapshot and publish it through one `volatile` reference. Readers never lock.

**Example.** A lazy singleton with the holder idiom. The JVM runs the nested class initialiser once, under a lock, and every thread sees the finished object. The test starts eight threads at once and checks that they all get the same instance, built once.

```java
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicInteger;

public class Main {
    record Config(String url, int timeoutMs) {}

    static final AtomicInteger LOADS = new AtomicInteger();

    static final class Lazy {
        static final Config INSTANCE = load();        // runs once, when Lazy is first used

        static Config load() {
            LOADS.incrementAndGet();
            return new Config("db.example", 500);
        }
    }

    public static void main(String[] args) throws Exception {
        ExecutorService ex = Executors.newFixedThreadPool(8);
        try {
            CountDownLatch start = new CountDownLatch(1);
            Future<Config>[] results = new Future[8];
            for (int i = 0; i < 8; i++) {
                results[i] = ex.submit(() -> {
                    start.await();
                    return Lazy.INSTANCE;
                });
            }
            start.countDown();
            Config first = results[0].get(10, TimeUnit.SECONDS);
            for (Future<Config> f : results) {
                assert f.get(10, TimeUnit.SECONDS) == first;      // the same instance for everybody
            }
            assert LOADS.get() == 1;                              // built exactly once
            assert first.url().equals("db.example") && first.timeoutMs() == 500;
        } finally {
            ex.shutdownNow();
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- Is a `final` field enough if the object holds a mutable `List`? The list reference is safely visible, but the list is not thread-safe. Use `List.copyOf` and never modify it.
- Why does double-checked locking need `volatile`? Without it the reference can become visible before the fields of the new object.
- Are `String` and `record` safe to share? Yes, if their components are immutable too. A record holding an `ArrayList` is only shallowly immutable.

**Watch out.** Letting `this` escape in a constructor (starting a thread, registering a listener, storing `this` in a static field) breaks the final-field guarantee. Use a static factory method that finishes construction first.

**See also:** [JV3.2](#jv3-2) · [JV3.3](#jv3-3) · [JV3.15](#jv3-15)

**Read more:** [JLS 17.5 final Field Semantics](https://docs.oracle.com/javase/specs/jls/se25/html/jls-17.html) · [A Strategy for Defining Immutable Objects](https://docs.oracle.com/javase/tutorial/essential/concurrency/imstrat.html)

---

<a id="jv3-9"></a>

#### JV3.9 · ★★★ · What is a deadlock, how do you detect it, and how do you prevent it?

> **SHORT ANSWER**
>
> **A deadlock is a cycle of threads, each holding a lock the next one needs.** It needs four conditions together: mutual exclusion, hold and wait, no pre-emption, and circular wait. Break one of them. The usual fix is a global lock order.
>
> **Detect it with a thread dump** (`jcmd <pid> Thread.print`, which reports "Found one Java-level deadlock") or `ThreadMXBean.findDeadlockedThreads()`.

**DETAILED ANSWER**

**How it happens.** Thread 1 locks A then waits for B. Thread 2 locks B then waits for A. Neither can proceed, and the program just stops. A deadlock is silent: no exception, no CPU use, and requests start to time out.

**Detecting it.** A thread dump lists each thread's state, the lock it waits for and the locks it holds. For `synchronized` and for `java.util.concurrent` locks (`ReentrantLock`), the JVM finds cycles itself and prints "Found one Java-level deadlock" with the threads and the locks. Take two or three dumps a few seconds apart: a thread that is in the same place every time is stuck. In code, `ThreadMXBean.findDeadlockedThreads()` returns the ids of deadlocked threads, which makes a health check possible. Deadlock detection does not cover threads that wait on a condition that nobody will ever signal: that is a hang, not a deadlock.

**Preventing it**

- **Global lock order.** Always take locks in the same order (for example by account id). A cycle then cannot form.
- **Timeouts.** `tryLock(timeout)` gives up and lets you back off and retry. This is the way out when the order is not known in advance.
- **Fewer locks, shorter locks.** Do not call unknown code (callbacks, listeners) while holding a lock ("open calls").
- **Do not share.** Message passing or a single owner thread removes the need for locks.

**Related problems.** *Livelock*: threads keep reacting to each other and make no progress (two people stepping aside in a corridor). *Starvation*: a thread never gets the lock, for example under an unfair policy or because of a priority problem.

**Example.** Two workers take two `ReentrantLock`s in opposite order and meet at a gate, so the deadlock is certain. The main thread finds it with `ThreadMXBean`, then breaks it by interrupting the workers. This works only because the workers use `lockInterruptibly()`: a thread blocked on `synchronized` cannot be interrupted, which is one more reason to prefer `tryLock` and interruptible locks for code that must recover.

```java
import java.lang.management.ManagementFactory;
import java.lang.management.ThreadMXBean;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.locks.ReentrantLock;

public class Main {
    static void lockBoth(ReentrantLock first, ReentrantLock second, CountDownLatch gate) {
        try {
            first.lockInterruptibly();
            try {
                gate.countDown();
                gate.await();                    // both threads now hold their first lock
                second.lockInterruptibly();      // each waits for the other's lock: deadlock
                second.unlock();
            } finally {
                first.unlock();
            }
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
    }

    public static void main(String[] args) throws Exception {
        ReentrantLock a = new ReentrantLock();
        ReentrantLock b = new ReentrantLock();
        CountDownLatch gate = new CountDownLatch(2);
        Thread t1 = new Thread(() -> lockBoth(a, b, gate), "worker-1");
        Thread t2 = new Thread(() -> lockBoth(b, a, gate), "worker-2");
        t1.start();
        t2.start();

        ThreadMXBean mx = ManagementFactory.getThreadMXBean();
        long[] ids = null;
        long deadline = System.nanoTime() + TimeUnit.SECONDS.toNanos(10);
        while (ids == null && System.nanoTime() < deadline) {
            ids = mx.findDeadlockedThreads();
            Thread.sleep(10);
        }
        assert ids != null && ids.length == 2;           // the JVM sees the cycle

        t1.interrupt();                                   // break the deadlock
        t2.interrupt();
        t1.join(5_000);
        t2.join(5_000);
        assert !t1.isAlive() && !t2.isAlive();
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

The fix with a global order is two lines: sort the two locks by a stable key (an id) and always lock the smaller one first.

```java
void transfer(Account from, Account to, long amount) {
    Account first = from.id() < to.id() ? from : to;      // same order for every caller
    Account second = first == from ? to : from;
    synchronized (first) {
        synchronized (second) {
            from.debit(amount);
            to.credit(amount);
        }
    }
}
```

**Follow-ups to expect**

- How do you find a deadlock in production? Take a thread dump with `jcmd <pid> Thread.print`, read the deadlock section, and compare two dumps.
- Can a single thread deadlock itself? Yes, with a non-reentrant lock (`StampedLock`) or by waiting on a future that only it could complete.
- Does a database have deadlocks too? Yes, and it resolves them by aborting one transaction. The remedy is similar: lock rows in a consistent order.

**Watch out.** A deadlock that happens once a month usually comes from a rare call order. Reading the lock order in the code review is cheaper than finding it in production.

**See also:** [JV3.5](#jv3-5) · [JV3.6](#jv3-6) · [JV3.21](#jv3-21)

**Read more:** [Deadlock (Java Tutorials)](https://docs.oracle.com/javase/tutorial/essential/concurrency/deadlock.html) · [ThreadMXBean Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.management/java/lang/management/ThreadMXBean.html)

---

<a id="jv3-10"></a>

#### JV3.10 · ★★★ · How does `ThreadPoolExecutor` work, and how do you size a pool?

> **SHORT ANSWER**
>
> **The pool runs a task on a core thread; when the core threads are busy it queues the task; when the queue is full it adds threads up to the maximum; then it rejects.** The five parameters are core size, maximum size, keep-alive, work queue and rejection handler.
>
> **Use a bounded queue.** `newFixedThreadPool` has an unbounded queue and `newCachedThreadPool` has no thread limit: both hide overload until memory or threads run out. Size by workload: about the core count for CPU-bound work, more for I/O-bound work.

**DETAILED ANSWER**

**The order surprises people.** Threads beyond the core size are created only when the queue is *full*, not when the core threads are busy. So with an unbounded queue the maximum size never matters.

| Part | What it does |
|---|---|
| `corePoolSize` | threads kept even when idle (unless `allowCoreThreadTimeOut`) |
| `workQueue` | holds tasks when the core threads are busy: `ArrayBlockingQueue` (bounded), `LinkedBlockingQueue` (unbounded by default), `SynchronousQueue` (no storage: hand off directly) |
| `maximumPoolSize` | extra threads, used only when the queue is full |
| `keepAliveTime` | how long extra threads idle before they stop |
| `RejectedExecutionHandler` | what happens when queue and threads are full |

**Rejection policies:** `AbortPolicy` (default) throws `RejectedExecutionException`. `CallerRunsPolicy` runs the task in the caller's thread, which slows the producer down: it is the simplest back-pressure. `DiscardPolicy` drops the task silently. `DiscardOldestPolicy` drops the oldest queued task.

**The factory methods.** `newFixedThreadPool(n)` is core = max = n with an unbounded `LinkedBlockingQueue`: a slow consumer makes the queue grow until `OutOfMemoryError`. `newCachedThreadPool()` uses a `SynchronousQueue` and an unlimited number of threads: a burst can create thousands of threads. `newSingleThreadExecutor()` is the same unbounded queue with one thread. Build a `ThreadPoolExecutor` yourself with a bounded queue, a named `ThreadFactory` and a rejection policy.

**Sizing.** CPU-bound tasks: about one thread per core (cores + 1 at most). I/O-bound tasks: threads ≈ cores × (1 + wait time ÷ compute time), then cap by what the downstream system can take (a database pool of 20 connections makes 200 threads pointless). Measure with real load. Separate pools for separate kinds of work, so a slow dependency cannot take every thread (the bulkhead idea). For many blocking tasks on Java 21 and later, consider virtual threads and a `Semaphore` instead of a big pool.

**Example.** A pool with 1 core thread, a maximum of 2 and a queue of size 1. Four blocking tasks show the order: the first gets the core thread, the second waits in the queue, the third gets an extra thread, and the fourth is rejected.

```java
import java.util.concurrent.*;

public class Main {
    public static void main(String[] args) throws Exception {
        CountDownLatch release = new CountDownLatch(1);
        ThreadPoolExecutor pool = new ThreadPoolExecutor(
                1, 2, 30, TimeUnit.SECONDS, new ArrayBlockingQueue<>(1));   // AbortPolicy by default
        Runnable block = () -> {
            try {
                release.await();
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
            }
        };
        try {
            pool.execute(block);                                              // task 1: the core thread
            assert pool.getPoolSize() == 1 && pool.getQueue().isEmpty();
            pool.execute(block);                                              // task 2: waits in the queue
            assert pool.getPoolSize() == 1 && pool.getQueue().size() == 1;
            pool.execute(block);                                              // task 3: queue full, so a second thread
            assert pool.getPoolSize() == 2;
            boolean rejected = false;
            try {
                pool.execute(block);                                          // task 4: no room left
            } catch (RejectedExecutionException e) {
                rejected = true;
            }
            assert rejected;
        } finally {
            release.countDown();
            pool.shutdown();
        }
        assert pool.awaitTermination(10, TimeUnit.SECONDS);
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- What does `shutdown()` do versus `shutdownNow()`? `shutdown()` stops accepting tasks and finishes the queued ones. `shutdownNow()` also interrupts running tasks and returns the tasks that never started.
- A task submitted with `submit()` throws. Where does the exception go? Into the `Future`. If nobody calls `get()`, it is lost. With `execute()` it goes to the thread's uncaught exception handler.
- What happens when a task inside the pool waits for another task of the same pool? With all threads waiting, the pool deadlocks (thread starvation). Use separate pools or non-blocking composition.

**Watch out.** A `CallerRunsPolicy` on a pool called from a request thread means the request thread runs the task. That is fine for back-pressure, but it can block an event loop or a server thread. Know who the caller is.

**See also:** [JV3.11](#jv3-11) · [JV3.17](#jv3-17) · [JV3.20](#jv3-20)

**Read more:** [ThreadPoolExecutor Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ThreadPoolExecutor.html) · [Executors Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/Executors.html)

---

<a id="jv3-11"></a>

#### JV3.11 · ★★★ · How do `Future` and `CompletableFuture` differ, and how do you compose, handle errors and set timeouts?

> **SHORT ANSWER**
>
> **`Future` can only be waited for with a blocking `get()`. `CompletableFuture` lets you chain steps without blocking:** `thenApply` is map, `thenCompose` is flatMap (the step returns another future), `thenCombine` joins two independent futures.
>
> **Handle errors with `exceptionally` (recover) or `handle` (result or error), and bound the wait with `orTimeout` or `completeOnTimeout`.**

**DETAILED ANSWER**

A `Future` has `get`, `isDone` and `cancel`, and nothing to chain. A `CompletableFuture` is both a future and a promise: you can complete it yourself, and you can attach steps that run when it finishes.

| Method | Meaning | Think of it as |
|---|---|---|
| `thenApply(f)` | transform the result with a plain function | `map` |
| `thenCompose(f)` | `f` returns a future; flatten it | `flatMap` |
| `thenCombine(other, f)` | wait for both, combine | `zip` |
| `thenAccept(c)`, `thenRun(r)` | consume the result, or just run something | side effect |
| `allOf(...)`, `anyOf(...)` | wait for all, or for the first | fan-in |
| `exceptionally(f)` | turn an exception into a value | `catch` |
| `handle((r, e) -> ...)` | see result or exception, return a new value | `catch` plus map |
| `whenComplete((r, e) -> ...)` | observe, cannot change the outcome | `finally` |

**Exceptions.** An exception in one step skips the following `thenApply` steps and reaches the first `exceptionally` or `handle`. Downstream stages see a `CompletionException` that wraps the real cause. `get()` throws a checked `ExecutionException` with the cause, `join()` throws an unchecked `CompletionException`. Unwrap with `getCause()`.

**Timeouts (Java 9+).** `orTimeout(1, SECONDS)` completes the future exceptionally with a `TimeoutException`. `completeOnTimeout(fallback, 1, SECONDS)` completes it with a default value. Neither cancels the work that is already running: the task keeps its thread. The timeout is delivered by a shared scheduler thread, so a dependent stage may run on it.

**Practical rules.** Pass your own executor to the `*Async` methods for blocking work (see the next question). Never call `join()` or `get()` inside a step that runs in the same pool: it can starve the pool. Keep steps short and non-blocking.

**Example.** The program combines two lookups, chains a dependent one, recovers from a failure, shows the two ways exceptions surface, and applies both timeout styles.

```java
import java.util.concurrent.*;

public class Main {
    static CompletableFuture<Integer> value(ExecutorService ex, int v) {
        return CompletableFuture.supplyAsync(() -> v, ex);
    }

    public static void main(String[] args) throws Exception {
        ExecutorService ex = Executors.newFixedThreadPool(2);
        try {
            assert value(ex, 20).thenCombine(value(ex, 22), Integer::sum).get(5, TimeUnit.SECONDS) == 42;
            assert value(ex, 1).thenCompose(x -> value(ex, x + 1)).get(5, TimeUnit.SECONDS) == 2;

            CompletableFuture<Integer> failing = CompletableFuture.supplyAsync(() -> {
                throw new IllegalStateException("boom");
            }, ex);
            assert failing.exceptionally(t -> -1).get(5, TimeUnit.SECONDS) == -1;     // recover
            try {
                failing.get(5, TimeUnit.SECONDS);
                throw new AssertionError("get must throw");
            } catch (ExecutionException e) {
                assert e.getCause() instanceof IllegalStateException;                  // checked, with the cause
            }
            try {
                failing.join();
                throw new AssertionError("join must throw");
            } catch (CompletionException e) {
                assert e.getCause() instanceof IllegalStateException;                  // unchecked wrapper
            }

            CompletableFuture<String> never = new CompletableFuture<>();
            String fallback = never.completeOnTimeout("fallback", 50, TimeUnit.MILLISECONDS).get(5, TimeUnit.SECONDS);
            assert fallback.equals("fallback");
            try {
                new CompletableFuture<String>().orTimeout(50, TimeUnit.MILLISECONDS).get(5, TimeUnit.SECONDS);
                throw new AssertionError("orTimeout must fail");
            } catch (ExecutionException e) {
                assert e.getCause() instanceof TimeoutException;
            }
        } finally {
            ex.shutdownNow();
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- `thenApply` or `thenCompose`? If your function returns a plain value, `thenApply`. If it returns a `CompletableFuture`, `thenCompose`; otherwise you end up with a nested future.
- How do you run three calls in parallel and wait for all? Start them, then `CompletableFuture.allOf(a, b, c).join()` and read each result.
- Does `cancel(true)` interrupt the running task? No. For a `CompletableFuture`, cancel only completes the future; the code that was running goes on.

**Watch out.** `thenApply(x -> slowBlockingCall(x))` runs on whichever thread completes the previous step, which may be a pool thread or the caller. Use `thenApplyAsync(f, myExecutor)` for blocking work.

**See also:** [JV3.10](#jv3-10) · [JV3.12](#jv3-12) · [JV3.19](#jv3-19)

**Read more:** [CompletableFuture Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/CompletableFuture.html) · [CompletionStage Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/CompletionStage.html)

---

<a id="jv3-12"></a>

#### JV3.12 · ★★ · Which executor does `CompletableFuture` use by default, and why does that matter?

> **SHORT ANSWER**
>
> **`supplyAsync` and the other `*Async` methods without an executor run on `ForkJoinPool.commonPool()`.** That pool is shared by the whole JVM, including parallel streams, and its size is about the core count minus one. Blocking calls in it starve everything else that uses it.
>
> **Pass your own executor for I/O work.** Dependent stages without `Async` run on the thread that completes the previous stage, or on the caller if it is already complete.

**DETAILED ANSWER**

The common pool is designed for short, CPU-bound tasks. Its threads are daemon threads, so the JVM can exit while they are idle. If a task blocks it (a JDBC call, an HTTP call, `Thread.sleep`), one of only a few threads is gone. A handful of slow calls can then freeze every parallel stream and every other `CompletableFuture` in the application. That is the classic production incident.

Before Java 25, if the common pool had parallelism below 2 (a one-core container), `CompletableFuture` silently started a new thread for every async task instead. Since Java 25 async methods without an executor always use the common pool. Container CPU limits therefore matter: with a limit of 1 CPU the common pool has almost no parallelism.

| Method | Runs on |
|---|---|
| `supplyAsync(s)`, `runAsync(r)` | common pool |
| `supplyAsync(s, executor)` | your executor |
| `thenApply(f)` | the completing thread, or the caller if already complete |
| `thenApplyAsync(f)` | common pool |
| `thenApplyAsync(f, executor)` | your executor |

**Example.** The program shows that a plain `supplyAsync` runs on a common-pool thread and that your own executor runs on your named thread.

```java
import java.util.concurrent.*;

public class Main {
    public static void main(String[] args) throws Exception {
        String viaDefault = CompletableFuture.supplyAsync(() -> Thread.currentThread().getName())
                .get(5, TimeUnit.SECONDS);
        assert viaDefault.startsWith("ForkJoinPool.commonPool-worker");

        ExecutorService io = Executors.newFixedThreadPool(2, r -> {
            Thread t = new Thread(r, "io-worker");
            t.setDaemon(true);
            return t;
        });
        try {
            String viaOwn = CompletableFuture.supplyAsync(() -> Thread.currentThread().getName(), io)
                    .get(5, TimeUnit.SECONDS);
            assert viaOwn.equals("io-worker");
        } finally {
            io.shutdownNow();
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- How would you do 100 parallel HTTP calls? Use a bounded executor sized for the downstream limit (or virtual threads with a `Semaphore`), not the common pool.
- Can you change the common pool size? Yes, with `-Djava.util.concurrent.ForkJoinPool.common.parallelism=N`, but fixing the blocking code is better.

**Watch out.** A `CompletableFuture` chain on the default pool looks fine in tests on a 10-core laptop and stalls in a 1-CPU container. Test with the production CPU limit.

**See also:** [JV3.11](#jv3-11) · [JV3.17](#jv3-17) · [JV3.20](#jv3-20)

**Read more:** [CompletableFuture Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/CompletableFuture.html) · [ForkJoinPool Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ForkJoinPool.html)

---

<a id="jv3-13"></a>

#### JV3.13 · ★★ · How do `CountDownLatch`, `CyclicBarrier`, `Semaphore` and `Phaser` differ?

> **SHORT ANSWER**
>
> **`CountDownLatch` is a one-shot gate: wait until a count reaches zero.** **`CyclicBarrier` makes a fixed group wait for each other, and can be reused.** **`Semaphore` limits how many threads are inside a section at once (permits).** `Phaser` is a flexible barrier with a changing number of parties and several phases.

**DETAILED ANSWER**

| Class | Question it answers | Reusable | Counts |
|---|---|---|---|
| `CountDownLatch` | "has everything I wait for happened?" | no | events (any thread may count down) |
| `CyclicBarrier` | "have all N of us arrived?" | yes | parties (each calls `await`) |
| `Semaphore` | "may I enter? (at most N inside)" | yes | permits |
| `Phaser` | barrier with joining and leaving parties and phases | yes | registered parties |

**Latch.** The main thread waits for N workers (`await`), or workers wait for a start signal (a latch of 1, the "starting gun"). `countDown` happens-before the return of `await`. It cannot be reset.

**Barrier.** All parties call `await`; the last arrival releases everybody and can first run a barrier action. If a thread times out or is interrupted, the barrier breaks and the others get `BrokenBarrierException`. Use it for step-by-step parallel computations.

**Semaphore.** `acquire` takes a permit and blocks when none is left; `release` gives it back. It limits concurrent access to a scarce resource (database connections, a rate-limited API) or caps the number of tasks in flight. Always release in `finally`. `Semaphore(1)` is a lock that is not owned by a thread: another thread may release it.

**Example.** A latch waits for five tasks. A barrier with a barrier action counts two rounds of four threads. A semaphore with three permits is hit by twenty tasks, and the highest number inside at once never passes three.

```java
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicInteger;

public class Main {
    public static void main(String[] args) throws Exception {
        ExecutorService ex = Executors.newFixedThreadPool(8);
        try {
            CountDownLatch done = new CountDownLatch(5);
            AtomicInteger finished = new AtomicInteger();
            for (int i = 0; i < 5; i++) {
                ex.execute(() -> {
                    finished.incrementAndGet();
                    done.countDown();
                });
            }
            assert done.await(5, TimeUnit.SECONDS) && finished.get() == 5;

            AtomicInteger rounds = new AtomicInteger();
            CyclicBarrier barrier = new CyclicBarrier(4, rounds::incrementAndGet);   // runs once per round
            CountDownLatch end = new CountDownLatch(4);
            for (int i = 0; i < 4; i++) {
                ex.execute(() -> {
                    try {
                        barrier.await(5, TimeUnit.SECONDS);
                        barrier.await(5, TimeUnit.SECONDS);                          // reused for round two
                    } catch (Exception e) {
                        throw new RuntimeException(e);
                    } finally {
                        end.countDown();
                    }
                });
            }
            assert end.await(5, TimeUnit.SECONDS) && rounds.get() == 2;

            Semaphore permits = new Semaphore(3);
            AtomicInteger inside = new AtomicInteger();
            AtomicInteger peak = new AtomicInteger();
            CountDownLatch all = new CountDownLatch(20);
            for (int i = 0; i < 20; i++) {
                ex.execute(() -> {
                    try {
                        permits.acquire();
                        try {
                            peak.accumulateAndGet(inside.incrementAndGet(), Math::max);
                            Thread.sleep(2);
                            inside.decrementAndGet();
                        } finally {
                            permits.release();
                        }
                    } catch (InterruptedException e) {
                        Thread.currentThread().interrupt();
                    } finally {
                        all.countDown();
                    }
                });
            }
            assert all.await(10, TimeUnit.SECONDS);
            assert peak.get() >= 1 && peak.get() <= 3;
        } finally {
            ex.shutdownNow();
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- Latch or future? Use a latch to wait for events from many threads. Use futures when you also need results.
- Can a semaphore be used to build a bounded queue? Yes, but a `BlockingQueue` is simpler and tested.

**Watch out.** A `CountDownLatch` whose count never reaches zero because a worker threw before `countDown` hangs the waiter forever. Call `countDown` in `finally`, and wait with a timeout.

**See also:** [JV3.10](#jv3-10) · [JV3.14](#jv3-14) · [JV3.17](#jv3-17)

**Read more:** [java.util.concurrent package summary](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/package-summary.html) · [Phaser Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/Phaser.html)

---

<a id="jv3-14"></a>

#### JV3.14 · ★★★ · How do you build a producer-consumer pipeline with a `BlockingQueue`?

> **SHORT ANSWER**
>
> **Put a bounded `BlockingQueue` between the threads.** `put` blocks when the queue is full and `take` blocks when it is empty, so the queue does the waiting and gives you back-pressure: a fast producer is slowed down to the speed of the consumers.
>
> **Tell the consumers to stop with a poison pill** (a special item), one per consumer, or by shutting down the executor. The `put` to `take` hand-over is also a happens-before edge.

**DETAILED ANSWER**

The `BlockingQueue` family:

| Class | Behaviour |
|---|---|
| `ArrayBlockingQueue` | bounded, fixed array, one lock |
| `LinkedBlockingQueue` | optionally bounded (unbounded by default), separate head and tail locks |
| `SynchronousQueue` | no storage: each `put` waits for a `take` (direct hand-off) |
| `PriorityBlockingQueue` | unbounded, ordered by priority |
| `DelayQueue` | items become available after a delay |
| `LinkedTransferQueue` | `transfer` waits until a consumer has received the item |

Each queue offers three flavours of every operation: throwing (`add`, `remove`), blocking (`put`, `take`) and timed (`offer(x, t, unit)`, `poll(t, unit)`). In a pipeline use the blocking and timed forms.

**Design points.** (1) Choose a *bounded* queue: it makes overload visible and protects memory. (2) Decide what a producer does when the queue is full: wait (`put`), give up after a time (`offer` with a timeout), or drop and count. (3) Decide how consumers learn that production is over: a poison pill per consumer, or `shutdown` and `awaitTermination`. (4) Handle `InterruptedException`: stop cleanly, and restore the flag. (5) An exception in a consumer must not silently kill it.

**Example.** One producer sends 1 to 1000 into a queue of size 4, two consumers add the numbers up. The producer sends two poison pills at the end. The total is exactly 500,500.

```java
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicLong;

public class Main {
    static final int POISON = -1;

    public static void main(String[] args) throws Exception {
        BlockingQueue<Integer> queue = new ArrayBlockingQueue<>(4);   // bounded: put() waits when full
        int consumers = 2;
        AtomicLong sum = new AtomicLong();
        ExecutorService ex = Executors.newFixedThreadPool(3);
        try {
            for (int c = 0; c < consumers; c++) {
                ex.execute(() -> {
                    try {
                        for (int v; (v = queue.take()) != POISON; ) {
                            sum.addAndGet(v);
                        }
                    } catch (InterruptedException e) {
                        Thread.currentThread().interrupt();
                    }
                });
            }
            Future<?> producer = ex.submit(() -> {
                try {
                    for (int i = 1; i <= 1000; i++) {
                        queue.put(i);
                    }
                    for (int c = 0; c < consumers; c++) {
                        queue.put(POISON);                            // one pill for each consumer
                    }
                } catch (InterruptedException e) {
                    Thread.currentThread().interrupt();
                }
            });
            producer.get(10, TimeUnit.SECONDS);
        } finally {
            ex.shutdown();
        }
        assert ex.awaitTermination(10, TimeUnit.SECONDS);
        assert sum.get() == 500_500L;
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- Why not `wait`/`notify`? You can (see the bounded buffer in question 5), but it is easy to get wrong. The queue is tested code.
- How do you pick the queue size? Small enough to cap latency and memory, big enough to smooth bursts. Watch the queue length as a metric.
- What if a consumer is slower than the producer for a long time? The queue fills, the producer blocks, and you have back-pressure. If the producer is a request thread, decide between waiting, rejecting with an error, or shedding load.

**Watch out.** An unbounded `LinkedBlockingQueue` turns a slow consumer into an `OutOfMemoryError` hours later. Bound it, or monitor its size.

**See also:** [JV3.5](#jv3-5) · [JV3.10](#jv3-10) · [JV3.13](#jv3-13)

**Read more:** [BlockingQueue Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/BlockingQueue.html) · [java.util.concurrent package summary](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/package-summary.html)

---

<a id="jv3-15"></a>

#### JV3.15 · ★★★ · How does `ConcurrentHashMap` stay thread-safe, and what can go wrong inside `computeIfAbsent`?

> **SHORT ANSWER**
>
> **Reads are lock-free, and a write locks only one bin (the head node of one bucket), or uses CAS when the bin is empty.** Methods like `merge`, `compute` and `computeIfAbsent` are atomic for one key. A separate `get` then `put` is two steps and is not atomic.
>
> **The function you pass to `compute*` must be short, must not block, and must not touch the same map.** Updating other entries of the map from inside it can throw `IllegalStateException` ("Recursive update"), deadlock, or corrupt the result.

**DETAILED ANSWER**

**How it works (Java 8 and later).** The table is an array of bins. An empty bin is filled with a CAS. A non-empty bin is changed under `synchronized` on its first node, so threads that touch different bins never wait for each other. Long bins become red-black trees. `get` does not lock at all, because node values are `volatile`. Resizing is done cooperatively by the threads that notice it. Older versions (Java 7) used segments, which are gone.

**Rules and traps**

- No `null` keys or values. A `null` result would be ambiguous: "absent" or "mapped to null"?
- `size()` is an estimate while other threads are writing. Use `mappingCount()` for a `long`. Iterators and streams are *weakly consistent*: they never throw `ConcurrentModificationException`, and may or may not show concurrent changes.
- **Check-then-act is still a race.** `if (!map.containsKey(k)) map.put(k, v)` can overwrite another thread's value. Use `putIfAbsent`, `computeIfAbsent`, `merge` or `compute`.
- `computeIfAbsent(key, f)` runs `f` at most once per key, under the bin lock. While it runs, other writers to that bin wait. So `f` must be quick. A remote call inside it blocks unrelated keys in the same bin.
- A recursive memoiser (`computeIfAbsent` calling itself for a smaller key, such as Fibonacci) is the classic trap: in Java 8 it could loop forever, and since Java 9 it may throw `IllegalStateException`. The Javadoc says the function must not update any other mapping of the map.
- Compound actions over several keys are not atomic. Lock outside the map or redesign.
- Values stored in the map must be thread-safe themselves, or immutable: `map.get(k).add(x)` on a plain `ArrayList` value is a race.

**Example.** Eight threads each call `merge` 5,000 times on one key and `computeIfAbsent` for ten keys. The count is exact, and the factory ran once per key.

```java
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicInteger;

public class Main {
    public static void main(String[] args) throws Exception {
        ConcurrentHashMap<String, Integer> counts = new ConcurrentHashMap<>();
        ConcurrentHashMap<Integer, String> cache = new ConcurrentHashMap<>();
        AtomicInteger created = new AtomicInteger();
        int threads = 8;
        int rounds = 5_000;
        ExecutorService ex = Executors.newFixedThreadPool(threads);
        CountDownLatch start = new CountDownLatch(1);
        try {
            Future<?>[] futures = new Future<?>[threads];
            for (int t = 0; t < threads; t++) {
                futures[t] = ex.submit(() -> {
                    start.await();
                    for (int i = 0; i < rounds; i++) {
                        counts.merge("hits", 1, Integer::sum);                  // atomic read-modify-write
                        cache.computeIfAbsent(i % 10, k -> {                    // runs at most once per key
                            created.incrementAndGet();
                            return "v" + k;
                        });
                    }
                    return null;
                });
            }
            start.countDown();
            for (Future<?> f : futures) {
                f.get(20, TimeUnit.SECONDS);
            }
        } finally {
            ex.shutdownNow();
        }
        assert counts.get("hits") == threads * rounds;
        assert created.get() == 10 && cache.size() == 10;
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- `ConcurrentHashMap` or `Collections.synchronizedMap`? The synchronised wrapper has one lock for everything and needs external locking for iteration. `ConcurrentHashMap` scales and has atomic compound methods.
- Does `ConcurrentHashMap` make `map.get(k).add(x)` safe? No, only the map operations are safe, not the value.
- How would you build a cache of expensive objects? `computeIfAbsent` with a cheap function that returns a lazy holder (a `Future` or `Supplier`), so the real work happens outside the bin lock.

**Watch out.** Do the expensive work outside the map. Store a `CompletableFuture<V>` with `computeIfAbsent`, and complete it after you leave the function.

**See also:** [JV3.2](#jv3-2) · [JV3.7](#jv3-7) · [JV3.8](#jv3-8)

**Read more:** [ConcurrentHashMap Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ConcurrentHashMap.html) · [Memory Consistency Properties](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/package-summary.html)

---

<a id="jv3-16"></a>

#### JV3.16 · ★★ · What is a `ThreadLocal`, how does it leak in thread pools, and what replaces it?

> **SHORT ANSWER**
>
> **A `ThreadLocal` gives each thread its own copy of a variable.** It is used for per-request context such as a user or a transaction. In a thread pool the threads live on, so a value that is not removed stays and is seen by the next task.
>
> **Call `remove()` in `finally`.** In new code prefer `ScopedValue` (final in Java 25): an immutable value bound for the duration of a call, which cannot leak.

**DETAILED ANSWER**

**How it works.** Each `Thread` holds a map from `ThreadLocal` objects to values. The keys are weak references, the values are strong. In a pool the worker thread lives for the life of the application, so a value set by one task survives into the next task and keeps everything it references alive. In an application server, a value that references a class from a web application can keep the whole class loader in memory after a redeploy.

**Problems in practice.** (1) *Leaks and wrong data*: the next request sees the previous user's context, which is also a security problem. (2) *Memory*: millions of virtual threads, each with its own copies, cost real memory. (3) *Hidden dependency*: code reads context that is not in its parameters, which makes testing hard. (4) *Inheritance*: `InheritableThreadLocal` copies the value only when a child thread is created, which does not fit pools.

**`ScopedValue`.** Final in Java 25 (JEP 506). You bind a value for a block of code, `ScopedValue.where(KEY, value).run(() -> ...)`, and code called inside can read `KEY.get()`. When the block ends, the binding is gone. The value is immutable, and bound only for the call, so it cannot leak or be changed by callees. Structured concurrency can pass the bindings to the threads it forks.

**Example.** A single worker thread shows the leak: the second task still sees the first task's user until `remove()` is called. Then a scoped value is bound for one call only.

```java
import java.util.concurrent.*;

public class Main {
    static final ThreadLocal<String> USER = new ThreadLocal<>();
    static final ScopedValue<String> TENANT = ScopedValue.newInstance();

    public static void main(String[] args) throws Exception {
        ExecutorService one = Executors.newSingleThreadExecutor();
        try {
            one.submit(() -> USER.set("alice")).get();                       // task 1 forgets to clean up
            assert "alice".equals(one.submit(() -> USER.get()).get());       // task 2 sees task 1's user: a leak
            one.submit(() -> USER.remove()).get();                           // the fix: remove() in finally
            assert one.submit(() -> USER.get()).get() == null;
        } finally {
            one.shutdownNow();
        }

        assert !TENANT.isBound();
        ScopedValue.where(TENANT, "acme").run(() -> {
            assert TENANT.get().equals("acme");                              // visible inside the call
        });
        assert !TENANT.isBound();                                            // gone when the call ends
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- Where does Spring use `ThreadLocal`? Security context, transaction synchronisation and request attributes. That is why they must be propagated to other threads explicitly.
- How do you pass context to an async task? Capture it and pass it as a parameter, or wrap the task (a decorator that copies the context and clears it in `finally`).

**Watch out.** `InheritableThreadLocal` does not help in a pool. The value is copied when the worker is created, not when the task is submitted, so tasks see stale data.

**See also:** [JV3.17](#jv3-17) · [JV3.18](#jv3-18)

**Read more:** [JEP 506: Scoped Values](https://openjdk.org/jeps/506) · [ThreadLocal Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/ThreadLocal.html)

---

<a id="jv3-17"></a>

#### JV3.17 · ★★★ · How are virtual threads scheduled, what is pinning, and when should you not use them?

> **SHORT ANSWER**
>
> **A virtual thread is a cheap Java thread that the JVM runs on a small pool of carrier (platform) threads.** When it blocks on I/O, a lock or `sleep`, it is unmounted and the carrier runs another virtual thread. You can have millions, so use one per task and never pool them.
>
> **They help blocking, I/O-bound code, not CPU-bound loops** (no time slicing). Pinning, where a blocked virtual thread keeps its carrier, is now rare: `synchronized` stopped pinning in Java 24, and native frames still pin.

**DETAILED ANSWER**

**Scheduling.** Virtual threads are scheduled by a `ForkJoinPool` in FIFO mode (parallelism equal to the CPU count by default). A virtual thread runs until it blocks, then its stack is copied to the heap and it is unmounted; when it can continue, it is scheduled again, possibly on another carrier. Blocking I/O in the JDK (sockets, files via NIO, `Thread.sleep`, `java.util.concurrent` locks and queues) is written to unmount the thread. There is no time slicing: a virtual thread that computes for a long time keeps its carrier until it finishes or blocks.

**Pinning.** A pinned virtual thread cannot unmount, so a blocking call blocks the carrier too. Up to Java 23 that happened inside `synchronized` blocks, which made `synchronized` plus blocking I/O a throughput trap. JEP 491 (Java 24) removed that case, including `Object.wait`. Pinning remains while a native method or a foreign function call is on the stack, and while a class initialiser runs. Watch for the JFR event `jdk.VirtualThreadPinned`.

**How to use them**

- One virtual thread per task: `Executors.newVirtualThreadPerTaskExecutor()` or `Thread.ofVirtual().start(task)`. Do not pool them: the point is that they are cheap.
- **Limit concurrency with a `Semaphore`,** not with a pool size. The limit protects the downstream resource (a database, an API), because a million virtual threads will happily overload it.
- Prefer `ReentrantLock` or the higher-level classes over `synchronized` if you must support Java 21 to 23.
- Avoid heavy `ThreadLocal` use: each virtual thread has its own copies.

**When not to use them.** CPU-bound work (no benefit, and no fairness), code that depends on pinned native calls, and code that relies on a fixed pool size for rate limiting. In a framework that already runs on an event loop, they add little.

**Example.** 2,000 tasks run on virtual threads, each waits 5 ms, and a semaphore lets only 50 of them work at the same moment. All tasks complete, and every task ran on a virtual thread.

```java
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicInteger;

public class Main {
    public static void main(String[] args) throws Exception {
        AtomicInteger done = new AtomicInteger();
        AtomicInteger virtual = new AtomicInteger();
        Semaphore limit = new Semaphore(50);          // protects the downstream resource, not the threads
        try (ExecutorService ex = Executors.newVirtualThreadPerTaskExecutor()) {
            for (int i = 0; i < 2_000; i++) {
                ex.submit(() -> {
                    limit.acquire();
                    try {
                        if (Thread.currentThread().isVirtual()) {
                            virtual.incrementAndGet();
                        }
                        Thread.sleep(5);              // blocking: the virtual thread unmounts
                        done.incrementAndGet();
                    } finally {
                        limit.release();
                    }
                    return null;
                });
            }
        }                                             // close() waits until every task has finished
        assert done.get() == 2_000;
        assert virtual.get() == 2_000;
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- Do virtual threads replace reactive programming? For many services, yes: you keep simple blocking code with similar scalability. Reactive streams still fit back-pressure pipelines.
- How do you see them in a thread dump? `jcmd <pid> Thread.dump_to_file -format=json file` includes virtual threads. The classic `Thread.print` lists only platform threads.
- Does a virtual thread get faster I/O? No. It lets you wait for a lot of I/O at once without a lot of memory.

**Watch out.** "Pool the virtual threads to limit concurrency" is the wrong reflex. A pool of virtual threads only re-creates the problem you wanted to avoid. Use a semaphore.

**See also:** [JV3.10](#jv3-10) · [JV3.16](#jv3-16) · [JV3.18](#jv3-18)

**Read more:** [JEP 444: Virtual Threads](https://openjdk.org/jeps/444) · [JEP 491: Synchronize Virtual Threads without Pinning](https://openjdk.org/jeps/491) · [Virtual Threads (dev.java)](https://dev.java/learn/new-features/virtual-threads/)

---

<a id="jv3-18"></a>

#### JV3.18 · ★ · What are structured concurrency and scoped values, and what is their status?

> **SHORT ANSWER**
>
> **Structured concurrency treats a group of subtasks as one unit of work:** you start them in a scope, wait for them, and the scope does not end until they are done. If one fails, the others can be cancelled. **It is still a preview API** (fifth preview in Java 25), so it needs `--enable-preview` and the API can still change. **Scoped values are final in Java 25.**

**DETAILED ANSWER**

**The idea.** With `ExecutorService`, a subtask can outlive the method that started it, and an error in one subtask does not stop the others (they leak). Structured concurrency gives concurrent code the same shape as ordinary code: a task starts, forks its subtasks inside a block, and the block ends only when they all have. That makes cancellation, error handling and thread dumps (parent and child are linked) much easier.

**Status (checked on openjdk.org for this document).** Virtual threads are final (Java 21). Scoped values are final in Java 25 (JEP 506). Structured concurrency is in preview: JEP 505 is the fifth preview in Java 25, and the notes of this topic list further previews in 26 and 27. The API has changed between previews (for example how a scope is created and how results are joined), so do not copy examples from older articles.

**What to say in an interview.** The concept (a parent owns its children, fail-fast, no leaked tasks), that it fits virtual threads because forking is cheap, that scoped values let child tasks inherit context safely, and that you would not put a preview API into production code. You can mention `CompletableFuture.allOf` and `ExecutorService.invokeAll` as the stable alternatives today.

**Follow-ups to expect**

- What is the difference from `invokeAll`? `invokeAll` waits for all tasks and returns futures. A structured scope can cancel the siblings as soon as one fails, and ties the lifetime of the tasks to the block.
- How does it relate to Kotlin coroutines or Go? Similar goals: a scope owns its child tasks. Java adds it on top of threads.

**Watch out.** Mixing up "final" and "preview" costs credibility. Say: virtual threads final in 21, scoped values final in 25, structured concurrency still preview.

**See also:** [JV3.16](#jv3-16) · [JV3.17](#jv3-17)

**Read more:** [JEP 505: Structured Concurrency](https://openjdk.org/jeps/505) · [JEP 506: Scoped Values](https://openjdk.org/jeps/506)

---

<a id="jv3-19"></a>

#### JV3.19 · ★★ · How should you handle interrupts and cancel work properly?

> **SHORT ANSWER**
>
> **Interruption is a request, not a command.** `interrupt()` sets a flag, and blocking methods (`sleep`, `wait`, `take`, `await`) throw `InterruptedException` and clear it. Your code must react: stop its work and either rethrow, or restore the flag with `Thread.currentThread().interrupt()`.
>
> **Never swallow it** with an empty catch block. `Future.cancel(true)` and `shutdownNow()` work only by interrupting.

**DETAILED ANSWER**

**Rules**

1. A method that blocks should declare `throws InterruptedException` and let it pass, if it can.
2. If you must catch it (inside a `Runnable`), restore the flag and return, so the code above you can see that the thread was asked to stop.
3. A long computation that never blocks must poll `Thread.currentThread().isInterrupted()` in its loop. Otherwise there is nothing to deliver the request to.
4. `Thread.interrupted()` *clears* the flag; `isInterrupted()` only reads it. Mixing them up loses the request.
5. Blocked I/O on classic sockets and `synchronized` entry do not react to interrupts. NIO channels, `lockInterruptibly` and `Lock.tryLock(timeout)` do.
6. Cancel pools with `shutdown()` then `awaitTermination`, and call `shutdownNow()` as the last resort. Tasks must be written to stop when interrupted.

**With futures.** `future.cancel(true)` interrupts the thread that runs the task, and the future reports `isCancelled()`. `cancel(false)` only prevents a task that has not started. For a `CompletableFuture`, `cancel` completes the future but does not interrupt the code behind it.

**Example.** A worker sleeps, gets interrupted, sees the flag cleared by the exception, and restores it. A second task is cancelled with `cancel(true)` and observes the interrupt.

```java
import java.util.concurrent.*;

public class Main {
    public static void main(String[] args) throws Exception {
        CountDownLatch started = new CountDownLatch(1);
        CountDownLatch finished = new CountDownLatch(1);
        boolean[] flagInsideCatch = new boolean[1];
        boolean[] flagAfterRestore = new boolean[1];
        Thread worker = new Thread(() -> {
            started.countDown();
            try {
                Thread.sleep(60_000);
            } catch (InterruptedException e) {
                flagInsideCatch[0] = Thread.currentThread().isInterrupted();   // false: the exception cleared it
                Thread.currentThread().interrupt();                              // restore it for the caller
                flagAfterRestore[0] = Thread.currentThread().isInterrupted();
            } finally {
                finished.countDown();
            }
        });
        worker.start();
        assert started.await(5, TimeUnit.SECONDS);
        worker.interrupt();
        assert finished.await(5, TimeUnit.SECONDS);
        worker.join(5_000);
        assert !flagInsideCatch[0] && flagAfterRestore[0];

        ExecutorService ex = Executors.newSingleThreadExecutor();
        try {
            CountDownLatch running = new CountDownLatch(1);
            CountDownLatch sawInterrupt = new CountDownLatch(1);
            Future<?> f = ex.submit(() -> {
                running.countDown();
                try {
                    Thread.sleep(60_000);
                } catch (InterruptedException e) {
                    sawInterrupt.countDown();
                }
            });
            assert running.await(5, TimeUnit.SECONDS);
            assert f.cancel(true);                                              // interrupts the running task
            assert sawInterrupt.await(5, TimeUnit.SECONDS);
            assert f.isCancelled();
        } finally {
            ex.shutdownNow();
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- What does `Thread.stop()` do now? It always throws `UnsupportedOperationException` in recent Java versions. Use interrupts.
- How do you stop a thread blocked on a socket read? Close the socket from another thread (the read then fails), or use NIO with interruptible channels.
- What is a good shutdown sequence for a service? Stop accepting work, `shutdown()`, `awaitTermination` with a time limit, then `shutdownNow()`, then log what was lost.

**Watch out.** `catch (InterruptedException e) { }` or only logging the error makes a thread impossible to stop. It is one of the most common causes of services that "hang on shutdown".

**See also:** [JV3.10](#jv3-10) · [JV3.11](#jv3-11) · [JV3.14](#jv3-14)

**Read more:** [Interrupts (Java Tutorials)](https://docs.oracle.com/javase/tutorial/essential/concurrency/interrupt.html) · [Thread Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html)

---

<a id="jv3-20"></a>

#### JV3.20 · ★★ · What are the `ForkJoinPool` and work stealing, and what does Amdahl's law say about parallel speed-up?

> **SHORT ANSWER**
>
> **`ForkJoinPool` splits a big task into subtasks (`fork`), waits for them (`join`) and combines the results.** Each worker has its own deque, and idle workers steal from the busy ones, so the load balances itself. It is the engine of parallel streams and of the common pool.
>
> **Concurrency is dealing with many things at once; parallelism is doing many at once on many cores.** **Amdahl's law:** speed-up ≤ 1 ÷ ((1 − p) + p ÷ n). The part that stays serial sets a ceiling.

**DETAILED ANSWER**

**How it works.** A `RecursiveTask<V>` (returns a value) or `RecursiveAction` splits itself in `compute()` until the pieces are small, forks one half, computes the other in the current thread, then joins. Idle workers take tasks from the *tail* of another worker's deque while the owner works on the *head*, which keeps contention low. It suits CPU-bound, divisible work with no blocking. The *common pool* (`ForkJoinPool.commonPool()`) has a parallelism of about cores − 1 and is shared by the JVM.

**What makes parallelism pay.** The work must be big enough (splitting costs), divisible, free of shared mutable state and CPU-bound. A threshold stops splitting when pieces become small; without one, task overhead eats the gain.

**Amdahl's law.** If a fraction p of the work can run in parallel and n workers do it, the best speed-up is 1 ÷ ((1 − p) + p ÷ n). With p = 0.95 and 8 cores the speed-up is about 5.9, and with unlimited cores it can never exceed 20. So find the serial part (locks, I/O, merging results) before you add cores. Gustafson's law is the optimistic view: with more cores you tackle bigger problems.

**Example.** A `RecursiveTask` sums the numbers 1 to 1,000,000 with a threshold, and the result matches the closed formula. Then the speed-up figures from Amdahl's law are checked.

```java
import java.util.concurrent.*;

public class Main {
    static class SumTask extends RecursiveTask<Long> {
        private static final int THRESHOLD = 10_000;
        private final int from;
        private final int to;                               // exclusive

        SumTask(int from, int to) {
            this.from = from;
            this.to = to;
        }

        @Override
        protected Long compute() {
            if (to - from <= THRESHOLD) {
                long sum = 0;
                for (int i = from; i < to; i++) {
                    sum += i;
                }
                return sum;
            }
            int mid = (from + to) >>> 1;
            SumTask left = new SumTask(from, mid);
            SumTask right = new SumTask(mid, to);
            left.fork();                                    // run the left half somewhere else
            return right.compute() + left.join();           // do the right half here, then combine
        }
    }

    static double amdahl(double p, int n) {
        return 1.0 / ((1 - p) + p / n);
    }

    public static void main(String[] args) {
        long n = 1_000_000;
        long result = new ForkJoinPool(4).invoke(new SumTask(1, (int) n + 1));
        assert result == n * (n + 1) / 2;

        assert Math.abs(amdahl(0.95, 8) - 5.9259) < 0.001;
        assert amdahl(0.95, 1_000_000) < 20.0;              // the ceiling is 1 / (1 - p)
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- Why is a parallel stream sometimes slower? Small data, a splitting cost, boxing, shared state and blocking calls in the common pool. See the collections topic.
- Should a `ForkJoinTask` block on I/O? No. If it must, use `ForkJoinPool.managedBlock` so the pool can add a compensating thread.

**Watch out.** Do not run blocking I/O in the common pool: it is shared with parallel streams and `CompletableFuture`. Give I/O its own executor.

**See also:** [JV3.10](#jv3-10) · [JV3.12](#jv3-12)

**Read more:** [ForkJoinPool Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ForkJoinPool.html) · [Fork/Join (Java Tutorials)](https://docs.oracle.com/javase/tutorial/essential/concurrency/forkjoin.html)

---

<a id="jv3-21"></a>

#### JV3.21 · ★★ · How do you find and test a race condition?

> **SHORT ANSWER**
>
> **Make it fail on purpose: start many threads at the same moment, repeat thousands of times, and check an invariant at the end.** Then diagnose with thread dumps and Java Flight Recorder (JFR) lock and park events, and prevent with code review, `@GuardedBy` annotations and static analysis.
>
> **A passing test proves little.** Races depend on timing, the CPU architecture and the JIT: use `jcstress` for memory-model questions.

**DETAILED ANSWER**

**Finding the bug**

1. *Reproduce.* A "start gun" (`CountDownLatch`) releases N threads together; each does the suspect operation many times; the main thread then checks an invariant (a count, a sum, no duplicate ids). Repeat in a loop, with more threads than cores.
2. *Read the code for the patterns.* Check-then-act on shared data, a read-modify-write on a non-atomic field, a lock that does not cover all accesses, a collection that is not thread-safe, a mutable object that is published without an edge, iteration while another thread modifies.
3. *Observe the live system.* Thread dumps (`jcmd <pid> Thread.print`) show who holds and who waits. JFR events (`jdk.JavaMonitorEnter`, `jdk.ThreadPark`) show contention. Logs with thread names and sequence numbers show orderings.
4. *Prove memory-model effects.* `jcstress` (OpenJDK) runs tiny concurrent tests millions of times and counts every outcome, including the "impossible" ones. It is the tool for questions about `volatile`, `final` and reordering.

**Preventing the bug**

- Prefer designs without shared mutable state (immutable data, message passing, one owner thread).
- Document the locking: `@GuardedBy("lock")` (from annotations used by SpotBugs and Error Prone) turns a convention into something a tool can check.
- Use static analysis (SpotBugs, Error Prone) and review concurrency code with a checklist: what is shared, who writes, which lock or edge protects it?

**Example.** A stress harness for a counter. Eight threads wait at a start gun, each increments 20,000 times, and the harness repeats five rounds. The `AtomicLong` version always reaches the exact total. The same harness would expose an unsynchronised `long` (it prints a smaller number most of the time, but nothing guarantees it, so the program asserts only on the correct version).

```java
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicLong;
import java.util.function.Supplier;

public class Main {
    interface Counter {
        void increment();

        long get();
    }

    static long runRound(Supplier<Counter> factory, int threads, int perThread) throws Exception {
        Counter counter = factory.get();
        ExecutorService ex = Executors.newFixedThreadPool(threads);
        CountDownLatch ready = new CountDownLatch(threads);
        CountDownLatch go = new CountDownLatch(1);
        try {
            Future<?>[] futures = new Future<?>[threads];
            for (int t = 0; t < threads; t++) {
                futures[t] = ex.submit(() -> {
                    ready.countDown();
                    go.await();                              // the start gun: all threads begin together
                    for (int i = 0; i < perThread; i++) {
                        counter.increment();
                    }
                    return null;
                });
            }
            assert ready.await(10, TimeUnit.SECONDS);
            go.countDown();
            for (Future<?> f : futures) {
                f.get(30, TimeUnit.SECONDS);
            }
        } finally {
            ex.shutdownNow();
        }
        return counter.get();
    }

    public static void main(String[] args) throws Exception {
        Supplier<Counter> atomic = () -> {
            AtomicLong value = new AtomicLong();
            return new Counter() {
                public void increment() {
                    value.incrementAndGet();
                }

                public long get() {
                    return value.get();
                }
            };
        };
        for (int round = 0; round < 5; round++) {
            assert runRound(atomic, 8, 20_000) == 160_000L;   // the invariant holds in every round
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- A bug that only appears in production under load: what do you do? Capture thread dumps and a JFR recording during the problem, look for threads blocked on the same monitor or spinning, and reproduce with a stress harness at the same concurrency.
- Is `Thread.sleep` a way to make a test deterministic? No. Use latches and barriers to force the interleaving you want to test.

**Watch out.** Adding logging or a debugger often hides the race, because it changes the timing. Reason about the code first, then reproduce.

**See also:** [JV3.3](#jv3-3) · [JV3.7](#jv3-7) · [JV3.9](#jv3-9)

**Read more:** [jcstress (OpenJDK)](https://github.com/openjdk/jcstress) · [JFR event reference (JDK 25)](https://sap.github.io/SapMachine/jfrevents/) · [Java Concurrency in Practice](https://jcip.net/)

<a id="jv3-practice"></a>

### Practice

**Exercise 1: reproduce and fix a lost update (30 minutes).**

1. Write a counter class with a plain `long` field and an `increment()` method. Start 8 threads with a start gun, each calling it 100,000 times.
2. Print the final value several times and note how it varies. Then fix it three ways: `synchronized`, `AtomicLong`, `LongAdder`.
3. Make the field `volatile` and show that it still fails.

Done when: you can explain in two sentences why `volatile` does not fix it and why `LongAdder` can beat `AtomicLong`.

**Exercise 2: a bounded pipeline (45 minutes).**

1. Build a producer, a bounded `ArrayBlockingQueue` and three consumers, with poison pills for shutdown.
2. Make one consumer slow and watch the producer block. Print the queue size every 100 ms.
3. Replace the queue with `SynchronousQueue` and describe the change in behaviour.

Done when: you can show back-pressure working and explain why you chose the queue size.

**Exercise 3: break and fix a thread pool (30 minutes).**

1. Create `newFixedThreadPool(2)` and submit 10 tasks that wait on a latch. Watch the queue grow with `getQueue().size()`.
2. Rebuild it as a `ThreadPoolExecutor` with a bounded queue and `CallerRunsPolicy`, then with `AbortPolicy`, and compare what the submitting thread experiences.
3. Take a thread dump with `jcmd <pid> Thread.print` while the pool is busy and find the worker threads.

Done when: you can recite the order "core threads, queue, extra threads, rejection" and show it with your own program.

**Exercise 4: deadlock, detect, fix (30 minutes).**

1. Write the two-lock deadlock with `synchronized`. Run it, take a thread dump and find the "Found one Java-level deadlock" section.
2. Fix it with a global lock order. Then fix it a second way with `tryLock(timeout)` and a retry with random back-off.

Done when: you can read the dump and name the two threads and the two locks involved.

<a id="jv3-reading"></a>

### Further reading

- [JLS chapter 17: Threads and Locks](https://docs.oracle.com/javase/specs/jls/se25/html/jls-17.html) - the memory model, happens-before and final field semantics, as the specification states them
- [java.util.concurrent package summary](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/package-summary.html) - the classes, and the memory consistency properties of each
- [Lesson: Concurrency (Java Tutorials)](https://docs.oracle.com/javase/tutorial/essential/concurrency/) - threads, synchronisation, liveness, guarded blocks, executors
- [JEP 444: Virtual Threads](https://openjdk.org/jeps/444) - the design, with the rules for use
- [JEP 491: Synchronize Virtual Threads without Pinning](https://openjdk.org/jeps/491) - what changed in Java 24 and what still pins
- [JEP 506: Scoped Values](https://openjdk.org/jeps/506) - final in Java 25
- [JEP 505: Structured Concurrency (Fifth Preview)](https://openjdk.org/jeps/505) - the preview API and its motivation
- [Java Concurrency in Practice](https://jcip.net/) - the standard book; the chapters on publication and the memory model are still the reference

---

<a id="jv4"></a>

## JV4 · JVM and performance

[↑ Contents](#contents)

**★★★ Must have.** **How deep to prepare.** Asked at senior level as "a service is slow or runs out of memory: what do you do?". Know the memory areas, how G1 and ZGC differ, how to read a GC log, how to find a leak, and how container limits change JVM behaviour.

<a id="jv4-notes"></a>

### Notes

A JVM process has more memory than the heap. Knowing where each kind of memory lives tells you which flag, which tool and which error message belong to a problem.

#### Where memory lives

| Area | Holds | Sized by | Typical error |
|---|---|---|---|
| Heap | objects and arrays | `-Xmx`, `-XX:MaxRAMPercentage` | `OutOfMemoryError: Java heap space` |
| Thread stacks | frames, locals | `-Xss` per thread | `StackOverflowError`, "unable to create native thread" |
| Metaspace | class metadata (native memory) | `-XX:MaxMetaspaceSize` | `OutOfMemoryError: Metaspace` |
| Code cache | JIT-compiled code | `-XX:ReservedCodeCacheSize` | JIT stops, slower code |
| Direct memory | `ByteBuffer.allocateDirect`, Netty | `-XX:MaxDirectMemorySize` | `OutOfMemoryError: Direct buffer memory` |
| GC and JVM internals | collector data, symbols | automatic | container killed (OOMKilled) |

The container sees heap plus all the other areas. A JVM with `-Xmx` equal to the container limit is killed by the kernel (exit code 137), because the other areas need memory too.

#### A diagnosis method

1. Is it CPU, memory, latency or a hang? Look at metrics first (CPU, heap after GC, GC pause time, thread count).
2. Take evidence: thread dumps (`jcmd <pid> Thread.print`), a JFR recording, a heap dump (`jcmd <pid> GC.heap_dump file`) or a GC log.
3. Form one hypothesis, change one thing, measure again.

#### Collectors in one table

| Collector | Goal | Notes |
|---|---|---|
| Serial | smallest footprint | single thread, tiny containers |
| Parallel | throughput | long pauses, batch jobs |
| G1 | balance of pause and throughput | default; heap split in regions; pause target `-XX:MaxGCPauseMillis` |
| ZGC | pauses under a millisecond or so, almost independent of heap size | generational mode is the default since Java 23 |
| Shenandoah | low pauses, concurrent compaction | generational mode is final in Java 25 |

**Example.** A service has long pauses once a day. The GC log shows full collections after the old generation fills, and the heap after each collection climbs. That is a leak, not a collector problem: take a heap dump and find what holds the objects.

**Watch out.** Do not tune flags before you know the problem. Most "GC problems" are allocation or leak problems in the application.

**Cheat sheet**

- Heap, stacks, metaspace, code cache and direct memory are separate; the container limit covers all of them.
- `-XX:MaxRAMPercentage` sizes the heap from the container limit (default 25%); `-Xmx` fixes it.
- G1 is the default; ZGC and Shenandoah are low-pause options for large heaps. Java 27 makes G1 the default everywhere.
- Read GC logs with `-Xlog:gc*`; watch pause time, allocation rate, and heap after GC.
- A heap after each full GC that keeps growing means a leak. Use a heap dump and a dominator tree (Eclipse MAT).
- JFR (`-XX:StartFlightRecording`) is low-overhead and safe in production. Async-profiler gives flame graphs.
- `ClassNotFoundException` is a checked failure of `Class.forName`; `NoClassDefFoundError` means a class that existed at compile time is missing or failed to initialise at run time.
- JIT: interpreter, then C1, then C2 (tiered). A benchmark must warm up; use JMH.
- `OutOfMemoryError` has many kinds: heap, metaspace, direct buffer, native thread, GC overhead. Each needs a different fix.
- Weak and soft references are for caches the GC may clear; strong references cause leaks.
- CDS and AppCDS cut start-up time; native image cuts it further but changes peak performance and reflection.

<a id="jv4-questions"></a>

### Questions

- [JV4.1](#jv4-1) ★★★ What are the JVM memory areas and what lives where?
- [JV4.2](#jv4-2) ★★★ How do G1 and ZGC differ, and how do you diagnose long pauses?
- [JV4.3](#jv4-3) ★★★ How do you find a memory leak in production?
- [JV4.4](#jv4-4) ★★★ How do container memory and CPU limits affect the JVM?
- [JV4.5](#jv4-5) ★★ How does the JIT compiler work, and why does a benchmark need warm-up?
- [JV4.6](#jv4-6) ★★ How do class loaders work, and what is the difference between ClassNotFoundException and NoClassDefFoundError?
- [JV4.7](#jv4-7) ★★★ How do you investigate a slow service or high CPU with JFR, thread dumps and profilers?
- [JV4.8](#jv4-8) ★★ What kinds of OutOfMemoryError exist and what do you do for each?
- [JV4.9](#jv4-9) ★★ What are strong, soft, weak and phantom references, and when do you use them?
- [JV4.10](#jv4-10) ★★ How do you reduce start-up time and footprint: CDS, AppCDS and native image?
- [JV4.11](#jv4-11) ★★ What do compact object headers and the other recent memory features change?
- [JV4.12](#jv4-12) ★★ Why are hand-written Java benchmarks wrong, and what is JMH?

---

<a id="jv4-1"></a>

#### JV4.1 · ★★★ · What are the JVM memory areas and what lives where?

> **SHORT ANSWER**
>
> **The heap holds objects (young and old generation). Each thread has its own stack for frames and local variables. Metaspace holds class metadata in native memory. The code cache holds JIT-compiled code. Direct buffers and the JVM's own structures use native memory too.**
>
> The container limit covers all of these, not only the heap.

**DETAILED ANSWER**

New objects are allocated in the young generation (a thread-local allocation buffer makes this very fast). Objects that survive several collections are promoted to the old generation. Objects that do not escape a method can be removed by escape analysis and never reach the heap. A thread stack is created per thread (about 1 MB by default on 64-bit Linux), so 5,000 threads cost gigabytes outside the heap. Metaspace replaced PermGen in Java 8, and grows until its limit or the machine limit.

**Follow-ups to expect**

- Where do `static` fields live? Their values are on the heap (as part of the class's mirror object); the class metadata is in metaspace.
- Stack or heap for a local object? Conceptually the heap; escape analysis may allocate it in registers.

**Watch out.** "Set -Xmx to the container size" is a recipe for OOMKilled. Leave room for metaspace, stacks and direct memory.

**See also:** [JV4.4](#jv4-4) · [JV4.10](#jv4-10)

**Read more:** [Java Virtual Machine Guide: Memory](https://docs.oracle.com/en/java/javase/25/vm/) · [HotSpot GC Tuning Guide](https://docs.oracle.com/en/java/javase/25/gctuning/)

---

<a id="jv4-2"></a>

#### JV4.2 · ★★★ · How do G1 and ZGC differ, and how do you diagnose long pauses?

> **SHORT ANSWER**
>
> **G1 splits the heap into regions and collects the ones with the most garbage first, mostly in short stop-the-world pauses aimed at a target (`-XX:MaxGCPauseMillis`). ZGC does almost all of its work concurrently with the application, so pauses stay very short and do not grow with heap size, at the cost of some CPU and memory.**
>
> **To diagnose a long pause, read the GC log** (`-Xlog:gc*`): find the pause type and cause, the heap before and after, and whether the pause is evacuation, remark or a full GC.

**DETAILED ANSWER**

G1 is the default and fits most services. Choose ZGC when pause time is a service-level target and the heap is large (many gigabytes), or Shenandoah for similar goals. A long G1 pause usually has one of these causes: a big live set that must be copied, humongous allocations (arrays larger than half a region), a to-space exhaustion or a full GC after the old generation fills, or the machine being starved (swap, CPU throttling, a noisy neighbour: look at "real" versus "user and sys" time in the log).

Diagnosis steps: turn on the log, find the longest pauses, check their cause, then look at the allocation rate and at heap after GC. If the heap after GC grows, you have a leak. If pauses grow with the live set, tune the heap size or switch collector. Pause time and throughput trade off, so state your target first.

```text
java -Xlog:gc*:file=gc.log:time,uptime,level,tags -XX:+UseZGC -jar app.jar
```

**Follow-ups to expect**

- What is a humongous object in G1? An allocation of at least half a region; it goes straight to the old generation and can cause fragmentation.
- Is ZGC always better? No. It uses more memory and CPU for the concurrent work; throughput-oriented batch jobs often prefer G1 or Parallel.

**Watch out.** Check CPU throttling in containers before you blame the collector: a throttled GC thread looks like a long pause.

**See also:** [JV4.3](#jv4-3) · [JV4.8](#jv4-8)

**Read more:** [HotSpot GC Tuning Guide](https://docs.oracle.com/en/java/javase/25/gctuning/) · [JEP 439: Generational ZGC](https://openjdk.org/jeps/439)

---

<a id="jv4-3"></a>

#### JV4.3 · ★★★ · How do you find a memory leak in production?

> **SHORT ANSWER**
>
> **Confirm the leak first: the heap after each full GC keeps growing over hours.** Then take a heap dump (`jcmd <pid> GC.heap_dump file.hprof`), open it in Eclipse MAT or a similar tool, look at the dominator tree and the biggest retained sizes, and follow the path to the GC roots to see what holds the objects.
>
> Compare two dumps taken some time apart to see which class grows.

**DETAILED ANSWER**

Typical leaks: a static or long-lived collection that only grows (a cache without eviction, a listener list), `ThreadLocal` values in pools, unclosed resources (connections, streams), class loaders that cannot be unloaded after a redeploy, and large per-session objects. A leak is "memory that is reachable but no longer needed", so the garbage collector cannot help.

Practical points: a heap dump pauses the JVM and writes a file as large as the live heap, so do it on one instance and make sure there is disk space. Set `-XX:+HeapDumpOnOutOfMemoryError -XX:HeapDumpPath=...` so the evidence exists when the crash comes. In JFR, the old-object sample event can point to leak candidates with little overhead. Watch the live set metric, not the heap used (which includes garbage).

**Follow-ups to expect**

- How do you tell a leak from a big but stable heap? A leak grows without bound; a stable live set plateaus after warm-up.
- A native memory leak? The heap is stable but the process grows: use Native Memory Tracking (`-XX:NativeMemoryTracking=summary` and `jcmd VM.native_memory`).

**Watch out.** Heap dumps contain passwords and personal data. Treat the file as sensitive.

**See also:** [JV4.1](#jv4-1) · [JV4.9](#jv4-9)

**Read more:** [Troubleshooting Guide: memory leaks](https://docs.oracle.com/en/java/javase/25/troubleshoot/) · [Eclipse Memory Analyzer](https://eclipse.dev/mat/)

---

<a id="jv4-4"></a>

#### JV4.4 · ★★★ · How do container memory and CPU limits affect the JVM?

> **SHORT ANSWER**
>
> **Modern JVMs read the container's cgroup limits.** Heap defaults to 25% of the memory limit (`-XX:MaxRAMPercentage` changes it), and `availableProcessors()` follows the CPU limit, which sizes the GC threads and the common `ForkJoinPool`.
>
> **Set the heap to a share of the limit (for example 60 to 75%)** and leave the rest for metaspace, thread stacks, direct memory and the JVM. With a heap near the limit the kernel kills the process (OOMKilled, exit 137).

**DETAILED ANSWER**

CPU: a limit of 1 CPU makes the JVM choose the serial collector in old versions and gives the common pool almost no parallelism, so code that works on a laptop can stall in the cluster. CPU limits also throttle (the kernel stops the container for part of each 100 ms period), which shows as latency spikes and long GC pauses even when average CPU is low. Many teams set CPU requests but no CPU limit for latency-sensitive services; that is a policy decision, so know both sides.

```java
public class Main {
    public static void main(String[] args) {
        Runtime rt = Runtime.getRuntime();
        assert rt.availableProcessors() >= 1;                         // follows the container CPU limit
        assert rt.maxMemory() > 0;                                    // the heap limit the JVM chose
        System.out.println("cpus=" + rt.availableProcessors() + " maxHeapMB=" + rt.maxMemory() / (1024 * 1024));
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- How do you see what the JVM decided? `java -XX:+PrintFlagsFinal -version` shows the values, and `jcmd <pid> VM.flags` shows them for a running process.
- What about the Kubernetes `requests` and `limits`? The limit is the hard cap (kill); the request is for scheduling.

**Watch out.** Check `availableProcessors()` inside the container, not on your laptop. Thread pools sized from it change with the limit.

**See also:** [JV4.1](#jv4-1) · [JV4.2](#jv4-2)

**Read more:** [Java in containers (Oracle docs)](https://docs.oracle.com/en/java/javase/25/docs/specs/man/java.html) · [Kubernetes: resource management for containers](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/)

---

<a id="jv4-5"></a>

#### JV4.5 · ★★ · How does the JIT compiler work, and why does a benchmark need warm-up?

> **SHORT ANSWER**
>
> **The JVM first interprets bytecode, counts how often methods and loops run, and compiles hot ones: C1 quickly with light optimisation, then C2 with heavy optimisation (inlining, escape analysis, loop unrolling) based on the profile (tiered compilation).** If an assumption turns out wrong, it deoptimises back to the interpreter.
>
> **So the first seconds are slow and noisy;** a fair benchmark warms up and measures many iterations (use JMH).

**DETAILED ANSWER**

The JIT optimises on observed behaviour: if a call site has always seen one class, it inlines the call and guards the assumption. Loading a second class later invalidates it. This is why a method that was fast in a test can slow down in production when the data mix changes. Start-up and warm-up cost matter for short-lived processes (serverless, CLI tools), which is where AppCDS and native image help.

**Follow-ups to expect**

- What is OSR? On-stack replacement: switching a running loop from interpreted to compiled code.
- Can you see what is compiled? `-XX:+PrintCompilation`, or the JFR compilation events.

**Watch out.** A `main` method with a loop and a `System.nanoTime()` pair is not a benchmark.

**See also:** [JV4.12](#jv4-12)

**Read more:** [JEP 197: Segmented Code Cache](https://openjdk.org/jeps/197) · [HotSpot JIT: tiered compilation](https://docs.oracle.com/en/java/javase/25/vm/)

---

<a id="jv4-6"></a>

#### JV4.6 · ★★ · How do class loaders work, and what is the difference between `ClassNotFoundException` and `NoClassDefFoundError`?

> **SHORT ANSWER**
>
> **Class loaders form a parent-first hierarchy (bootstrap, platform, application): a loader asks its parent before it loads a class itself.** `ClassNotFoundException` is a checked exception thrown when code asks for a class by name (`Class.forName`, `loadClass`) and it cannot be found. **`NoClassDefFoundError` is an error: the class was there at compile time but is missing at run time, or its static initialiser failed earlier.**
>
> Look at the cause: a missing JAR, a version conflict, or an `ExceptionInInitializerError` before it.

**DETAILED ANSWER**

Frameworks and application servers use their own loaders to isolate applications. A class is identified by its name and its loader, so the same class loaded by two loaders gives `ClassCastException: X cannot be cast to X`. A loader that is still referenced (by a thread, a static, a `ThreadLocal`) keeps all of its classes alive, which is the classic redeploy leak.

```java
public class Main {
    public static void main(String[] args) {
        try {
            Class.forName("no.such.Type");
            throw new AssertionError("expected an exception");
        } catch (ClassNotFoundException expected) {
            // asked for a class by name: checked exception
        }
        assert Main.class.getClassLoader() != null;                   // the application class loader
        assert String.class.getClassLoader() == null;                 // JDK core classes come from the bootstrap loader
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- What does a custom class loader let you do? Plug-ins, hot reload, isolation. Child-first loading breaks the parent-first rule on purpose (servlet containers).
- How do you debug it? `-verbose:class`, or print `X.class.getProtectionDomain().getCodeSource()`.

**Watch out.** `NoClassDefFoundError` after an earlier `ExceptionInInitializerError` hides the first, real failure. Search the log for it.

**See also:** [JV4.3](#jv4-3)

**Read more:** [ClassLoader Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/ClassLoader.html)

---

<a id="jv4-7"></a>

#### JV4.7 · ★★★ · How do you investigate a slow service or high CPU with JFR, thread dumps and profilers?

> **SHORT ANSWER**
>
> **Start with the symptom: high CPU, high latency with low CPU, or a hang.** High CPU: take 2 or 3 thread dumps (`jcmd <pid> Thread.print`) or a flame graph and look for the hot methods. Low CPU but slow: look for threads waiting on locks, I/O or pools (blocked and waiting states). **JFR (`jcmd <pid> JFR.start duration=60s filename=rec.jfr`) is safe in production** and records CPU, allocation, locks, GC and I/O.
>
> Async-profiler gives low-bias flame graphs for CPU, allocation and lock time.

**DETAILED ANSWER**

Method: find the thread that uses the CPU (`top -H -p <pid>`), convert its id to hex, and find the `nid` in the thread dump. Several dumps seconds apart show whether the same threads sit in the same place. In JFR Mission Control look at hot methods, allocation by class and stack, lock contention (`jdk.JavaMonitorEnter`), and GC pauses. For latency, also measure outside the JVM: the downstream calls and the database, because most slow services wait for something else.

```text
jcmd <pid> Thread.print > dump1.txt
jcmd <pid> JFR.start name=rec duration=60s filename=/tmp/rec.jfr settings=profile
jcmd <pid> GC.heap_info
```

**Follow-ups to expect**

- JFR or a heap dump? JFR for behaviour over time; a heap dump for "what holds memory right now".
- Overhead of JFR? Low, in the order of a percent or two with default settings.

**Watch out.** A profiler run on your laptop with different data and no load tells you little. Profile a production-like instance under load.

**See also:** [JV4.2](#jv4-2) · [JV4.5](#jv4-5)

**Read more:** [JDK Flight Recorder (Oracle docs)](https://docs.oracle.com/en/java/javase/25/jfapi/) · [async-profiler](https://github.com/async-profiler/async-profiler)

---

<a id="jv4-8"></a>

#### JV4.8 · ★★ · What kinds of `OutOfMemoryError` exist and what do you do for each?

> **SHORT ANSWER**
>
> **The message after `OutOfMemoryError:` tells you which area is full.** *Java heap space*: a leak or a heap that is too small. *Metaspace*: too many classes (class loader leak, dynamic proxies). *Direct buffer memory*: off-heap buffers not freed. *Unable to create native thread*: too many threads or an OS limit. *GC overhead limit exceeded*: the JVM spends almost all time in GC.
>
> Always enable `-XX:+HeapDumpOnOutOfMemoryError`.

**DETAILED ANSWER**

Fix by cause, not by size. A bigger heap only delays a leak. For "native thread", reduce the number of threads (use pools or virtual threads) or the stack size, and check ulimits and container pid limits. For metaspace, look for repeated class generation (scripting engines, reflection proxies, redeploys). An `OutOfMemoryError` can happen in any thread, and the JVM may continue in a damaged state: many teams use `-XX:+ExitOnOutOfMemoryError` and let the orchestrator restart the process.

```java
public class Main {
    public static void main(String[] args) {
        try {
            long[] tooBig = new long[Integer.MAX_VALUE];              // fails immediately: larger than the VM allows
            throw new AssertionError("allocated " + tooBig.length);
        } catch (OutOfMemoryError expected) {
            assert expected.getMessage() != null;                     // the message names the area that failed
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- Should you catch `OutOfMemoryError`? Rarely; maybe to log and exit. Do not carry on.
- "GC overhead limit exceeded" fix? Same as heap space: find the retention or the allocation rate.

**Watch out.** Container OOMKilled is not a Java `OutOfMemoryError`. It is the kernel, and there is no Java stack trace.

**See also:** [JV4.1](#jv4-1) · [JV4.3](#jv4-3) · [JV4.4](#jv4-4)

**Read more:** [Troubleshooting OutOfMemoryError](https://docs.oracle.com/en/java/javase/25/troubleshoot/)

---

<a id="jv4-9"></a>

#### JV4.9 · ★★ · What are strong, soft, weak and phantom references, and when do you use them?

> **SHORT ANSWER**
>
> **A strong reference keeps an object alive. A soft reference is cleared only when memory is short (a memory-sensitive cache). A weak reference is cleared at the next GC once no strong reference remains (canonical maps, `WeakHashMap`, listeners). A phantom reference is for cleanup actions after an object is collected (`Cleaner`).**
>
> Most leaks are strong references that nobody removed.

**DETAILED ANSWER**

`WeakHashMap` holds its keys weakly, so an entry disappears when the key is no longer used anywhere else. It is a trap if the value references the key, because then the key stays reachable. For real caches use a library (Caffeine) with size limits and expiry. `java.lang.ref.Cleaner` replaces `finalize()`, which is deprecated for removal.

```java
import java.lang.ref.WeakReference;

public class Main {
    public static void main(String[] args) {
        Object payload = new Object();
        WeakReference<Object> weak = new WeakReference<>(payload);
        assert weak.get() == payload;                                  // still strongly reachable
        payload = null;
        for (int i = 0; i < 20 && weak.get() != null; i++) {
            System.gc();                                               // a hint only, so retry
        }
        assert weak.get() == null;                                     // cleared once nothing else holds it
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- Why is `finalize()` bad? Unpredictable timing, can resurrect objects, slows GC; use try-with-resources or `Cleaner`.
- `SoftReference` caches? Behaviour depends on the collector and heap pressure, so prefer explicit limits.

**Watch out.** `System.gc()` is a request. Never rely on it in production code.

**See also:** [JV4.3](#jv4-3)

**Read more:** [java.lang.ref package](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/ref/package-summary.html)

---

<a id="jv4-10"></a>

#### JV4.10 · ★★ · How do you reduce start-up time and footprint: CDS, AppCDS and native image?

> **SHORT ANSWER**
>
> **Class Data Sharing (CDS) maps pre-parsed JDK classes from an archive; AppCDS adds your application's classes,** which cuts start-up by a noticeable share with no code change. **A GraalVM native image compiles ahead of time into a native executable:** start-up in milliseconds and a small footprint, but longer builds, restrictions on reflection and dynamic features, and usually lower peak throughput than a warmed-up JIT.
>
> Recent JDKs add ahead-of-time caches (Project Leyden) that keep the JIT and reduce warm-up; their status changes by release, so check the current JEPs.

**DETAILED ANSWER**

Choose by need. Long-running services: JIT is fine, and AppCDS is cheap. Serverless functions and CLI tools: native image or AOT caches pay off. Spring Boot supports AOT processing and native images, with extra configuration for reflection, proxies and resources.

**Follow-ups to expect**

- What does native image give up? Dynamic class loading, some reflection without hints, and peak optimisation from runtime profiles.
- How do you try AppCDS? Run once with `-XX:ArchiveClassesAtExit=app.jsa`, then start with `-XX:SharedArchiveFile=app.jsa`.

**See also:** [JV4.5](#jv4-5)

**Read more:** [JEP 514: Ahead-of-Time Command-Line Ergonomics](https://openjdk.org/jeps/514) · [Class Data Sharing (Java docs)](https://docs.oracle.com/en/java/javase/25/vm/class-data-sharing.html)

---

<a id="jv4-11"></a>

#### JV4.11 · ★★ · What do compact object headers and the other recent memory features change?

> **SHORT ANSWER**
>
> **Compact object headers (JEP 519, product feature in Java 25, on by default in Java 27 through JEP 534) shrink the header of every object from 12 to 8 bytes on typical 64-bit JVMs.** Services with many small objects use less heap, and GC gets lighter.
>
> Generational ZGC arrived in 21 and became ZGC's only mode later; generational Shenandoah is final in 25 (JEP 521).

**DETAILED ANSWER**

Why it matters: a header is paid per object, so a heap with hundreds of millions of small objects can shrink by a visible amount without code changes. In Java 25 enable it with `-XX:+UseCompactObjectHeaders`; measure on your own workload. Libraries that rely on the old layout (some agents and serialisation tricks) need to be compatible.

**Follow-ups to expect**

- Any risk? Compatibility with tools that read object layouts; test with your libraries.

**Watch out.** Quote the exact figure from the JEP for your platform, and say you measured your own service.

**See also:** [JV4.1](#jv4-1)

**Read more:** [JEP 519: Compact Object Headers](https://openjdk.org/jeps/519) · [JEP 534: Compact Object Headers by Default](https://openjdk.org/jeps/534)

---

<a id="jv4-12"></a>

#### JV4.12 · ★★ · Why are hand-written Java benchmarks wrong, and what is JMH?

> **SHORT ANSWER**
>
> **A loop with `System.nanoTime()` mostly measures the JIT, not your code:** it may be interpreted at first, the result may be unused so the JIT removes the work (dead-code elimination), constants may be folded, and GC and other threads add noise. **JMH (Java Microbenchmark Harness) handles warm-up, forks a fresh JVM, and gives you `Blackhole` to consume results.**
>
> For load tests of services, beware coordinated omission: a tool that waits for each response hides the delays of requests that should have started.

**DETAILED ANSWER**

Use JMH for algorithm and data-structure choices, and a load-testing tool (Gatling, k6, wrk2) for services. Report percentiles (p50, p95, p99), not averages, and the test conditions: hardware, JVM flags, data size, number of threads. A benchmark that cannot be repeated is an anecdote.

**Follow-ups to expect**

- What is coordinated omission? A load generator that sends the next request only after the previous reply under-counts the latency of a stall.
- What is false sharing? Threads writing to different variables that share a cache line slow each other down (see the concurrency topic).

**See also:** [JV4.5](#jv4-5)

**Read more:** [JMH (OpenJDK Code Tools)](https://github.com/openjdk/jmh) · [How NOT to measure latency (Gil Tene)](https://www.youtube.com/watch?v=lJ8ydIuPFeU)

<a id="jv4-practice"></a>

### Practice

**Exercise 1: read a GC log (30 minutes).** Run a small program that allocates in a loop with `-Xlog:gc*:file=gc.log` and `-Xmx64m`. Find the pause times, the heap before and after, and the cause of each collection. Done when you can explain one line of the log word by word.

**Exercise 2: leak and find it (45 minutes).** Write a program with a static list that grows. Run it with `-XX:+HeapDumpOnOutOfMemoryError -Xmx64m`. Open the dump in Eclipse MAT and find the leak from the dominator tree. Done when you can show the path to the GC root.

**Exercise 3: flight recording (30 minutes).** Start any CPU-bound program, record 30 seconds with `jcmd <pid> JFR.start`, open the file in JDK Mission Control or run `jfr print --events jdk.ExecutionSample`. Done when you can name the hottest method.

<a id="jv4-reading"></a>

### Further reading

- [HotSpot Virtual Machine Garbage Collection Tuning Guide (JDK 25)](https://docs.oracle.com/en/java/javase/25/gctuning/) - collectors, sizing and tuning
- [JDK Flight Recorder (JDK 25)](https://docs.oracle.com/en/java/javase/25/jfapi/) - recording and events
- [Troubleshooting Guide (JDK 25)](https://docs.oracle.com/en/java/javase/25/troubleshoot/) - memory leaks, hangs and crashes
- [JEP 439: Generational ZGC](https://openjdk.org/jeps/439) - how and why ZGC became generational
- [JEP 519: Compact Object Headers](https://openjdk.org/jeps/519) - the memory saving, with measurements
- [async-profiler](https://github.com/async-profiler/async-profiler) - flame graphs for CPU, allocation and locks
- [Eclipse Memory Analyzer (MAT)](https://eclipse.dev/mat/) - heap dump analysis

---

<a id="jv5"></a>

## JV5 · Java 17 to 25

[↑ Contents](#contents)

**★★★ Must have.** **How deep to prepare.** Very likely asked at senior level as "what changed in Java since 8" or "what do you use from Java 17 or 21". Know records, sealed types, pattern matching, virtual threads, what is final and what is still preview, and how to choose an LTS.

<a id="jv5-notes"></a>

### Notes

Java ships a feature release every six months. Only some releases are long-term support (LTS): 8, 11, 17, 21 and 25. Production systems usually stay on LTS. Employers ask this topic to learn whether you write modern Java and whether you can migrate old code safely.

#### Release facts (checked on openjdk.org, December 2026)

| Release | General availability | LTS | Features a backend engineer should know |
|---|---|---|---|
| 17 | September 2021 | yes | sealed classes (JEP 409), strong encapsulation of JDK internals (JEP 403), records and text blocks already final |
| 21 | 19 September 2023 | yes | virtual threads (JEP 444), record patterns (440), pattern matching for `switch` (441), sequenced collections (431), generational ZGC (439) |
| 25 | 16 September 2025 | yes | scoped values final (506), flexible constructor bodies (513), compact source files and instance `main` (512), module import declarations (511), compact object headers (519), generational Shenandoah (521) |
| 26 | 17 March 2026 | no | HTTP/3 in the HTTP client (517), structured concurrency sixth preview (525), G1 throughput work (522) |
| 27 | 15 September 2026 | no | G1 default in all environments (523), compact object headers by default (534), post-quantum hybrid key exchange for TLS 1.3 (527), structured concurrency seventh preview (533) |

LTS releases come every two years, so the next one after 25 is expected to be 29 in September 2027 (a pattern, not a promise). Releases between LTS versions get updates only for six months.

#### Features by Java version (final, not preview)

- 9: modules, `List.of`. 10: `var`. 11: `HttpClient`, `String.isBlank` and `strip`.
- 14: switch expressions. 15: text blocks. 14/15: helpful `NullPointerException` messages.
- 16: records, pattern matching for `instanceof`. 17: sealed classes.
- 18: UTF-8 is the default charset. 21: virtual threads, record patterns, pattern matching for `switch`, sequenced collections.
- 22: unnamed variables and patterns (`_`). 24: stream gatherers, no more pinning in `synchronized`.
- 25: scoped values, flexible constructor bodies.

#### Still preview in 25 and later

Structured concurrency (fifth preview in 25, sixth in 26, seventh in 27), primitive types in patterns, stable values and lazy constants. Preview features need `--enable-preview` and can change: do not use them in production code.

**Watch out.** Say "final" or "preview" for every feature you mention. Mixing them up is the most common way to lose credibility on this topic.

**Cheat sheet**

- LTS releases: 8, 11, 17, 21, 25. Java 27 is out (15 September 2026) but not LTS.
- Records (16), sealed classes (17), pattern matching for `switch` and record patterns (21) are final.
- Virtual threads are final since 21; `synchronized` stopped pinning them in 24 (JEP 491).
- Scoped values are final in 25 (JEP 506). Structured concurrency is still preview (seventh preview in 27).
- Switch expressions (14), text blocks (15), `var` (10) are everyday syntax now.
- Since 17 the JDK internals are strongly encapsulated: `--add-opens` is needed for deep reflection.
- Since 18 the default charset is UTF-8. Since 24 the Security Manager cannot be enabled.
- Java 27 makes G1 the default collector everywhere and compact object headers the default.
- A migration from 8 to 21 or 25 breaks on removed APIs (Java EE modules, Nashorn), illegal reflective access and old libraries.

<a id="jv5-questions"></a>

### Questions

- [JV5.1](#jv5-1) ★★★ What problems do records, sealed types and pattern matching solve? Show an exhaustive switch.
- [JV5.2](#jv5-2) ★★★ How does pattern matching work for instanceof and switch?
- [JV5.3](#jv5-3) ★★★ What changed in your daily code between Java 8 and Java 21 or 25?
- [JV5.4](#jv5-4) ★★★ How do you choose a Java version for production, and what does LTS mean?
- [JV5.5](#jv5-5) ★★ What do virtual threads, scoped values, stream gatherers and structured concurrency look like today (final or…
- [JV5.6](#jv5-6) ★★★ What breaks when you migrate from Java 8 or 11 to 17, 21 or 25, and how do you do it safely?
- [JV5.7](#jv5-7) ★★ What are text blocks, var and switch expressions, and what are the style rules?
- [JV5.8](#jv5-8) ★★ What do flexible constructor bodies and compact source files (Java 25) change?
- [JV5.9](#jv5-9) ★ What do Java 26 and 27 add that matters to a backend engineer?

---

<a id="jv5-1"></a>

#### JV5.1 · ★★★ · What problems do records, sealed types and pattern matching solve? Show an exhaustive `switch`.

> **SHORT ANSWER**
>
> **Records remove the boilerplate of immutable data classes. Sealed types list every allowed subtype. Pattern matching tests and takes a value apart in one step.** Together they model "one of these shapes" as data, and the compiler checks that a `switch` over a sealed type covers every case, so no `default` is needed.
>
> Adding a new subtype later makes every incomplete `switch` fail to compile.

**DETAILED ANSWER**

A **record** declares `private final` fields, a canonical constructor, accessors, `equals`, `hashCode` and `toString`. A compact constructor validates the arguments. Records are shallowly immutable and cannot extend a class. A **sealed** interface or class names its permitted subclasses (`permits`), which must be `final`, `sealed` or `non-sealed`. **Pattern matching for `switch`** (final in 21) accepts type patterns, record patterns, guards (`when`) and `null`.

```java
public class Main {
    sealed interface Shape permits Circle, Rectangle, Square { }

    record Circle(double radius) implements Shape {
        Circle {
            if (radius <= 0) {
                throw new IllegalArgumentException("radius must be positive");   // compact constructor
            }
        }
    }

    record Rectangle(double width, double height) implements Shape { }

    record Square(double side) implements Shape { }

    static double area(Shape s) {
        return switch (s) {                                            // exhaustive: the compiler checks every case
            case Circle c -> Math.PI * c.radius() * c.radius();
            case Rectangle(double w, double h) -> w * h;               // record pattern
            case Square sq when sq.side() == 0 -> 0;                   // guard
            case Square sq -> sq.side() * sq.side();
        };
    }

    public static void main(String[] args) {
        assert area(new Rectangle(2, 3)) == 6.0;
        assert area(new Square(4)) == 16.0;
        assert Math.abs(area(new Circle(1)) - Math.PI) < 1e-12;
        assert new Rectangle(1, 2).equals(new Rectangle(1, 2));
        try {
            new Circle(-1);
            throw new AssertionError("expected an exception");
        } catch (IllegalArgumentException expected) {
            // validation in the compact constructor
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- When not to use a record? When the type needs mutable state, inheritance, or a JPA entity (entities need a no-argument constructor and mutable fields).
- Why avoid `default` in a switch over a sealed type? It switches off the completeness check.
- Records and serialisation or Jackson? Both work with records in current versions.

**Watch out.** A record is only shallowly immutable. A record with a `List` component needs `List.copyOf` in its compact constructor.

**See also:** [JV5.2](#jv5-2) · [JV5.3](#jv5-3)

**Read more:** [Records (Java Language Updates)](https://docs.oracle.com/en/java/javase/25/language/records.html) · [Sealed Classes (Java Language Updates)](https://docs.oracle.com/en/java/javase/25/language/sealed-classes-and-interfaces.html)

---

<a id="jv5-2"></a>

#### JV5.2 · ★★★ · How does pattern matching work for `instanceof` and `switch`?

> **SHORT ANSWER**
>
> **`obj instanceof String s` tests the type and binds `s` in one step, with no cast.** In a `switch`, `case Integer i when i > 5 ->` matches by type and an extra condition (a guard); `case null` handles null explicitly. Record patterns such as `case Point(int x, int y)` take a record apart and can be nested.
>
> Order matters: a more general pattern before a specific one is a compile error (dominance).

**DETAILED ANSWER**

Without a `case null`, a `switch` on `null` throws `NullPointerException`. Pattern variables have flow-sensitive scope: after `if (!(o instanceof String s)) return;` the name `s` is usable. Java 25 still has *primitive types in patterns* as a preview, so `case int i` on a boxed value is not yet standard.

```java
public class Main {
    record Point(int x, int y) { }

    record Line(Point from, Point to) { }

    static String describe(Object o) {
        return switch (o) {
            case null -> "null";
            case Integer i when i > 100 -> "big int";
            case Integer i -> "int " + i;
            case String s -> "string of " + s.length();
            case Line(Point(var x1, var y1), Point(var x2, var y2)) -> "line length^2 " + ((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
            default -> "other";
        };
    }

    public static void main(String[] args) {
        assert describe(null).equals("null");
        assert describe(500).equals("big int") && describe(7).equals("int 7");
        assert describe("abc").equals("string of 3");
        assert describe(new Line(new Point(0, 0), new Point(3, 4))).equals("line length^2 25");
        Object o = "text";
        if (o instanceof String s && s.length() == 4) {
            assert s.equals("text");                                   // s is in scope here, no cast
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- Why does Java use guards and not `&&` in a case? A case label is a pattern; the guard is a separate boolean condition.
- Is it faster than `instanceof` chains? About the same; the gain is correctness and exhaustiveness.

**Watch out.** A `default` with a sealed hierarchy hides new subtypes. Keep it only for open hierarchies such as `Object`.

**See also:** [JV5.1](#jv5-1)

**Read more:** [Pattern Matching (Java Language Updates)](https://docs.oracle.com/en/java/javase/25/language/pattern-matching.html) · [JEP 441: Pattern Matching for switch](https://openjdk.org/jeps/441)

---

<a id="jv5-3"></a>

#### JV5.3 · ★★★ · What changed in your daily code between Java 8 and Java 21 or 25?

> **SHORT ANSWER**
>
> **Less boilerplate and more safety.** `var`, text blocks, switch expressions, records, sealed types, pattern matching, `List.of`/`Map.of`, `Stream.toList()`, the standard `HttpClient`, helpful NullPointerException messages and UTF-8 by default. **For concurrency:** virtual threads (21) and scoped values (25); `synchronized` no longer pins virtual threads (24).
>
> **For the platform:** modules and strong encapsulation (since 9 and 17), the Security Manager is gone, and ZGC and G1 improved. Library choice changed too: Jakarta EE namespaces, Spring Boot 3 and 4 need Java 17 or newer.

**DETAILED ANSWER**

How to answer in an interview: pick five changes you actually use and show the before and after. Examples: a `Map.of` instead of the static initialiser block; a text block for JSON or SQL; `switch` expression with `yield`; `record` for DTOs; `HttpClient` instead of `HttpURLConnection`; `Optional.orElseThrow()`; `try-with-resources` on an existing variable (Java 9); `String.repeat`, `isBlank`, `strip` (11).

```java
import java.util.List;
import java.util.Map;

public class Main {
    record User(String name, int age) { }

    public static void main(String[] args) {
        var users = List.of(new User("ann", 31), new User("bob", 17));          // var, List.of, record
        String json = """
                {"name": "ann", "adult": true}
                """;                                                           // text block
        String label = switch (users.get(1).age() / 18) {                      // switch expression
            case 0 -> "minor";
            default -> "adult";
        };
        var adults = users.stream().filter(u -> u.age() >= 18).map(User::name).toList();   // Stream.toList (16)
        assert label.equals("minor") && adults.equals(List.of("ann"));
        assert json.strip().startsWith("{\"name\"");
        assert Map.of("k", 1).get("k") == 1;
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- What would you not use yet? Preview features such as structured concurrency.
- What about the module system? Most applications run on the class path; modules matter for the JDK itself and for libraries that ship `module-info`.

**Sample wording.** "In daily code I use records for data, switch expressions with pattern matching, text blocks for SQL and JSON, and virtual threads for blocking I/O. I have not put preview APIs into production."

**See also:** [JV5.1](#jv5-1) · [JV5.4](#jv5-4)

**Read more:** [Java Language Updates](https://docs.oracle.com/en/java/javase/25/language/) · [dev.java: Learn Java](https://dev.java/learn/)

---

<a id="jv5-4"></a>

#### JV5.4 · ★★★ · How do you choose a Java version for production, and what does LTS mean?

> **SHORT ANSWER**
>
> **Choose the newest LTS that your frameworks support, and plan the next upgrade.** Java 25 is the current LTS (September 2025); the earlier ones are 21, 17, 11 and 8. A non-LTS release such as 26 or 27 gets updates for only six months.
>
> **LTS means vendors provide security updates for years,** with different dates per vendor (Oracle, Eclipse Temurin, Amazon Corretto, Red Hat and others). Look up the vendor's own timeline before you promise a date.

**DETAILED ANSWER**

Practical rules. (1) New services start on the current LTS. (2) Keep a CI job that builds on the next release, so the upgrade is small. (3) Check what your framework needs: Spring Boot 3 requires Java 17 or later, and Boot 4 builds on Spring Framework 7 with a Java 17 baseline and support up to the newest LTS. (4) Container images: use a maintained JRE or JDK image and pin the tag. (5) Do not run production on a release that has lost updates.

The cost of staying on an old LTS is unpatched security issues and missing performance work (for example, generational ZGC in 21, compact object headers in 25). The cost of running a short-lived release is a forced upgrade every six months.

**Follow-ups to expect**

- Is Java 27 worth it? Only if you have the capacity for six-month upgrades; most teams wait for the next LTS.
- Who pays for support? OpenJDK builds from several vendors are free; some vendors sell extended support.

**Watch out.** Quote dates only after checking the vendor page. Support timelines differ and change.

**See also:** [JV5.5](#jv5-5) · [JV5.6](#jv5-6)

**Read more:** [OpenJDK: JDK 25](https://openjdk.org/projects/jdk/25/) · [OpenJDK: JDK 27](https://openjdk.org/projects/jdk/27/) · [Spring Boot system requirements](https://docs.spring.io/spring-boot/system-requirements.html)

---

<a id="jv5-5"></a>

#### JV5.5 · ★★ · What do virtual threads, scoped values, stream gatherers and structured concurrency look like today (final or preview)?

> **SHORT ANSWER**
>
> **Final:** virtual threads (21), stream gatherers (24), scoped values (25), sequenced collections (21), record patterns (21). **Still preview:** structured concurrency (fifth preview in 25, sixth in 26, seventh in 27), primitive patterns, stable values and lazy constants.
>
> Preview APIs need `--enable-preview` and may change, so keep them out of production code.

**DETAILED ANSWER**

What each gives you. *Virtual threads* make blocking code scalable (see the concurrency topic). *Scoped values* are immutable per-call context that replaces many `ThreadLocal` uses. *Stream gatherers* (`Stream.gather`) let you write custom intermediate operations such as windowing (`Gatherers.windowFixed`) and scan. *Structured concurrency* treats forked subtasks as one unit of work with fail-fast cancellation.

```java
import java.util.List;
import java.util.stream.Gatherers;

public class Main {
    static final ScopedValue<String> USER = ScopedValue.newInstance();

    public static void main(String[] args) throws Exception {
        List<List<Integer>> windows = List.of(1, 2, 3, 4, 5).stream()
                .gather(Gatherers.windowFixed(2))                       // stream gatherers, final since Java 24
                .toList();
        assert windows.equals(List.of(List.of(1, 2), List.of(3, 4), List.of(5)));

        ScopedValue.where(USER, "alice").run(() -> {                    // scoped values, final in Java 25
            assert USER.get().equals("alice");
        });

        Thread vt = Thread.ofVirtual().start(() -> { });                // virtual threads, final since Java 21
        vt.join();
        assert vt.isVirtual();
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- How do you try a preview feature? `javac --release 25 --enable-preview` and `java --enable-preview`.
- Why do previews exist? So that the community can test an API before it is frozen for good.

**Watch out.** A preview class file only runs on the exact Java version that compiled it.

**See also:** [JV5.4](#jv5-4)

**Read more:** [JEP 485: Stream Gatherers](https://openjdk.org/jeps/485) · [JEP 506: Scoped Values](https://openjdk.org/jeps/506) · [JEP 505: Structured Concurrency (Fifth Preview)](https://openjdk.org/jeps/505)

---

<a id="jv5-6"></a>

#### JV5.6 · ★★★ · What breaks when you migrate from Java 8 or 11 to 17, 21 or 25, and how do you do it safely?

> **SHORT ANSWER**
>
> **The common breakages are: strong encapsulation of JDK internals (`InaccessibleObjectException`, fix with libraries upgrades or `--add-opens`), removed modules and APIs (Java EE and CORBA in 11, Nashorn), old libraries and bytecode tools that cannot read new class files, and the `javax` to `jakarta` rename in Jakarta EE 9+ frameworks.**
>
> **Migrate in steps:** build and test on the new JDK, upgrade dependencies first, run `jdeps` and `jdeprscan`, fix warnings, then change the language level.

**DETAILED ANSWER**

A checklist. (1) Run the build and tests on the target JDK while still compiling for the old release. (2) Update the build plugins, test frameworks and mocking libraries (Mockito, ByteBuddy, Lombok, JaCoCo, ASM versions must understand the new class file format). (3) `jdeps --jdk-internals` lists uses of internal APIs. (4) Reflection into `java.base` fails by default since Java 17 (JEP 403): upgrade the library, and use `--add-opens` only as a stop-gap. (5) Java EE APIs (JAXB, JAX-WS, `javax.annotation`) must be added as dependencies; Spring Boot 3 and later use `jakarta.*`. (6) The default charset is UTF-8 since 18; the Security Manager is deprecated for removal and cannot be enabled since 24; finalisation is deprecated for removal. (7) Container behaviour: the JVM reads cgroup limits, so re-check heap sizes. (8) Measure: GC defaults and performance changed.

**Follow-ups to expect**

- 8 to 25 in one jump or in steps? Both work. Steps (8 to 11 to 17 to 21) isolate the breakages; one jump is fine for small services with good tests.
- What is the cheapest win after the upgrade? Switching to virtual threads for blocking I/O, and updating the base image.

**Watch out.** A green build on the new JDK is not enough. Run the integration tests and a load test: reflection and bytecode problems appear at run time.

**See also:** [JV5.4](#jv5-4)

**Read more:** [JEP 403: Strongly Encapsulate JDK Internals](https://openjdk.org/jeps/403) · [Spring Boot 3.0 Migration Guide](https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.0-Migration-Guide)

---

<a id="jv5-7"></a>

#### JV5.7 · ★★ · What are text blocks, `var` and switch expressions, and what are the style rules?

> **SHORT ANSWER**
>
> **Text blocks (`"""`) are multi-line string literals with incidental indentation removed. `var` infers the type of a local variable. Switch expressions return a value, use `->` with no fall-through, and must be exhaustive.**
>
> Use `var` when the type is obvious on the right-hand side; never for fields or method signatures.

**DETAILED ANSWER**

Text block rules: the closing delimiter position sets the indentation; trailing spaces are removed; `\` at a line end suppresses the newline; `.formatted(...)` fills values. Good for SQL, JSON and HTML. `var` is not dynamic typing: the type is fixed at compile time. A switch expression with several statements uses `yield` to return a value. A `switch` over an enum without a `default` is checked for completeness when it is an expression.

```java
import java.util.List;

public class Main {
    enum Day { MON, TUE, SAT, SUN }

    public static void main(String[] args) {
        String sql = """
                SELECT id, name
                FROM users
                WHERE age > %d
                """.formatted(18);
        assert sql.startsWith("SELECT id, name\n") && sql.endsWith("age > 18\n");

        var days = List.of(Day.MON, Day.SAT);
        for (var d : days) {
            int hours = switch (d) {                                   // exhaustive without default for an enum
                case MON, TUE -> 8;
                case SAT, SUN -> {
                    int base = 0;
                    yield base;                                        // a block needs yield
                }
            };
            assert hours == (d == Day.MON ? 8 : 0);
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- Can `var` hurt readability? Yes, in `var x = service.process();` where the type is unclear.
- Is the `switch` statement still fall-through? The old `case X:` form still falls through; the arrow form does not.

**See also:** [JV5.3](#jv5-3)

**Read more:** [Text Blocks (Java Language Updates)](https://docs.oracle.com/en/java/javase/25/language/text-blocks.html)

---

<a id="jv5-8"></a>

#### JV5.8 · ★★ · What do flexible constructor bodies and compact source files (Java 25) change?

> **SHORT ANSWER**
>
> **Flexible constructor bodies (final in 25) let you run statements before `super(...)` or `this(...)`, as long as they do not use the object being built.** You can validate or compute arguments first, and assign your own fields early. **Compact source files and instance `main` (final in 25)** let a small program be a file with a plain `void main()`, and module import declarations (`import module java.base;`) import a whole module.
>
> The first fixes the old "overridable method called from a super constructor" trap; the second is for teaching and scripts.

**DETAILED ANSWER**

Before 25, `super(...)` had to be the first statement, so validation needed a static helper method. Now `Child(int x) { if (x < 0) throw new IllegalArgumentException(); super(x); }` is legal. Code before `super` cannot read `this` and cannot call instance methods, but it can assign fields of the subclass, so a parent constructor that calls an overridden method sees initialised values.

**Follow-ups to expect**

- Are these features for production? Flexible constructor bodies yes; compact source files mainly for learning and scripts.
- Can you still run single-file programs with `java File.java`? Yes, since Java 11.

**See also:** [JV5.3](#jv5-3)

**Read more:** [JEP 513: Flexible Constructor Bodies](https://openjdk.org/jeps/513) · [JEP 512: Compact Source Files and Instance Main Methods](https://openjdk.org/jeps/512)

---

<a id="jv5-9"></a>

#### JV5.9 · ★ · What do Java 26 and 27 add that matters to a backend engineer?

> **SHORT ANSWER**
>
> **Java 26 (March 2026): HTTP/3 in the `HttpClient` (JEP 517) and less synchronisation in G1 (JEP 522). Java 27 (September 2026): G1 becomes the default collector in all environments (JEP 523), compact object headers are on by default (JEP 534, less heap per object), and TLS 1.3 gets a post-quantum hybrid key exchange (JEP 527).**
>
> Neither is an LTS release. Their features reach the next LTS.

**DETAILED ANSWER**

What to say: compact object headers shrink each object header from 12 bytes to 8 on typical 64-bit JVMs, which lowers heap use and can improve cache behaviour; check the exact numbers in the JEP and measure your own service. "G1 in all environments" matters for small containers where the JVM used to pick the serial collector. The post-quantum key exchange protects recorded traffic against a future quantum computer.

**Follow-ups to expect**

- Should you move to 27 now? Test it in CI; production waits for an LTS unless you can upgrade every six months.

**Watch out.** These were checked on the openjdk.org release pages for this document. Verify again before you quote them.

**See also:** [JV5.4](#jv5-4)

**Read more:** [JEP 523: Make G1 the Default Garbage Collector in All Environments](https://openjdk.org/jeps/523) · [JEP 534: Compact Object Headers by Default](https://openjdk.org/jeps/534) · [JEP 517: HTTP/3 for the HTTP Client API](https://openjdk.org/jeps/517)

<a id="jv5-practice"></a>

### Practice

**Exercise 1: model with sealed types (30 minutes).** Take a class hierarchy with an `instanceof` chain (for example payment methods). Rewrite it as a sealed interface with records and a `switch`. Add a new subtype and confirm the compiler lists every switch to fix. Done when no `default` remains.

**Exercise 2: a migration dry run (45 minutes).** Take any older project or a sample that uses `javax.xml.bind`, `Nashorn` or reflection into `sun.misc`. Compile and run it on JDK 25, run `jdeps --jdk-internals`, and fix each message. Done when you can list the three most common breakages from your own run.

**Exercise 3: version cheat sheet (20 minutes).** From memory write a table of Java 8, 11, 17, 21, 25 with the three features of each. Check it against the OpenJDK release pages. Done when you can mark each feature final or preview without looking.

<a id="jv5-reading"></a>

### Further reading

- [OpenJDK: JDK 25](https://openjdk.org/projects/jdk/25/) - the JEP list and schedule of the current LTS
- [OpenJDK: JDK 21](https://openjdk.org/projects/jdk/21/) - the previous LTS: virtual threads, record patterns, sequenced collections
- [Java Language Updates](https://docs.oracle.com/en/java/javase/25/language/) - records, sealed classes, pattern matching and text blocks explained
- [dev.java](https://dev.java/learn/) - the official learning site for modern Java
- [JEP 403: Strongly Encapsulate JDK Internals](https://openjdk.org/jeps/403) - why old reflection code fails on 17 and later
- [JEP 444: Virtual Threads](https://openjdk.org/jeps/444) - the design and rules of use

---

<a id="jv6"></a>

## JV6 · I/O, time, reflection and serialisation

[↑ Contents](#contents)

**★★ Should have.** **How deep to prepare.** Asked often in short form: "how do you handle money?", "Instant or LocalDateTime?", "what is wrong with Java serialisation?". Know the pitfalls of BigDecimal and java.time well; the rest at the level of one clear paragraph each.

<a id="jv6-notes"></a>

### Notes

These are the library areas where small misunderstandings cause production bugs: wrong money totals, wrong times after a clock change, garbled text, and security holes from deserialisation. Each has one safe default.

#### Safe defaults

| Area | Default |
|---|---|
| Money | `BigDecimal` built from a `String`, or integer cents; explicit scale and `RoundingMode` |
| Points in time | `Instant` for storage and logs; `ZonedDateTime` (with a region ID) for human schedules |
| Text bytes | always name the charset: `StandardCharsets.UTF_8` |
| Files | `java.nio.file.Files` and `Path`, in try-with-resources |
| Object transfer | JSON or a schema format; avoid native Java serialisation |
| Plug-ins | `ServiceLoader` |

#### java.time types

| Type | Meaning | Use for |
|---|---|---|
| `Instant` | a point on the UTC time line | timestamps, storage |
| `LocalDate`, `LocalTime`, `LocalDateTime` | wall-clock reading, no zone | birthdays, opening hours, "09:30" |
| `ZonedDateTime` | local date-time plus region rules | meetings in a city, DST-aware maths |
| `OffsetDateTime` | local date-time plus a fixed offset | APIs and databases that store offsets |
| `Duration`, `Period` | time-based and date-based amounts | elapsed time vs calendar months |

**Watch out.** Never build money from a `double`: `new BigDecimal(0.1)` is 0.1000000000000000055511151231257827...

**Cheat sheet**

- `BigDecimal`: construct from `String`; `equals` compares scale (`1.0` is not `1.00`), use `compareTo`; always give `divide` a scale and `RoundingMode`.
- Banker's rounding is `HALF_EVEN`; the "school" rule is `HALF_UP`.
- `Instant` for machines, `ZonedDateTime` for people, `LocalDateTime` has no zone and cannot identify a moment.
- Use region IDs (`Europe/Amsterdam`), not fixed offsets or abbreviations.
- Inject a `Clock` to test time-dependent code.
- `DateTimeFormatter` is thread-safe; `SimpleDateFormat` is not.
- UTF-8 is the default charset since Java 18, but still pass the charset explicitly.
- `Files.lines` and `Files.walk` must be closed.
- Native Java deserialisation of untrusted data is a remote-code-execution risk; use `ObjectInputFilter` if you cannot avoid it.
- `Proxy.newProxyInstance` proxies interfaces only; class proxies need CGLIB or ByteBuddy.
- Reflection into JDK internals is blocked since Java 17 unless the package is opened.
- `ServiceLoader` finds implementations declared in `META-INF/services` or in `module-info` (`provides ... with`).

<a id="jv6-questions"></a>

### Questions

- [JV6.1](#jv6-1) ★★★ How do you handle money in Java, and what are the BigDecimal pitfalls?
- [JV6.2](#jv6-2) ★★★ What is the difference between Instant, LocalDateTime, ZonedDateTime and OffsetDateTime, and what are the DST…
- [JV6.3](#jv6-3) ★★ What is NIO.2 and how do Path and Files differ from java.io.File?
- [JV6.4](#jv6-4) ★★ What are the charset pitfalls when converting bytes and text?
- [JV6.5](#jv6-5) ★★ What are reflection, annotations and dynamic proxies used for, and what do they cost?
- [JV6.6](#jv6-6) ★★ Why is Java deserialisation dangerous, and what do you use instead?
- [JV6.7](#jv6-7) ★ What are ServiceLoader and the Java module system (JPMS) used for?

---

<a id="jv6-1"></a>

#### JV6.1 · ★★★ · How do you handle money in Java, and what are the `BigDecimal` pitfalls?

> **SHORT ANSWER**
>
> **Never use `double` or `float` for money.** Use `BigDecimal` built from a `String` (or an integer count of the smallest unit), with an explicit scale and rounding mode.
>
> **Pitfalls:** `new BigDecimal(0.1)` carries the binary error; `equals` compares scale as well as value (`1.0` is not equal to `1.00`), so use `compareTo`; `divide` without a scale and rounding mode throws for non-terminating results such as 1/3.

**DETAILED ANSWER**

Binary floating point cannot represent 0.1 exactly, so sums drift. `BigDecimal` stores an unscaled integer and a scale. Choose the scale from the currency (two decimals for EUR, none for JPY) and the rounding rule from the business rule: `HALF_EVEN` (banker's rounding) avoids bias over many operations and is common in finance, `HALF_UP` matches what people expect on paper. A `BigDecimal` as a `HashMap` key is a trap, because `1.0` and `1.00` are different keys: normalise with `setScale` or `stripTrailingZeros`.

```java
import java.math.BigDecimal;
import java.math.RoundingMode;

public class Main {
    public static void main(String[] args) {
        assert 0.1 + 0.2 != 0.3;                                         // double cannot represent these exactly
        assert new BigDecimal("0.1").add(new BigDecimal("0.2")).equals(new BigDecimal("0.3"));
        assert !new BigDecimal(0.1).equals(new BigDecimal("0.1"));       // built from a double: carries the error
        assert !new BigDecimal("1.0").equals(new BigDecimal("1.00"));    // equals compares the scale too
        assert new BigDecimal("1.0").compareTo(new BigDecimal("1.00")) == 0;
        BigDecimal third = BigDecimal.ONE.divide(new BigDecimal("3"), 4, RoundingMode.HALF_EVEN);
        assert third.toString().equals("0.3333");
        try {
            BigDecimal.ONE.divide(new BigDecimal("3"));                  // no scale: cannot be represented exactly
            throw new AssertionError("expected an exception");
        } catch (ArithmeticException expected) {
            // Non-terminating decimal expansion
        }
        assert new BigDecimal("2.345").setScale(2, RoundingMode.HALF_EVEN).toString().equals("2.34");
        assert new BigDecimal("2.345").setScale(2, RoundingMode.HALF_UP).toString().equals("2.35");
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- Cents as `long` instead? Fast and simple, but you must handle currencies with other decimals and any division by hand.
- How do you store it in the database? `NUMERIC(19,4)` or similar, mapped to `BigDecimal`; never `FLOAT`.
- Is there a money API? JSR 354 (`javax.money`) exists as a library; many teams use a small own `Money(amount, currency)` record.

**Watch out.** Round only at the end of a calculation and at the boundaries the business defines, not after every step.

**See also:** [JV6.2](#jv6-2)

**Read more:** [BigDecimal Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/math/BigDecimal.html)

---

<a id="jv6-2"></a>

#### JV6.2 · ★★★ · What is the difference between `Instant`, `LocalDateTime`, `ZonedDateTime` and `OffsetDateTime`, and what are the DST traps?

> **SHORT ANSWER**
>
> **`Instant` is a moment on the UTC time line (use it for timestamps and storage). `LocalDateTime` is a wall-clock reading with no zone: it does not identify a moment. `ZonedDateTime` adds a region ID such as `Europe/Amsterdam` and its daylight-saving rules; `OffsetDateTime` adds only a fixed offset.**
>
> **DST traps:** a local time can fall in a gap (it does not exist) or an overlap (it happens twice). `plusDays(1)` keeps the wall-clock time, `plusHours(24)` keeps elapsed time.

**DETAILED ANSWER**

Rules of thumb. Store and log `Instant` (or UTC). For "every Monday at 09:30 in Amsterdam", store the `LocalDateTime` or time and the zone ID, and compute the instant late, because governments change rules. Convert at the edge with `atZone(zone)` and `withZoneSameInstant(otherZone)`. Never use fixed offsets or three-letter abbreviations to mean a place. Inject a `java.time.Clock` instead of calling `Instant.now()` everywhere, so tests can fix the time.

```java
import java.time.Clock;
import java.time.Instant;
import java.time.LocalDateTime;
import java.time.ZoneId;
import java.time.ZoneOffset;
import java.time.ZonedDateTime;

public class Main {
    public static void main(String[] args) {
        ZoneId ams = ZoneId.of("Europe/Amsterdam");
        ZonedDateTime gap = ZonedDateTime.of(LocalDateTime.of(2026, 3, 29, 2, 30), ams);   // 02:30 does not exist
        assert gap.toLocalTime().toString().equals("03:30");

        ZonedDateTime saturday = ZonedDateTime.of(LocalDateTime.of(2026, 3, 28, 9, 30), ams);
        assert saturday.plusDays(1).toLocalTime().toString().equals("09:30");     // wall-clock time kept
        assert saturday.plusHours(24).toLocalTime().toString().equals("10:30");   // 24 real hours later

        Instant moment = Instant.parse("2026-06-01T12:00:00Z");
        assert moment.atZone(ams).getHour() == 14;                                // UTC+2 in summer
        assert moment.atOffset(ZoneOffset.UTC).getHour() == 12;

        Clock fixed = Clock.fixed(moment, ZoneOffset.UTC);                        // testable "now"
        assert Instant.now(fixed).equals(moment);
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- `Duration` or `Period`? `Duration` is exact seconds; `Period` is calendar units (a month is not a fixed number of seconds).
- What about `java.util.Date` and `SimpleDateFormat`? Legacy, mutable, and the formatter is not thread-safe; convert at the boundary with `toInstant()`.
- Which type goes in a JSON API? ISO-8601 strings: `Instant` as `2026-06-01T12:00:00Z`, or an offset date-time.

**Watch out.** A `LocalDateTime` in a database column of an international system is a bug waiting for the first user in another zone.

**See also:** [JV6.1](#jv6-1)

**Read more:** [Date Time (Java Tutorials)](https://docs.oracle.com/javase/tutorial/datetime/index.html) · [ZonedDateTime Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/ZonedDateTime.html)

---

<a id="jv6-3"></a>

#### JV6.3 · ★★ · What is NIO.2 and how do `Path` and `Files` differ from `java.io.File`?

> **SHORT ANSWER**
>
> **`Path` and `Files` (Java 7) replace `File`.** They have real error reporting (exceptions with causes instead of `false`), symbolic-link support, atomic move, directory walking and one-line read/write helpers (`readString`, `writeString`, `lines`, `walk`).
>
> **Streams from `Files.lines`, `Files.walk` and `Files.list` hold open handles: close them with try-with-resources.**

**DETAILED ANSWER**

Use `Files.readString(path)` and `Files.writeString(path, text)` for small files, `Files.newBufferedReader` for streaming text, and `Files.copy(..., REPLACE_EXISTING)` or `Files.move(..., ATOMIC_MOVE)` for safe replacement (write to a temp file in the same directory, then move). `Path.resolve` joins paths; `normalize` removes `..`, and a path from user input must be checked with `startsWith(base)` after normalising to prevent path traversal.

```java
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardCopyOption;
import java.util.stream.Stream;

public class Main {
    public static void main(String[] args) throws IOException {
        Path dir = Files.createTempDirectory("nio");
        try {
            Path tmp = dir.resolve("data.tmp");
            Path target = dir.resolve("data.txt");
            Files.writeString(tmp, "héllo\nworld\n", StandardCharsets.UTF_8);
            Files.move(tmp, target, StandardCopyOption.ATOMIC_MOVE);          // readers never see a half-written file
            assert Files.readString(target, StandardCharsets.UTF_8).startsWith("héllo");
            try (Stream<String> lines = Files.lines(target)) {
                assert lines.count() == 2;
            }
            Path evil = dir.resolve("../outside.txt").normalize();
            assert !evil.startsWith(dir);                                    // the traversal check
        } finally {
            try (Stream<Path> walk = Files.walk(dir)) {
                walk.sorted(java.util.Comparator.reverseOrder()).forEach(p -> p.toFile().delete());
            }
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- `File.delete()` returns `false` on failure. `Files.delete` throws a specific exception.
- Large files? Stream them; memory-map with `FileChannel.map` for random access.

**Watch out.** `Files.walk` without closing leaks directory handles.

**See also:** [JV6.4](#jv6-4)

**Read more:** [File I/O (Featuring NIO.2) (Java Tutorials)](https://docs.oracle.com/javase/tutorial/essential/io/fileio.html) · [Files Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

---

<a id="jv6-4"></a>

#### JV6.4 · ★★ · What are the charset pitfalls when converting bytes and text?

> **SHORT ANSWER**
>
> **Bytes only become text through a charset, so always name it:** `s.getBytes(StandardCharsets.UTF_8)`, `new String(bytes, StandardCharsets.UTF_8)`, `Files.readString(path, UTF_8)`. Since Java 18 (JEP 400) the default charset is UTF-8, but code, files and other systems may still use something else.
>
> **Wrong charset gives mojibake (`Ã©` for `é`) or silent replacement characters.** `String.length()` counts UTF-16 units, not user-visible characters.

**DETAILED ANSWER**

Problems to know. A `String` has no encoding; a byte array does. `System.out` uses the console's encoding (`stdout.encoding`), which can differ from the file default. HTTP bodies carry the charset in `Content-Type`. Emoji and some scripts need two `char`s (a surrogate pair), so `length()` and `charAt` can split them: use `codePointCount` and code-point streams. For decoding untrusted input use a `CharsetDecoder` with `REPORT` to fail on malformed bytes instead of replacing them.

```java
import java.nio.charset.StandardCharsets;

public class Main {
    public static void main(String[] args) {
        String s = "é";
        byte[] utf8 = s.getBytes(StandardCharsets.UTF_8);
        assert utf8.length == 2;
        assert new String(utf8, StandardCharsets.ISO_8859_1).equals("Ã©");       // wrong charset: mojibake
        assert new String(utf8, StandardCharsets.UTF_8).equals(s);
        String emoji = "😀";
        assert emoji.length() == 2 && emoji.codePointCount(0, emoji.length()) == 1;
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- What does `file.encoding` do now? It can still be set; the default is UTF-8 unless you ask for the native charset.
- Why does "é" sometimes have two code points? Composed versus decomposed forms: normalise with `java.text.Normalizer`.

**Watch out.** A test that passes on a UTF-8 laptop can fail on a build server with a different locale if the charset is implicit.

**See also:** [JV6.3](#jv6-3)

**Read more:** [JEP 400: UTF-8 by Default](https://openjdk.org/jeps/400) · [StandardCharsets Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/charset/StandardCharsets.html)

---

<a id="jv6-5"></a>

#### JV6.5 · ★★ · What are reflection, annotations and dynamic proxies used for, and what do they cost?

> **SHORT ANSWER**
>
> **Reflection reads and calls classes at run time by name; annotations add metadata that frameworks read; a dynamic proxy creates an object implementing given interfaces whose calls go to an `InvocationHandler`.** Spring, Hibernate, Jackson and JUnit are built on them: dependency injection, AOP, serialisation, test discovery.
>
> **Costs:** slower than direct calls (less so with `MethodHandle` and caching), no compile-time checks, and since Java 17 `setAccessible(true)` on JDK internals fails unless the package is opened.

**DETAILED ANSWER**

A JDK dynamic proxy works only for interfaces. To proxy a class, frameworks generate a subclass (CGLIB, ByteBuddy), so the class and its methods must not be `final`. This is why a self-call inside a Spring bean skips the proxy. Annotation processing at compile time (Lombok, MapStruct, Dagger) avoids run-time reflection and gives faster start-up, which is why frameworks move there for native images.

```java
import java.lang.reflect.InvocationHandler;
import java.lang.reflect.Proxy;
import java.util.ArrayList;
import java.util.List;

public class Main {
    interface Greeter {
        String greet(String name);
    }

    public static void main(String[] args) throws Exception {
        List<String> calls = new ArrayList<>();
        Greeter real = name -> "hello " + name;
        InvocationHandler handler = (proxy, method, a) -> {
            calls.add(method.getName());                                 // cross-cutting logic: logging, timing, security
            return method.invoke(real, a);
        };
        Greeter proxy = (Greeter) Proxy.newProxyInstance(
                Greeter.class.getClassLoader(), new Class<?>[] {Greeter.class}, handler);
        assert proxy.greet("ann").equals("hello ann");
        assert calls.equals(List.of("greet"));

        var m = String.class.getMethod("length");                        // reflection: call by name
        assert (int) m.invoke("abcd") == 4;
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Follow-ups to expect**

- Reflection or `MethodHandle`? Method handles are faster after JIT and checked at link time; reflection is simpler.
- Why do frameworks need `--add-opens`? Strong encapsulation blocks deep reflection into the JDK.

**See also:** [JV6.7](#jv6-7)

**Read more:** [Reflection (Java Tutorials)](https://docs.oracle.com/javase/tutorial/reflect/index.html) · [Proxy Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/reflect/Proxy.html)

---

<a id="jv6-6"></a>

#### JV6.6 · ★★ · Why is Java deserialisation dangerous, and what do you use instead?

> **SHORT ANSWER**
>
> **Deserialising untrusted bytes with `ObjectInputStream` can execute attacker-chosen code through "gadget chains" in classes on your class path.** It is a long-running source of remote-code-execution vulnerabilities (OWASP: insecure deserialisation).
>
> **Avoid native Java serialisation.** Exchange data as JSON, Protobuf or Avro into plain data types. If you must read serialised objects, set an allow-list `ObjectInputFilter` (a process-wide filter since JEP 290 and JEP 415).

**DETAILED ANSWER**

Why it is risky: deserialisation creates objects and runs methods (`readObject`, `readResolve`) before your code can check anything. Other problems: the format ties you to class structure (`serialVersionUID`), it leaks private fields, and records and enums have their own rules. Safer designs: map to a DTO, validate it, then build the domain object. Jackson has a similar risk with polymorphic typing enabled for arbitrary classes, so keep it restricted.

```java
ObjectInputFilter filter = ObjectInputFilter.Config.createFilter("com.example.dto.*;java.base/*;!*");
ObjectInputStream in = new ObjectInputStream(input);
in.setObjectInputFilter(filter);                    // allow-list: everything else is rejected
```

**Follow-ups to expect**

- How do you find usages? Search for `ObjectInputStream`, `readObject`, and libraries that use Java serialisation (some caches and session stores).
- Is `Serializable` always bad? It is fine in-process. The risk is untrusted input.

**Watch out.** A filter that blocks known bad classes (a deny-list) is weaker than an allow-list.

**See also:** [JV6.5](#jv6-5)

**Read more:** [Serialization Filtering (Java docs)](https://docs.oracle.com/en/java/javase/25/core/serialization-filtering1.html) · [OWASP Deserialization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Deserialization_Cheat_Sheet.html)

---

<a id="jv6-7"></a>

#### JV6.7 · ★ · What are `ServiceLoader` and the Java module system (JPMS) used for?

> **SHORT ANSWER**
>
> **`ServiceLoader` discovers implementations of an interface at run time (plug-ins, drivers, SPI).** On the class path, an implementation lists itself in `META-INF/services/<interface>`; in the module system `module-info.java` uses `provides X with Y` and `uses X`.
>
> **JPMS (Java 9) adds strong encapsulation:** a module exports only the packages it chooses, and `requires` declares dependencies. Most applications still run on the class path; the JDK itself and some libraries are modular.

**DETAILED ANSWER**

Use `ServiceLoader.load(Service.class)` and iterate (it is lazy). JDBC drivers and logging backends are found this way. JPMS gives reliable configuration and a smaller runtime (`jlink`), but mixing it with frameworks that use reflection needs `opens` declarations. Spring Boot applications normally run as class-path applications.

**Follow-ups to expect**

- Why `--add-opens`? A module can allow deep reflection into a package only if it `opens` it.
- ServiceLoader or Spring? Spring's DI is richer; `ServiceLoader` has no dependencies and is good for small plug-in points.

**See also:** [JV6.5](#jv6-5)

**Read more:** [ServiceLoader Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ServiceLoader.html) · [JEP 261: Module System](https://openjdk.org/jeps/261)

<a id="jv6-practice"></a>

### Practice

**Exercise 1: money without surprises (20 minutes).** Write `Money(BigDecimal amount, String currency)` as a record with scale taken from the currency, `add`, `multiply(rate)` and `allocate(int parts)` that never loses a cent. Done when 100.00 split in 3 sums to 100.00 and a test with 0.1 + 0.2 passes.

**Exercise 2: DST day (20 minutes).** For a weekly 09:30 meeting in Amsterdam, print the matching New York times for six weeks around the March clock changes. Done when you can explain each shift.

**Exercise 3: charset round trip (15 minutes).** Write a file with `é` and an emoji in UTF-8, read it back with ISO-8859-1, then correctly. Done when you can show the bytes and explain the wrong output.

<a id="jv6-reading"></a>

### Further reading

- [Date Time (Java Tutorials)](https://docs.oracle.com/javase/tutorial/datetime/index.html) - `java.time` explained by topic
- [BigDecimal Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/math/BigDecimal.html) - scale, precision, rounding modes
- [File I/O (Featuring NIO.2) (Java Tutorials)](https://docs.oracle.com/javase/tutorial/essential/io/fileio.html) - paths, files, walking trees
- [JEP 400: UTF-8 by Default](https://openjdk.org/jeps/400) - what changed in Java 18
- [Reflection (Java Tutorials)](https://docs.oracle.com/javase/tutorial/reflect/index.html) - classes, methods, fields at run time
- [OWASP Deserialization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Deserialization_Cheat_Sheet.html) - the attack and the defences

---

<a id="jv7"></a>

## JV7 · Build and test tooling

[↑ Contents](#contents)

**★★ Should have.** **How deep to prepare.** Asked as "how do you manage dependencies and test a service?". Know how Maven and Gradle resolve versions, how to find a conflict, what a BOM is, and how you use JUnit, Mockito and quality gates without over-mocking.

<a id="jv7-notes"></a>

### Notes

Build tools turn source into a tested artifact the same way on every machine. The interview questions are about repeatability (the same inputs give the same output), dependency control (which version wins and why) and tests that are fast and trustworthy.

#### Maven and Gradle

|  | Maven | Gradle |
|---|---|---|
| Model | fixed lifecycle (validate, compile, test, package, verify, install, deploy) | task graph you can extend |
| Config | XML `pom.xml` | Groovy or Kotlin DSL |
| Version conflict | nearest definition in the dependency tree wins | highest version wins (default) |
| Shared versions | BOM with `dependencyManagement` and `scope import` | `platform(...)` or version catalogs |
| Speed | slower for large builds | incremental builds, build cache, daemon |

#### Dependency scopes and configurations

Maven scopes: `compile`, `provided` (the runtime supplies it), `runtime`, `test`. Gradle separates `api` and `implementation` (what leaks to consumers), `compileOnly`, `runtimeOnly` and `testImplementation`. Keep test libraries out of production artifacts.

#### Test pyramid for a Java service

Many fast unit tests, fewer integration tests (database, HTTP) using real dependencies in containers, a few end-to-end tests. Mocks isolate your code from slow or unreliable collaborators; they are a tool, not a goal.

**Watch out.** Version ranges and `latest` make builds irreproducible. Pin versions and update them on purpose.

**Cheat sheet**

- Maven mediation: nearest definition wins; Gradle: highest version wins.
- Find a conflict: `mvn dependency:tree`, `gradle dependencies` or `dependencyInsight`; the Maven enforcer plugin can fail the build on convergence problems.
- A BOM (bill of materials) pins a consistent set of versions: Maven `import` scope, Gradle `platform`.
- `provided` and `compileOnly` mean "not packaged".
- Reproducible builds: pinned versions, fixed plugin versions, no timestamps, locked dependencies.
- JUnit 5 = Platform + Jupiter + Vintage; `@ParameterizedTest`, extensions instead of runners and rules.
- TestNG: groups, data providers, dependent tests, parallel config; JUnit 5 covers most of this now.
- Mockito: `mock` (all stubbed), `spy` (real object, partly stubbed); strict stubs catch unused stubbings.
- Do not mock types you do not own or value objects; prefer fakes or real objects in integration tests.
- Coverage shows what ran, not what is verified: pair JaCoCo with mutation testing and review.
- Quality gates (Checkstyle, Spotless, SonarQube) belong in CI so every change meets the same bar.

<a id="jv7-questions"></a>

### Questions

- [JV7.1](#jv7-1) ★★★ How do Maven and Gradle resolve dependency versions, and how do you diagnose a conflict?
- [JV7.2](#jv7-2) ★★ What are the main differences between Maven and Gradle, and when would you choose each?
- [JV7.3](#jv7-3) ★★★ JUnit 5 or TestNG: how do they differ?
- [JV7.4](#jv7-4) ★★★ How do you use Mockito well: mock, spy, strict stubs, and when not to mock?
- [JV7.5](#jv7-5) ★★ What do quality gates and coverage tell you, and what do they not?

---

<a id="jv7-1"></a>

#### JV7.1 · ★★★ · How do Maven and Gradle resolve dependency versions, and how do you diagnose a conflict?

> **SHORT ANSWER**
>
> **Maven picks the version that is nearest to your project in the dependency tree (the first declaration wins on a tie). Gradle picks the highest version requested anywhere in the graph.** You can force either: declare the version yourself (Maven `dependencyManagement`, Gradle constraints or `platform`).
>
> **Diagnose with `mvn dependency:tree -Dverbose` or `gradle dependencyInsight --dependency name`,** then align versions with a BOM, and enforce it with the Maven enforcer plugin or Gradle's strict versions.

**DETAILED ANSWER**

Typical symptom: `NoSuchMethodError` or `ClassNotFoundException` at run time, because two libraries want different versions of a third and the build chose one. Fixes: upgrade the library that is behind, exclude the transitive dependency, or manage the version centrally. A BOM (Spring Boot's dependency management is one) gives a tested set of versions, so you leave version numbers off the dependencies it covers.

```text
mvn dependency:tree -Dverbose -Dincludes=com.fasterxml.jackson.core
gradle dependencyInsight --dependency jackson-databind --configuration runtimeClasspath
```

**Follow-ups to expect**

- What is a transitive dependency? One that your dependency needs. You inherit it unless you exclude it.
- Why do builds become irreproducible? Version ranges, snapshots, and unpinned plugins.

**Watch out.** Excluding a transitive dependency to "fix" a conflict can hide a real incompatibility. Run the tests.

**See also:** [JV7.2](#jv7-2)

**Read more:** [Maven: Dependency Mechanism](https://maven.apache.org/guides/introduction/introduction-to-dependency-mechanism.html) · [Gradle: Dependency resolution](https://docs.gradle.org/current/userguide/dependency_resolution.html)

---

<a id="jv7-2"></a>

#### JV7.2 · ★★ · What are the main differences between Maven and Gradle, and when would you choose each?

> **SHORT ANSWER**
>
> **Maven is convention-based and uniform: a fixed lifecycle, declarative XML and a huge plug-in ecosystem, so every project looks the same.** **Gradle is more flexible and faster on big builds (incremental builds, build cache, daemon, parallel execution), with the build written in Groovy or Kotlin.**
>
> Choose Maven for predictability and simple builds; Gradle for large multi-module builds and custom logic. Both can build the same project, and many teams use both in different repositories.

**DETAILED ANSWER**

Multi-module builds: Maven uses a parent POM with modules; Gradle uses settings and subprojects with convention plug-ins. For reproducibility use the wrapper (`mvnw`, `gradlew`) so everyone uses the same tool version. Gradle's flexibility is also a risk: unrestricted build scripts can become hard to read.

**Follow-ups to expect**

- What is a Gradle version catalog? A central file (`libs.versions.toml`) with the dependency versions.
- Where do you cache? Local repository (`~/.m2`, `~/.gradle`) and a shared build cache in CI.

**See also:** [JV7.1](#jv7-1)

**Read more:** [Maven Getting Started](https://maven.apache.org/guides/getting-started/) · [Gradle User Manual](https://docs.gradle.org/current/userguide/userguide.html)

---

<a id="jv7-3"></a>

#### JV7.3 · ★★★ · JUnit 5 or TestNG: how do they differ?

> **SHORT ANSWER**
>
> **JUnit 5 (Platform, Jupiter, Vintage) has a modular design, `@ParameterizedTest`, nested tests, and an extension model that replaces runners and rules. TestNG has groups, data providers, test dependencies and XML-driven suites built in.**
>
> For new Java code, JUnit 5 is the default and is supported best by Spring Boot, IDEs and CI tools. TestNG remains common in existing codebases.

**DETAILED ANSWER**

Lifecycle: JUnit 5 uses `@BeforeEach`, `@AfterEach`, `@BeforeAll`, `@AfterAll`; TestNG uses `@BeforeMethod`, `@AfterMethod`, `@BeforeClass`. Parameterised tests: JUnit's `@ParameterizedTest` with `@ValueSource`, `@CsvSource`, `@MethodSource`; TestNG's `@DataProvider`. JUnit creates a new test instance per test method by default, so fields are not shared between tests. Parallel execution is configurable in both.

**Follow-ups to expect**

- How do you migrate? JUnit's Vintage engine runs old JUnit 4 tests; TestNG to JUnit 5 is a rewrite of annotations and assertions.
- How do you test exceptions? `assertThrows(Type.class, () -> ...)` in JUnit 5.

**See also:** [JV7.4](#jv7-4)

**Read more:** [JUnit 5 User Guide](https://junit.org/junit5/docs/current/user-guide/) · [TestNG documentation](https://testng.org/)

---

<a id="jv7-4"></a>

#### JV7.4 · ★★★ · How do you use Mockito well: mock, spy, strict stubs, and when not to mock?

> **SHORT ANSWER**
>
> **A mock replaces a collaborator, and you stub its answers and verify its calls. A spy wraps a real object and lets you stub only some methods.** Use strict stubs (`MockitoExtension`) so unused stubbings fail the test.
>
> **Do not mock what you do not own (use an adapter or a fake), value objects, or the class under test. Too many mocks test the implementation, not the behaviour,** and break on every refactoring.

**DETAILED ANSWER**

Good practice: mock only the boundaries (a repository, an HTTP client), keep the logic in plain objects that need no mocks, and test collaboration with a few `verify` calls on important side effects. `ArgumentCaptor` captures what was passed. Prefer fakes (an in-memory repository) for stateful collaborators, and Testcontainers for real databases in integration tests. Mockito's mock maker uses an agent: recent JDKs warn about dynamic agent loading, so the Mockito documentation describes how to configure the agent explicitly; check the version notes for your JDK and Mockito.

**Follow-ups to expect**

- `when(...).thenReturn` or `doReturn(...).when(...)`? The second form is needed for spies and for void methods.
- Mock a static method? Possible with `mockStatic`, but it is usually a sign to introduce an injectable dependency.

**Watch out.** `verify(mock, times(n))` on everything makes tests brittle. Verify outcomes, not every call.

**See also:** [JV7.3](#jv7-3) · [JV7.5](#jv7-5)

**Read more:** [Mockito documentation](https://javadoc.io/doc/org.mockito/mockito-core/latest/org/mockito/Mockito.html) · [Mocks Aren't Stubs (Martin Fowler)](https://martinfowler.com/articles/mocksArentStubs.html)

---

<a id="jv7-5"></a>

#### JV7.5 · ★★ · What do quality gates and coverage tell you, and what do they not?

> **SHORT ANSWER**
>
> **Coverage (JaCoCo) shows which lines or branches ran during the tests, not whether the tests check anything.** A test with no assertions gives full coverage. **Mutation testing (PIT) changes the code and checks that tests fail,** which measures test strength.
>
> Quality gates in CI (Spotless for formatting, Checkstyle for rules, SonarQube for bugs, smells and security hotspots, a coverage floor on new code) make the bar the same for every change.

**DETAILED ANSWER**

Use gates on *new code* to avoid a big-bang cleanup of old code, and fail the build on blocker issues. Chasing a high overall coverage number leads to low-value tests. Review the tests themselves: are the assertions meaningful, are edge cases and failures covered?

**Follow-ups to expect**

- What coverage target is sensible? A floor on new code (around 70 to 80%) plus attention to critical paths; numbers are a guide, not a goal.
- Static analysis false positives? Suppress with a reason, not blindly.

**See also:** [JV7.4](#jv7-4)

**Read more:** [JaCoCo documentation](https://www.jacoco.org/jacoco/trunk/doc/) · [PIT mutation testing](https://pitest.org/)

<a id="jv7-practice"></a>

### Practice

**Exercise 1: create and fix a conflict (30 minutes).** In a small project add two libraries that need different versions of a third. Show the conflict with the dependency tree, then fix it with a BOM or a managed version. Done when the tree shows one version and the app runs.

**Exercise 2: refactor out a mock (30 minutes).** Take a test with five mocks, move the logic into a plain class that needs none, and keep one mock at the boundary. Done when the test still passes after you rename an internal method.

**Exercise 3: mutation check (30 minutes).** Run PIT on a small class with high line coverage and read the surviving mutants. Done when you can name one test that is missing.

<a id="jv7-reading"></a>

### Further reading

- [Maven: Introduction to the Dependency Mechanism](https://maven.apache.org/guides/introduction/introduction-to-dependency-mechanism.html) - scopes, mediation, BOM import
- [Gradle User Manual](https://docs.gradle.org/current/userguide/userguide.html) - dependency resolution, build cache, plug-ins
- [JUnit 5 User Guide](https://junit.org/junit5/docs/current/user-guide/) - annotations, parameterised tests, extensions
- [Mockito Javadoc](https://javadoc.io/doc/org.mockito/mockito-core/latest/org/mockito/Mockito.html) - the full feature list with examples
- [Mocks Aren't Stubs (Martin Fowler)](https://martinfowler.com/articles/mocksArentStubs.html) - the test double vocabulary
- [JaCoCo documentation](https://www.jacoco.org/jacoco/trunk/doc/) - what the coverage counters mean

---

<a id="jv8"></a>

## JV8 · Java coding katas

[↑ Contents](#contents)

**★ Good to have.** **How deep to prepare.** Live-coding rounds test this API fluency in disguise, but katas are rarely asked by name. Do the three ★★★ katas until you can write them cold, and treat the rest as a reading and typing drill.

<a id="jv8-notes"></a>

### Notes

A kata is a small exercise that you repeat until the code comes out without thinking. These katas are not clever puzzles. Each one trains a standard-library skill that a senior interviewer expects you to have in your fingers: collectors, comparators, `java.time`, `BigDecimal`, generics, iterators and sealed types. Algorithm and data-structure drills live in the algorithms volume. Here the goal is fluency with the JDK itself. The topic has 30 katas.

#### How to use the katas

1. Read only the heading and the **Problem** paragraph. Do not look at the solution.
2. Start a timer for the `target` minutes in the `PROBLEM:` line. Write the solution in a scratch file, in a plain editor or with completion switched off.
3. Run it on the examples and fix it. When the timer rings, stop and note how far you got.
4. Read **Approach** and the **Java solution** and compare. Write down every API name you had to look up. That list is your real study list.
5. Say the **Follow-ups to expect** aloud, then repeat the kata two or three days later without looking.

The stars set the depth. Redo a ★★★ kata until you can write it inside the target time without notes. Do a ★★ kata once and re-read its approach a week later. For a ★ kata, read the solution, run it and remember the one trap.

#### What API fluency means in an interview

Interviewers rarely ask for exotic classes. They watch whether you reach for the right tool without stopping: `Comparator.comparing` instead of a hand-written compare, `LocalDate` instead of `Date`, `BigDecimal` for money, a `record` for a value type. Three things are judged:

- **Speed.** You know the names and the argument order of the 40 or so calls you use every week, so the interview is about the problem and not about the Javadoc.
- **Judgement.** You can say why you chose a tool and what it costs, for example that `sorted()` has to buffer the whole stream.
- **Safety.** You name the edge case before the interviewer does: empty input, `null`, ties, overflow, a daylight saving change.

It is fine to say "I would check the exact method name in the Javadoc" for a rare class. It is not fine for `Map.merge` or `List.sort`. Say your assumptions aloud before you type, show the example you will test with, and state the complexity when you finish.

#### The APIs behind katas 1 to 15

| Katas | APIs | The one thing to remember |
|---|---|---|
| 1 to 4 | `groupingBy`, `counting`, `teeing`, `partitioningBy`, `summarizingInt`, `flatMap` | A downstream collector runs once per group; `partitioningBy` always has both keys |
| 5 | `LinkedHashMap(cap, load, accessOrder)`, `removeEldestEntry` | In access order even `get` changes the structure |
| 6 and 14 | `record`, `Objects.equals`, `List.copyOf`, builder | A record is only shallowly immutable: copy mutable components |
| 7 | `Comparator.comparing`, `thenComparing`, `nullsLast`, `reversed` | `reversed()` also flips where the nulls go |
| 8 | `String.lines`, a char loop, `split` with a limit, `BigDecimal` | `split(",")` drops trailing empty fields |
| 9 and 10 | `LocalDate`, `datesUntil`, `ZonedDateTime`, `ZoneId` | Use region IDs; `plusDays` is not `plusHours(24)` |
| 11 | `BigDecimal`, `RoundingMode`, `Math.floorDiv` | Build from a `String`; compare with `compareTo` |
| 12 and 13 | bounded generics, `Iterable`, `Iterator` | Producers extend, consumers super; one new iterator per call |
| 15 | sealed interface, record patterns, `switch` expression | No `default` means the compiler checks every case |

#### Running the solutions

Every solution is a complete program with asserts. Compile and run it with `javac Main.java` and `java -ea Main`. Java switches assertions off by default, so without `-ea` every `assert` is skipped and a broken solution looks fine. Production code throws exceptions instead of using `assert`; here the asserts are the test.

**Example.** A fluent word count is one line with `merge`. A loop that calls `containsKey`, then `get`, then `put` also works, but it tells the interviewer that you do not know the API.

```java
Map<String, Integer> counts = new HashMap<>();
for (String word : words) counts.merge(word, 1, Integer::sum);
```

**Watch out.** A clever stream is not a better answer. If a pipeline needs a nested collector that you cannot explain in one sentence, write a loop. Interviewers prefer the version they can review in one pass, and they will ask you to explain every line.

**Cheat sheet**

- `groupingBy(f, TreeMap::new, downstream)` picks the map type; `partitioningBy` always has both keys; `teeing(c1, c2, merger)` runs two collectors in one pass.
- `Map.Entry.comparingByValue(Comparator.reverseOrder())` compiles; `comparingByValue().reversed()` does not.
- `comparing(f).thenComparing(g)`; wrap a nullable key with `nullsLast(c)` and never call `reversed()` on the wrapper.
- `new LinkedHashMap<>(16, 0.75f, true)` plus `removeEldestEntry` is a ready-made LRU cache.
- A `record` writes `equals`, `hashCode` and `toString`; copy mutable components with `List.copyOf` in the compact constructor.
- `sealed interface` plus `record` cases plus a `switch` without `default`: the compiler checks every case (patterns in `switch`: Java 21).
- `start.datesUntil(end)` streams the days from `start` up to, but not including, `end`.
- `ZonedDateTime.plusDays` keeps the wall-clock time, `plusHours` keeps the elapsed time; use IDs like `Europe/Amsterdam`.
- `new BigDecimal("0.10")` or `BigDecimal.valueOf(d)`, never `new BigDecimal(0.1)`; compare with `compareTo`.
- `Math.floorDiv` and `Math.floorMod` split whole cents correctly, even for negative totals.
- `<T extends Comparable<? super T>> T max(Collection<? extends T> c)`: producers extend, consumers super.
- `iterator()` returns a fresh iterator on every call; `hasNext()` consumes nothing; `next()` throws `NoSuchElementException` at the end.

<a id="jv8-questions"></a>

### Questions

- [JV8.1](#jv8-1) ★★ Top 10 most frequent words with streams: count the words of a text and return the ten most frequent ones, ign…
- [JV8.2](#jv8-2) ★★ Group employees by department with the average salary and the top earner: for each department compute the ave…
- [JV8.3](#jv8-3) ★ Flatten nested lists, distinct, sorted, limited (flatMap): from a list of lists of integers return the k smal…
- [JV8.4](#jv8-4) ★ Partition numbers into primes and non-primes with summary statistics: split the numbers 1 to N into primes an…
- [JV8.5](#jv8-5) ★★★ LRU cache with LinkedHashMap: build a fixed-size cache whose get and put run in O(1) and that removes the lea…
- [JV8.6](#jv8-6) ★★ Immutable value class with equals, hashCode and toString, then the record version: write a class whose instan…
- [JV8.7](#jv8-7) ★★★ Multi-field Comparator with nulls and ties: sort people by last name, then first name, then age (oldest first…
- [JV8.8](#jv8-8) ★★ Parse and aggregate CSV lines without a library (handle quoted commas simply): sum an amount column per categ…
- [JV8.9](#jv8-9) ★ Business days between two dates with java.time: count the Monday-to-Friday days in a date range, optionally s…
- [JV8.10](#jv8-10) ★ Convert a meeting time across time zones including a DST edge: show a meeting scheduled in Amsterdam in other…
- [JV8.11](#jv8-11) ★★ Split a bill without losing cents (BigDecimal): divide an amount among n people so that the shares add up exa…
- [JV8.12](#jv8-12) ★★ Generic max with bounded types: write one method that returns the largest element of any collection of compar…
- [JV8.13](#jv8-13) ★ A custom Iterable and Iterator used in a for-each: make a Range class you can loop over, with a step
- [JV8.14](#jv8-14) ★★ Builder with validation producing an immutable object: build an Order that cannot be changed and cannot exist…
- [JV8.15](#jv8-15) ★★★ Expression evaluator with a sealed interface, records and a switch expression: model arithmetic as a closed t…
- [JV8.16](#jv8-16) ★★ Thread-safe counter three ways: make a counter correct under eight threads with synchronized, AtomicLong and…
- [JV8.17](#jv8-17) ★★ Two-stage pipeline with BlockingQueue and a stop signal: parse strings in one thread and square the numbers i…
- [JV8.18](#jv8-18) ★★ Parallel sum with a ForkJoin RecursiveTask and with a parallel stream: add up two million numbers and compare…
- [JV8.19](#jv8-19) ★★★ CompletableFuture fan-out and fan-in with a timeout and a fallback: call three services in parallel and still…
- [JV8.20](#jv8-20) ★★★ Retry with exponential backoff and jitter as a reusable wrapper: retry a flaky call, wait longer each time, a…
- [JV8.21](#jv8-21) ★★ Money transfer without deadlock: move money between two accounts from two threads in opposite directions usin…
- [JV8.22](#jv8-22) ★★ Ten thousand blocking tasks on virtual threads and on a fixed pool: run the same work both ways and check the…
- [JV8.23](#jv8-23) ★★★ A memoizer with ConcurrentHashMap that computes each value once: cache an expensive function safely under man…
- [JV8.24](#jv8-24) ★★ A thread-safe event bus with listener failure isolation: publish events to listeners and let one broken liste…
- [JV8.25](#jv8-25) ★ A simple object pool with Semaphore: lend at most N reusable objects to many threads
- [JV8.26](#jv8-26) ★★ A delayed-task scheduler with DelayQueue: run tasks in the order of their due time, not of insertion
- [JV8.27](#jv8-27) ★★ Read a large file lazily with Files.lines and try-with-resources: count the error lines of a 100,000-line log…
- [JV8.28](#jv8-28) ★ Text wrap and justify with StringBuilder: break text into lines of a given width and spread the spaces
- [JV8.29](#jv8-29) ★ Base64 and hex encoding with a round trip: encode bytes as text, decode them back, and know the URL-safe vari…
- [JV8.30](#jv8-30) ★★ A tiny dependency-injection container with reflection and an annotation: create objects through constructor i…

---

<a id="jv8-1"></a>

#### JV8.1 · ★★ · Top 10 most frequent words with streams: count the words of a text and return the ten most frequent ones, ignoring case

*Pattern: streams and collectors · Easy · Target 10 min · Practise: LeetCode 692*

> **SHORT ANSWER**
>
> **Group the lower-cased words with `groupingBy(w -> w, counting())`, sort the entries by count descending and then by word, and keep ten.**
>
> Counting is O(n). Sorting the m distinct words is O(m log m), or O(m log k) with a heap of size k.
>
> The alphabetical tie-break makes the answer deterministic, because `HashMap` order is not.

**DETAILED ANSWER**

**Problem.** Given a text, return the `k` most frequent words with their counts, highest count first. Ignore case. Treat every run of characters that are not letters or digits as a separator. If two words have the same count, put the alphabetically smaller word first, so the result is always the same.

**Example.** For `the cat and the dog and the bird` and `k = 3` the answer is `the=3, and=2, bird=1`. The words `bird`, `cat` and `dog` all appear once, and `bird` comes first alphabetically.

**Approach.** The loop version is a `HashMap` filled with `merge(word, 1, Integer::sum)`, followed by a sort of the entries. The stream version says the same in four steps:

- Split with `Pattern.splitAsStream` on `[^\p{L}\p{N}]+` and drop the empty strings. A text that starts with a separator gives an empty first element.
- Collect with `groupingBy(identity(), counting())`. The result is a `Map<String, Long>`.
- Stream the entries and sort them: count descending, then key ascending.
- Apply `limit(k)` and `toList()`.

**Complexity.** Splitting and counting are O(n) for n words. The sort is O(m log m) for m distinct words. A min-heap of size k brings this to O(m log k), which only matters when m is huge and k is small. Memory is O(m).

**Java solution**

```java
import java.util.Comparator;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.function.Function;
import java.util.regex.Pattern;
import java.util.stream.Collectors;

public class Main {
    private static final Pattern SEPARATORS = Pattern.compile("[^\\p{L}\\p{N}]+");

    static List<Map.Entry<String, Long>> topWords(String text, int k) {
        return SEPARATORS.splitAsStream(text.toLowerCase(Locale.ROOT))
                .filter(w -> !w.isEmpty())                       // a leading separator gives ""
                .collect(Collectors.groupingBy(Function.identity(), Collectors.counting()))
                .entrySet().stream()
                .sorted(Map.Entry.<String, Long>comparingByValue(Comparator.reverseOrder())
                        .thenComparing(Map.Entry.comparingByKey()))     // ties: alphabetical
                .limit(k)
                .toList();
    }

    public static void main(String[] args) {
        String text = "The cat and the dog. The bird, and THE fish! Cat? Één één";
        assert topWords(text, 3).toString().equals("[the=4, and=2, cat=2]");
        assert topWords(text, 4).toString().equals("[the=4, and=2, cat=2, één=2]");
        assert topWords("the cat and the dog and the bird", 3).toString()
                .equals("[the=3, and=2, bird=1]");
        assert topWords("", 5).isEmpty() && topWords(" ,, ", 5).isEmpty();
        assert topWords("x y", 0).isEmpty();
        assert topWords("b a b a c", 10).toString().equals("[a=2, b=2, c=1]");   // k too big
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls and edge cases**

- `Map.Entry.comparingByValue().reversed()` does not compile: Java has no target type for the generic call that you chain `.reversed()` onto, so it infers `Object` for the key. Pass the comparator into `comparingByValue`, as the solution does.
- `counting()` returns `Long`, not `Integer`. Assigning the value to an `int` needs `intValue()`.
- Use `toLowerCase(Locale.ROOT)`. With a Turkish default locale, "TITLE" becomes "tıtle".
- `\W+` looks like the obvious separator, but it is ASCII-only by default and cuts "één" into pieces. `\p{L}` covers accented letters.
- This version splits "don't" into two words at the apostrophe. Say so, and ask whether it matters.
- Without a tie-break, equal counts come out in `HashMap` order, which can differ between runs and JDK versions.
- A negative `k` makes `limit` throw `IllegalArgumentException`; `k = 0` returns an empty list.

**Follow-ups to expect**

- What if the text does not fit in memory? Read it with `Files.lines` inside try-with-resources and count with a `HashMap`. If even the distinct words do not fit, hash-partition the words into files, count each file, and merge the top k of each.
- Can you do better for a small k? Keep a `PriorityQueue` of size k with the weakest candidate on top, and remove the top whenever the size goes above k.
- Does a parallel stream help? Perhaps on a very large list that is already in memory, but merging the partial maps costs time too, so measure before you claim it.

**See also:** [JV8.2](#jv8-2) · [JV8.7](#jv8-7)

**Read more:** [Collectors](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html) · [Map.Entry](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Map.Entry.html) · [Pattern](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/regex/Pattern.html)

---

<a id="jv8-2"></a>

#### JV8.2 · ★★ · Group employees by department with the average salary and the top earner: for each department compute the average salary and the best-paid employee in one pass

*Pattern: streams and collectors · Medium · Target 15 min*

> **SHORT ANSWER**
>
> **Use `groupingBy(dept, TreeMap::new, teeing(averagingLong(salary), maxBy(bySalary), merge))`.**
>
> `teeing` (Java 12) sends every element of a group to two collectors and combines their results, so one pass is enough.
>
> A group is never empty, so unwrapping the `Optional` from `maxBy` is safe. Cost: O(n log g) for g departments in a `TreeMap`.

**DETAILED ANSWER**

**Problem.** You have employees with a name, a department and a yearly salary. Return, for each department, the average salary and the employee with the highest salary. Departments must come out in alphabetical order. When two people share the top salary, the one with the alphabetically smaller name wins.

**Example.** Department `dev` has Anna 5000, Bram 7000, Daan 7000 and Eva 5000. Department `ops` has Carla 4000 and Fenna 5000. The result is: `dev` with average 6000 and top earner Bram (tie on 7000, and `Bram` comes before `Daan`), and `ops` with average 4500 and top earner Fenna.

**Approach.** Think of `groupingBy` as a loop that sorts elements into buckets, plus a downstream collector that reduces each bucket. Here you need two reductions on the same bucket. You could group twice and join the results (two passes, clumsy), or collect a `List` per group and compute afterwards (simple, but it keeps every element in memory). `Collectors.teeing` does it in one pass: it feeds each element to two collectors and merges their results with a function.

- Average: `averagingLong(Employee::salary)` returns a `Double`.
- Top earner: `maxBy(comparator)` returns an `Optional`. Put the tie-break in the comparator, because the documentation does not say which of two equal elements `maxBy` returns.
- Merger: `(avg, top) -> new DeptStats(avg, top.orElseThrow())`. A group always has at least one element, so the `Optional` is never empty.
- Pass `TreeMap::new` as the map factory to get sorted departments.

**Complexity.** One pass over the data. Each element costs O(1) in the collectors and O(log g) for the `TreeMap` lookup, so O(n log g) in total; with a `HashMap` it is O(n). Memory is O(g).

**Java solution**

```java
import java.util.Comparator;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;
import java.util.stream.Collectors;

public class Main {
    record Employee(String name, String dept, long salary) {}
    record DeptStats(double average, Employee top) {}

    static Map<String, DeptStats> byDepartment(List<Employee> staff) {
        Comparator<Employee> highestPaid = Comparator.comparingLong(Employee::salary)
                .thenComparing(Employee::name, Comparator.reverseOrder());  // tie: smaller name
        return staff.stream().collect(Collectors.groupingBy(
                Employee::dept,
                TreeMap::new,                                       // departments in sorted order
                Collectors.teeing(
                        Collectors.averagingLong(Employee::salary),
                        Collectors.maxBy(highestPaid),
                        (avg, top) -> new DeptStats(avg, top.orElseThrow()))));
    }

    public static void main(String[] args) {
        var staff = List.of(
                new Employee("Anna", "dev", 5000), new Employee("Daan", "dev", 7000),
                new Employee("Bram", "dev", 7000), new Employee("Eva", "dev", 5000),
                new Employee("Carla", "ops", 4000), new Employee("Fenna", "ops", 5000));
        var stats = byDepartment(staff);
        assert stats.keySet().toString().equals("[dev, ops]");
        assert stats.get("dev").average() == 6000.0;
        assert stats.get("dev").top().name().equals("Bram");       // tie on 7000: "Bram" < "Daan"
        assert stats.get("ops").average() == 4500.0;
        assert stats.get("ops").top().name().equals("Fenna");
        assert byDepartment(List.of()).isEmpty();
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls and edge cases**

- `groupingBy` makes no promise about the map type; in practice it is a `HashMap`. Pass a factory such as `TreeMap::new` or `LinkedHashMap::new` when the order matters.
- Money in `double` hides rounding errors. Whole euros are fine for a kata; for cents use `long` or `BigDecimal`.
- An empty input gives an empty map, not groups with empty statistics.
- `summarizingLong` gives count, sum, min, max and average in one go, but it cannot tell you who earns the maximum.
- `maxBy` with a comparator that only looks at the salary leaves the winner of a tie unspecified. That is why the comparator has a second key.

**Follow-ups to expect**

- How would you compute the average with `BigDecimal`? Use `teeing` again: one collector sums with `reducing(BigDecimal.ZERO, mapper, BigDecimal::add)`, the other counts, and the merger divides with an explicit scale and `RoundingMode`.
- How do you get the top three earners per department? Use `collectingAndThen(toList(), list -> list.stream().sorted(...).limit(3).toList())`, or a bounded heap per group when the data is big.
- What if a salary can be missing? Filter those employees out before grouping, or map them to zero, and say which one you chose and why.

**See also:** [JV8.1](#jv8-1) · [JV8.4](#jv8-4)

**Read more:** [Collectors](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html) · [java.util.stream package](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/package-summary.html)

---

<a id="jv8-3"></a>

#### JV8.3 · ★ · Flatten nested lists, distinct, sorted, limited (flatMap): from a list of lists of integers return the k smallest distinct values in ascending order

*Pattern: streams and collectors · Easy · Target 8 min*

> **SHORT ANSWER**
>
> **`nested.stream().flatMap(List::stream).distinct().sorted().limit(k).toList()`.**
>
> `flatMap` turns each inner list into a stream and joins them into one stream.
>
> `distinct` and `sorted` are stateful and buffer their input: O(n log n) time, O(n) memory. A bounded heap gives O(n log k).

**DETAILED ANSWER**

**Problem.** A list contains lists of integers. Inner lists can be empty, and numbers can repeat across lists. Return the `k` smallest distinct numbers in ascending order. If there are fewer than `k` distinct numbers, return all of them.

**Example.** For `[[5, 3, 9], [], [3, 1, 7, 5], [8, 2]]` and `k = 4` the answer is `[1, 2, 3, 5]`.

**Approach.** `map` turns one element into one element. `flatMap` turns one element into a stream of zero or more elements and joins all those streams. Here each inner list becomes `list.stream()`.

- `flatMap(List::stream)` merges the lists into one stream.
- `distinct()` removes repeats using `equals` and keeps the first occurrence.
- `sorted()` orders the numbers naturally.
- `limit(k)` keeps the first k.

A stateful operation such as `sorted()` has to see every element before it can pass on the first one, so `limit` after it does not make the sort cheaper. Put `distinct()` before `sorted()`, so that fewer elements are sorted.

**Complexity.** Time O(n log n) in the worst case and memory O(n) for the distinct set and the sort buffer. For a huge input and a small k, a `PriorityQueue` of size k brings the time down to O(n log k).

**Java solution**

```java
import java.util.List;
import java.util.stream.Stream;

public class Main {
    static List<Integer> smallestDistinct(List<List<Integer>> nested, int limit) {
        return nested.stream()
                .flatMap(List::stream)        // many lists become one stream of Integer
                .distinct()
                .sorted()
                .limit(limit)
                .toList();
    }

    /** Any depth: a List is expanded again, everything else is one element. */
    static Stream<Object> deepFlatten(Object item) {
        return item instanceof List<?> list
                ? list.stream().flatMap(Main::deepFlatten)
                : Stream.of(item);
    }

    public static void main(String[] args) {
        List<List<Integer>> nested = List.of(
                List.of(5, 3, 9), List.of(), List.of(3, 1, 7, 5), List.of(8, 2));
        assert smallestDistinct(nested, 4).equals(List.of(1, 2, 3, 5));
        assert smallestDistinct(nested, 50).equals(List.of(1, 2, 3, 5, 7, 8, 9));
        assert smallestDistinct(List.of(), 3).isEmpty();
        assert smallestDistinct(List.of(List.of(), List.of()), 3).isEmpty();
        Object tree = List.of(1, List.of(2, List.of(3, List.of(4))), 5);
        assert deepFlatten(tree).toList().equals(List.of(1, 2, 3, 4, 5));
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls and edge cases**

- A `null` inner list makes `List::stream` throw `NullPointerException`. Add `.filter(Objects::nonNull)` before `flatMap` if the input can contain nulls.
- The function you give to `flatMap` must return a `Stream`. The Javadoc says a `null` result is treated as an empty stream, but return `Stream.empty()` instead of relying on that.
- `distinct()` uses `equals` and `hashCode`. For your own classes make sure both exist.
- For an `int[][]` use `Arrays.stream(rows).flatMapToInt(Arrays::stream)`. It stays on primitives and avoids boxing.
- `Stream.toList()` (Java 16) returns an unmodifiable list. If you need a mutable one, use `Collectors.toCollection(ArrayList::new)`.

**Follow-ups to expect**

- What if the nesting has any depth? Recurse, as `deepFlatten` does: it flat-maps itself when it meets a `List`. A very deep structure can overflow the stack, so for that case use an explicit `Deque`.
- When would you use `mapMulti` (Java 16) instead? When each element produces only a few results, because it avoids creating a small stream for each element. In an interview `flatMap` is the expected answer.
- Why not `sorted()` first? It would sort the duplicates too, which is more work.

**See also:** [JV8.1](#jv8-1)

**Read more:** [Stream](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html) · [java.util.stream package](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/package-summary.html)

---

<a id="jv8-4"></a>

#### JV8.4 · ★ · Partition numbers into primes and non-primes with summary statistics: split the numbers 1 to N into primes and non-primes and report count, sum, minimum, maximum and average for each group

*Pattern: streams and collectors · Easy · Target 10 min*

> **SHORT ANSWER**
>
> **`boxed().collect(partitioningBy(isPrime, summarizingInt(i -> i)))`.**
>
> The result is a `Map<Boolean, IntSummaryStatistics>` with count, sum, min, max and average per group, from one pass.
>
> Both keys always exist, even for an empty group. Trial division up to the square root costs O(√n) per number.

**DETAILED ANSWER**

**Problem.** Take the integers of a stream, for example 1 to 20. Split them into primes and non-primes. For each group report the count, sum, minimum, maximum and average. Remember that 1 is not prime.

**Example.** For 1 to 20 the primes are 2, 3, 5, 7, 11, 13, 17 and 19: count 8, sum 77, min 2, max 19, average 9.625. The other 12 numbers, including 1, have sum 133, min 1 and max 20.

**Approach.** `Collectors.partitioningBy(predicate, downstream)` is `groupingBy` for a yes-or-no question. It returns a `Map<Boolean, D>`, and the downstream collector reduces each side. `summarizingInt` is a ready-made downstream collector that tracks five numbers in one pass. `IntStream` has no `collect(Collector)`, so call `boxed()` first. For the predicate: a number `n` greater than 1 is prime if no `d` from 2 up to the square root of `n` divides it. If `n` had a divisor above its square root, it would also have a matching divisor below it, so you never need to look further.

**Complexity.** Each primality test costs O(√n), so all numbers up to N cost at most O(N√N). A sieve of Eratosthenes does the whole range in O(N log log N) time and O(N) memory. The statistics collector is O(1) per element.

**Java solution**

```java
import java.util.IntSummaryStatistics;
import java.util.Map;
import java.util.stream.Collectors;
import java.util.stream.IntStream;

public class Main {
    static boolean isPrime(int n) {
        return n > 1 && IntStream.rangeClosed(2, (int) Math.sqrt(n)).noneMatch(d -> n % d == 0);
    }

    static Map<Boolean, IntSummaryStatistics> split(IntStream numbers) {
        return numbers.boxed().collect(Collectors.partitioningBy(
                Main::isPrime, Collectors.summarizingInt(Integer::intValue)));
    }

    public static void main(String[] args) {
        var stats = split(IntStream.rangeClosed(1, 20));
        IntSummaryStatistics primes = stats.get(true);
        IntSummaryStatistics others = stats.get(false);
        assert primes.getCount() == 8 && primes.getSum() == 77 && primes.getAverage() == 9.625;
        assert primes.getMin() == 2 && primes.getMax() == 19;
        assert others.getCount() == 12 && others.getSum() == 133;
        assert others.getMin() == 1 && others.getMax() == 20;      // 1 is not prime
        var onlyEven = split(IntStream.of(4, 6, 8));
        assert onlyEven.get(true).getCount() == 0;                  // key exists, group is empty
        assert onlyEven.get(true).getMin() == Integer.MAX_VALUE;    // the no-data marker
        assert isPrime(Integer.MAX_VALUE) && !isPrime(0) && !isPrime(-7) && !isPrime(1_000_000);
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls and edge cases**

- An empty group still has a statistics object. Its count is 0, but `getMin()` is `Integer.MAX_VALUE` and `getMax()` is `Integer.MIN_VALUE`. Check the count before you print a minimum.
- `partitioningBy` always has both the `true` and the `false` key. `groupingBy` only has the keys that occurred.
- 0, 1 and negative numbers are not prime.
- Use `(int) Math.sqrt(n)` as the upper bound. A loop condition such as `d * d <= n` overflows `int` when `n` is close to `Integer.MAX_VALUE` and then runs far too long.
- Writing `isPrime` with a `for` loop is just as good. The point of the kata is the collector, not the test.

**Follow-ups to expect**

- How would you do it for the numbers up to 10 million? Use a sieve of Eratosthenes: a `boolean[]` where you cross out the multiples of each prime, then stream the indexes. (LeetCode 204, Count Primes, practises this.)
- How do you test a very large number, with hundreds of digits? `BigInteger.isProbablePrime(certainty)` is a probabilistic test and is the standard answer.
- What if you need three groups, such as small, medium and large? Use `groupingBy` with a classifier function instead of `partitioningBy`.

**See also:** [JV8.2](#jv8-2)

**Read more:** [IntSummaryStatistics](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/IntSummaryStatistics.html) · [Collectors](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

---

<a id="jv8-5"></a>

#### JV8.5 · ★★★ · LRU cache with LinkedHashMap: build a fixed-size cache whose get and put run in O(1) and that removes the least recently used entry when it is full

*Pattern: hash map plus linked list · Medium · Target 20 min · Practise: LeetCode 146*

> **SHORT ANSWER**
>
> **Use a `LinkedHashMap` created with `accessOrder = true` and override `removeEldestEntry` to return `size() > capacity`.**
>
> In access order every `get` and `put` moves the entry to the newest end, and the map drops the eldest entry after an insert.
>
> All operations are O(1) on average. The class is not thread-safe, not even for reads.

**DETAILED ANSWER**

**Problem.** Build a cache with a fixed capacity. `get(key)` returns the value or `null`, and `put(key, value)` stores a value. Both count as a "use" of the key. When a `put` would make the cache larger than its capacity, remove the entry that was used longest ago. Both operations must run in constant time.

**Example.** Capacity 2. After `put(a)`, `put(b)`, `get(a)` and `put(c)`, the cache holds `a` and `c`: `b` was evicted, because `a` was used after `b`. Then `put(a, 10)` refreshes `a`, and `put(d)` evicts `c`.

**Approach.** The classic design is a hash map for O(1) lookup plus a doubly linked list that keeps the keys in order of use. On every use you move the entry to the front, and when the cache is full you remove from the back. `LinkedHashMap` is exactly this structure, ready-made.

- The constructor `LinkedHashMap(initialCapacity, loadFactor, accessOrder)` with `accessOrder = true` keeps the entries ordered from least to most recently accessed.
- The method `removeEldestEntry(eldest)` is called after `put` has inserted a new entry. If it returns `true`, the map removes the eldest entry. `size() > capacity` is the LRU rule.
- Wrap the map in a small class instead of extending it. Then the public API is only `get`, `put` and whatever you add, and nobody can call `remove` or `putAll` by accident.

Which calls count as an access in access order? The Javadoc lists `put`, `putIfAbsent`, `get`, `getOrDefault`, `compute`, `computeIfAbsent`, `computeIfPresent` and `merge`. `containsKey` and the `keySet`, `values` and `entrySet` views do not, so you can look inside the cache without changing the order. Since Java 21 `LinkedHashMap` is also a `SequencedMap`, so `firstEntry()` shows the eldest entry directly.

**Complexity.** `get` and `put` are O(1) on average. Memory is O(capacity).

**Java solution (LinkedHashMap)**

```java
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

public class Main {
    static final class LruCache<K, V> {
        private final Map<K, V> map;

        LruCache(int capacity) {
            if (capacity < 1) throw new IllegalArgumentException("capacity must be at least 1");
            this.map = new LinkedHashMap<>(16, 0.75f, true) {     // true = access order
                @Override
                protected boolean removeEldestEntry(Map.Entry<K, V> eldest) {
                    return size() > capacity;                    // called after a new key was added
                }
            };
        }

        V get(K key) { return map.get(key); }                    // also marks the key as newest
        void put(K key, V value) { map.put(key, value); }
        List<K> keysOldestFirst() { return List.copyOf(map.keySet()); }
    }

    public static void main(String[] args) {
        var cache = new LruCache<String, Integer>(2);
        cache.put("a", 1);
        cache.put("b", 2);
        assert cache.get("a") == 1;                               // "a" is now the newest
        cache.put("c", 3);                                        // over capacity: "b" goes
        assert cache.get("b") == null;
        assert cache.keysOldestFirst().equals(List.of("a", "c"));
        cache.put("a", 10);                                       // updating also refreshes
        cache.put("d", 4);                                        // evicts "c", not "a"
        assert cache.keysOldestFirst().equals(List.of("a", "d")) && cache.get("a") == 10;
        try {
            new LruCache<String, String>(0);
            assert false : "capacity 0 must be rejected";
        } catch (IllegalArgumentException expected) {
            // ok
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Java solution (by hand, for when LinkedHashMap is not allowed)**

Interviewers often ask for the structure underneath. Keep a `HashMap<K, Node>` and a doubly linked list with two sentinel nodes, so you never test for null at the ends. A doubly linked list is needed because unlinking a node in O(1) requires its predecessor.

```java
import java.util.HashMap;
import java.util.Map;

public class Main {
    static final class LruCache<K, V> {
        private final class Node {
            final K key;
            V value;
            Node prev, next;
            Node(K key, V value) { this.key = key; this.value = value; }
        }

        private final int capacity;
        private final Map<K, Node> index = new HashMap<>();
        private final Node head = new Node(null, null);   // sentinel before the newest entry
        private final Node tail = new Node(null, null);   // sentinel after the oldest entry

        LruCache(int capacity) {
            this.capacity = capacity;
            head.next = tail;                             // empty list: head <-> tail
            tail.prev = head;
        }

        V get(K key) {
            Node n = index.get(key);
            if (n == null) return null;
            touch(n);
            return n.value;
        }

        void put(K key, V value) {
            Node n = index.get(key);
            if (n == null) {
                if (index.size() == capacity) {           // full: drop the oldest entry
                    Node eldest = tail.prev;
                    unlink(eldest);
                    index.remove(eldest.key);
                }
                n = new Node(key, value);
                index.put(key, n);
            }
            n.value = value;
            touch(n);
        }

        private void touch(Node n) {                      // move to the front
            if (n.prev != null) unlink(n);
            n.prev = head;
            n.next = head.next;
            head.next.prev = n;
            head.next = n;
        }

        private void unlink(Node n) { n.prev.next = n.next; n.next.prev = n.prev; }
    }

    public static void main(String[] args) {
        var cache = new LruCache<String, Integer>(2);
        cache.put("a", 1);
        cache.put("b", 2);
        assert cache.get("a") == 1;
        cache.put("c", 3);                                // evicts "b"
        assert cache.get("b") == null && cache.get("c") == 3;
        cache.put("a", 10);
        cache.put("d", 4);                                // evicts "c"
        assert cache.get("c") == null && cache.get("a") == 10 && cache.get("d") == 4;
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls and edge cases**

- Forgetting the `true` in the constructor gives insertion order, which means first-in-first-out eviction, not LRU. A test that reads an old key and then overflows the cache catches this.
- In access order, `get` is a structural modification. Calling `get` while you iterate over the map throws `ConcurrentModificationException`.
- `get` returning `null` can mean "missing" or "stored null". Reject null values, or return `Optional`.
- The class is not thread-safe: even `get` rewrites the links. Guard every method with one lock. For heavy concurrent use pick a library.
- Reject a capacity below 1 in the constructor.

**Follow-ups to expect**

- How do you make it thread-safe? Put `synchronized` on `get` and `put`, or wrap the map with `Collections.synchronizedMap`. One lock is fine for a small cache. For high contention use a library such as Caffeine, which uses a Window TinyLfu policy that beats plain LRU on many workloads.
- How do you add a time to live? Store an expiry time next to each value, and treat an expired entry as missing in `get`. Evict lazily on access, and add a scheduled clean-up only if memory matters.
- Why is the hand-made list doubly linked? To unlink a node in O(1) you must reach its predecessor. A singly linked list would need a scan.

**Watch out.** Say "access order" out loud when you present the `LinkedHashMap` version. The most common bug is a cache that evicts in insertion order because the third constructor argument is `false`.

**Sample wording.** I would start with a LinkedHashMap in access order and override removeEldestEntry. If you want the structure underneath, it is a hash map plus a doubly linked list with two sentinel nodes.

**See also:** [JV8.13](#jv8-13)

**Read more:** [LinkedHashMap](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/LinkedHashMap.html) · [Caffeine: cache efficiency and eviction policies](https://github.com/ben-manes/caffeine/wiki/Efficiency)

---

<a id="jv8-6"></a>

#### JV8.6 · ★★ · Immutable value class with equals, hashCode and toString, then the record version: write a class whose instances never change, then replace most of the code with a record

*Pattern: immutable value types · Easy · Target 15 min*

> **SHORT ANSWER**
>
> **Make the class `final`, all fields `final`, copy mutable inputs in the constructor, and base `equals`, `hashCode` and `toString` on all fields.**
>
> A `record` generates all three methods from its components, but it is only shallowly immutable.
>
> So copy a mutable component, such as a list, in the compact constructor.

**DETAILED ANSWER**

**Problem.** Model an order with an `id` and a list of `items`. Instances must be immutable and safe to use as keys in a `HashMap`. Write it as a plain class first, then as a `record`. Show that a list passed in by the caller cannot change the order afterwards.

**Example.** After `new Order("A1", source)`, a call to `source.add("sneaky")` must not change the order. Two orders with the same id and the same items must be equal, and they must have the same hash code.

**Approach.** An immutable class needs five things:

- A `final` class, so that a subclass cannot add mutable state or break `equals`.
- `private final` fields and no setters.
- A defensive copy of every mutable input in the constructor. `List.copyOf` returns an unmodifiable copy and rejects null elements.
- No getter that hands out a mutable field. Here the copy is already unmodifiable, so the getter can return it as it is.
- `equals`, `hashCode` and `toString` over the same fields. In `equals`, check the same-reference shortcut, then `instanceof`, then compare the fields. In a `final` class `instanceof` is safe. `hashCode` uses `Objects.hash` over the same fields, so equal objects always have equal hash codes.

The record version declares only the components, `(String id, List<String> items)`. The compiler writes the constructor, the accessors `id()` and `items()`, `equals`, `hashCode` and `toString`. A compact constructor has no parameter list. It runs first, and then the fields are assigned, so you can validate the parameters and reassign them: `items = List.copyOf(items)`.

**Complexity.** Construction copies the list, which is O(n). `equals` and `hashCode` are O(n) in the number of items. An immutable object can cache its hash code, as `String` does, when it is used as a key very often.

**Java solution**

```java
import java.util.ArrayList;
import java.util.List;
import java.util.Objects;

public class Main {
    /** The classic version: everything is written by hand. */
    static final class OrderClass {
        private final String id;
        private final List<String> items;

        OrderClass(String id, List<String> items) {
            this.id = Objects.requireNonNull(id, "id");
            this.items = List.copyOf(items);             // defensive copy, unmodifiable
        }

        String id() { return id; }
        List<String> items() { return items; }

        @Override
        public boolean equals(Object o) {
            if (this == o) return true;
            if (!(o instanceof OrderClass other)) return false;
            return id.equals(other.id) && items.equals(other.items);
        }

        @Override
        public int hashCode() { return Objects.hash(id, items); }

        @Override
        public String toString() { return "Order[id=" + id + ", items=" + items + "]"; }
    }

    /** The same value type as a record: equals, hashCode and toString are generated. */
    record Order(String id, List<String> items) {
        Order {                                          // compact constructor
            Objects.requireNonNull(id, "id");
            items = List.copyOf(items);
        }
    }

    public static void main(String[] args) {
        List<String> source = new ArrayList<>(List.of("book", "pen"));
        var a = new OrderClass("A1", source);
        var b = new Order("A1", source);
        source.add("sneaky");                            // must not leak into either object
        assert a.items().size() == 2 && b.items().size() == 2;
        var a2 = new OrderClass("A1", List.of("book", "pen"));
        assert a.equals(a2) && a.hashCode() == a2.hashCode();
        var b2 = new Order("A1", List.of("book", "pen"));
        assert b.equals(b2) && b.hashCode() == b2.hashCode();
        assert !b.equals(new Order("A2", List.of("book", "pen")));
        assert a.toString().equals("Order[id=A1, items=[book, pen]]");
        assert b.toString().contains("id=A1");           // the record format is not specified
        try {
            b.items().add("x");
            assert false : "items must be unmodifiable";
        } catch (UnsupportedOperationException expected) {
            // ok
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls and edge cases**

- A record is shallowly immutable. A `List` component is still mutable, and a caller who keeps the reference can change it, unless you copy it in the compact constructor.
- `Collections.unmodifiableList(list)` is a view: later changes to the original list show through. `List.copyOf` is a snapshot.
- Overriding `equals` without `hashCode` breaks `HashMap` and `HashSet`.
- Never include a mutable field in `hashCode`. An object in a `HashSet` whose hash code changes can no longer be found.
- The exact text of a record's `toString` and its hash code values are not specified, so do not assert on them and do not store them.
- A record is final, cannot extend a class and has no no-argument constructor, so it does not fit the JPA entity rules. Use records for DTOs and value objects.

**Follow-ups to expect**

- Why make the class `final`? A subclass could add mutable state, or add a field to `equals` and break its symmetry.
- Why are immutable objects good map keys, and good in concurrent code? Their hash code never changes. Other threads also see the `final` fields as the constructor set them, provided `this` does not escape during construction, so no lock is needed.
- What does a record not give you? Defensive copies and validation (you write them), inheritance, and any `with`-style copy method.

**See also:** [JV8.14](#jv8-14) · [JV8.15](#jv8-15)

**Read more:** [Record classes (Java Language Updates)](https://docs.oracle.com/en/java/javase/25/language/records.html) · [java.lang.Record](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Record.html) · [List](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/List.html)

---

<a id="jv8-7"></a>

#### JV8.7 · ★★★ · Multi-field Comparator with nulls and ties: sort people by last name, then first name, then age (oldest first), with missing values last and a fully deterministic order

*Pattern: sorting with comparators · Medium · Target 15 min*

> **SHORT ANSWER**
>
> **Chain `Comparator.comparing(key, keyComparator).thenComparing(...)` and wrap nullable keys in `nullsLast`.**
>
> Reverse a single key with `Comparator.reverseOrder()` for that key. Calling `reversed()` on the whole chain also moves the nulls.
>
> End with a unique key, so the order is total. `List.sort` is stable. Cost: O(n log n).

**DETAILED ANSWER**

**Problem.** Sort a list of people by last name, then first name (both ignoring case), then age with the oldest first. A missing last name, first name or age sorts after all present values. If two people are equal on all three keys, the result must still be the same for any input order.

**Example.** Take these people as (id, last name, first name, age): (1, de Vries, Anna, 30), (2, Bakker, Bram, 41), (3, bakker, Anna, no age), (4, Bakker, bram, 50), (5, no last name, Zed, 20), (6, Bakker, Bram, 41). The ids come out as 3, 4, 2, 6, 1, 5. Anna comes before the Brams, the 50-year-old comes before the two 41-year-olds, those two are ordered by id, and the person without a last name is last.

**Approach.** Build the comparator from small pieces, one per rule.

- `Comparator.comparing(Person::last, TEXT)` takes a key extractor and a comparator for the keys. `TEXT` is `nullsLast(String.CASE_INSENSITIVE_ORDER)`.
- `thenComparing(...)` is used only when all earlier keys are equal.
- For "oldest first, missing last" pass `Comparator.nullsLast(Comparator.reverseOrder())` as the key comparator. The nulls stay last, because `nullsLast` is the outer wrapper.
- A final unique key, here the id, breaks the remaining ties. Without it, equal elements keep their input order, because `List.sort` is stable, so the result would still depend on the input order.

A comparator must obey a contract: `compare(a, b)` and `compare(b, a)` have opposite signs, and the order is transitive. Never write `a.age - b.age`, because the subtraction can overflow. Use `Integer.compare` or `comparingInt`.

**Complexity.** The sort does O(n log n) comparisons, and each comparison looks at up to four keys. `List.sort` is a stable merge sort.

**Java solution**

```java
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.Comparator;
import java.util.List;
import java.util.TreeSet;

public class Main {
    record Person(int id, String last, String first, Integer age) {}

    static final Comparator<String> TEXT = Comparator.nullsLast(String.CASE_INSENSITIVE_ORDER);
    static final Comparator<Integer> OLDEST_FIRST = Comparator.nullsLast(Comparator.reverseOrder());

    static final Comparator<Person> ORDER = Comparator
            .comparing(Person::last, TEXT)                 // 1. last name, missing last
            .thenComparing(Person::first, TEXT)            // 2. first name
            .thenComparing(Person::age, OLDEST_FIRST)      // 3. oldest first, missing last
            .thenComparingInt(Person::id);                 // 4. unique key: the order is total

    static List<Integer> ids(List<Person> people) {
        List<Person> sorted = new ArrayList<>(people);
        sorted.sort(ORDER);
        return sorted.stream().map(Person::id).toList();
    }

    public static void main(String[] args) {
        List<Person> people = List.of(
                new Person(1, "de Vries", "Anna", 30), new Person(2, "Bakker", "Bram", 41),
                new Person(3, "bakker", "Anna", null), new Person(4, "Bakker", "bram", 50),
                new Person(5, null, "Zed", 20), new Person(6, "Bakker", "Bram", 41));
        assert ids(people).equals(List.of(3, 4, 2, 6, 1, 5)) : ids(people);
        List<Person> reversed = new ArrayList<>(people);
        Collections.reverse(reversed);
        assert ids(reversed).equals(ids(people));            // the same result for any input order

        // Trap 1: reversing a nullsLast comparator moves the nulls to the front.
        Comparator<Integer> wrong =
                Comparator.nullsLast(Comparator.<Integer>naturalOrder()).reversed();
        List<Integer> a = new ArrayList<>(Arrays.asList(2, null, 3));
        List<Integer> b = new ArrayList<>(a);
        a.sort(wrong);
        b.sort(OLDEST_FIRST);
        assert a.equals(Arrays.asList(null, 3, 2)) && b.equals(Arrays.asList(3, 2, null));

        // Trap 2: a TreeSet treats compare() == 0 as "same element" and drops the other one.
        var byLast = new TreeSet<>(Comparator.comparing(Person::last, TEXT));
        byLast.addAll(people);
        assert byLast.size() == 3;                           // Bakker, de Vries, null
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls and edge cases**

- `Comparator.nullsLast(Comparator.naturalOrder()).reversed()` puts the nulls first, because `reversed()` flips the whole result. Put `reverseOrder()` inside `nullsLast`. The program checks both versions.
- `Comparator.comparing(p -> p.last()).reversed()` does not compile when you use a lambda, because `p` is typed as `Object`. A method reference (`Person::last`) or an explicit parameter type (`(Person p) -> p.last()`) fixes it.
- `String.CASE_INSENSITIVE_ORDER` ignores the locale. For names shown to Dutch users use `java.text.Collator.getInstance(...)`. It is a `Comparator<Object>`, so it also fits inside `nullsLast`. Prefixes such as "van" and "de" need their own rules.
- A `TreeSet` or `TreeMap` treats `compare == 0` as "same element". A comparator that ignores a field silently drops entries: the program shows a `TreeSet` that keeps 3 of the 6 people.
- Use `comparingInt`, `comparingLong` and `comparingDouble` for primitive keys, because they avoid boxing. Compare doubles with `Double.compare`: it puts `NaN` after all other values and `-0.0` before `0.0`, so it gives a consistent order.
- A comparator that is inconsistent with `equals` is allowed, but the `Comparator` Javadoc warns that sorted sets and maps then behave "strangely". Document it when you use such a comparator in a sorted collection.

**Follow-ups to expect**

- How do you sort a map's entries by value descending and then by key? `Map.Entry.<K, V>comparingByValue(Comparator.reverseOrder()).thenComparing(Map.Entry.comparingByKey())`, as in kata 1.
- What does "stable" give you? Equal elements keep their input order, so you can sort by the secondary key first and the primary key second. `List.sort` is stable, and so is `Stream.sorted()` on an ordered stream.
- What if computing the sort key is expensive? Compute it once per element, for example into a record, and sort on that. Do not recompute it in every comparison.

**Watch out.** `reversed()` applies to everything built before it. Reverse one key by giving that key a reversed comparator, and keep `nullsLast` on the outside.

**Sample wording.** I chain comparing and thenComparing, wrap the nullable keys in nullsLast, finish with a unique id so the order is total, and I never use subtraction in a comparator.

**See also:** [JV8.1](#jv8-1) · [JV8.12](#jv8-12)

**Read more:** [Comparator](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Comparator.html) · [Object Ordering (Java Tutorials)](https://docs.oracle.com/javase/tutorial/collections/interfaces/order.html) · [Collator](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/text/Collator.html)

---

<a id="jv8-8"></a>

#### JV8.8 · ★★ · Parse and aggregate CSV lines without a library (handle quoted commas simply): sum an amount column per category when fields may be quoted and may contain commas

*Pattern: string parsing · Medium · Target 25 min*

> **SHORT ANSWER**
>
> **Walk each line character by character with an `inQuotes` flag.**
>
> A comma outside quotes ends a field, and `""` inside quotes is one literal quote. `split(",")` fails on quoted commas and drops trailing empty fields.
>
> Then group the rows by category and add the amounts with `BigDecimal`. Cost: O(n) in the number of characters.

**DETAILED ANSWER**

**Problem.** Each line has the form `name,category,amount`. A field may be wrapped in double quotes, and then it may contain commas. A doubled quote (`""`) inside a quoted field stands for one quote character. The first line is a header. Return the total amount per category, sorted by category name. Reject malformed lines with a clear exception.

**Example.** The lines `"Smith, Anna",food,12.50`, `Bob,food,7.25`, `"The ""Big"" Shop",tools,100` and `Eve,food,0.25` give `food=20.00` and `tools=100`. The first line has three fields: `Smith, Anna`, `food` and `12.50`. The name of the third line is `The "Big" Shop`.

**Approach.** A regular expression or `split` is enough for files without quotes. Quotes need memory of "am I inside quotes?", which makes the parser a small state machine.

- Loop over the characters, with a `StringBuilder` for the current field and a boolean `quoted`.
- A quote followed by another quote, while `quoted` is true, appends one literal quote and skips the second one.
- Any other quote toggles `quoted`.
- A comma while `quoted` is false ends the field.
- At the end of the line add the last field. A line that ends while `quoted` is still true is malformed.

After parsing, check that the row has three fields, then use `groupingBy(category, TreeMap::new, reducing(ZERO, amount, add))`. `String.lines()` (Java 11) splits on `\n`, `\r` and `\r\n`, so files from Windows work too, and `skip(1)` drops the header.

**Complexity.** One pass over all characters: O(n). Memory is O(longest line) for the parser, plus the aggregated map.

**Java solution**

```java
import java.math.BigDecimal;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;
import java.util.stream.Collectors;

public class Main {
    static List<String> parseLine(String line) {
        List<String> fields = new ArrayList<>();
        StringBuilder field = new StringBuilder();
        boolean quoted = false;
        for (int i = 0; i < line.length(); i++) {
            char c = line.charAt(i);
            if (quoted && c == '"' && i + 1 < line.length() && line.charAt(i + 1) == '"') {
                field.append('"');                        // "" inside quotes: one literal quote
                i++;
            } else if (c == '"') {
                quoted = !quoted;                         // opening or closing quote
            } else if (c == ',' && !quoted) {
                fields.add(field.toString());             // a comma outside quotes ends the field
                field.setLength(0);
            } else {
                field.append(c);
            }
        }
        if (quoted) throw new IllegalArgumentException("unterminated quote: " + line);
        fields.add(field.toString());                     // the last field has no comma after it
        return fields;
    }

    static List<String> parseRow(String line) {
        List<String> f = parseLine(line);
        if (f.size() != 3) throw new IllegalArgumentException("expected 3 fields: " + line);
        return f;
    }

    static Map<String, BigDecimal> totals(String csv) {
        return csv.lines().skip(1)                        // skip the header; handles \n and \r\n
                .filter(line -> !line.isBlank())
                .map(Main::parseRow)
                .collect(Collectors.groupingBy(f -> f.get(1).trim(), TreeMap::new,
                        Collectors.reducing(BigDecimal.ZERO, f -> new BigDecimal(f.get(2).trim()),
                                BigDecimal::add)));
    }

    public static void main(String[] args) {
        String csv = String.join("\r\n", "name,category,amount",
                "\"Smith, Anna\",food,12.50", "Bob,food,7.25",
                "\"The \"\"Big\"\" Shop\",tools,100", "", "Eve,food,0.25");
        assert totals(csv).toString().equals("{food=20.00, tools=100}") : totals(csv);
        assert parseLine("a,,\"b,c\",").equals(List.of("a", "", "b,c", ""));
        assert parseLine("\"The \"\"Big\"\" Shop\"").equals(List.of("The \"Big\" Shop"));
        assert parseLine("").equals(List.of(""));
        assert "a,b,,".split(",").length == 2 && "a,b,,".split(",", -1).length == 4;
        for (String bad : List.of("\"open,x,1", "only,two")) {
            try { parseRow(bad); assert false : bad; } catch (IllegalArgumentException expected) { }
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls and edge cases**

- `"a,b,,".split(",")` returns two elements, because trailing empty strings are removed. `split(",", -1)` keeps all four. A hand-written parser does not have this problem.
- Excel uses a semicolon as the list separator when the decimal mark is a comma, as in the Netherlands. Then `12,50` is one decimal number and not two fields. Make the delimiter a parameter and agree on the number format.
- Some exports (for example Excel's "CSV UTF-8") start with a byte order mark, `\uFEFF`, which sticks to the first header name. Strip it.
- RFC 4180 allows a line break inside a quoted field. A line-by-line parser cannot read that. You need a reader that continues the field on the next line while `quoted` is true.
- This parser is lenient: a stray quote in the middle of an unquoted field toggles the quote mode. Say so, or reject it.
- Parse money with `new BigDecimal(String)`, never through `double`.
- Put the line number in error messages. It saves the next person an hour.

**Follow-ups to expect**

- When would you use a library? Almost always in production, for example Apache Commons CSV or the CSV module of Jackson. They handle line breaks inside fields, escapes, headers and encodings. In an interview you show that you understand what they do.
- How do you process a 10 GB file? Stream it with `Files.lines` or a `BufferedReader` and aggregate while reading. The map of totals stays small.
- How do you report all bad lines instead of only the first? Collect each error with its line number in a list, and throw once at the end.

**See also:** [JV8.11](#jv8-11)

**Read more:** [RFC 4180: Common Format and MIME Type for CSV Files](https://www.rfc-editor.org/rfc/rfc4180) · [String](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/String.html) · [Microsoft: Import or export text and CSV files](https://support.microsoft.com/en-us/office/import-or-export-text-txt-or-csv-files-5250ac4c-663c-47ce-937b-339e391393ba)

---

<a id="jv8-9"></a>

#### JV8.9 · ★ · Business days between two dates with java.time: count the Monday-to-Friday days in a date range, optionally skipping public holidays

*Pattern: date arithmetic · Easy · Target 12 min*

> **SHORT ANSWER**
>
> **Stream `start.datesUntil(end)` and keep the days that are not Saturday, Sunday or a holiday.**
>
> The start day counts and the end day does not. That is O(days).
>
> For O(1), count 5 days per full week, walk the remaining 0 to 6 days, and subtract the holidays that fall on weekdays in the range.

**DETAILED ANSWER**

**Problem.** Count the working days in the half-open range from `start` (included) to `end` (excluded). Working days are Monday to Friday, except the days in a given set of holidays. Reject a range where `end` is before `start`.

**Example.** From Monday 21 December 2026 up to Monday 28 December 2026 there are 5 weekdays. If Friday 25 and Saturday 26 December are holidays, the answer is 4, because Saturday was already a weekend day.

**Approach.** Ask first whether the end date is included. `datesUntil(end)` and `ChronoUnit.DAYS.between(start, end)` both exclude it, which fits the half-open convention of most date APIs.

- Simple version: `start.datesUntil(end)`, keep the weekdays that are not holidays, then `count()`. It reads like the requirement and is fast enough for many years of dates.
- Fast version: `days = DAYS.between(start, end)`. Every block of 7 days has exactly 5 weekdays, so start with `days / 7 * 5`. Then walk the last `days % 7` days one by one. Finally subtract the holidays that fall on a weekday inside the range.
- Test the fast version against the simple one over many ranges, as the program does. This is a cheap way to trust clever code.

**Complexity.** Simple version: O(days). Fast version: O(1) for the arithmetic plus O(h) to filter h holidays.

**Java solution**

```java
import java.time.DayOfWeek;
import java.time.LocalDate;
import java.time.temporal.ChronoUnit;
import java.util.Set;

public class Main {
    static boolean isWeekday(LocalDate d) {
        DayOfWeek day = d.getDayOfWeek();
        return day != DayOfWeek.SATURDAY && day != DayOfWeek.SUNDAY;
    }

    /** Working days in [start, end): the start day counts, the end day does not. */
    static long businessDays(LocalDate start, LocalDate end, Set<LocalDate> holidays) {
        return start.datesUntil(end)                      // throws if end is before start
                .filter(d -> isWeekday(d) && !holidays.contains(d))
                .count();
    }

    /** Same answer without a loop over every day: 5 per full week, then at most 6 days. */
    static long businessDaysFast(LocalDate start, LocalDate end, Set<LocalDate> holidays) {
        long days = ChronoUnit.DAYS.between(start, end);
        if (days < 0) throw new IllegalArgumentException("end is before start");
        long count = days / 7 * 5;
        for (LocalDate d = start.plusDays(days / 7 * 7); d.isBefore(end); d = d.plusDays(1)) {
            if (isWeekday(d)) count++;
        }
        long free = holidays.stream()                     // a weekend holiday must not count twice
                .filter(h -> isWeekday(h) && !h.isBefore(start) && h.isBefore(end))
                .count();
        return count - free;
    }

    public static void main(String[] args) {
        LocalDate monday = LocalDate.of(2026, 12, 21);
        Set<LocalDate> holidays = Set.of(LocalDate.of(2026, 12, 25), LocalDate.of(2026, 12, 26));
        assert businessDays(monday, monday.plusDays(7), Set.of()) == 5;
        assert businessDays(monday, monday.plusDays(7), holidays) == 4;   // Fri 25 is free
        assert businessDays(monday, monday, Set.of()) == 0;
        LocalDate saturday = LocalDate.of(2026, 12, 26);
        assert businessDays(saturday, saturday.plusDays(2), Set.of()) == 0;   // Sat and Sun
        assert businessDays(LocalDate.of(2026, 1, 1), LocalDate.of(2027, 1, 1), Set.of()) == 261;
        LocalDate first = LocalDate.of(2026, 12, 1);      // compare both versions on many ranges
        for (int i = 0; i < 70; i++) {
            for (int j = i; j < 70; j++) {
                LocalDate a = first.plusDays(i), b = first.plusDays(j);
                long simple = businessDays(a, b, holidays);
                assert simple == businessDaysFast(a, b, holidays) : a + " " + b;
            }
        }
        try {
            businessDays(monday.plusDays(1), monday, Set.of());
            assert false : "end before start must be rejected";
        } catch (IllegalArgumentException expected) {
            // ok
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls and edge cases**

- `Period.between(a, b).getDays()` returns only the days part of "x months and y days", not the total. Use `ChronoUnit.DAYS.between`.
- A holiday on a weekend must not be subtracted, or you count it twice. The program only counts holidays that fall on weekdays.
- `datesUntil` throws `IllegalArgumentException` when the end is before the start. Decide what your method does and say it.
- `LocalDate` has no time zone, but "today" does. Pass in a `Clock` or the date itself instead of calling `LocalDate.now()` inside the method, so that you can test it.
- Public holidays depend on the country and the year, and some move with Easter. Take them as input from a calendar or a file. Do not hard-code them.
- Not every country has a Saturday and Sunday weekend. If the requirement says so, make the weekend a parameter, for example a `Set<DayOfWeek>`.

**Follow-ups to expect**

- How do you add N business days to a date? Step forward one day at a time and count only business days. That is O(N), and you can use the weekly arithmetic when N is large.
- How do you find the next business day after a given date? Add one day until the day is a weekday and not a holiday. A custom `TemporalAdjuster` can package this logic.
- What about time zones? Convert the instant to the zone of the business first, with `atZone(zone).toLocalDate()`, and then count.

**See also:** [JV8.10](#jv8-10)

**Read more:** [LocalDate](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/LocalDate.html) · [Period and Duration (Java Tutorials)](https://docs.oracle.com/javase/tutorial/datetime/iso/period.html)

---

<a id="jv8-10"></a>

#### JV8.10 · ★ · Convert a meeting time across time zones including a DST edge: show a meeting scheduled in Amsterdam in other time zones and handle the nights when the clocks change

*Pattern: date and time arithmetic · Medium · Target 15 min*

> **SHORT ANSWER**
>
> **Build a `ZonedDateTime` from the local date-time and a region ID such as `Europe/Amsterdam`, then call `withZoneSameInstant(target)`.**
>
> Never use fixed offsets or abbreviations. The gap between two cities changes when only one of them switches clocks.
>
> A time that falls in a gap moves forward, and a time in an overlap gets the earlier offset by default.

**DETAILED ANSWER**

**Problem.** A meeting is planned at 09:30 local time in Amsterdam, every Monday. Show the time in New York for three consecutive Mondays around the clock change of March 2026. Also show what the API does with a local time that does not exist (spring) and with a local time that happens twice (autumn).

**Example.** The United States changed its clocks on 8 March 2026 and the EU on 29 March 2026. So the meetings on 16 and 23 March are at 04:30 in New York (5 hours apart), and the meeting on 30 March is at 03:30 (6 hours apart). On 29 March the Amsterdam clocks jump from 02:00 to 03:00, so 02:30 does not exist. On 25 October they go back from 03:00 to 02:00, so 02:30 happens twice.

**Approach.** Keep three types apart. An `Instant` is one moment on the time line. A `LocalDateTime` is a wall-clock reading with no meaning until you add a zone. A `ZonedDateTime` is a local date-time plus a zone with its rules.

- Convert with `ZonedDateTime.of(local, fromZone).withZoneSameInstant(toZone)`.
- The zone rules, from the tz database that the JDK carries, tell the offset on each date.
- Gap: `ZonedDateTime.of` moves the time later by the length of the gap, so 02:30 becomes 03:30.
- Overlap: `of` picks the earlier offset (summer time). `withLaterOffsetAtOverlap()` picks the other one.
- `plusDays(1)` works on the local time line, so it keeps 09:30 even when that day has only 23 hours. `plusHours(24)` works on the instant time line.

For storage, keep past events as an `Instant`. For a future meeting keep the intended local date-time and the zone ID, because governments change zone rules, and compute the instant late.

**Complexity.** Constant work per conversion. The difficulty is correctness, not speed.

**Java solution**

```java
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.ZoneId;
import java.time.ZonedDateTime;
import java.util.List;
import java.util.stream.Stream;

public class Main {
    static final ZoneId AMSTERDAM = ZoneId.of("Europe/Amsterdam");
    static final ZoneId NEW_YORK = ZoneId.of("America/New_York");

    static ZonedDateTime convert(LocalDateTime local, ZoneId from, ZoneId to) {
        return ZonedDateTime.of(local, from).withZoneSameInstant(to);
    }

    public static void main(String[] args) {
        // Weekly 09:30 meeting in Amsterdam. The US changed its clocks on 8 March 2026,
        // the EU on 29 March, so New York is 5 hours behind and then 6 hours behind.
        List<String> inNewYork = Stream.iterate(LocalDate.of(2026, 3, 16), d -> d.plusWeeks(1))
                .limit(3)
                .map(d -> convert(d.atTime(9, 30), AMSTERDAM, NEW_YORK).toLocalTime().toString())
                .toList();
        assert inNewYork.equals(List.of("04:30", "04:30", "03:30")) : inNewYork;

        // Gap: at 02:00 on 29 March 2026 the clocks jump to 03:00, so 02:30 does not exist.
        var gap = ZonedDateTime.of(LocalDateTime.of(2026, 3, 29, 2, 30), AMSTERDAM);
        assert gap.toString().equals("2026-03-29T03:30+02:00[Europe/Amsterdam]");

        // Overlap: at 03:00 on 25 October 2026 the clocks go back, so 02:30 happens twice.
        var overlap = ZonedDateTime.of(LocalDateTime.of(2026, 10, 25, 2, 30), AMSTERDAM);
        assert overlap.getOffset().getTotalSeconds() == 7200;                   // earlier: summer
        assert overlap.withLaterOffsetAtOverlap().getOffset().getTotalSeconds() == 3600;

        // plusDays keeps the wall-clock time, plusHours keeps the elapsed time.
        var saturday = ZonedDateTime.of(LocalDateTime.of(2026, 3, 28, 9, 30), AMSTERDAM);
        assert saturday.plusDays(1).toLocalTime().toString().equals("09:30");   // 23 hours later
        assert saturday.plusHours(24).toLocalTime().toString().equals("10:30"); // 24 hours later
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls and edge cases**

- Use region IDs such as `Europe/Amsterdam`. A fixed offset like `+01:00` has no daylight saving rules, and an abbreviation such as CST means different zones in different countries.
- The offset between two cities is not constant. Never hard-code "New York is 6 hours behind".
- A recurring meeting means "09:30 on Mondays in this zone", not "every 168 hours".
- Zone rules are data, and governments change them. The JDK carries its own copy of the tz database, so keep the JDK patched.
- Format dates for people with `DateTimeFormatter` and the user's locale, and show the zone or the offset in the text.
- Inject a `Clock` for "now". Then a test can pin the date to a DST night.

**Follow-ups to expect**

- How do you store a future meeting? Store the local date-time and the zone ID, which is what the user meant, and compute the instant when you need it. If the rules change, the instant moves with them.
- What do you do with a user input of 02:30 on the gap night? Accept the adjustment from the API but show it to the user, or reject it with a clear message. A scheduler should ask.
- How do you model "last Sunday of the month" meetings? Use `TemporalAdjusters.lastInMonth(DayOfWeek.SUNDAY)`.

**See also:** [JV8.9](#jv8-9)

**Read more:** [ZonedDateTime](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/ZonedDateTime.html) · [Time Zone and Offset Classes (Java Tutorials)](https://docs.oracle.com/javase/tutorial/datetime/iso/timezones.html) · [Theory and pragmatics of the tz code and data (IANA)](https://data.iana.org/time-zones/theory.html)

---

<a id="jv8-11"></a>

#### JV8.11 · ★★ · Split a bill without losing cents (BigDecimal): divide an amount among n people so that the shares add up exactly to the total

*Pattern: money arithmetic · Easy · Target 15 min*

> **SHORT ANSWER**
>
> **Round every share down to the cent, then give the leftover cents one by one to the first shares.** The shares then add up to the total exactly, and no two differ by more than one cent.
>
> Use `BigDecimal` built from a `String`, never from a `double`.

**DETAILED ANSWER**

**Problem.** Split 100.00 euros among 3 people. A plain division gives 33.33 each, and 0.01 disappears. Return a list of n amounts with two decimals that sum to the total and differ by at most one cent.

**Example.** `100.00` among 3 gives `[33.34, 33.33, 33.33]`. `0.01` among 3 gives `[0.01, 0.00, 0.00]`.

**Approach.** Divide with scale 2 and `RoundingMode.DOWN` to get the base share. The remainder is `total - base * n`, which is a whole number of cents. Add one cent to that many shares. Check the input with `setScale(2, UNNECESSARY)`, which throws if the amount has fractions of a cent.

**Cost.** O(n) time and space.

```java
import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.ArrayList;
import java.util.List;

public class Main {
    static List<BigDecimal> split(BigDecimal total, int people) {
        BigDecimal exact = total.setScale(2, RoundingMode.UNNECESSARY);      // no fractions of a cent allowed
        BigDecimal count = BigDecimal.valueOf(people);
        BigDecimal base = exact.divide(count, 2, RoundingMode.DOWN);
        int extraCents = exact.subtract(base.multiply(count)).movePointRight(2).intValueExact();
        BigDecimal cent = new BigDecimal("0.01");
        List<BigDecimal> shares = new ArrayList<>();
        for (int i = 0; i < people; i++) {
            shares.add(i < extraCents ? base.add(cent) : base);
        }
        return shares;
    }

    public static void main(String[] args) {
        List<BigDecimal> shares = split(new BigDecimal("100.00"), 3);
        assert shares.toString().equals("[33.34, 33.33, 33.33]") : shares;
        assert shares.stream().reduce(BigDecimal.ZERO, BigDecimal::add).equals(new BigDecimal("100.00"));
        assert split(new BigDecimal("0.01"), 3).toString().equals("[0.01, 0.00, 0.00]");
        assert new BigDecimal("1.10").compareTo(new BigDecimal("1.1")) == 0;
        assert !new BigDecimal("1.10").equals(new BigDecimal("1.1"));        // equals compares the scale too
        assert !new BigDecimal(0.1).equals(new BigDecimal("0.1"));            // never build money from a double
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls.** `equals` on `BigDecimal` compares value and scale, so use `compareTo` for numeric equality, and never use a `BigDecimal` as a `HashMap` key without normalising the scale. `divide` without a scale and rounding mode throws for non-terminating results such as 1 / 3. Different currencies have a different number of decimals (JPY has none): take the scale from the currency.

**Follow-up.** Weighted shares (60/40): compute each share with `DOWN`, then hand out the remaining cents by the largest fractional remainder. Storing money as `long` cents is a common alternative.

**Read more:** [BigDecimal Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/math/BigDecimal.html)

---

<a id="jv8-12"></a>

#### JV8.12 · ★★ · Generic max with bounded types: write one method that returns the largest element of any collection of comparable items

*Pattern: generics · Medium · Target 15 min*

> **SHORT ANSWER**
>
> **Use `<T extends Comparable<? super T>> T max(Collection<? extends T> items)`.** `? extends T` lets the method read from a collection of subtypes. `? super T` accepts a type that inherits its `compareTo` from a parent class.
>
> A simpler `T extends Comparable<T>` rejects a `Dog` that only implements `Comparable<Animal>`.

**DETAILED ANSWER**

**Problem.** Write `max` so that it works for `Integer`, `String` and a class `Dog extends Animal` where only `Animal` implements `Comparable<Animal>`. Add an overload that takes a `Comparator`. An empty collection must throw `NoSuchElementException`.

**Example.** `max(List.of(3, 9, 4))` is 9; `max(List.of("pear", "zebra"))` is `"zebra"`; `max(dogs)` compiles and returns the heaviest dog.

**Approach.** Take the first element as the best, then compare the rest with `compareTo` (or the comparator). The bound is the point of the kata: `Comparable<? super T>` is "producer extends, consumer super" (PECS) applied to the comparison, because `compareTo` consumes a `T`.

**Cost.** O(n) time, O(1) space.

```java
import java.util.Collection;
import java.util.Comparator;
import java.util.Iterator;
import java.util.List;
import java.util.NoSuchElementException;

public class Main {
    static <T extends Comparable<? super T>> T max(Collection<? extends T> items) {
        Iterator<? extends T> it = items.iterator();
        T best = it.next();                                          // NoSuchElementException when empty
        while (it.hasNext()) {
            T x = it.next();
            if (x.compareTo(best) > 0) {
                best = x;
            }
        }
        return best;
    }

    static <T> T max(Collection<? extends T> items, Comparator<? super T> cmp) {
        Iterator<? extends T> it = items.iterator();
        T best = it.next();
        while (it.hasNext()) {
            T x = it.next();
            if (cmp.compare(x, best) > 0) {
                best = x;
            }
        }
        return best;
    }

    static class Animal implements Comparable<Animal> {
        final int weight;

        Animal(int weight) {
            this.weight = weight;
        }

        public int compareTo(Animal o) {
            return Integer.compare(weight, o.weight);
        }
    }

    static class Dog extends Animal {
        Dog(int weight) {
            super(weight);
        }
    }

    public static void main(String[] args) {
        assert max(List.of(3, 9, 4)) == 9;
        assert max(List.of("pear", "apple", "zebra")).equals("zebra");
        Dog heaviest = max(List.of(new Dog(10), new Dog(30), new Dog(20)));   // needs "? super T"
        assert heaviest.weight == 30;
        assert max(List.of("aaa", "b", "cc"), Comparator.comparingInt(String::length)).equals("aaa");
        try {
            max(List.<Integer>of());
            throw new AssertionError("expected an exception");
        } catch (NoSuchElementException expected) {
            // an empty collection has no maximum
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls.** With `T extends Comparable<T>`, the `Dog` call does not compile. Returning `Optional<T>` is friendlier than throwing for an empty input. Do not subtract to compare (`a - b` overflows): use `Integer.compare`. `Collections.max` already does this, so know it exists.

**Follow-up.** Why `? extends T` on the parameter? So that a `List<Dog>` can be passed where `T` is `Animal`. Write a `min` and a `maxBy(Function<T, K>)` version.

**Read more:** [Lesson: Generics (Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/generics/index.html)

---

<a id="jv8-13"></a>

#### JV8.13 · ★ · A custom Iterable and Iterator used in a for-each: make a `Range` class you can loop over, with a step

*Pattern: iterator protocol · Easy · Target 15 min*

> **SHORT ANSWER**
>
> **Implement `Iterable<Integer>` with an `iterator()` method that returns a new cursor each time.** The cursor needs `hasNext()` and `next()`. `next()` must throw `NoSuchElementException` when there is nothing left.
>
> A for-each loop is just a call to `iterator()` plus `hasNext()` and `next()`.

**DETAILED ANSWER**

**Problem.** Write `Range(from, to, step)` for the half-open interval `[from, to)`. `for (int i : new Range(0, 10, 3))` visits 0, 3, 6, 9. Two loops over the same `Range` must not disturb each other.

**Example.** `new Range(0, 10, 3)` sums to 18. A second iterator created from the same range starts from `from` again.

**Approach.** Keep the state in the iterator, not in the `Range`. The `Range` is an immutable description and the iterator is the cursor. Validate `step > 0` in the constructor. `Iterable` gives you `forEach` and `spliterator()` for free, so a stream view costs one line with `StreamSupport`.

**Cost.** O(1) memory, O(1) per element.

```java
import java.util.Iterator;
import java.util.NoSuchElementException;
import java.util.stream.StreamSupport;

public class Main {
    static final class Range implements Iterable<Integer> {
        private final int from;
        private final int to;
        private final int step;

        Range(int from, int to, int step) {
            if (step <= 0) {
                throw new IllegalArgumentException("step must be positive");
            }
            this.from = from;
            this.to = to;
            this.step = step;
        }

        @Override
        public Iterator<Integer> iterator() {
            return new Iterator<>() {
                private int next = from;                        // the cursor lives in the iterator

                @Override
                public boolean hasNext() {
                    return next < to;
                }

                @Override
                public Integer next() {
                    if (!hasNext()) {
                        throw new NoSuchElementException();
                    }
                    int value = next;
                    next += step;
                    return value;
                }
            };
        }
    }

    public static void main(String[] args) {
        int sum = 0;
        for (int i : new Range(0, 10, 3)) {
            sum += i;                                           // 0 + 3 + 6 + 9
        }
        assert sum == 18;

        Iterator<Integer> one = new Range(0, 1, 1).iterator();
        assert one.next() == 0 && !one.hasNext();
        try {
            one.next();
            throw new AssertionError("expected an exception");
        } catch (NoSuchElementException expected) {
            // the iterator is exhausted
        }

        Range r = new Range(0, 3, 1);
        Iterator<Integer> a = r.iterator();
        Iterator<Integer> b = r.iterator();
        a.next();
        a.next();
        assert b.next() == 0;                                   // independent cursors
        assert StreamSupport.stream(r.spliterator(), false).mapToInt(Integer::intValue).sum() == 3;
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls.** `next += step` can overflow near `Integer.MAX_VALUE` and loop forever: use `long` for the cursor if the bounds can be that large. `remove()` is a default method that throws `UnsupportedOperationException`, which is right for a read-only range. A fail-fast iterator over a mutable collection also checks a modification counter.

**Follow-up.** Make an infinite Fibonacci `Iterator` and take the first 10 values with `Stream.generate` or a `limit`. Why is `Iterable` better than returning an `Iterator` directly? Only an `Iterable` works in a for-each loop and can be traversed again.

**Read more:** [Iterator Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Iterator.html)

---

<a id="jv8-14"></a>

#### JV8.14 · ★★ · Builder with validation producing an immutable object: build an `Order` that cannot be changed and cannot exist in an invalid state

*Pattern: builder and immutability · Medium · Target 20 min*

> **SHORT ANSWER**
>
> **Collect the values in a mutable builder, validate everything in `build()`, and copy them into an object with only `final` fields.** Copy the collections with `List.copyOf`, so the builder can be reused without changing orders that were built earlier.
>
> The constructor is private, so the only way to get an `Order` is through a valid build.

**DETAILED ANSWER**

**Problem.** An order has an id, a customer, one or more items and a priority from 1 to 5 (default 3). Missing or invalid values must fail at `build()` with a clear message. Changing the builder afterwards, or the list the order returns, must not change the order.

**Example.** `Order.builder().id("o-1").customer("acme").item("pen").build()` works. A builder without an id throws `IllegalStateException("id is required")`.

**Approach.** Builder methods return `this`. `build()` checks all rules and reports the first problem (or all of them). The `Order` copies the list with `List.copyOf`, which is unmodifiable and rejects nulls. A `record` can replace the class when you want the same with less code, with the validation in a compact constructor.

**Cost.** O(n) to copy the items.

```java
import java.util.ArrayList;
import java.util.List;
import java.util.Objects;

public class Main {
    static final class Order {
        private final String id;
        private final String customer;
        private final List<String> items;
        private final int priority;

        private Order(Builder b) {
            this.id = b.id;
            this.customer = b.customer;
            this.items = List.copyOf(b.items);                       // defensive copy, unmodifiable
            this.priority = b.priority;
        }

        List<String> items() {
            return items;
        }

        int priority() {
            return priority;
        }

        static Builder builder() {
            return new Builder();
        }

        static final class Builder {
            private String id;
            private String customer;
            private final List<String> items = new ArrayList<>();
            private int priority = 3;

            Builder id(String v) {
                this.id = v;
                return this;
            }

            Builder customer(String v) {
                this.customer = v;
                return this;
            }

            Builder item(String v) {
                items.add(Objects.requireNonNull(v, "item"));
                return this;
            }

            Builder priority(int v) {
                this.priority = v;
                return this;
            }

            Order build() {
                if (id == null || id.isBlank()) {
                    throw new IllegalStateException("id is required");
                }
                if (customer == null || customer.isBlank()) {
                    throw new IllegalStateException("customer is required");
                }
                if (items.isEmpty()) {
                    throw new IllegalStateException("at least one item is required");
                }
                if (priority < 1 || priority > 5) {
                    throw new IllegalStateException("priority must be between 1 and 5");
                }
                return new Order(this);
            }
        }
    }

    public static void main(String[] args) {
        Order.Builder b = Order.builder().id("o-1").customer("acme").item("pen");
        Order o = b.build();
        b.item("pencil");                                            // the builder is reused ...
        assert o.items().equals(List.of("pen")) && o.priority() == 3; // ... the order does not change
        try {
            o.items().add("x");
            throw new AssertionError("the list must be unmodifiable");
        } catch (UnsupportedOperationException expected) {
            // good
        }
        try {
            Order.builder().customer("acme").item("pen").build();
            throw new AssertionError("id is required");
        } catch (IllegalStateException e) {
            assert e.getMessage().contains("id");
        }
        try {
            Order.builder().id("o").customer("c").item("i").priority(9).build();
            throw new AssertionError("priority must be checked");
        } catch (IllegalStateException e) {
            assert e.getMessage().contains("priority");
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls.** Validate in `build()`, not in the setters, because rules often involve several fields. Do not store the builder's list directly. Make the class `final`. Use `IllegalStateException` for "the builder is not complete", and `IllegalArgumentException` for a bad single argument. A builder is not thread-safe.

**Follow-up.** When is a builder overkill? For three or four required fields, a record with a static factory is simpler. How would Lombok's `@Builder` differ? It generates the same shape, with no validation unless you add it.

**Read more:** [Records (Java Language Updates)](https://docs.oracle.com/en/java/javase/25/language/records.html)

---

<a id="jv8-15"></a>

#### JV8.15 · ★★★ · Expression evaluator with a sealed interface, records and a switch expression: model arithmetic as a closed type and evaluate it without a default branch

*Pattern: sealed types and pattern matching · Medium · Target 20 min*

> **SHORT ANSWER**
>
> **Model the expression as a sealed interface with one record per kind of node, and evaluate it with a `switch` over the interface.** Because the interface is sealed, the compiler knows every case, so the switch needs no `default` and a new node type becomes a compile error until you handle it.
>
> Record patterns take the node apart in the `case` label.

**DETAILED ANSWER**

**Problem.** Support numbers, addition, multiplication, negation and division. Write `eval(Expr)` returning a `double` and `show(Expr)` returning a string such as `(2 + (3 * -4))`. Division by zero must throw `ArithmeticException`.

**Example.** `Add(Num(2), Mul(Num(3), Neg(Num(4))))` evaluates to -10 and prints as `(2 + (3 * -4))`.

**Approach.** A `sealed interface Expr permits ...` and records for the nodes give an algebraic data type. In `eval`, a `switch` expression with record patterns (`case Add(Expr l, Expr r) -> ...`) both checks the type and extracts the parts. Recursion walks the tree. This replaces the Visitor pattern: new operations are new functions, and the compiler checks completeness.

**Cost.** O(n) for n nodes; the stack depth is the height of the tree.

```java
public class Main {
    sealed interface Expr permits Num, Add, Mul, Neg, Div { }

    record Num(double value) implements Expr { }

    record Add(Expr left, Expr right) implements Expr { }

    record Mul(Expr left, Expr right) implements Expr { }

    record Neg(Expr operand) implements Expr { }

    record Div(Expr left, Expr right) implements Expr { }

    static double eval(Expr e) {
        return switch (e) {                                          // exhaustive: no default needed
            case Num n -> n.value();
            case Add(Expr l, Expr r) -> eval(l) + eval(r);
            case Mul(Expr l, Expr r) -> eval(l) * eval(r);
            case Neg(Expr o) -> -eval(o);
            case Div(Expr l, Expr r) -> {
                double divisor = eval(r);
                if (divisor == 0.0) {
                    throw new ArithmeticException("division by zero");
                }
                yield eval(l) / divisor;
            }
        };
    }

    static String show(Expr e) {
        return switch (e) {
            case Num n -> n.value() == Math.rint(n.value()) ? String.valueOf((long) n.value()) : String.valueOf(n.value());
            case Add a -> "(" + show(a.left()) + " + " + show(a.right()) + ")";
            case Mul m -> "(" + show(m.left()) + " * " + show(m.right()) + ")";
            case Neg n -> "-" + show(n.operand());
            case Div d -> "(" + show(d.left()) + " / " + show(d.right()) + ")";
        };
    }

    public static void main(String[] args) {
        Expr e = new Add(new Num(2), new Mul(new Num(3), new Neg(new Num(4))));
        assert eval(e) == -10.0;
        assert show(e).equals("(2 + (3 * -4))");
        try {
            eval(new Div(new Num(1), new Num(0)));
            throw new AssertionError("expected an exception");
        } catch (ArithmeticException expected) {
            // division by zero is reported, not hidden as Infinity
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls.** Adding a `default` branch to a switch over a sealed type switches off the completeness check, so leave it out. Records are shallowly immutable. A very deep tree can overflow the stack, so mention an explicit stack if the input is untrusted. The order of `case` labels matters when one pattern is more general than another.

**Follow-up.** Add a `Var(String name)` node and an `Environment` parameter. Add a `simplify` function that folds constants (`Add(Num, Num)`). Compare with the Visitor pattern: the visitor needs an `accept` method in every node, and a switch does not.

**Read more:** [Sealed Classes (Java Language Updates)](https://docs.oracle.com/en/java/javase/25/language/sealed-classes-and-interfaces.html) · [Pattern Matching (Java Language Updates)](https://docs.oracle.com/en/java/javase/25/language/pattern-matching.html)

---

<a id="jv8-16"></a>

#### JV8.16 · ★★ · Thread-safe counter three ways: make a counter correct under eight threads with `synchronized`, `AtomicLong` and `LongAdder`

*Pattern: concurrency basics · Easy · Target 15 min*

> **SHORT ANSWER**
>
> **`count++` is read, add, write, so two threads can lose an update.** Fix it with a lock (`synchronized`), with a CAS loop (`AtomicLong`), or with striped cells (`LongAdder`, best for many threads that rarely read).
>
> `volatile` alone does not fix it.

**DETAILED ANSWER**

**Problem.** Write a `Counter` interface and three implementations. Eight threads increment 50,000 times each. The result must be exactly 400,000 for all three.

**Example.** An unsynchronised `long` usually ends below 400,000, but not always, so a test cannot prove it is broken. The test therefore checks only the correct versions.

**Approach.** `synchronized` on both `increment` and `get` gives atomicity and visibility. `AtomicLong.incrementAndGet` is lock-free. `LongAdder.increment` spreads contention over cells and `sum()` adds them up. A start gate (`CountDownLatch`) makes the threads begin together, which makes a race likely if there is one.

**Cost.** All three are O(1) per increment; the difference is how they behave under contention.

```java
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.atomic.AtomicLong;
import java.util.concurrent.atomic.LongAdder;

public class Main {
    interface Counter {
        void increment();

        long get();
    }

    static final class Synchronized implements Counter {
        private long n;

        public synchronized void increment() {
            n++;
        }

        public synchronized long get() {
            return n;
        }
    }

    static final class Atomic implements Counter {
        private final AtomicLong n = new AtomicLong();

        public void increment() {
            n.incrementAndGet();
        }

        public long get() {
            return n.get();
        }
    }

    static final class Adder implements Counter {
        private final LongAdder n = new LongAdder();

        public void increment() {
            n.increment();
        }

        public long get() {
            return n.sum();
        }
    }

    static long hammer(Counter c, int threads, int each) throws Exception {
        ExecutorService ex = Executors.newFixedThreadPool(threads);
        CountDownLatch go = new CountDownLatch(1);
        try {
            Future<?>[] fs = new Future<?>[threads];
            for (int t = 0; t < threads; t++) {
                fs[t] = ex.submit(() -> {
                    go.await();
                    for (int i = 0; i < each; i++) {
                        c.increment();
                    }
                    return null;
                });
            }
            go.countDown();
            for (Future<?> f : fs) {
                f.get(30, TimeUnit.SECONDS);
            }
        } finally {
            ex.shutdownNow();
        }
        return c.get();
    }

    public static void main(String[] args) throws Exception {
        assert hammer(new Synchronized(), 8, 50_000) == 400_000L;
        assert hammer(new Atomic(), 8, 50_000) == 400_000L;
        assert hammer(new Adder(), 8, 50_000) == 400_000L;
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls.** A `get()` that is not synchronised in the first class would be a visibility bug. `LongAdder.sum()` is not an atomic snapshot. Making the field `volatile` does not make `n++` atomic.

**Follow-up.** Which one is fastest under heavy contention, and why? Measure with JMH, not with a loop and `System.nanoTime`.

**See also:** [JV8.17](#jv8-17)

**Read more:** [java.util.concurrent.atomic package](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/atomic/package-summary.html)

---

<a id="jv8-17"></a>

#### JV8.17 · ★★ · Two-stage pipeline with `BlockingQueue` and a stop signal: parse strings in one thread and square the numbers in another

*Pattern: producer consumer · Medium · Target 20 min*

> **SHORT ANSWER**
>
> **Connect the stages with bounded queues and send a stop marker through the pipeline.** Each stage takes from its input queue, does its work, and puts to its output queue. When a stage sees the stop marker, it passes it on and ends.
>
> The bounded queues give back-pressure for free: a slow stage slows the stages before it.

**DETAILED ANSWER**

**Problem.** Strings such as `" 2"` go into stage 1, which trims and parses them. Stage 2 squares the numbers and collects them. The order of the results must match the input order, and both stages must end by themselves.

**Example.** Input `"1"`, `" 2"`, `"3 "`, `"4"` gives `[1, 4, 9, 16]`.

**Approach.** One thread per stage keeps the order. A special value ends the stream: a stop string for stage 1, and a sentinel number for stage 2. Each stage forwards the signal downstream. Use `put` and `take`, which block, and wait for the stages with `Future.get(timeout)`.

**Cost.** O(n) total; memory is bounded by the queue capacities.

```java
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.concurrent.ArrayBlockingQueue;
import java.util.concurrent.BlockingQueue;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;
import java.util.concurrent.TimeUnit;

public class Main {
    static final String STOP = "<stop>";

    public static void main(String[] args) throws Exception {
        BlockingQueue<String> raw = new ArrayBlockingQueue<>(8);
        BlockingQueue<Integer> parsed = new ArrayBlockingQueue<>(8);
        List<Integer> squares = Collections.synchronizedList(new ArrayList<>());
        ExecutorService ex = Executors.newFixedThreadPool(2);
        try {
            Future<?> parser = ex.submit(() -> {
                for (String s; !(s = raw.take()).equals(STOP); ) {
                    parsed.put(Integer.parseInt(s.trim()));
                }
                parsed.put(Integer.MIN_VALUE);                       // pass the stop signal to the next stage
                return null;
            });
            Future<?> squarer = ex.submit(() -> {
                for (int v; (v = parsed.take()) != Integer.MIN_VALUE; ) {
                    squares.add(v * v);
                }
                return null;
            });
            for (String s : List.of("1", " 2", "3 ", "4")) {
                raw.put(s);
            }
            raw.put(STOP);
            parser.get(10, TimeUnit.SECONDS);
            squarer.get(10, TimeUnit.SECONDS);
        } finally {
            ex.shutdownNow();
        }
        assert squares.equals(List.of(1, 4, 9, 16));                 // one thread per stage keeps the order
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls.** With several consumers in a stage, send one stop marker per consumer, and the order is no longer guaranteed. A sentinel that can also be real data (here `Integer.MIN_VALUE`) is a bug waiting to happen: wrap items in a type with an explicit `Stop` variant. If a stage throws, the stages after it wait forever, so catch the exception and still forward the stop marker.

**Follow-up.** How would you scale the slow stage? Add consumers, accept unordered output or tag items with a sequence number and re-order at the end.

**See also:** [JV8.16](#jv8-16)

**Read more:** [BlockingQueue Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/BlockingQueue.html)

---

<a id="jv8-18"></a>

#### JV8.18 · ★★ · Parallel sum with a ForkJoin `RecursiveTask` and with a parallel stream: add up two million numbers and compare the three ways

*Pattern: fork join · Medium · Target 20 min*

> **SHORT ANSWER**
>
> **Split the range until a piece is small (a threshold), compute the pieces in parallel, and add the results.** Fork one half, compute the other in the current thread, then join. Use a `LongStream` with `.parallel()` when you do not need control over the splitting.
>
> Parallelism pays only when the work per element is large enough and the data splits cheaply.

**DETAILED ANSWER**

**Problem.** Sum a `long[]` of the numbers 1 to 2,000,000 with a `RecursiveTask`, with a parallel stream and with a plain stream. All three must match the formula n(n+1)/2.

**Example.** For n = 2,000,000 the sum is 2,000,001,000,000.

**Approach.** `compute()` returns the sum directly when `to - from` is at most the threshold. Otherwise it splits in the middle, forks the left half, computes the right half itself and joins the left. Forking both halves and joining both wastes the current thread.

**Cost.** O(n) work, O(log n) depth with enough cores. For a plain addition the sequential loop is so cheap that parallelism rarely helps; the kata is about the mechanics.

```java
import java.util.concurrent.ForkJoinPool;
import java.util.concurrent.RecursiveTask;
import java.util.stream.LongStream;

public class Main {
    static final class SumTask extends RecursiveTask<Long> {
        private final long[] data;
        private final int from;
        private final int to;                                        // exclusive

        SumTask(long[] data, int from, int to) {
            this.data = data;
            this.from = from;
            this.to = to;
        }

        @Override
        protected Long compute() {
            if (to - from <= 50_000) {                               // small enough: do it here
                long s = 0;
                for (int i = from; i < to; i++) {
                    s += data[i];
                }
                return s;
            }
            int mid = (from + to) >>> 1;
            SumTask left = new SumTask(data, from, mid);
            left.fork();                                             // the left half runs elsewhere
            return new SumTask(data, mid, to).compute() + left.join();
        }
    }

    public static void main(String[] args) {
        int n = 2_000_000;
        long[] data = LongStream.rangeClosed(1, n).toArray();
        long expected = (long) n * (n + 1) / 2;
        assert ForkJoinPool.commonPool().invoke(new SumTask(data, 0, n)) == expected;
        assert LongStream.of(data).parallel().sum() == expected;
        assert LongStream.of(data).sum() == expected;
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls.** A threshold that is too small makes the task overhead larger than the work. Blocking inside a `ForkJoinTask` starves the pool. Parallel streams use the common pool, which the rest of the JVM shares. Use `long` for the sum: an `int` overflows for this input.

**Follow-up.** Why `(from + to) >>> 1` and not `(from + to) / 2`? The sum can overflow `int`, and the unsigned shift is safe. How would you measure the real speed-up? With JMH, and by checking how many cores the container has.

**Read more:** [Fork/Join (Java Tutorials)](https://docs.oracle.com/javase/tutorial/essential/concurrency/forkjoin.html)

---

<a id="jv8-19"></a>

#### JV8.19 · ★★★ · CompletableFuture fan-out and fan-in with a timeout and a fallback: call three services in parallel and still answer when one hangs

*Pattern: asynchronous composition · Medium · Target 20 min*

> **SHORT ANSWER**
>
> **Start all calls at once, give each its own timeout with a fallback value, and wait for all with `allOf`.** `completeOnTimeout(value, time, unit)` turns a hung call into a default answer, and `exceptionally` turns an error into one.
>
> The total time is the slowest timeout, not the sum of the calls.

**DETAILED ANSWER**

**Problem.** Call services a, b and c in parallel. Service b never answers. The combined result must be `[a:ok, b:fallback, c:ok]` after about 50 ms. A service that throws must give a default value.

**Example.** Results in the order of the calls, with `b:fallback` in place of the hung service.

**Approach.** Each call is a `CompletableFuture`. Wrap it with `completeOnTimeout` (the fallback after the timeout). `CompletableFuture.allOf(...)` completes when every future is done, then `join()` each one to collect the values in order. Pass your own executor so the work does not run in the common pool.

**Cost.** Time is the maximum over the calls; memory is O(number of calls).

```java
import java.util.List;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.TimeUnit;
import java.util.stream.Collectors;

public class Main {
    static CompletableFuture<String> fast(String name, ExecutorService ex) {
        return CompletableFuture.supplyAsync(() -> name + ":ok", ex);
    }

    public static void main(String[] args) throws Exception {
        ExecutorService ex = Executors.newFixedThreadPool(4);
        try {
            CompletableFuture<String> neverAnswers = new CompletableFuture<>();     // a hung dependency
            List<CompletableFuture<String>> calls = List.of(
                    fast("a", ex).completeOnTimeout("a:fallback", 2, TimeUnit.SECONDS),
                    neverAnswers.completeOnTimeout("b:fallback", 50, TimeUnit.MILLISECONDS),
                    fast("c", ex).completeOnTimeout("c:fallback", 2, TimeUnit.SECONDS));
            CompletableFuture.allOf(calls.toArray(new CompletableFuture<?>[0])).get(5, TimeUnit.SECONDS);
            List<String> results = calls.stream().map(CompletableFuture::join).collect(Collectors.toList());
            assert results.equals(List.of("a:ok", "b:fallback", "c:ok")) : results;

            CompletableFuture<String> failing = CompletableFuture.supplyAsync(() -> {
                throw new IllegalStateException("down");
            }, ex);
            assert failing.exceptionally(t -> "default").get(5, TimeUnit.SECONDS).equals("default");
        } finally {
            ex.shutdownNow();
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls.** A timeout does not cancel the work behind it: the hung call still holds a thread. Without `exceptionally`, one failed call makes `allOf` fail and you lose the other results. Never call `join()` inside a pool task that the same pool must run. Timeouts belong on the call itself (HTTP client timeouts), not only on the future.

**Follow-up.** How do you return as soon as the first answer arrives? `anyOf`, or `applyToEither`. How would you limit the number of calls in flight? A `Semaphore`, or a bounded executor.

**Read more:** [CompletableFuture Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/CompletableFuture.html)

---

<a id="jv8-20"></a>

#### JV8.20 · ★★★ · Retry with exponential backoff and jitter as a reusable wrapper: retry a flaky call, wait longer each time, and test it without sleeping

*Pattern: resilience · Medium · Target 25 min*

> **SHORT ANSWER**
>
> **Wait `random(0, min(cap, base * 2^attempt))` between attempts ("full jitter"), give up after a maximum number of attempts, and rethrow the last error.** Backoff avoids hammering a struggling service, and jitter stops many clients from retrying at the same moment.
>
> Inject the sleeper and the random source, so the test runs instantly and deterministically.

**DETAILED ANSWER**

**Problem.** Write `retry(task, maxAttempts, base, cap, random, sleeper)`. It calls the task, returns its result if it works, and otherwise sleeps and tries again. After the last failure it throws the last exception.

**Example.** With base 100 ms and cap 250 ms, the delays before attempts 2, 3 and 4 are random values below 100, 200 and 250 ms.

**Approach.** Loop over the attempts. On an exception remember it; if attempts are left, compute the ceiling `min(cap, base << (attempt - 1))` and sleep a random time below it. The `Sleeper` interface is the seam: production passes `Thread::sleep`, the test passes a lambda that records the delay.

**Cost.** O(maxAttempts) calls; the waiting time is bounded by the sum of the ceilings.

```java
import java.time.Duration;
import java.util.ArrayList;
import java.util.List;
import java.util.Random;
import java.util.concurrent.Callable;

public class Main {
    interface Sleeper {
        void sleep(Duration d) throws InterruptedException;
    }

    static <T> T retry(Callable<T> task, int maxAttempts, Duration base, Duration cap,
                       Random random, Sleeper sleeper) throws Exception {
        Exception last = null;
        for (int attempt = 1; attempt <= maxAttempts; attempt++) {
            try {
                return task.call();
            } catch (Exception e) {
                last = e;
                if (attempt == maxAttempts) {
                    break;
                }
                long ceiling = Math.min(cap.toMillis(), base.toMillis() << (attempt - 1));   // exponential, capped
                sleeper.sleep(Duration.ofMillis((long) (random.nextDouble() * ceiling)));    // full jitter
            }
        }
        throw last;
    }

    public static void main(String[] args) throws Exception {
        List<Duration> slept = new ArrayList<>();
        int[] calls = {0};
        Callable<String> flaky = () -> {
            if (++calls[0] < 4) {
                throw new IllegalStateException("try " + calls[0]);
            }
            return "done";
        };
        String result = retry(flaky, 5, Duration.ofMillis(100), Duration.ofMillis(250), new Random(42), slept::add);
        assert result.equals("done") && calls[0] == 4 && slept.size() == 3;
        assert slept.get(0).toMillis() < 100 && slept.get(1).toMillis() < 200 && slept.get(2).toMillis() < 250;

        calls[0] = 0;
        try {
            retry(() -> {
                calls[0]++;
                throw new java.io.IOException("always");
            }, 3, Duration.ofMillis(10), Duration.ofMillis(50), new Random(1), d -> { });
            throw new AssertionError("expected the last exception");
        } catch (java.io.IOException expected) {
            assert calls[0] == 3;
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls.** Retry only errors that can succeed later (timeouts, 503, connection reset), never validation errors (400), and only for idempotent operations, or add an idempotency key. Without a cap, `base << attempt` overflows. Retries multiply load: a limit of three attempts at three layers is 27 calls. A circuit breaker stops retrying when the dependency is clearly down. Respect `InterruptedException`.

**Follow-up.** What are the other jitter styles? "Equal jitter" (half fixed, half random) and "decorrelated jitter". How does a retry budget differ from a retry count? A budget limits retries as a share of all traffic.

**Read more:** [Exponential Backoff and Jitter (AWS Architecture Blog)](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/)

---

<a id="jv8-21"></a>

#### JV8.21 · ★★ · Money transfer without deadlock: move money between two accounts from two threads in opposite directions using a global lock order

*Pattern: lock ordering · Medium · Target 20 min*

> **SHORT ANSWER**
>
> **Always lock the two accounts in the same order, for example the lower id first.** Then no cycle of waiting threads can form, whatever the direction of the transfer. Check the invariant afterwards: the total amount of money has not changed.
>
> A test that runs both directions many times and has a timeout on `get` would hang or fail if the order were wrong.

**DETAILED ANSWER**

**Problem.** `transfer(from, to, amount)` must be atomic for both accounts. Thread 1 moves money from A to B 20,000 times while thread 2 moves from B to A 20,000 times. The program must not deadlock and the total must stay 20,000.

**Example.** Two accounts with 10,000 each; the total is 20,000 at the end.

**Approach.** Decide the order from a stable key (the id), not from the argument order. Lock the first account, then the second, then change both balances, and unlock in reverse order in `finally` blocks. Reading the balances after the futures complete is safe because `Future.get` gives a happens-before edge.

**Cost.** O(1) per transfer; the two locks are held for a very short time.

```java
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.locks.ReentrantLock;

public class Main {
    static final class Account {
        final int id;
        long balance;
        final ReentrantLock lock = new ReentrantLock();

        Account(int id, long balance) {
            this.id = id;
            this.balance = balance;
        }
    }

    static void transfer(Account from, Account to, long amount) {
        Account first = from.id < to.id ? from : to;                // one global order: lower id first
        Account second = first == from ? to : from;
        first.lock.lock();
        try {
            second.lock.lock();
            try {
                if (from.balance >= amount) {
                    from.balance -= amount;
                    to.balance += amount;
                }
            } finally {
                second.lock.unlock();
            }
        } finally {
            first.lock.unlock();
        }
    }

    public static void main(String[] args) throws Exception {
        Account a = new Account(1, 10_000);
        Account b = new Account(2, 10_000);
        ExecutorService ex = Executors.newFixedThreadPool(2);
        try {
            Future<?> f1 = ex.submit(() -> {
                for (int i = 0; i < 20_000; i++) {
                    transfer(a, b, 1);
                }
            });
            Future<?> f2 = ex.submit(() -> {
                for (int i = 0; i < 20_000; i++) {
                    transfer(b, a, 1);
                }
            });
            f1.get(30, TimeUnit.SECONDS);                            // a deadlock would time out here
            f2.get(30, TimeUnit.SECONDS);
        } finally {
            ex.shutdownNow();
        }
        assert a.balance + b.balance == 20_000L;                     // money is conserved
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls.** Locking in argument order (`from` then `to`) is the classic bug. If two accounts can have the same id, add a tie-breaker. A transfer to the same account would lock the same lock twice, which is fine for a reentrant lock. Do not call outside code while holding the locks.

**Follow-up.** How would you do it with `tryLock(timeout)` instead of an order? Try both, back off and retry. How does a database handle the same problem? It detects the cycle and aborts one transaction.

**See also:** [JV8.16](#jv8-16)

**Read more:** [Deadlock (Java Tutorials)](https://docs.oracle.com/javase/tutorial/essential/concurrency/deadlock.html)

---

<a id="jv8-22"></a>

#### JV8.22 · ★★ · Ten thousand blocking tasks on virtual threads and on a fixed pool: run the same work both ways and check the results

*Pattern: virtual threads · Easy · Target 15 min*

> **SHORT ANSWER**
>
> **For blocking work, give every task its own virtual thread** with `Executors.newVirtualThreadPerTaskExecutor()`. A fixed pool of 200 platform threads handles at most 200 waiting tasks at a time. Virtual threads wait cheaply, so ten thousand of them is fine.
>
> Assert on the results, never on timing.

**DETAILED ANSWER**

**Problem.** Submit 10,000 tasks that each sleep for 1 ms (a stand-in for a blocking call) and return `n % 7`. Add up the results with a pool of 200 threads and with virtual threads. Both sums must be equal to the expected value.

**Example.** The expected sum is computed with a plain loop, so the check does not depend on any executor.

**Approach.** Write one function `runAll(ExecutorService, int)` and call it with both executors. `ExecutorService` is `AutoCloseable` since Java 19, so `try-with-resources` waits for the tasks and shuts the executor down. Collect the futures first and read them afterwards, so that the tasks overlap.

**Cost.** O(n) tasks. The wall time is about n × 1 ms ÷ 200 for the pool and close to the longest single task for virtual threads (not asserted).

```java
import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;
import java.util.concurrent.TimeUnit;

public class Main {
    static long runAll(ExecutorService ex, int tasks) throws Exception {
        List<Future<Integer>> futures = new ArrayList<>();
        for (int i = 0; i < tasks; i++) {
            int n = i;
            futures.add(ex.submit(() -> {
                Thread.sleep(1);                                    // blocking work
                return n % 7;
            }));
        }
        long sum = 0;
        for (Future<Integer> f : futures) {
            sum += f.get(60, TimeUnit.SECONDS);
        }
        return sum;
    }

    public static void main(String[] args) throws Exception {
        int tasks = 10_000;
        long expected = 0;
        for (int i = 0; i < tasks; i++) {
            expected += i % 7;
        }
        try (ExecutorService platform = Executors.newFixedThreadPool(200)) {
            assert runAll(platform, tasks) == expected;
        }
        try (ExecutorService virtual = Executors.newVirtualThreadPerTaskExecutor()) {
            assert runAll(virtual, tasks) == expected;
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls.** Virtual threads do not make CPU-bound work faster. Do not pool them. They can overload a downstream system, so limit the concurrency with a `Semaphore`. Code that holds a native frame while it blocks can still pin the carrier thread.

**Follow-up.** How do you limit the in-flight calls to 100 with virtual threads? Acquire a `Semaphore` before the call and release it in `finally`. How do you see virtual threads in a thread dump? With `jcmd <pid> Thread.dump_to_file`.

**Read more:** [JEP 444: Virtual Threads](https://openjdk.org/jeps/444)

---

<a id="jv8-23"></a>

#### JV8.23 · ★★★ · A memoizer with `ConcurrentHashMap` that computes each value once: cache an expensive function safely under many threads

*Pattern: concurrent cache · Medium · Target 25 min*

> **SHORT ANSWER**
>
> **Store a `FutureTask` in the map with `putIfAbsent`, and let only the thread that won the race run it, outside the map.** Every other thread waits on the same future. The function runs once per key, and no user code runs under the map's internal lock.
>
> Calling an expensive or recursive function inside `computeIfAbsent` holds up other writers and can fail with "Recursive update".

**DETAILED ANSWER**

**Problem.** `Memoizer<K, V>` wraps a function. Sixteen concurrent calls for four different keys must run the function exactly four times, and every caller gets the right value.

**Example.** `squares.get(3)` called by four threads at once computes 9 once.

**Approach.** Create a `FutureTask` for the key, try `putIfAbsent`. If it returns `null`, you won the race: run the task. Either way call `get()` on the task that is in the map. This is the pattern from *Java Concurrency in Practice*. Remove the entry if the computation fails, or the failure is cached forever.

**Cost.** One map operation per call plus one computation per key.

```java
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;
import java.util.concurrent.FutureTask;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.function.Function;

public class Main {
    static final class Memoizer<K, V> {
        private final ConcurrentHashMap<K, FutureTask<V>> cache = new ConcurrentHashMap<>();
        private final Function<K, V> compute;

        Memoizer(Function<K, V> compute) {
            this.compute = compute;
        }

        V get(K key) throws Exception {
            FutureTask<V> task = new FutureTask<>(() -> compute.apply(key));
            FutureTask<V> existing = cache.putIfAbsent(key, task);  // cheap: no user code under the bin lock
            if (existing == null) {
                existing = task;
                task.run();                                         // only the winner computes, outside the map
            }
            return existing.get();
        }
    }

    public static void main(String[] args) throws Exception {
        AtomicInteger calls = new AtomicInteger();
        Memoizer<Integer, Integer> squares = new Memoizer<>(k -> {
            calls.incrementAndGet();
            return k * k;
        });
        ExecutorService ex = Executors.newFixedThreadPool(8);
        try {
            CountDownLatch go = new CountDownLatch(1);
            Future<?>[] fs = new Future<?>[16];
            for (int i = 0; i < 16; i++) {
                int key = i % 4;
                fs[i] = ex.submit(() -> {
                    go.await();
                    return squares.get(key);
                });
            }
            go.countDown();
            int total = 0;
            for (Future<?> f : fs) {
                total += (Integer) f.get(10, TimeUnit.SECONDS);
            }
            assert total == 4 * (0 + 1 + 4 + 9);
            assert calls.get() == 4;                                // each key was computed exactly once
        } finally {
            ex.shutdownNow();
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls.** If the function throws, the failed `FutureTask` stays in the cache and every later call fails: remove it (`cache.remove(key, task)`) before you rethrow. An unbounded cache is a memory leak: use a size limit or a library such as Caffeine for real work. `computeIfAbsent` is fine when the function is quick and does not touch the map.

**Follow-up.** What is wrong with a recursive Fibonacci memoizer written with `computeIfAbsent`? The function updates the same map while the map is computing, which can throw `IllegalStateException` or loop. How would you add expiry? Store a timestamp and recompute when it is old, or use a cache library.

**Read more:** [ConcurrentHashMap Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ConcurrentHashMap.html)

---

<a id="jv8-24"></a>

#### JV8.24 · ★★ · A thread-safe event bus with listener failure isolation: publish events to listeners and let one broken listener not stop the others

*Pattern: observer pattern · Medium · Target 20 min*

> **SHORT ANSWER**
>
> **Keep the listeners of each topic in a `CopyOnWriteArrayList` inside a `ConcurrentHashMap`, and call each listener in its own `try/catch`.** Iterating a copy-on-write list never throws `ConcurrentModificationException`, even if another thread subscribes meanwhile. Catching per listener means one bug does not silence the rest.
>
> Return or log the failures, do not swallow them.

**DETAILED ANSWER**

**Problem.** `subscribe(topic, listener)` and `publish(topic, event)`. A listener that throws must not stop the later listeners. Subscribing from several threads must not lose subscriptions.

**Example.** Three listeners on `orders`, the second one throws. After `publish("orders", "o-1")` the first and third have seen the event and one failure is reported.

**Approach.** `computeIfAbsent(topic, t -> new CopyOnWriteArrayList<>())` creates the list once. Publishing iterates a snapshot of the list. Writes are rare and reads are frequent, which is exactly the case where copy-on-write wins. Run the listeners on the publisher's thread for simplicity, or hand them to an executor for isolation from slow listeners.

**Cost.** Subscribe is O(n) (it copies the array). Publish is O(listeners).

```java
import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.CopyOnWriteArrayList;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;
import java.util.concurrent.TimeUnit;
import java.util.function.Consumer;

public class Main {
    static final class EventBus {
        final ConcurrentHashMap<String, CopyOnWriteArrayList<Consumer<String>>> listeners = new ConcurrentHashMap<>();

        void subscribe(String topic, Consumer<String> listener) {
            listeners.computeIfAbsent(topic, t -> new CopyOnWriteArrayList<>()).add(listener);
        }

        List<Throwable> publish(String topic, String event) {
            List<Throwable> failures = new ArrayList<>();
            CopyOnWriteArrayList<Consumer<String>> list = listeners.get(topic);
            if (list == null) {
                return failures;
            }
            for (Consumer<String> listener : list) {                // iterates a snapshot
                try {
                    listener.accept(event);
                } catch (RuntimeException e) {
                    failures.add(e);                                // isolate the failure, keep going
                }
            }
            return failures;
        }
    }

    public static void main(String[] args) throws Exception {
        EventBus bus = new EventBus();
        List<String> seen = new CopyOnWriteArrayList<>();
        bus.subscribe("orders", e -> seen.add("A:" + e));
        bus.subscribe("orders", e -> {
            throw new IllegalStateException("listener bug");
        });
        bus.subscribe("orders", e -> seen.add("C:" + e));
        List<Throwable> failures = bus.publish("orders", "o-1");
        assert seen.equals(List.of("A:o-1", "C:o-1")) && failures.size() == 1;
        assert bus.publish("unknown", "x").isEmpty();

        ExecutorService ex = Executors.newFixedThreadPool(4);
        try {
            CountDownLatch go = new CountDownLatch(1);
            Future<?>[] fs = new Future<?>[4];
            for (int t = 0; t < 4; t++) {
                fs[t] = ex.submit(() -> {
                    go.await();
                    for (int i = 0; i < 100; i++) {
                        bus.subscribe("load", e -> { });
                    }
                    return null;
                });
            }
            go.countDown();
            for (Future<?> f : fs) {
                f.get(10, TimeUnit.SECONDS);
            }
        } finally {
            ex.shutdownNow();
        }
        assert bus.listeners.get("load").size() == 400;              // no lost subscriptions
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls.** Catching `Exception` per listener hides programming errors unless you log them. A slow listener delays all later ones: use an executor if that matters. Listeners that unsubscribe themselves are safe with copy-on-write. Strong references to listeners are a memory leak when owners forget to unsubscribe.

**Follow-up.** How would you guarantee the order of events per topic across threads? Use a single-thread executor per topic. How is this different from `Flow` or a message broker? There is no persistence, no back-pressure and no delivery guarantee across processes.

**Read more:** [CopyOnWriteArrayList Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/CopyOnWriteArrayList.html)

---

<a id="jv8-25"></a>

#### JV8.25 · ★ · A simple object pool with `Semaphore`: lend at most N reusable objects to many threads

*Pattern: resource pool · Medium · Target 20 min*

> **SHORT ANSWER**
>
> **A `Semaphore` with N permits counts the free objects, and a `ConcurrentLinkedQueue` holds the idle ones.** `borrow()` acquires a permit (it blocks when all objects are lent), then takes an idle object or creates one. `giveBack()` puts the object into the queue before it releases the permit.
>
> The order in `giveBack` matters: queue first, permit second.

**DETAILED ANSWER**

**Problem.** Build `Pool<T>(size, factory)`. Fifty tasks on ten threads borrow a `StringBuilder`, use it and return it. No more than three may be lent at once and no more than three objects may ever be created.

**Example.** With a size of 3, the highest number of objects in use at the same time is at most 3, and the factory was called at most 3 times.

**Approach.** Because the permit is released after the object is back in the queue, a thread that gets the next permit always finds an idle object, or may create one only when fewer than N objects exist. Use `try/finally` around the use of the object. The semaphore is fair here, so waiting threads are served in order.

**Cost.** O(1) per borrow and return.

```java
import java.util.concurrent.ConcurrentLinkedQueue;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Semaphore;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.function.Supplier;

public class Main {
    static final class Pool<T> {
        private final Semaphore permits;
        private final ConcurrentLinkedQueue<T> idle = new ConcurrentLinkedQueue<>();
        private final Supplier<T> factory;

        Pool(int size, Supplier<T> factory) {
            this.permits = new Semaphore(size, true);
            this.factory = factory;
        }

        T borrow() throws InterruptedException {
            permits.acquire();                                       // blocks while all objects are lent
            T item = idle.poll();
            return item != null ? item : factory.get();
        }

        void giveBack(T item) {
            idle.add(item);                                          // first back into the queue ...
            permits.release();                                       // ... then let the next borrower in
        }
    }

    public static void main(String[] args) throws Exception {
        AtomicInteger created = new AtomicInteger();
        AtomicInteger inUse = new AtomicInteger();
        AtomicInteger peak = new AtomicInteger();
        Pool<StringBuilder> pool = new Pool<>(3, () -> {
            created.incrementAndGet();
            return new StringBuilder();
        });
        ExecutorService ex = Executors.newFixedThreadPool(10);
        try {
            CountDownLatch done = new CountDownLatch(50);
            for (int i = 0; i < 50; i++) {
                ex.execute(() -> {
                    try {
                        StringBuilder sb = pool.borrow();
                        try {
                            peak.accumulateAndGet(inUse.incrementAndGet(), Math::max);
                            sb.setLength(0);
                            sb.append("x");
                            Thread.sleep(1);
                            inUse.decrementAndGet();
                        } finally {
                            pool.giveBack(sb);
                        }
                    } catch (InterruptedException e) {
                        Thread.currentThread().interrupt();
                    } finally {
                        done.countDown();
                    }
                });
            }
            assert done.await(20, TimeUnit.SECONDS);
        } finally {
            ex.shutdownNow();
        }
        assert peak.get() <= 3 && created.get() <= 3;
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls.** Returning an object twice, or one that never came from the pool, breaks the count: real pools track ownership. A borrowed object must be reset before reuse. Pooling cheap objects is usually slower than allocating them. Pools for scarce resources (connections) also need validation, timeouts on `borrow`, and eviction of broken objects: use HikariCP rather than your own.

**Follow-up.** How do you add `borrow(timeout)`? Use `tryAcquire(timeout, unit)`. What does a connection pool do in addition? It validates and replaces dead connections and exposes metrics.

**See also:** [JV8.16](#jv8-16)

**Read more:** [Semaphore Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/Semaphore.html)

---

<a id="jv8-26"></a>

#### JV8.26 · ★★ · A delayed-task scheduler with `DelayQueue`: run tasks in the order of their due time, not of insertion

*Pattern: delayed queue · Medium · Target 20 min*

> **SHORT ANSWER**
>
> **Make the task implement `Delayed` and put it into a `DelayQueue`.** `take()` blocks until the head's delay has expired and then returns it, so a worker thread simply loops on `take()`. `compareTo` orders the queue by due time, so the earliest task is always at the head.
>
> `poll()` returns `null` while nothing is due, and `peek()` shows the head even if it is not due.

**DETAILED ANSWER**

**Problem.** Add three jobs with delays of 150, 30 and 90 ms in that order. A worker must run them in the order fast, middle, slow, and each must run only after its delay.

**Example.** The order of execution is `["fast", "middle", "slow"]`, not the insertion order.

**Approach.** Store the absolute due time in nanoseconds (`System.nanoTime() + delay`), which is immune to wall-clock changes. `getDelay` returns the time that is left, converted to the requested unit. `compareTo` compares due times. The test asserts the order and never the exact timing.

**Cost.** O(log n) to add and to take; the queue is a heap.

```java
import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.DelayQueue;
import java.util.concurrent.Delayed;
import java.util.concurrent.TimeUnit;

public class Main {
    static final class Job implements Delayed {
        final String name;
        final long dueNanos;

        Job(String name, long delayMs) {
            this.name = name;
            this.dueNanos = System.nanoTime() + TimeUnit.MILLISECONDS.toNanos(delayMs);
        }

        @Override
        public long getDelay(TimeUnit unit) {
            return unit.convert(dueNanos - System.nanoTime(), TimeUnit.NANOSECONDS);
        }

        @Override
        public int compareTo(Delayed other) {
            return Long.compare(dueNanos, ((Job) other).dueNanos);
        }
    }

    public static void main(String[] args) throws Exception {
        DelayQueue<Job> queue = new DelayQueue<>();
        queue.add(new Job("slow", 150));
        queue.add(new Job("fast", 30));
        queue.add(new Job("middle", 90));
        assert queue.peek().name.equals("fast");                     // the head is the earliest due time

        List<String> order = new ArrayList<>();
        Thread worker = new Thread(() -> {
            try {
                for (int i = 0; i < 3; i++) {
                    order.add(queue.take().name);                    // waits until the head is due
                }
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
            }
        });
        worker.start();
        worker.join(5_000);
        assert !worker.isAlive();
        assert order.equals(List.of("fast", "middle", "slow"));      // by due time, not by insertion order
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls.** Use `System.nanoTime()` for due times, not `currentTimeMillis`, which can jump. `compareTo` must be consistent with `getDelay`. A worker that dies on an exception stops the scheduler, so catch exceptions around each task. For real scheduling use `ScheduledExecutorService`, which has threads, cancellation and fixed-rate schedules.

**Follow-up.** How do you cancel a job? `queue.remove(job)`. What is the difference between `scheduleAtFixedRate` and `scheduleWithFixedDelay`? The first keeps a constant start-to-start period, the second waits between the end of one run and the start of the next.

**Read more:** [DelayQueue Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/DelayQueue.html)

---

<a id="jv8-27"></a>

#### JV8.27 · ★★ · Read a large file lazily with `Files.lines` and try-with-resources: count the error lines of a 100,000-line log without loading it

*Pattern: lazy file processing · Easy · Target 15 min*

> **SHORT ANSWER**
>
> **`Files.lines(path)` returns a lazy `Stream<String>` that reads one line at a time, so memory use stays flat.** The stream holds an open file, so you must close it: put it in a try-with-resources block.
>
> `Files.readAllLines` loads every line into memory and suits only small files.

**DETAILED ANSWER**

**Problem.** Write a log file with 100,000 lines, where every hundredth line starts with `ERROR`. Count the error lines with a stream. Read the first two lines as well.

**Example.** The count is 1,000, and the first two lines are `ERROR line 0` and `INFO line 1`.

**Approach.** Create the file with `Files.createTempFile` and write the lines from a stream. Read it with `try (Stream<String> lines = Files.lines(file))`. `filter(...).count()` is a terminal operation that pulls the lines through. Delete the temporary file in `finally`.

**Cost.** O(n) time, O(1) memory for the count.

```java
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.stream.Collectors;
import java.util.stream.IntStream;
import java.util.stream.Stream;

public class Main {
    public static void main(String[] args) throws IOException {
        Path file = Files.createTempFile("kata", ".log");
        try {
            try (Stream<String> generated = IntStream.range(0, 100_000)
                    .mapToObj(i -> (i % 100 == 0 ? "ERROR " : "INFO ") + "line " + i)) {
                Files.write(file, (Iterable<String>) generated::iterator);
            }
            long errors;
            try (Stream<String> lines = Files.lines(file)) {          // lazy, and it must be closed
                errors = lines.filter(l -> l.startsWith("ERROR")).count();
            }
            assert errors == 1_000;
            try (Stream<String> lines = Files.lines(file)) {
                assert lines.limit(2).collect(Collectors.toList()).equals(List.of("ERROR line 0", "INFO line 1"));
            }
        } finally {
            Files.deleteIfExists(file);
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls.** A stream that is not closed leaks a file handle. `Files.lines` throws `UncheckedIOException` from inside the stream if reading fails midway. The default charset for `Files.lines` is UTF-8, and malformed input throws `MalformedInputException`. For very large files with custom parsing use a `BufferedReader` loop, or a memory-mapped file.

**Follow-up.** How do you process the file in parallel? `lines.parallel()` works for the splitting that the file spliterator supports, but the gain is small for I/O-bound reading. How do you follow a growing log (`tail -f`)? Poll with a `WatchService` or keep reading with a `BufferedReader` and sleep.

**Read more:** [Files Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

---

<a id="jv8-28"></a>

#### JV8.28 · ★ · Text wrap and justify with `StringBuilder`: break text into lines of a given width and spread the spaces

*Pattern: string building · Medium · Target 25 min*

> **SHORT ANSWER**
>
> **Fill each line greedily: add the next word while it still fits, otherwise start a new line.** To justify a line, divide the missing spaces evenly over the gaps and give the leftover spaces to the first gaps.
>
> Build the lines with `StringBuilder`, not with repeated string concatenation.

**DETAILED ANSWER**

**Problem.** `wrap(text, width)` returns lines of at most `width` characters, splitting only at spaces. `justify(line, width)` pads the line to exactly `width` by widening the gaps. A line with one word is left alone.

**Example.** `wrap("the quick brown fox jumps over the lazy dog", 15)` gives `["the quick brown", "fox jumps over", "the lazy dog"]`. `justify("fox jumps over", 15)` is `"fox  jumps over"`.

**Approach.** Split on `\s+`. For each word, if the line is not empty and adding a space and the word would exceed the width, finish the line. A word longer than the width cannot be placed: reject it with an exception (or split it, if the requirement says so). In `justify`, with `g` gaps and `s` spaces to place, every gap gets `s / g`, and the first `s % g` gaps get one extra.

**Cost.** O(length of the text).

```java
import java.util.ArrayList;
import java.util.List;

public class Main {
    static List<String> wrap(String text, int width) {
        List<String> lines = new ArrayList<>();
        StringBuilder line = new StringBuilder();
        for (String word : text.trim().split("\\s+")) {
            if (word.length() > width) {
                throw new IllegalArgumentException("word longer than the width: " + word);
            }
            if (line.length() > 0 && line.length() + 1 + word.length() > width) {
                lines.add(line.toString());
                line.setLength(0);
            }
            if (line.length() > 0) {
                line.append(' ');
            }
            line.append(word);
        }
        if (line.length() > 0) {
            lines.add(line.toString());
        }
        return lines;
    }

    static String justify(String line, int width) {
        String[] words = line.split(" ");
        if (words.length == 1) {
            return line;
        }
        int letters = 0;
        for (String w : words) {
            letters += w.length();
        }
        int gaps = words.length - 1;
        int spaces = width - letters;
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < words.length; i++) {
            sb.append(words[i]);
            if (i < gaps) {
                sb.append(" ".repeat(spaces / gaps + (i < spaces % gaps ? 1 : 0)));
            }
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        List<String> lines = wrap("the quick brown fox jumps over the lazy dog", 15);
        assert lines.equals(List.of("the quick brown", "fox jumps over", "the lazy dog"));
        assert lines.stream().allMatch(l -> l.length() <= 15);
        assert justify("fox jumps over", 15).equals("fox  jumps over");
        assert justify("the quick brown", 17).equals("the  quick  brown");
        assert justify("single", 10).equals("single");
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls.** The last line of a paragraph is normally not justified. Tabs, several spaces and non-breaking spaces need a clear rule. Counting `length()` is wrong for characters outside the Basic Multilingual Plane and for wide characters: the width in code points or in display columns is a different question.

**Follow-up.** How would you do "optimal" wrapping that minimises the raggedness (the Knuth-Plass idea)? With dynamic programming over the break points. How would you handle hyphenation? With a dictionary or a library.

**Read more:** [StringBuilder Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/StringBuilder.html)

---

<a id="jv8-29"></a>

#### JV8.29 · ★ · Base64 and hex encoding with a round trip: encode bytes as text, decode them back, and know the URL-safe variant

*Pattern: encoding · Easy · Target 10 min*

> **SHORT ANSWER**
>
> **Use `Base64.getEncoder()` for the standard alphabet and `Base64.getUrlEncoder()` for URLs and file names**, which use `-` and `_` instead of `+` and `/`. `HexFormat.of()` (Java 17) converts bytes to hex and back. Always convert text to bytes with an explicit charset.
>
> Base64 and hex are encodings, not encryption.

**DETAILED ANSWER**

**Problem.** Encode `"hello"` to Base64 and decode it back. Show a byte sequence where the standard and URL-safe alphabets differ. Turn `"hi"` into hex and back. An invalid Base64 string must throw.

**Example.** `"hello"` becomes `aGVsbG8=`. The bytes `fb ff fe` become `+//+` in the standard alphabet and `-__-` in the URL-safe one. `"hi"` becomes `6869`.

**Approach.** Base64 maps three bytes to four characters, padding with `=` when the length is not a multiple of three. `withoutPadding()` drops the `=`. The decoder throws `IllegalArgumentException` for characters outside the alphabet. `HexFormat` has `formatHex`, `parseHex` and options such as `withUpperCase()`.

**Cost.** O(n) time and space.

```java
import java.nio.charset.StandardCharsets;
import java.util.Arrays;
import java.util.Base64;
import java.util.HexFormat;

public class Main {
    public static void main(String[] args) {
        byte[] data = "hello".getBytes(StandardCharsets.UTF_8);
        String b64 = Base64.getEncoder().encodeToString(data);
        assert b64.equals("aGVsbG8=");
        assert Arrays.equals(Base64.getDecoder().decode(b64), data);

        byte[] binary = {(byte) 0xfb, (byte) 0xff, (byte) 0xfe};
        assert Base64.getEncoder().encodeToString(binary).equals("+//+");              // standard: + and /
        assert Base64.getUrlEncoder().encodeToString(binary).equals("-__-");           // URL-safe: - and _
        assert Base64.getUrlEncoder().withoutPadding().encodeToString(data).equals("aGVsbG8");

        HexFormat hex = HexFormat.of();
        assert hex.formatHex("hi".getBytes(StandardCharsets.UTF_8)).equals("6869");
        assert Arrays.equals(hex.parseHex("6869"), "hi".getBytes(StandardCharsets.UTF_8));
        assert HexFormat.of().withUpperCase().formatHex(new byte[] {(byte) 0xca, (byte) 0xfe}).equals("CAFE");

        try {
            Base64.getDecoder().decode("not base64!");
            throw new AssertionError("expected an exception");
        } catch (IllegalArgumentException expected) {
            // characters outside the alphabet are rejected
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls.** Using the platform default charset in `getBytes()` makes the result depend on the machine. Base64 grows the data by about a third. A JWT uses the URL-safe alphabet without padding. `Base64.getMimeEncoder()` adds line breaks every 76 characters. Do not log secrets "protected" by Base64: anyone can decode them.

**Follow-up.** How do you encode a large stream? `Base64.getEncoder().wrap(outputStream)`. How do you compare two hex strings safely when they are secrets? With a constant-time comparison such as `MessageDigest.isEqual` on the bytes.

**Read more:** [HexFormat Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/HexFormat.html)

---

<a id="jv8-30"></a>

#### JV8.30 · ★★ · A tiny dependency-injection container with reflection and an annotation: create objects through constructor injection, as singletons

*Pattern: reflection and recursion · Hard · Target 35 min*

> **SHORT ANSWER**
>
> **Look up the constructor marked `@Inject`, create each parameter recursively through the container, and cache the instances.** Reflection reads the parameter types with `getParameterTypes()` and creates the object with `newInstance`. An interface is mapped to an implementation with `bind`.
>
> Keep a stack of the types being created: if a type appears twice, report a circular dependency instead of overflowing the stack.

**DETAILED ANSWER**

**Problem.** `Container.get(Service.class)` must build a `Service` whose constructor needs a `Repo`. `Repo` is an interface bound to `SqlRepo`. Each type is created once. Classes `A` and `B` that need each other must fail with a clear message.

**Example.** `c.get(Service.class)` returns the same instance on every call, and `service.repo` is the same instance as `c.get(Repo.class)`.

**Approach.** Define a runtime annotation `@Inject` for constructors. In `get`, return the cached instance if there is one. Otherwise resolve the implementation class (`bindings.getOrDefault`), check the "being created" stack, pick the `@Inject` constructor (or the no-argument one), resolve its parameters with `get`, call `newInstance`, cache the result, and pop the stack in `finally`.

**Cost.** One reflective construction per type; a lookup per call afterwards.

```java
import java.lang.annotation.ElementType;
import java.lang.annotation.Retention;
import java.lang.annotation.RetentionPolicy;
import java.lang.annotation.Target;
import java.lang.reflect.Constructor;
import java.util.ArrayDeque;
import java.util.Arrays;
import java.util.Deque;
import java.util.HashMap;
import java.util.Map;

public class Main {
    @Retention(RetentionPolicy.RUNTIME)
    @Target(ElementType.CONSTRUCTOR)
    @interface Inject { }

    static final class Container {
        private final Map<Class<?>, Class<?>> bindings = new HashMap<>();
        private final Map<Class<?>, Object> singletons = new HashMap<>();
        private final Deque<Class<?>> creating = new ArrayDeque<>();

        <T> void bind(Class<T> type, Class<? extends T> impl) {
            bindings.put(type, impl);
        }

        @SuppressWarnings("unchecked")
        <T> T get(Class<T> type) {
            Object existing = singletons.get(type);
            if (existing != null) {
                return (T) existing;
            }
            Class<?> impl = bindings.getOrDefault(type, type);
            if (creating.contains(impl)) {
                throw new IllegalStateException("circular dependency: " + creating + " -> " + impl.getSimpleName());
            }
            creating.push(impl);
            try {
                Constructor<?> ctor = pickConstructor(impl);
                Object[] args = Arrays.stream(ctor.getParameterTypes()).map(this::get).toArray();
                ctor.setAccessible(true);
                Object created = ctor.newInstance(args);
                singletons.put(type, created);
                return (T) created;
            } catch (ReflectiveOperationException e) {
                throw new IllegalStateException("cannot create " + impl.getName(), e);
            } finally {
                creating.pop();
            }
        }

        private static Constructor<?> pickConstructor(Class<?> impl) {
            for (Constructor<?> c : impl.getDeclaredConstructors()) {
                if (c.isAnnotationPresent(Inject.class)) {
                    return c;
                }
            }
            try {
                return impl.getDeclaredConstructor();
            } catch (NoSuchMethodException e) {
                throw new IllegalStateException(impl.getName() + " needs a no-arg or an @Inject constructor");
            }
        }
    }

    interface Repo {
        String find();
    }

    static class SqlRepo implements Repo {
        public String find() {
            return "row";
        }
    }

    static class Service {
        final Repo repo;

        @Inject
        Service(Repo repo) {
            this.repo = repo;
        }
    }

    static class A {
        @Inject
        A(B b) { }
    }

    static class B {
        @Inject
        B(A a) { }
    }

    public static void main(String[] args) {
        Container c = new Container();
        c.bind(Repo.class, SqlRepo.class);
        Service s = c.get(Service.class);
        assert s.repo.find().equals("row");
        assert c.get(Service.class) == s;                            // singleton scope
        assert c.get(Repo.class) == s.repo;
        try {
            c.get(A.class);
            throw new AssertionError("expected a circular dependency error");
        } catch (IllegalStateException e) {
            assert e.getMessage().contains("circular");
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Pitfalls.** This container is not thread-safe and has no scopes except singleton. Field and setter injection need more reflection. `setAccessible(true)` fails across named modules unless the package is opened. Frameworks avoid runtime reflection cost and failures with annotation processing or generated code (compile-time DI). Constructor injection makes circular dependencies visible at start-up, which is a reason to prefer it.

**Follow-up.** How do Spring and Guice solve circularity? Spring can inject a half-built singleton through setters or fields (and warns against it); constructor cycles fail at start-up. How would you add prototype scope? Skip the cache for types marked as prototypes.

**Read more:** [Reflection (Java Tutorials)](https://docs.oracle.com/javase/tutorial/reflect/index.html) · [Annotations (Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/annotations/index.html)

<a id="jv8-practice"></a>

### Practice

**Exercise 1: the timed round (60 minutes).** Pick five katas you have not seen: two from collections or streams, one from `java.time` or `BigDecimal`, one concurrency kata and one design kata. Give each its target time on a clock, with no notes and no IDE hints. Compare with the book. Done when you can name, for each miss, the API you did not remember.

**Exercise 2: extend a kata (30 minutes).** Take the LRU cache and make it thread-safe in two ways (a lock around the `LinkedHashMap`, and a `ConcurrentHashMap` with a separate order structure). Explain the trade-off. Then take the retry wrapper and add a circuit breaker. Done when both have tests that run in milliseconds.

**Exercise 3: repeat and speed up (20 minutes a week).** Redo every kata that you needed more than the target time for, one week later, from a blank file. Done when you finish each one within its target.

<a id="jv8-reading"></a>

### Further reading

- [Java SE 25 API documentation](https://docs.oracle.com/en/java/javase/25/docs/api/index.html) - the reference for every class used in these katas
- [Java Tutorials: Collections](https://docs.oracle.com/javase/tutorial/collections/index.html) - the framework, with the streams chapter
- [Java Tutorials: Date Time](https://docs.oracle.com/javase/tutorial/datetime/index.html) - `java.time` explained by topic
- [Java Tutorials: Concurrency](https://docs.oracle.com/javase/tutorial/essential/concurrency/) - threads, locks, executors and the fork/join framework
- [java.util.concurrent package summary](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/package-summary.html) - the building blocks used in the concurrency katas
- [Java Language Updates](https://docs.oracle.com/en/java/javase/25/language/) - records, sealed classes and pattern matching, as used in kata 15

---

<a id="jvq"></a>

## JVQ · Self-check quiz

[↑ Contents](#contents)

**★★ Should have.** **How deep to prepare.** Take this cold at the end of the Java volume and again a week later. Each question is one fact you should be able to say in a sentence; target at least 16 correct out of 20, and re-read the linked full answer for every miss.

<a id="jvq-notes"></a>

### Notes

This quiz samples the whole Java volume: language basics, collections and streams, concurrency, the JVM, modern Java, and the library traps. Cover the short answer, say yours aloud, then compare. Score 1 for correct without notes. Anything below 16 means you should repeat the weakest topic before moving on.

Use it as a diagnostic too: the topic of each miss tells you which chapter to review first. The linked questions hold the full reasoning and the code.

**Cheat sheet**

- Equal objects must have equal hash codes; override both or neither.
- Java passes everything by value; for objects the value is the reference.
- `HashMap`: 16 buckets, load factor 0.75, treeifies at 8 per bucket.
- `volatile` gives visibility and ordering, not atomicity.
- A thread pool grows beyond the core size only when the queue is full.
- `thenCompose` flattens a future that returns a future; `thenApply` maps.
- Virtual threads: one per task, never pooled, limit with a `Semaphore`.
- A heap after GC that keeps growing means a leak.
- LTS releases: 8, 11, 17, 21, 25.
- `BigDecimal` from a `String`, compare with `compareTo`.

<a id="jvq-questions"></a>

### Questions

- [JVQ.1](#jvq-1) ★★★ What is the contract between equals and hashCode?
- [JVQ.2](#jvq-2) ★★ Why is String immutable, and what is the string pool?
- [JVQ.3](#jvq-3) ★★★ Is Java pass-by-value or pass-by-reference?
- [JVQ.4](#jvq-4) ★★ Why can Integer a == Integer b be true for 100 and false for 1000?
- [JVQ.5](#jvq-5) ★★ What is the difference between checked and unchecked exceptions?
- [JVQ.6](#jvq-6) ★★★ What are the default capacity and load factor of a HashMap, and when does it resize?
- [JVQ.7](#jvq-7) ★★★ What happens if a HashMap key is mutated after insertion?
- [JVQ.8](#jvq-8) ★★★ How do you remove items from a list while iterating?
- [JVQ.9](#jvq-9) ★★ Why is comparing with a - b in a comparator wrong?
- [JVQ.10](#jvq-10) ★★ What happens when Collectors.toMap meets a duplicate key?
- [JVQ.11](#jvq-11) ★★★ What does volatile guarantee, and what does it not?
- [JVQ.12](#jvq-12) ★★★ In which order does a ThreadPoolExecutor use its threads and queue?
- [JVQ.13](#jvq-13) ★★★ What is the difference between thenApply and thenCompose?
- [JVQ.14](#jvq-14) ★★★ How many virtual threads should you use, and how do you limit concurrency?
- [JVQ.15](#jvq-15) ★★★ What are the four conditions of a deadlock, and what is the usual fix?
- [JVQ.16](#jvq-16) ★★★ The heap after each full GC keeps growing. What does that mean and what do you do?
- [JVQ.17](#jvq-17) ★★ What is the difference between ClassNotFoundException and NoClassDefFoundError?
- [JVQ.18](#jvq-18) ★★★ Which Java releases are LTS, and what are the final versus preview features?
- [JVQ.19](#jvq-19) ★★★ How do you handle money in Java?
- [JVQ.20](#jvq-20) ★★ How does Maven choose a version when two dependencies need different ones, and how do you find out?

---

<a id="jvq-1"></a>

#### JVQ.1 · ★★★ · What is the contract between `equals` and `hashCode`?

> **SHORT ANSWER**
>
> **If two objects are equal, they must return the same `hashCode`.** The reverse is not required. Override both together, using the same fields, or hash-based collections will not find your objects.

**DETAILED ANSWER**

If you override `equals` but not `hashCode`, two equal objects usually land in different buckets, so `HashMap.get` and `HashSet.contains` return the wrong answer. `hashCode` must also stay the same while the object is in a collection.

---

<a id="jvq-2"></a>

#### JVQ.2 · ★★ · Why is `String` immutable, and what is the string pool?

> **SHORT ANSWER**
>
> **Because a `String` never changes, it can be shared safely, cached (hash code), used as a map key and passed between threads.** Literals are stored once in the string pool, so `"a" == "a"` is true, while `new String("a") == "a"` is false.

**DETAILED ANSWER**

Immutability also makes strings safe for security-sensitive values such as class names and file paths, because nobody can change them after a check. Use `equals` to compare content and `StringBuilder` to build text in a loop.

---

<a id="jvq-3"></a>

#### JVQ.3 · ★★★ · Is Java pass-by-value or pass-by-reference?

> **SHORT ANSWER**
>
> **Always pass-by-value.** For an object, the value that is copied is the reference. A method can change the object it points to, but it cannot make the caller's variable point somewhere else.

**DETAILED ANSWER**

A swap method for two `Integer` variables does not work, which proves it. Changing a field of a passed object is visible to the caller, because both references point to the same object. Reassigning the parameter inside the method is not.

---

<a id="jvq-4"></a>

#### JVQ.4 · ★★ · Why can `Integer a == Integer b` be true for 100 and false for 1000?

> **SHORT ANSWER**
>
> **`Integer.valueOf` caches the values -128 to 127, so boxing them gives the same object, and `==` compares references.** Outside that range each boxing creates a new object. Compare boxed numbers with `equals`.

**DETAILED ANSWER**

Unboxing a `null` `Integer` throws a `NullPointerException`, a second trap of autoboxing. Prefer primitives for arithmetic and loops. Autoboxing hides this trap: the same code works in a small test and fails with real values, so never compare boxed numbers with `==`.

---

<a id="jvq-5"></a>

#### JVQ.5 · ★★ · What is the difference between checked and unchecked exceptions?

> **SHORT ANSWER**
>
> **Checked exceptions (subclasses of `Exception`, not `RuntimeException`) must be caught or declared; unchecked ones (`RuntimeException` and `Error`) need not be.** Use checked for recoverable conditions the caller can handle, unchecked for programming errors and for failures the caller cannot fix.

**DETAILED ANSWER**

Many modern libraries (Spring) wrap checked exceptions into unchecked ones, so business code stays free of `throws` clauses. Never swallow an exception with an empty `catch`.

---

<a id="jvq-6"></a>

#### JVQ.6 · ★★★ · What are the default capacity and load factor of a `HashMap`, and when does it resize?

> **SHORT ANSWER**
>
> **16 buckets and load factor 0.75.** When the number of entries passes capacity times load factor (12 at first), the table doubles and the entries are redistributed. Presize with `HashMap.newHashMap(n)` when you know the size.

**DETAILED ANSWER**

A bucket with 8 or more entries turns into a tree if the table has at least 64 buckets. Resizing is expensive because every entry is rehashed, so a map that grows during request handling can cause a latency spike at the moment of the resize.

**See also:** [JV2.2](#jv2-2) · [JV2.3](#jv2-3)

---

<a id="jvq-7"></a>

#### JVQ.7 · ★★★ · What happens if a `HashMap` key is mutated after insertion?

> **SHORT ANSWER**
>
> **The entry becomes unreachable by key.** It was stored in the bucket for the old hash code; after the change `get` looks in another bucket and returns `null`. The entry still counts in `size()`. Use immutable keys.

**DETAILED ANSWER**

The same happens with a `HashSet` element and with the ordering fields of a `TreeMap` key. The only safe design is an immutable key class, for example a record of immutable components, so the hash code can never change while the key is in the map.

**See also:** [JV2.4](#jv2-4)

---

<a id="jvq-8"></a>

#### JVQ.8 · ★★★ · How do you remove items from a list while iterating?

> **SHORT ANSWER**
>
> **Use `Iterator.remove()` or `list.removeIf(predicate)`.** Calling `list.remove` inside a for-each loop changes the modification count behind the iterator's back, so the next step throws `ConcurrentModificationException`.

**DETAILED ANSWER**

`CopyOnWriteArrayList` and `ConcurrentHashMap` iterate safely during changes, with weaker guarantees about what the iteration sees. Under the hood the enhanced for loop uses an iterator, and the list's own `remove` invalidates it, which is why the failure appears on the next iteration.

**See also:** [JV2.7](#jv2-7)

---

<a id="jvq-9"></a>

#### JVQ.9 · ★★ · Why is comparing with `a - b` in a comparator wrong?

> **SHORT ANSWER**
>
> **Subtraction overflows for large values and gives the wrong sign.** `Integer.MAX_VALUE - (-1)` is negative. Use `Integer.compare(a, b)` or `Comparator.comparingInt`.

**DETAILED ANSWER**

A broken comparator can make `List.sort` fail with "Comparison method violates its general contract!". A correct comparator is antisymmetric and transitive, and the factory methods `Comparator.comparing` and `thenComparing` give you that without hand-written arithmetic.

**See also:** [JV2.8](#jv2-8)

---

<a id="jvq-10"></a>

#### JVQ.10 · ★★ · What happens when `Collectors.toMap` meets a duplicate key?

> **SHORT ANSWER**
>
> **It throws `IllegalStateException`.** Pass a merge function as the third argument (`Integer::sum`, or `(a, b) -> a`) to decide what to do. Use `groupingBy` when a key can have several values.

**DETAILED ANSWER**

`toMap` also throws a `NullPointerException` for a `null` value and returns a `HashMap` with no order guarantee. In practice `toMap` is for unique keys and `groupingBy` for one-to-many data; the exception message names the duplicate key, which helps you find the bad row.

**See also:** [JV2.11](#jv2-11)

---

<a id="jvq-11"></a>

#### JVQ.11 · ★★★ · What does `volatile` guarantee, and what does it not?

> **SHORT ANSWER**
>
> **It guarantees visibility and ordering for that variable: a write happens-before later reads.** It does not make compound actions atomic: `count++` is read, add, write, and can lose updates. Use `AtomicInteger`, `LongAdder` or a lock.

**DETAILED ANSWER**

It suits flags and the safe publication of an immutable object. Visibility means other threads see the new value; ordering means writes made before the volatile write are visible to a thread that reads it afterwards, which is why it can publish an object safely.

**See also:** [JV3.2](#jv3-2)

---

<a id="jvq-12"></a>

#### JVQ.12 · ★★★ · In which order does a `ThreadPoolExecutor` use its threads and queue?

> **SHORT ANSWER**
>
> **Core threads first, then the queue, then extra threads up to the maximum, then rejection.** Extra threads appear only when the queue is full, so an unbounded queue means the maximum size never matters.

**DETAILED ANSWER**

`Executors.newFixedThreadPool` uses an unbounded queue; build the pool yourself with a bounded queue and a rejection policy. Because extra threads appear only after the queue is full, a pool with two core threads and an unbounded queue never grows, and slow tasks simply queue up until memory runs out.

**See also:** [JV3.10](#jv3-10)

---

<a id="jvq-13"></a>

#### JVQ.13 · ★★★ · What is the difference between `thenApply` and `thenCompose`?

> **SHORT ANSWER**
>
> **`thenApply` maps the result with a plain function (like `map`). `thenCompose` is for a function that returns another `CompletableFuture`, and it flattens it (like `flatMap`).** With `thenApply` you would get a nested future.

**DETAILED ANSWER**

`thenCombine` joins two independent futures, and `exceptionally` or `handle` deals with errors. A typical use is chaining dependent calls: fetch a user, then compose a call that fetches that user's orders, without blocking a thread in between.

**See also:** [JV3.11](#jv3-11)

---

<a id="jvq-14"></a>

#### JVQ.14 · ★★★ · How many virtual threads should you use, and how do you limit concurrency?

> **SHORT ANSWER**
>
> **One virtual thread per task, never pooled.** Limit the load on a downstream resource with a `Semaphore`, not with a pool size. Virtual threads help blocking I/O work, not CPU-bound loops.

**DETAILED ANSWER**

Since Java 24, `synchronized` no longer pins the carrier thread; native frames still do. A thousand virtual threads waiting for a slow service still overload it, so the number of permits should match what the downstream service can take.

**See also:** [JV3.17](#jv3-17)

---

<a id="jvq-15"></a>

#### JVQ.15 · ★★★ · What are the four conditions of a deadlock, and what is the usual fix?

> **SHORT ANSWER**
>
> **Mutual exclusion, hold and wait, no pre-emption and circular wait.** The usual fix removes circular wait with a global lock order; `tryLock` with a timeout is the alternative. Detect with `jcmd <pid> Thread.print`.

**DETAILED ANSWER**

Thread dumps list "Found one Java-level deadlock" with the threads and locks involved. Breaking any one of the four conditions prevents deadlock, but in code the practical choices are a lock order, a timeout, or removing the shared lock altogether.

**See also:** [JV3.9](#jv3-9)

---

<a id="jvq-16"></a>

#### JVQ.16 · ★★★ · The heap after each full GC keeps growing. What does that mean and what do you do?

> **SHORT ANSWER**
>
> **It means a leak: objects stay reachable and cannot be collected.** Take a heap dump (`jcmd <pid> GC.heap_dump`), open it in Eclipse MAT, and follow the biggest retained sizes to the GC root that holds them.

**DETAILED ANSWER**

Enable `-XX:+HeapDumpOnOutOfMemoryError`, and treat the dump as sensitive data. Also read the allocation rate and pause times in the GC log, because heavy allocation without a leak looks different: the heap after each collection stays flat.

**See also:** [JV4.3](#jv4-3)

---

<a id="jvq-17"></a>

#### JVQ.17 · ★★ · What is the difference between `ClassNotFoundException` and `NoClassDefFoundError`?

> **SHORT ANSWER**
>
> **`ClassNotFoundException` is a checked exception when you load a class by name and it is not found. `NoClassDefFoundError` is an error: the class was present at compile time but is missing at run time, or its static initialiser failed earlier.** Look for an earlier `ExceptionInInitializerError`.

**DETAILED ANSWER**

Both usually come from the class path or a version conflict. The first line of the stack trace is often misleading; read the 'Caused by' chain and the earlier log lines to find the real problem, such as a missing JAR.

**See also:** [JV4.6](#jv4-6)

---

<a id="jvq-18"></a>

#### JVQ.18 · ★★★ · Which Java releases are LTS, and what are the final versus preview features?

> **SHORT ANSWER**
>
> **LTS: 8, 11, 17, 21 and 25; Java 27 is out but not LTS.** Final: records, sealed classes, pattern matching for `switch`, virtual threads, scoped values (25). Still preview: structured concurrency.

**DETAILED ANSWER**

Use the newest LTS your frameworks support. Say 'final' or 'preview' for every feature you mention; mixing the two up is the most common slip in this topic, and interviewers notice it.

**See also:** [JV5.4](#jv5-4) · [JV5.5](#jv5-5)

---

<a id="jvq-19"></a>

#### JVQ.19 · ★★★ · How do you handle money in Java?

> **SHORT ANSWER**
>
> **Use `BigDecimal` built from a `String` (or integer cents), with an explicit scale and `RoundingMode`.** Never `double`. Compare with `compareTo`, because `equals` also compares the scale (`1.0` is not `1.00`).

**DETAILED ANSWER**

`divide` without a scale throws for non-terminating results such as 1/3. Round only where the business rules say so, usually at the end of a calculation, and store the value in a database `NUMERIC` column, never in a floating-point type.

**See also:** [JV6.1](#jv6-1)

---

<a id="jvq-20"></a>

#### JVQ.20 · ★★ · How does Maven choose a version when two dependencies need different ones, and how do you find out?

> **SHORT ANSWER**
>
> **Maven takes the version nearest to your project in the dependency tree; Gradle takes the highest.** Find it with `mvn dependency:tree -Dverbose` or `gradle dependencyInsight`, and fix it with a BOM or a managed version.

**DETAILED ANSWER**

Symptoms of a conflict are `NoSuchMethodError` or `ClassNotFoundException` at run time. To pin the choice, declare the version yourself in dependency management or import a BOM, and add the enforcer plugin so that a conflict breaks the build.

**See also:** [JV7.1](#jv7-1)

<a id="jvq-practice"></a>

### Practice

**Take it twice.** Cold at the end of week 2, then again one week later. Log the score and the topics of the misses in the tracker. Done when two runs in a row score at least 16.

<a id="jvq-reading"></a>

### Further reading

- [Java SE 25 API documentation](https://docs.oracle.com/en/java/javase/25/docs/api/index.html) - the reference behind every answer
- [Java Tutorials](https://docs.oracle.com/javase/tutorial/) - the language and core libraries, lesson by lesson
- [dev.java](https://dev.java/learn/) - the official learning site for modern Java

---

<a id="keyword-index"></a>

## Keyword index

[↑ Contents](#contents)

#### A

**aba problem** — [JV3.7](#jv3-7)

**abstract class** — [JV1.7](#jv1-7)

**access order** — [JV2.5](#jv2-5) · [JV8.5](#jv8-5)

**add-opens** — [JV5.6](#jv5-6)

**addsuppressed** — [JV1.12](#jv1-12)

**algebraic data type** — [JV8.15](#jv8-15)

**algebraic data types** — [JV5.1](#jv5-1)

**aliasing** — [JV1.3](#jv1-3)

**allof** — [JV8.19](#jv8-19)

**amdahl's law** — [JV3.20](#jv3-20)

**amortised** — [JV2.1](#jv2-1)

**annotation** — [JV8.30](#jv8-30)

**annotations** — [JV6.5](#jv6-5)

**anonymous class** — [JV1.14](#jv1-14)

**aot cache** — [JV4.10](#jv4-10)

**appcds** — [JV4.10](#jv4-10)

**argument** — [JV1.5](#jv1-5)

**argument captor** — [JV7.4](#jv7-4)

**arrayblockingqueue** — [JV3.14](#jv3-14) · [JV8.17](#jv8-17)

**arraydeque** — [JV2.14](#jv2-14)

**arraylist** — [JV2.1](#jv2-1)

**arraystoreexception** — [JV1.10](#jv1-10)

**async-profiler** — [JV4.7](#jv4-7)

**atomic** — [JV3.7](#jv3-7) · [JV3.15](#jv3-15)

**atomic move** — [JV6.3](#jv6-3)

**atomicity** — [JV3.2](#jv3-2) · [JV8.21](#jv8-21) · [JVQ.11](#jvq-11)

**atomiclong** — [JV3.7](#jv3-7) · [JV8.16](#jv8-16)

**atomicstampedreference** — [JV3.7](#jv3-7)

**autoboxing** — [JV1.13](#jv1-13) · [JVQ.4](#jvq-4)

**autocloseable** — [JV1.12](#jv1-12)

**availableprocessors** — [JV4.4](#jv4-4)

**averaginglong** — [JV8.2](#jv8-2)

#### B

**back-pressure** — [JV3.10](#jv3-10) · [JV3.14](#jv3-14) · [JV8.17](#jv8-17)

**barrier** — [JV3.13](#jv3-13)

**base64** — [JV8.29](#jv8-29)

**bigdecimal** — [JV6.1](#jv6-1) · [JV8.8](#jv8-8) · [JV8.11](#jv8-11) · [JVQ.19](#jvq-19)

**blackhole** — [JV4.12](#jv4-12)

**blocked** — [JV3.1](#jv3-1)

**blocking** — [JV2.12](#jv2-12) · [JV3.12](#jv3-12)

**blocking i/o** — [JV8.22](#jv8-22)

**blockingqueue** — [JV3.14](#jv3-14) · [JV8.17](#jv8-17)

**bom** — [JV7.1](#jv7-1) · [JVQ.20](#jvq-20)

**borrow** — [JV8.25](#jv8-25)

**bounded type** — [JV1.10](#jv1-10) · [JV8.12](#jv8-12)

**boxing** — [JV1.16](#jv1-16) · [JV2.12](#jv2-12) · [JVQ.4](#jvq-4)

**bridge method** — [JV1.9](#jv1-9)

**bucket** — [JV2.3](#jv2-3)

**build cache** — [JV7.2](#jv7-2)

**build tool** — [JV7.2](#jv7-2)

**builder pattern** — [JV8.14](#jv8-14)

**business days** — [JV8.9](#jv8-9)

**bytes** — [JV8.29](#jv8-29)

#### C

**c1** — [JV4.5](#jv4-5)

**c2** — [JV4.5](#jv4-5)

**cache** — [JV4.9](#jv4-9) · [JV8.23](#jv8-23)

**cache coherence** — [JV3.4](#jv3-4)

**cache eviction** — [JV8.5](#jv8-5)

**cache line** — [JV3.4](#jv3-4)

**cache locality** — [JV2.1](#jv2-1)

**callable** — [JV3.1](#jv3-1)

**cancellation** — [JV3.18](#jv3-18) · [JV3.19](#jv3-19)

**capacity** — [JVQ.6](#jvq-6)

**capture** — [JV1.14](#jv1-14)

**carrier thread** — [JV3.17](#jv3-17)

**cas** — [JV3.7](#jv3-7)

**cause** — [JV1.11](#jv1-11)

**cds** — [JV4.10](#jv4-10)

**cents** — [JV6.1](#jv6-1) · [JV8.11](#jv8-11)

**cglib** — [JV6.5](#jv6-5)

**cgroup** — [JV4.4](#jv4-4)

**chaining** — [JV2.3](#jv2-3)

**charset** — [JV6.4](#jv6-4)

**check-then-act** — [JV3.15](#jv3-15)

**checked exception** — [JV1.11](#jv1-11) · [JVQ.5](#jvq-5)

**checkstyle** — [JV7.5](#jv7-5)

**chronounit** — [JV8.9](#jv8-9)

**circular dependency** — [JV8.30](#jv8-30)

**circular wait** — [JVQ.15](#jvq-15)

**class loading** — [JV4.6](#jv4-6)

**classloader** — [JV4.6](#jv4-6) · [JVQ.17](#jvq-17)

**classnotfoundexception** — [JV4.6](#jv4-6) · [JVQ.17](#jvq-17)

**classpath** — [JV4.6](#jv4-6) · [JVQ.17](#jvq-17)

**clock** — [JV6.2](#jv6-2)

**code cache** — [JV4.1](#jv4-1)

**code coverage** — [JV7.5](#jv7-5)

**coffman conditions** — [JV3.9](#jv3-9) · [JVQ.15](#jvq-15)

**collectors** — [JV2.11](#jv2-11) · [JVQ.10](#jvq-10)

**collision** — [JV2.3](#jv2-3)

**collisions** — [JV1.1](#jv1-1)

**common pool** — [JV2.12](#jv2-12) · [JV3.12](#jv3-12) · [JV3.20](#jv3-20)

**compact constructor** — [JV8.6](#jv8-6)

**compact object headers** — [JV4.11](#jv4-11) · [JV5.9](#jv5-9)

**compact source files** — [JV5.8](#jv5-8)

**comparable** — [JV2.8](#jv2-8) · [JV8.12](#jv8-12)

**comparator** — [JV2.8](#jv2-8) · [JV8.7](#jv8-7) · [JV8.12](#jv8-12) · [JVQ.9](#jvq-9)

**compare** — [JVQ.9](#jvq-9)

**compare-and-set** — [JV3.7](#jv3-7)

**compareto** — [JV2.8](#jv2-8) · [JV6.1](#jv6-1) · [JV8.26](#jv8-26) · [JVQ.19](#jvq-19)

**comparing** — [JV2.8](#jv2-8)

**completablefuture** — [JV3.11](#jv3-11) · [JV3.12](#jv3-12) · [JV8.19](#jv8-19) · [JVQ.13](#jvq-13)

**completeontimeout** — [JV3.11](#jv3-11) · [JV8.19](#jv8-19)

**composition** — [JV1.8](#jv1-8)

**computeifabsent** — [JV3.15](#jv3-15) · [JV8.23](#jv8-23)

**concatenation** — [JV1.4](#jv1-4)

**concurrency** — [JV3.20](#jv3-20)

**concurrenthashmap** — [JV3.15](#jv3-15) · [JV8.23](#jv8-23) · [JV8.24](#jv8-24)

**concurrentlinkedqueue** — [JV8.25](#jv8-25)

**concurrentmodificationexception** — [JV2.7](#jv2-7) · [JVQ.8](#jvq-8)

**condition** — [JV3.6](#jv3-6)

**consistent with equals** — [JV2.8](#jv2-8)

**constant expression** — [JV1.4](#jv1-4)

**constant folding** — [JV4.12](#jv4-12)

**constant-specific body** — [JV1.15](#jv1-15)

**constructor** — [JV1.6](#jv1-6)

**constructor injection** — [JV8.30](#jv8-30)

**container** — [JV4.4](#jv4-4)

**contended** — [JV3.4](#jv3-4)

**contention** — [JV8.16](#jv8-16)

**contract** — [JV1.1](#jv1-1) · [JVQ.1](#jvq-1)

**cooperative** — [JV3.19](#jv3-19)

**coordinated omission** — [JV4.12](#jv4-12)

**copy** — [JV1.5](#jv1-5)

**copyof** — [JV2.9](#jv2-9)

**copyonwritearraylist** — [JV8.24](#jv8-24)

**core pool size** — [JV3.10](#jv3-10) · [JVQ.12](#jvq-12)

**countdownlatch** — [JV3.13](#jv3-13)

**counting** — [JV8.1](#jv8-1)

**covariance** — [JV1.10](#jv1-10)

**covariant return** — [JV1.16](#jv1-16)

**cpu limit** — [JV4.4](#jv4-4)

**csv** — [JV8.8](#jv8-8)

**custom exception** — [JV1.11](#jv1-11)

**cyclicbarrier** — [JV3.13](#jv3-13)

#### D

**data provider** — [JV7.3](#jv7-3)

**data race** — [JV3.3](#jv3-3) · [JV3.21](#jv3-21)

**dataaccessexception** — [JV1.11](#jv1-11)

**datesuntil** — [JV8.9](#jv8-9)

**daylight saving** — [JV8.10](#jv8-10)

**dayofweek** — [JV8.9](#jv8-9)

**dead code elimination** — [JV4.12](#jv4-12)

**deadlock** — [JV3.9](#jv3-9) · [JV8.21](#jv8-21) · [JVQ.15](#jvq-15)

**decorator** — [JV1.8](#jv1-8)

**default charset** — [JV6.4](#jv6-4)

**default executor** — [JV3.12](#jv3-12)

**default method** — [JV1.7](#jv1-7)

**defensive copy** — [JV1.3](#jv1-3) · [JV8.6](#jv8-6) · [JV8.14](#jv8-14)

**delayed** — [JV8.26](#jv8-26)

**delayqueue** — [JV8.26](#jv8-26)

**delegation** — [JV1.8](#jv1-8)

**delegation model** — [JV4.6](#jv4-6)

**deoptimisation** — [JV4.5](#jv4-5)

**dependency injection** — [JV8.20](#jv8-20) · [JV8.30](#jv8-30)

**dependency mediation** — [JV7.1](#jv7-1) · [JVQ.20](#jvq-20)

**dependency tree** — [JV7.1](#jv7-1) · [JVQ.20](#jvq-20)

**dependencyinsight** — [JV7.1](#jv7-1)

**deque** — [JV2.14](#jv2-14)

**deserialisation** — [JV6.6](#jv6-6)

**design for inheritance** — [JV1.8](#jv1-8)

**diamond problem** — [JV1.7](#jv1-7)

**direct buffer** — [JV4.8](#jv4-8)

**direct memory** — [JV4.1](#jv4-1)

**distinct** — [JV8.3](#jv8-3)

**divide and conquer** — [JV8.18](#jv8-18)

**dominance** — [JV5.2](#jv5-2)

**dominator tree** — [JV4.3](#jv4-3) · [JVQ.16](#jvq-16)

**double** — [JVQ.19](#jvq-19)

**double-checked locking** — [JV3.2](#jv3-2)

**doubly linked list** — [JV8.5](#jv8-5)

**downstream collector** — [JV2.11](#jv2-11) · [JV8.2](#jv8-2)

**dst** — [JV6.2](#jv6-2)

**dst gap** — [JV8.10](#jv8-10)

**dst overlap** — [JV8.10](#jv8-10)

**duplicate key** — [JV2.11](#jv2-11) · [JVQ.10](#jvq-10)

**dynamic dispatch** — [JV1.16](#jv1-16)

**dynamic proxy** — [JV6.5](#jv6-5)

#### E

**eclipse mat** — [JV4.3](#jv4-3)

**effectively final** — [JV1.14](#jv1-14)

**encoding** — [JV6.4](#jv6-4) · [JV8.29](#jv8-29)

**enforcer** — [JV7.1](#jv7-1)

**enum** — [JV1.15](#jv1-15)

**enummap** — [JV1.15](#jv1-15)

**enumset** — [JV1.15](#jv1-15)

**equals** — [JV1.1](#jv1-1) · [JV1.13](#jv1-13) · [JV8.6](#jv8-6) · [JVQ.1](#jvq-1) · [JVQ.4](#jvq-4)

**equals contract** — [JV2.4](#jv2-4)

**equivalence relation** — [JV1.1](#jv1-1)

**event bus** — [JV8.24](#jv8-24)

**eviction** — [JV2.5](#jv2-5)

**exception chaining** — [JV1.11](#jv1-11)

**exception design** — [JVQ.5](#jvq-5)

**exception isolation** — [JV8.24](#jv8-24)

**exception masking** — [JV1.12](#jv1-12)

**exception translation** — [JV1.11](#jv1-11)

**exceptionally** — [JV3.11](#jv3-11) · [JV8.19](#jv8-19)

**executor** — [JV8.22](#jv8-22)

**exhaustive switch** — [JV5.1](#jv5-1)

**exponential backoff** — [JV8.20](#jv8-20)

**extensions** — [JV7.3](#jv7-3)

#### F

**fail-fast** — [JV2.7](#jv2-7) · [JVQ.8](#jvq-8)

**fairness** — [JV3.6](#jv3-6)

**fallback** — [JV8.19](#jv8-19)

**false sharing** — [JV3.4](#jv3-4)

**fan-in** — [JV8.19](#jv8-19)

**fan-out** — [JV8.19](#jv8-19)

**fifo** — [JV2.14](#jv2-14)

**files** — [JV6.3](#jv6-3)

**files.lines** — [JV6.3](#jv6-3) · [JV8.27](#jv8-27)

**files.walk** — [JV6.3](#jv6-3)

**final** — [JV1.3](#jv1-3)

**final field** — [JV3.8](#jv3-8)

**finally** — [JV1.12](#jv1-12)

**fixed thread pool** — [JV8.22](#jv8-22)

**flame graph** — [JV4.7](#jv4-7)

**flatmap** — [JV8.3](#jv8-3) · [JVQ.13](#jvq-13)

**flexible constructor bodies** — [JV1.6](#jv1-6) · [JV5.8](#jv5-8)

**flight recorder** — [JV4.7](#jv4-7)

**floating point** — [JV6.1](#jv6-1)

**fluent api** — [JV8.14](#jv8-14)

**footprint** — [JV4.10](#jv4-10)

**for-each** — [JV8.13](#jv8-13)

**fork join** — [JV3.18](#jv3-18)

**forkjoinpool** — [JV2.12](#jv2-12) · [JV3.12](#jv3-12) · [JV3.20](#jv3-20) · [JV8.18](#jv8-18)

**formatting** — [JV8.28](#jv8-28)

**forwarding** — [JV1.8](#jv1-8)

**fragile base class** — [JV1.8](#jv1-8)

**framework** — [JV6.5](#jv6-5)

**future** — [JV3.1](#jv3-1) · [JV3.11](#jv3-11)

**future.cancel** — [JV3.19](#jv3-19)

**futuretask** — [JV8.23](#jv8-23)

#### G

**g1** — [JV4.2](#jv4-2)

**g1 default** — [JV5.9](#jv5-9)

**gadget chain** — [JV6.6](#jv6-6)

**garbage collection** — [JV4.2](#jv4-2)

**gc log** — [JV4.2](#jv4-2)

**gc overhead limit** — [JV4.8](#jv4-8)

**gc pause** — [JV4.2](#jv4-2)

**gc.heap_dump** — [JV4.3](#jv4-3)

**generational zgc** — [JV4.11](#jv4-11)

**generic array** — [JV1.9](#jv1-9)

**generics** — [JV1.9](#jv1-9) · [JV8.12](#jv8-12)

**getbytes** — [JV6.4](#jv6-4)

**getclass** — [JV1.2](#jv1-2)

**getdelay** — [JV8.26](#jv8-26)

**getfirst** — [JV2.15](#jv2-15)

**getlast** — [JV2.15](#jv2-15)

**graalvm** — [JV4.10](#jv4-10)

**gradle** — [JV7.2](#jv7-2) · [JVQ.20](#jvq-20)

**greedy algorithm** — [JV8.28](#jv8-28)

**groupingby** — [JV2.11](#jv2-11) · [JV8.1](#jv8-1) · [JV8.2](#jv8-2)

**guard** — [JV5.2](#jv5-2)

#### H

**handle** — [JV3.11](#jv3-11)

**happens-before** — [JV3.2](#jv3-2) · [JV3.3](#jv3-3) · [JV3.8](#jv3-8) · [JVQ.11](#jvq-11)

**hash collections** — [JVQ.1](#jvq-1)

**hashcode** — [JV1.1](#jv1-1) · [JV2.3](#jv2-3) · [JV2.4](#jv2-4) · [JV8.6](#jv8-6) · [JVQ.1](#jvq-1) · [JVQ.7](#jvq-7)

**hashmap** — [JV1.1](#jv1-1) · [JV2.2](#jv2-2) · [JV2.3](#jv2-3) · [JV2.4](#jv2-4) · [JV2.6](#jv2-6) · [JVQ.6](#jvq-6) · [JVQ.7](#jvq-7)

**hashset** — [JV1.1](#jv1-1)

**hasnext** — [JV8.13](#jv8-13)

**heap** — [JV2.14](#jv2-14) · [JV4.1](#jv4-1)

**heap after gc** — [JV4.3](#jv4-3) · [JVQ.16](#jvq-16)

**heap dump** — [JV4.3](#jv4-3) · [JVQ.16](#jvq-16)

**heap pollution** — [JV1.9](#jv1-9)

**heap space** — [JV4.8](#jv4-8)

**hexformat** — [JV8.29](#jv8-29)

**high cpu** — [JV4.7](#jv4-7)

**holidays** — [JV8.9](#jv8-9)

**hotspot** — [JV4.5](#jv4-5)

**http/3** — [JV5.9](#jv5-9)

**httpclient** — [JV5.3](#jv5-3)

#### I

**immutability** — [JV2.4](#jv2-4) · [JV3.8](#jv3-8) · [JV8.6](#jv8-6) · [JV8.14](#jv8-14) · [JVQ.2](#jvq-2)

**immutable** — [JV1.3](#jv1-3) · [JV1.4](#jv1-4)

**immutable collections** — [JV2.9](#jv2-9)

**incremental build** — [JV7.2](#jv7-2)

**inheritablethreadlocal** — [JV3.16](#jv3-16)

**inheritance** — [JV1.8](#jv1-8)

**initial capacity** — [JV2.2](#jv2-2)

**initialisation order** — [JV1.6](#jv1-6)

**initialization-on-demand holder** — [JV3.8](#jv3-8)

**inlining** — [JV4.5](#jv4-5)

**inner class** — [JV1.14](#jv1-14)

**instance initialiser** — [JV1.6](#jv1-6)

**instance main** — [JV5.8](#jv5-8)

**instanceof** — [JV1.2](#jv1-2) · [JV5.2](#jv5-2)

**instant** — [JV6.2](#jv6-2) · [JV8.10](#jv8-10)

**integer cache** — [JV1.13](#jv1-13) · [JVQ.4](#jvq-4)

**integer overflow** — [JVQ.9](#jvq-9)

**interface** — [JV1.7](#jv1-7)

**interface.super** — [JV1.7](#jv1-7)

**intermediate operation** — [JV2.10](#jv2-10)

**intern** — [JV1.4](#jv1-4) · [JVQ.2](#jvq-2)

**interrupt** — [JV3.19](#jv3-19)

**interruptedexception** — [JV3.19](#jv3-19)

**intrinsic lock** — [JV3.5](#jv3-5)

**intsummarystatistics** — [JV8.4](#jv8-4)

**invariance** — [JV1.10](#jv1-10)

**invariant** — [JV8.21](#jv8-21)

**ioc container** — [JV8.30](#jv8-30)

**iterable** — [JV8.13](#jv8-13)

**iteration order** — [JV2.6](#jv2-6)

**iterator** — [JV8.13](#jv8-13)

**iterator remove** — [JV2.7](#jv2-7) · [JVQ.8](#jvq-8)

#### J

**jacoco** — [JV7.5](#jv7-5)

**jakarta** — [JV5.6](#jv5-6)

**java 15** — [JV5.7](#jv5-7)

**java 21** — [JV5.3](#jv5-3)

**java 25** — [JVQ.18](#jvq-18)

**java 26** — [JV5.9](#jv5-9)

**java 27** — [JV5.9](#jv5-9)

**java 8** — [JV5.3](#jv5-3) · [JV5.6](#jv5-6)

**java modules** — [JV6.7](#jv6-7)

**java serialization** — [JV6.6](#jv6-6)

**java version** — [JV5.4](#jv5-4)

**java.io.file** — [JV6.3](#jv6-3)

**java.time** — [JV6.2](#jv6-2) · [JV8.9](#jv8-9)

**jcmd** — [JV3.9](#jv3-9) · [JV4.3](#jv4-3) · [JV4.7](#jv4-7)

**jcstress** — [JV3.21](#jv3-21)

**jdeps** — [JV5.6](#jv5-6)

**jdk 25** — [JV5.4](#jv5-4)

**jdk 27** — [JV5.4](#jv5-4)

**jep 400** — [JV6.4](#jv6-4)

**jep 431** — [JV2.15](#jv2-15)

**jep 444** — [JV3.17](#jv3-17) · [JV5.5](#jv5-5)

**jep 485** — [JV5.5](#jv5-5)

**jep 491** — [JV3.17](#jv3-17)

**jep 505** — [JV3.18](#jv3-18)

**jep 506** — [JV3.18](#jv3-18) · [JV5.5](#jv5-5)

**jep 511** — [JV5.8](#jv5-8)

**jep 512** — [JV5.8](#jv5-8)

**jep 513** — [JV1.6](#jv1-6) · [JV5.8](#jv5-8)

**jep 519** — [JV4.11](#jv4-11)

**jep 523** — [JV5.9](#jv5-9)

**jep 534** — [JV4.11](#jv4-11) · [JV5.9](#jv5-9)

**jfr** — [JV3.21](#jv3-21) · [JV4.7](#jv4-7)

**jit** — [JV4.5](#jv4-5)

**jitter** — [JV8.20](#jv8-20)

**jmh** — [JV4.12](#jv4-12)

**jmm** — [JV3.2](#jv3-2) · [JV3.3](#jv3-3)

**jpms** — [JV6.7](#jv6-7)

**json** — [JV6.6](#jv6-6)

**jstack** — [JV3.9](#jv3-9) · [JV4.7](#jv4-7)

**junit 5** — [JV7.3](#jv7-3)

**jupiter** — [JV7.3](#jv7-3)

**justify** — [JV8.28](#jv8-28)

**jvm memory** — [JV4.1](#jv4-1)

#### K

**kotlin dsl** — [JV7.2](#jv7-2)

**kubernetes** — [JV4.4](#jv4-4)

#### L

**lambda** — [JV1.14](#jv1-14)

**lazy** — [JV8.27](#jv8-27)

**lazy evaluation** — [JV2.10](#jv2-10)

**lifecycle** — [JV7.2](#jv7-2)

**lifo** — [JV2.14](#jv2-14)

**limit** — [JV8.3](#jv8-3)

**linkage** — [JV4.6](#jv4-6)

**linkedhashmap** — [JV2.5](#jv2-5) · [JV2.6](#jv2-6) · [JV8.5](#jv8-5)

**linkedhashset** — [JV2.15](#jv2-15)

**linkedlist** — [JV2.1](#jv2-1)

**liskov** — [JV1.8](#jv1-8)

**liskov substitution** — [JV1.2](#jv1-2)

**list** — [JV2.1](#jv2-1)

**list.copyof** — [JV1.3](#jv1-3) · [JV8.14](#jv8-14)

**list.of** — [JV2.9](#jv2-9)

**listener** — [JV8.24](#jv8-24)

**livelock** — [JV3.9](#jv3-9)

**load factor** — [JV2.2](#jv2-2) · [JVQ.6](#jvq-6)

**local variable type inference** — [JV5.7](#jv5-7)

**localdate** — [JV8.9](#jv8-9)

**localdatetime** — [JV6.2](#jv6-2)

**lock ordering** — [JV3.9](#jv3-9) · [JV8.21](#jv8-21) · [JVQ.15](#jvq-15)

**lock-free** — [JV3.7](#jv3-7)

**long-term support** — [JV5.4](#jv5-4)

**longadder** — [JV3.4](#jv3-4) · [JV3.7](#jv3-7) · [JV8.16](#jv8-16)

**lost entry** — [JV2.4](#jv2-4) · [JVQ.7](#jvq-7)

**lost update** — [JV8.16](#jv8-16)

**low latency** — [JV4.2](#jv4-2)

**lower bound** — [JV1.10](#jv1-10)

**lru cache** — [JV2.5](#jv2-5) · [JV8.5](#jv8-5)

**lts** — [JV5.4](#jv5-4) · [JVQ.18](#jvq-18)

#### M

**map** — [JV2.13](#jv2-13)

**map.entry comparator** — [JV8.1](#jv8-1)

**maven** — [JV7.2](#jv7-2) · [JVQ.20](#jvq-20)

**maxby** — [JV8.2](#jv8-2)

**maxgcpausemillis** — [JV4.2](#jv4-2)

**maximum pool size** — [JV3.10](#jv3-10) · [JVQ.12](#jvq-12)

**maxrampercentage** — [JV4.4](#jv4-4)

**memoizer** — [JV8.23](#jv8-23)

**memory barrier** — [JV3.3](#jv3-3)

**memory footprint** — [JV4.11](#jv4-11)

**memory leak** — [JV1.14](#jv1-14) · [JV4.3](#jv4-3) · [JVQ.16](#jvq-16)

**merge** — [JV3.15](#jv3-15)

**merge function** — [JVQ.10](#jvq-10)

**metaspace** — [JV4.1](#jv4-1) · [JV4.8](#jv4-8)

**method arguments** — [JVQ.3](#jvq-3)

**methodhandle** — [JV6.5](#jv6-5)

**microbenchmark** — [JV4.12](#jv4-12)

**migration** — [JV5.6](#jv5-6)

**mock** — [JV7.4](#jv7-4)

**mockito** — [JV7.4](#jv7-4)

**modcount** — [JV2.7](#jv2-7)

**modern java** — [JV5.3](#jv5-3)

**module import** — [JV5.8](#jv5-8)

**module-info** — [JV6.7](#jv6-7)

**mojibake** — [JV6.4](#jv6-4)

**money** — [JV6.1](#jv6-1) · [JV8.11](#jv8-11) · [JVQ.19](#jvq-19)

**monitor** — [JV3.5](#jv3-5)

**multi-module** — [JV7.2](#jv7-2)

**multiple inheritance** — [JV1.7](#jv1-7)

**mutable key** — [JV2.4](#jv2-4) · [JVQ.7](#jvq-7)

**mutation testing** — [JV7.5](#jv7-5)

#### N

**native image** — [JV4.10](#jv4-10)

**navigablemap** — [JV2.6](#jv2-6)

**nearest wins** — [JV7.1](#jv7-1)

**nested lists** — [JV8.3](#jv8-3)

**newfixedthreadpool** — [JV3.10](#jv3-10)

**newhashmap** — [JV2.2](#jv2-2)

**newvirtualthreadpertaskexecutor** — [JV8.22](#jv8-22)

**next** — [JV8.13](#jv8-13)

**nio.2** — [JV6.3](#jv6-3) · [JV8.27](#jv8-27)

**noclassdeffounderror** — [JV4.6](#jv4-6) · [JVQ.17](#jvq-17)

**nosuchelementexception** — [JV8.13](#jv8-13)

**notify** — [JV3.5](#jv3-5)

**notifyall** — [JV3.5](#jv3-5)

**null** — [JV2.13](#jv2-13)

**null argument** — [JV1.16](#jv1-16)

**null elements** — [JV2.9](#jv2-9)

**null handling** — [JV5.2](#jv5-2)

**null keys** — [JV3.15](#jv3-15)

**nullpointerexception** — [JV1.13](#jv1-13)

**nullsfirst** — [JV2.8](#jv2-8)

**nullslast** — [JV8.7](#jv8-7)

#### O

**object header** — [JV4.11](#jv4-11)

**object pool** — [JV8.25](#jv8-25)

**objectinputfilter** — [JV6.6](#jv6-6)

**objects.hash** — [JV1.1](#jv1-1)

**observer pattern** — [JV8.24](#jv8-24)

**offsetdatetime** — [JV6.2](#jv6-2)

**old generation** — [JV4.1](#jv4-1)

**oomkilled** — [JV4.4](#jv4-4)

**optimistic read** — [JV3.6](#jv3-6)

**optional** — [JV2.13](#jv2-13)

**ordering** — [JV2.12](#jv2-12) · [JV3.2](#jv3-2) · [JVQ.11](#jvq-11)

**ordinal** — [JV1.15](#jv1-15)

**orelse** — [JV2.13](#jv2-13)

**orelseget** — [JV2.13](#jv2-13)

**orelsethrow** — [JV2.13](#jv2-13)

**ortimeout** — [JV3.11](#jv3-11)

**outofmemoryerror** — [JV4.8](#jv4-8)

**over-mocking** — [JV7.4](#jv7-4)

**overload resolution** — [JV1.16](#jv1-16)

**overloading** — [JV1.16](#jv1-16)

**overridable method** — [JV1.6](#jv1-6)

**override** — [JVQ.1](#jvq-1)

**overriding** — [JV1.16](#jv1-16)

#### P

**padding** — [JV3.4](#jv3-4) · [JV8.29](#jv8-29)

**parallel stream** — [JV2.12](#jv2-12) · [JV8.18](#jv8-18)

**parallel streams** — [JV3.12](#jv3-12) · [JV3.20](#jv3-20)

**parallel tests** — [JV7.3](#jv7-3)

**parallelism** — [JV3.20](#jv3-20)

**parameter** — [JV1.5](#jv1-5)

**parameterized tests** — [JV7.3](#jv7-3)

**parameters** — [JVQ.3](#jvq-3)

**parsing** — [JV8.8](#jv8-8)

**partitioningby** — [JV2.11](#jv2-11) · [JV8.4](#jv8-4)

**pass by reference** — [JV1.5](#jv1-5)

**pass by value** — [JV1.5](#jv1-5) · [JVQ.3](#jvq-3)

**path** — [JV6.3](#jv6-3)

**pattern matching** — [JV5.1](#jv5-1) · [JV5.2](#jv5-2) · [JV8.15](#jv8-15)

**pecs** — [JV1.10](#jv1-10) · [JV8.12](#jv8-12)

**performance** — [JV3.4](#jv3-4)

**permits** — [JV3.13](#jv3-13)

**phantom reference** — [JV4.9](#jv4-9)

**phaser** — [JV3.13](#jv3-13)

**pinning** — [JV3.17](#jv3-17) · [JVQ.14](#jvq-14)

**pipeline** — [JV2.10](#jv2-10) · [JV8.17](#jv8-17)

**plugin** — [JV6.7](#jv6-7)

**poison pill** — [JV3.14](#jv3-14) · [JV8.17](#jv8-17)

**pool sizing** — [JV3.10](#jv3-10)

**pooling** — [JVQ.14](#jvq-14)

**post-quantum tls** — [JV5.9](#jv5-9)

**presizing** — [JV2.2](#jv2-2)

**preview** — [JV3.18](#jv3-18) · [JV5.5](#jv5-5) · [JVQ.18](#jvq-18)

**prime numbers** — [JV8.4](#jv8-4)

**priority queue** — [JV8.26](#jv8-26)

**priorityqueue** — [JV2.14](#jv2-14)

**private method** — [JV1.7](#jv1-7)

**producer consumer** — [JV3.14](#jv3-14) · [JV8.17](#jv8-17)

**profiling** — [JV4.7](#jv4-7)

**project leyden** — [JV4.10](#jv4-10)

**project loom** — [JV3.17](#jv3-17)

**provides** — [JV6.7](#jv6-7)

**proxy** — [JV1.2](#jv1-2)

**proxy.newproxyinstance** — [JV6.5](#jv6-5)

**put** — [JV3.14](#jv3-14)

**putifabsent** — [JV3.15](#jv3-15) · [JV8.23](#jv8-23)

#### Q

**quality gate** — [JV7.5](#jv7-5)

**queue** — [JV2.14](#jv2-14) · [JVQ.12](#jvq-12)

**quoted fields** — [JV8.8](#jv8-8)

#### R

**race condition** — [JV3.21](#jv3-21) · [JV8.16](#jv8-16)

**random access** — [JV2.1](#jv2-1)

**rate limiting** — [JV3.13](#jv3-13)

**readwritelock** — [JV3.6](#jv3-6)

**record** — [JV1.2](#jv1-2) · [JV1.3](#jv1-3) · [JV8.6](#jv8-6) · [JV8.15](#jv8-15)

**record patterns** — [JV5.1](#jv5-1) · [JV5.2](#jv5-2) · [JV8.15](#jv8-15)

**records** — [JV5.1](#jv5-1) · [JV5.3](#jv5-3)

**recursive update** — [JV8.23](#jv8-23)

**recursivetask** — [JV3.20](#jv3-20) · [JV8.18](#jv8-18)

**red-black tree** — [JV2.3](#jv2-3)

**reentrant** — [JV3.5](#jv3-5)

**reentrantlock** — [JV3.6](#jv3-6) · [JV8.21](#jv8-21)

**reference** — [JV1.5](#jv1-5) · [JVQ.3](#jvq-3)

**reference queue** — [JV4.9](#jv4-9)

**reflection** — [JV6.5](#jv6-5) · [JV8.30](#jv8-30)

**rehash** — [JV2.2](#jv2-2)

**reifiable** — [JV1.9](#jv1-9)

**rejection** — [JVQ.12](#jvq-12)

**rejection policy** — [JV3.10](#jv3-10)

**release** — [JV8.25](#jv8-25)

**release cadence** — [JV5.4](#jv5-4)

**remainder** — [JV8.11](#jv8-11)

**remote code execution** — [JV6.6](#jv6-6)

**remove** — [JV3.16](#jv3-16)

**removed apis** — [JV5.6](#jv5-6)

**removeeldestentry** — [JV2.5](#jv2-5) · [JV8.5](#jv8-5)

**removeif** — [JV2.7](#jv2-7) · [JVQ.8](#jvq-8)

**reordering** — [JV3.3](#jv3-3)

**request context** — [JV3.16](#jv3-16)

**resilience** — [JV8.20](#jv8-20)

**resize** — [JV2.2](#jv2-2) · [JVQ.6](#jvq-6)

**resource leak** — [JV8.27](#jv8-27)

**resource limit** — [JV8.25](#jv8-25)

**restore interrupt flag** — [JV3.19](#jv3-19)

**retained size** — [JV4.3](#jv4-3)

**retry** — [JV8.20](#jv8-20)

**return in finally** — [JV1.12](#jv1-12)

**return type** — [JV2.13](#jv2-13)

**reversed** — [JV2.15](#jv2-15) · [JV8.7](#jv8-7)

**rfc 4180** — [JV8.8](#jv8-8)

**round trip** — [JV8.29](#jv8-29)

**rounding** — [JV6.1](#jv6-1) · [JV8.11](#jv8-11) · [JVQ.19](#jvq-19)

**roundingmode** — [JV6.1](#jv6-1) · [JV8.11](#jv8-11)

**runnable** — [JV3.1](#jv3-1)

**runtimeexception** — [JV1.11](#jv1-11) · [JVQ.5](#jvq-5)

#### S

**safe publication** — [JV3.8](#jv3-8)

**scale** — [JV6.1](#jv6-1) · [JV8.11](#jv8-11)

**scheduler** — [JV8.26](#jv8-26)

**scoped values** — [JV3.18](#jv3-18) · [JV5.5](#jv5-5) · [JVQ.18](#jvq-18)

**scopedvalue** — [JV3.16](#jv3-16)

**sealed classes** — [JV5.1](#jv5-1)

**sealed interface** — [JV8.15](#jv8-15)

**security manager** — [JV5.6](#jv5-6)

**semaphore** — [JV3.13](#jv3-13) · [JV3.17](#jv3-17) · [JV8.25](#jv8-25) · [JVQ.14](#jvq-14)

**sequenced collections** — [JV2.15](#jv2-15)

**sequencedcollection** — [JV2.15](#jv2-15)

**sequential consistency** — [JV3.3](#jv3-3)

**serialversionuid** — [JV6.6](#jv6-6)

**serviceloader** — [JV6.7](#jv6-7)

**setaccessible** — [JV6.5](#jv6-5)

**shenandoah** — [JV4.2](#jv4-2) · [JV4.11](#jv4-11)

**short-circuit** — [JV2.10](#jv2-10)

**shutdownnow** — [JV3.19](#jv3-19)

**single use** — [JV2.10](#jv2-10)

**singleton** — [JV1.15](#jv1-15) · [JV8.30](#jv8-30)

**soft reference** — [JV4.9](#jv4-9)

**sonarqube** — [JV7.5](#jv7-5)

**sorted** — [JV8.3](#jv8-3)

**sorted map** — [JV2.6](#jv2-6)

**spi** — [JV6.7](#jv6-7)

**split** — [JV8.8](#jv8-8)

**spliterator** — [JV8.13](#jv8-13)

**spotbugs** — [JV3.21](#jv3-21)

**spotless** — [JV7.5](#jv7-5)

**spurious wakeup** — [JV3.5](#jv3-5)

**spy** — [JV7.4](#jv7-4)

**stable sort** — [JV8.7](#jv8-7)

**stack** — [JV2.14](#jv2-14) · [JV4.1](#jv4-1)

**stampedlock** — [JV3.6](#jv3-6)

**standardcharsets** — [JV6.4](#jv6-4)

**startup time** — [JV4.10](#jv4-10)

**starvation** — [JV3.9](#jv3-9)

**state machine** — [JV8.8](#jv8-8)

**stateful lambda** — [JV2.12](#jv2-12)

**static block** — [JV1.6](#jv1-6)

**static dispatch** — [JV1.16](#jv1-16)

**static method** — [JV1.7](#jv1-7)

**static nested class** — [JV1.14](#jv1-14)

**store buffer** — [JV3.3](#jv3-3)

**stream** — [JV2.10](#jv2-10) · [JV8.27](#jv8-27)

**stream gatherers** — [JV5.5](#jv5-5)

**stress test** — [JV3.21](#jv3-21)

**strict stubs** — [JV7.4](#jv7-4)

**string** — [JV1.4](#jv1-4) · [JVQ.2](#jvq-2)

**string pool** — [JV1.4](#jv1-4) · [JVQ.2](#jvq-2)

**string.repeat** — [JV8.28](#jv8-28)

**stringbuilder** — [JV1.4](#jv1-4) · [JV8.28](#jv8-28)

**strong encapsulation** — [JV5.6](#jv5-6)

**strong reference** — [JV4.9](#jv4-9)

**structured concurrency** — [JV3.18](#jv3-18) · [JV5.5](#jv5-5) · [JVQ.18](#jvq-18)

**structuredtaskscope** — [JV3.18](#jv3-18)

**stubbing** — [JV7.4](#jv7-4)

**subclass** — [JV1.2](#jv1-2)

**subtraction** — [JVQ.9](#jvq-9)

**summarizingint** — [JV8.4](#jv8-4)

**super** — [JV1.6](#jv1-6) · [JV8.12](#jv8-12)

**supplyasync** — [JV3.12](#jv3-12)

**support timeline** — [JV5.4](#jv5-4)

**suppressed exception** — [JV1.12](#jv1-12)

**swap** — [JV1.5](#jv1-5)

**switch** — [JV5.2](#jv5-2)

**switch expression** — [JV1.15](#jv1-15) · [JV5.7](#jv5-7) · [JV8.15](#jv8-15)

**switch expressions** — [JV5.3](#jv5-3)

**symmetry** — [JV1.2](#jv1-2)

**synchronized** — [JV3.5](#jv3-5) · [JV3.6](#jv3-6) · [JV8.16](#jv8-16)

**synchronizer** — [JV3.13](#jv3-13)

**synchronousqueue** — [JV3.14](#jv3-14)

#### T

**take** — [JV3.14](#jv3-14)

**teeing** — [JV2.11](#jv2-11) · [JV8.2](#jv8-2)

**temporary file** — [JV8.27](#jv8-27)

**terminal operation** — [JV2.10](#jv2-10)

**test double** — [JV7.4](#jv7-4)

**test lifecycle** — [JV7.3](#jv7-3)

**testability** — [JV8.20](#jv8-20)

**testing concurrency** — [JV3.21](#jv3-21)

**testng** — [JV7.3](#jv7-3)

**text blocks** — [JV5.3](#jv5-3) · [JV5.7](#jv5-7)

**text wrapping** — [JV8.28](#jv8-28)

**thenapply** — [JV3.11](#jv3-11) · [JVQ.13](#jvq-13)

**thencombine** — [JV3.11](#jv3-11)

**thencomparing** — [JV2.8](#jv2-8) · [JV8.7](#jv8-7)

**thencompose** — [JV3.11](#jv3-11) · [JVQ.13](#jvq-13)

**this escape** — [JV3.8](#jv3-8)

**this\$0** — [JV1.14](#jv1-14)

**thread dump** — [JV3.9](#jv3-9) · [JV3.21](#jv3-21) · [JV4.7](#jv4-7)

**thread lifecycle** — [JV3.1](#jv3-1)

**thread per task** — [JV3.17](#jv3-17) · [JVQ.14](#jvq-14)

**thread pool leak** — [JV3.16](#jv3-16)

**thread safety** — [JV1.3](#jv1-3) · [JV8.16](#jv8-16) · [JVQ.2](#jvq-2)

**thread states** — [JV3.1](#jv3-1)

**thread-safe** — [JV3.8](#jv3-8)

**thread.interrupted** — [JV3.19](#jv3-19)

**thread.state** — [JV3.1](#jv3-1)

**threadlocal** — [JV3.16](#jv3-16)

**threadpoolexecutor** — [JV3.10](#jv3-10) · [JVQ.12](#jvq-12)

**threshold** — [JV8.18](#jv8-18)

**thundering herd** — [JV8.20](#jv8-20)

**tie-break** — [JV8.7](#jv8-7)

**tiered compilation** — [JV4.5](#jv4-5)

**time zone** — [JV6.2](#jv6-2) · [JV8.10](#jv8-10)

**timeout** — [JV8.19](#jv8-19)

**timer** — [JV8.26](#jv8-26)

**tomap** — [JV2.11](#jv2-11) · [JVQ.10](#jvq-10)

**top-k** — [JV8.1](#jv8-1)

**tostring** — [JV8.6](#jv8-6)

**transfer** — [JV8.21](#jv8-21)

**transitivity** — [JV1.2](#jv1-2)

**treeification** — [JV2.3](#jv2-3)

**treemap** — [JV2.6](#jv2-6)

**trial division** — [JV8.4](#jv8-4)

**try-with-resources** — [JV1.12](#jv1-12) · [JV6.3](#jv6-3) · [JV8.22](#jv8-22) · [JV8.27](#jv8-27)

**trylock** — [JV3.6](#jv3-6) · [JV3.9](#jv3-9)

**type erasure** — [JV1.9](#jv1-9)

**type token** — [JV1.9](#jv1-9)

#### U

**unable to create native thread** — [JV4.8](#jv4-8)

**unboxing** — [JV1.13](#jv1-13)

**unchecked cast** — [JV1.9](#jv1-9)

**unchecked exception** — [JV1.11](#jv1-11) · [JVQ.5](#jvq-5)

**unmodifiable** — [JV1.3](#jv1-3)

**unmodifiablelist** — [JV2.9](#jv2-9)

**upgrade** — [JV5.4](#jv5-4)

**upper bound** — [JV1.10](#jv1-10)

**url-safe** — [JV8.29](#jv8-29)

**uses** — [JV6.7](#jv6-7)

**utf-8** — [JV6.4](#jv6-4)

#### V

**validation** — [JV8.14](#jv8-14)

**valueof** — [JV1.13](#jv1-13)

**values** — [JV1.15](#jv1-15)

**var** — [JV5.3](#jv5-3) · [JV5.7](#jv5-7)

**varargs** — [JV1.16](#jv1-16)

**version conflict** — [JV7.1](#jv7-1)

**view** — [JV2.9](#jv2-9)

**virtual threads** — [JV3.16](#jv3-16) · [JV3.17](#jv3-17) · [JV5.3](#jv5-3) · [JV5.5](#jv5-5) · [JV8.22](#jv8-22) · [JVQ.14](#jvq-14)

**visibility** — [JV3.2](#jv3-2) · [JVQ.11](#jvq-11)

**visitor** — [JV8.15](#jv8-15)

**volatile** — [JV3.2](#jv3-2) · [JVQ.11](#jvq-11)

#### W

**wait** — [JV3.5](#jv3-5)

**waiting** — [JV3.1](#jv3-1)

**warm-up** — [JV4.5](#jv4-5) · [JV4.12](#jv4-12)

**weak reference** — [JV4.9](#jv4-9)

**weakhashmap** — [JV4.9](#jv4-9)

**weakly consistent** — [JV2.7](#jv2-7) · [JV3.15](#jv3-15)

**when** — [JV5.2](#jv5-2)

**wildcard** — [JV1.10](#jv1-10) · [JV8.12](#jv8-12)

**word frequency** — [JV8.1](#jv8-1)

**work queue** — [JV3.10](#jv3-10)

**work stealing** — [JV3.20](#jv3-20) · [JV8.18](#jv8-18)

**wrapper** — [JV1.13](#jv1-13)

#### X

**xmx** — [JV4.4](#jv4-4)

#### Y

**yield** — [JV5.7](#jv5-7)

**young generation** — [JV4.1](#jv4-1)

#### Z

**zgc** — [JV4.2](#jv4-2)

**zoneddatetime** — [JV6.2](#jv6-2) · [JV8.10](#jv8-10)

**zoneid** — [JV8.10](#jv8-10)

#### #

**==** — [JV1.4](#jv1-4) · [JV1.13](#jv1-13) · [JVQ.4](#jvq-4)
