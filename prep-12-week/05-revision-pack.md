# Revision pack

**One week before the interviews: the key facts, the must-know short answers and the traps**

<a id="contents"></a>

## Contents

- [How to use this pack](#how-to-use-this-pack)
- [The seven days](#the-seven-days)
- [Cheat sheets](#cheat-sheets)
- [Must-know questions (3-star short answers)](#must-know-questions-3-star-short-answers)
- [Top gotchas](#top-gotchas)
- [Last 24 hours](#last-24-hours)

<a id="how-to-use-this-pack"></a>

## How to use this pack

This pack is generated from the volumes, so it can never disagree with them. It has four parts: the **seven-day plan**, the **cheat sheets** (the key facts of every topic), the **must-know questions** (the short answer of every ★★★ question) and the **top gotchas** (the traps of the ★★★ questions).

Use it in the last week. If an answer in the pack is not enough, follow the link to the full detailed answer in the volume.

<a id="the-seven-days"></a>

## The seven days

Seven days of about 3.5 hours: 75 minutes of cheat sheets, 60 minutes of short answers aloud, 45 minutes of coding and 30 minutes of flashcards. Take the days in order; each day is the pack sections below for that volume. Say every short answer aloud before you read it.

| Day | Focus | Cheat sheets (75 min) | Short answers aloud (60 min) | Coding (45 min) | Cards (30 min) |
|---|---|---|---|---|---|
| 1 | Java | JV1 to JV5 | 3-star questions of V01 | 2 problems from AL2 and AL3, timed | V01 misses |
| 2 | Spring and Hibernate | V02, V03 | 3-star questions of V02 and V03 | Shell one-liners (SH1, SH2) | V02, V03 misses |
| 3 | SQL and REST/OpenAPI | V04, V05 | 3-star questions of V04 and V05 | 3 problems: stacks, binary search, linked lists | V04, V05 misses |
| 4 | Security and software engineering | V06, V07, V08 | 3-star questions of V06, V07, V08 | 3 problems: trees, heaps, graphs | V06 to V08 misses |
| 5 | System design and AI | V09, V10 | 3-star questions of V09 and V10, plus two designs on paper | SQL: 3 window-function queries | V09, V10 misses |
| 6 | Python, stories, coding refresh | V11, V12, V14 | 3-star questions of V11 and V12; say 5 stories aloud | Re-solve the 15 problems on your redo list | V11, V12 misses |
| 7 | Mock day | Weak topics only | Everything you missed on days 1 to 6 | One live-coding simulation, 45 minutes | Last pass over all cards |

Volumes not yet written are simply empty in this pack. Written so far: AL1, AL15, AL2, AL3, JV1, JV2, JV3, JV4, JV5, JV6, JV7, JV8, JVQ, SH1.

<a id="cheat-sheets"></a>

## Cheat sheets

### V01 · Java

#### [JV1 · Language core and OOP traps](V01-java.md#jv1)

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

#### [JV2 · Collections and streams](V01-java.md#jv2)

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

#### [JV3 · Concurrency](V01-java.md#jv3)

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

#### [JV4 · JVM and performance](V01-java.md#jv4)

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

#### [JV5 · Java 17 to 25](V01-java.md#jv5)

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

#### [JV6 · I/O, time, reflection and serialisation](V01-java.md#jv6)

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

#### [JV7 · Build and test tooling](V01-java.md#jv7)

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

#### [JV8 · Java coding katas](V01-java.md#jv8)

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

### V13 · Algorithms and coding-round preparation

#### [AL1 · Complexity and collection costs](V13-algorithms.md#al1)

**Cheat sheet**

- n up to 10^5 needs O(n log n) or better; n up to 5,000 allows O(n^2); n up to 20 allows O(2^n).
- O is an upper bound, Θ is a tight bound, Ω is a lower bound; always name the case (worst, average, amortised).
- ArrayList: get O(1), add at the end amortised O(1), insert or remove in the middle O(n).
- LinkedList get(i) is O(n); use ArrayDeque for stacks and queues, never ArrayList.remove(0).
- HashMap is O(1) on average; crowded buckets become trees, so Comparable keys give O(log n) in the worst case.
- TreeMap and TreeSet are O(log n) for everything, plus floor, ceiling and range queries.
- PriorityQueue: offer and poll O(log n), peek O(1), remove(Object) O(n), build from a collection O(n); iteration is not sorted.
- Java sorts primitives with dual-pivot quicksort and objects with TimSort (stable); Python's sort is TimSort and always stable.
- A comparison sort needs Ω(n log n) comparisons; counting sort is O(n + k) for keys in 0..k-1.
- `s += t` in a loop is O(n^2); use StringBuilder or `''.join`.
- Python: `x in list` is O(n), `x in set` is O(1) on average; `list.pop(0)` is O(n), `deque.popleft()` is O(1).
- Append is amortised O(1) because capacity grows by a constant factor; a fixed increment would give O(n^2).
- Recursion depth d costs O(d) stack: Python allows 1,000 frames by default, Java a few tens of thousands.

#### [AL2 · Arrays, strings, hashing and prefix sums](V13-algorithms.md#al2)

**Cheat sheet**

- A nested loop over one array usually means "I am searching": replace the search with a hash set or hash map lookup.
- Two Sum: store `value -> index`, and look up `target - x` before you store `x`.
- Anagram groups: key by the sorted letters or by the 26 letter counts, never by a Java `int[]`.
- Prefix sums: the sum of `a[i..j]` is `prefix[j + 1] - prefix[i]`; seed the map with `{0: 1}`.
- Subarray sum with negative numbers: prefix sum plus hash map, never a sliding window.
- Longest consecutive run: count only from values whose `x - 1` is absent.
- Product except self: left products in one pass, a running right product in the second, no division.
- Kadane: `cur = max(x, cur + x)`; start from the first element so all-negative input works.
- Move zeroes and similar: the writer index follows the reader; keep the invariant in a comment.
- Rotate right by k: `k %= n`, reverse all, reverse the first k, reverse the rest.
- Dutch flag: `lo`, `mid`, `hi`; after a swap with `hi`, do not advance `mid`.
- Spiral: four boundaries; re-check `top <= bottom` and `left <= right` before the return trips.
- Java `int` wraps silently: use `long` for sums and products. Python has no overflow.
- Sort or normalise `HashMap` output before you assert on it.

#### [AL3 · Two pointers and sliding window](V13-algorithms.md#al3)

**Cheat sheet**

- Opposite-end pointers need a rule that says which end to move; sorted order or a "weaker end" argument supplies it.
- A sliding window needs monotone validity: shrinking a valid window keeps it valid.
- Expand with `right`, shrink with `while`, and record the answer when the window is valid.
- An inclusive window `left..right` has `right - left + 1` items.
- Each pointer moves forward at most n times, so the total is O(n), not O(n²).
- 3Sum is O(n²): sort, fix the first item, run two pointers on the rest, skip duplicates.
- Container: move the shorter line; moving the taller one can lose the best pair.
- Trapping water: settle the side whose running maximum is smaller.
- Sliding Window Maximum: a deque of indices with decreasing values; each index enters and leaves once.
- Minimum Window: a `need` count per character plus a `missing` counter; valid when `missing == 0`.
- Merge in place from the back: the write position never overtakes an unread item.
- Negative numbers break window sums; use prefix sums instead.
- Use `long` for sums and areas when values can be large.

#### [AL15 · Round playbook and toolkit](V13-algorithms.md#al15)

**Cheat sheet**

- Routine: clarify, examples, brute force, bottleneck, improve, code, test, complexity.
- Always say the brute force and its complexity first; it shows you understand the problem.
- Ask about input size: it tells you which complexity is needed.
- Get agreement on the approach before you write code.
- Test with your own example by hand before you say "done".
- Edge cases: empty, one element, duplicates, negatives, maximum size, no answer.
- Use meaningful names and small helper functions; the code is read aloud.
- A hint is not a failure: restate it, then use it.
- Midpoint: `lo + (hi - lo) / 2`. Compare ints with `Integer.compare`.
- Java stack and queue: `ArrayDeque`. Python queue: `collections.deque`.
- Copy before you store a mutable list in a result.
- Online assessment: read all problems, easiest first, keep time for rechecking, partial credit counts.
- State time and space complexity at the end, unprompted.

### V14 · Shell scripting and Linux

#### [SH1 · Bash fundamentals](V14-shell.md#sh1)

**Cheat sheet**

- Quote every expansion: `"$var"`, `"$(cmd)"`, `"$@"`.
- Use `#!/usr/bin/env bash` and say in a comment which bash version you need.
- `[[ ]]` is bash only and safer (no word splitting, pattern and regex matching); `[ ]` is POSIX.
- `$?` is the last exit status; `||` and `&&` chain on it; `!` negates it.
- `set -euo pipefail`: stop on error, error on unset variables, fail a pipeline if any part fails. Not a guarantee.
- `set -e` is ignored inside `if` conditions, after `||` and `&&`, and in command substitutions assigned with `local x=$(...)`.
- `while read` in a pipeline runs in a subshell: its variable changes are lost.
- Use `read -r` and `IFS=` to read lines literally.
- `trap 'cleanup' EXIT` runs on every exit; use `mktemp -d` for temporary files.
- `"$@"` keeps arguments intact; `$*` and unquoted `$@` re-split them.
- A subshell `( ... )` cannot change the parent's variables or directory; `source file` can.
- `printf '%s\n' "$x"` is safer than `echo` (which treats `-n` and escapes differently between shells).
- `command -v tool` tests whether a tool exists.
- `set -x` prints each command before it runs; set `PS4` to see file and line.

<a id="must-know-questions-3-star-short-answers"></a>

## Must-know questions (3-star short answers)

### V01 · Java

#### [JV1 · Language core and OOP traps](V01-java.md#jv1) (6)

**[JV1.1](V01-java.md#jv1-1)** What is the equals/hashCode contract, and what breaks if you override only one of them?

> **SHORT ANSWER**
>
> **Equal objects must have equal hash codes, so override both or neither.** `equals` must be reflexive, symmetric, transitive, consistent, and `false` for `null`. If you override only `equals`, equal objects usually get different hash codes, so `HashSet.contains` and `HashMap.get` miss them. If you override only `hashCode`, the bucket is found but `equals` still says "different". Build both from the same fields.

**[JV1.3](V01-java.md#jv1-3)** How do you design an immutable class in Java, and why do you need defensive copies?

> **SHORT ANSWER**
>
> **Make the class `final`, the fields `private final`, add no setters, and copy every mutable object that enters or leaves the class.** `final` only freezes the reference, not the object it points to, so a stored `List` or `Date` can still change from outside. Copy in the constructor, and return an immutable copy or view from getters. Immutable objects are thread-safe and safe as map keys. The price is extra allocation.

**[JV1.4](V01-java.md#jv1-4)** Why is String immutable, what is the string pool, and what does new String("a") == "a" return?

> **SHORT ANSWER**
>
> **`String` is immutable, so it can be pooled, cached, shared between threads and used as a map key. `new String("a") == "a"` is `false`.** Literals and compile-time constants are interned in the string pool, so equal literals are one object. `new String("a")` always creates a separate object, so `==` compares two references. Compare strings with `equals`. Use `StringBuilder` when you build text in a loop.

**[JV1.7](V01-java.md#jv1-7)** When do you choose an interface over an abstract class, and how does Java resolve the diamond problem with default methods?

> **SHORT ANSWER**
>
> **Use an interface for a capability or contract. Use an abstract class when subclasses share state or constructor logic.** Since Java 8 interfaces can have `default` and `static` methods, and since Java 9 `private` ones, but never instance fields. A class can implement many interfaces but extend one class. If two defaults clash, the class must override and can pick one with `A.super.m()`. A method from a class always beats an interface default.

**[JV1.9](V01-java.md#jv1-9)** What is type erasure, and what are its practical consequences?

> **SHORT ANSWER**
>
> **The compiler checks generics and then erases them: at run time `List<String>` and `List<Integer>` are both plain `List`, and casts appear where you read elements.** So you cannot write `new T()`, `new T[n]`, `instanceof List<String>` or `List<int>`. An unchecked cast can plant a wrong object that fails later with a `ClassCastException`, far from the mistake. Frameworks recover generic types from subclasses or fields through reflection.

**[JV1.11](V01-java.md#jv1-11)** Checked or unchecked exceptions? How do you design custom exceptions and translate them between layers?

> **SHORT ANSWER**
>
> **Use checked exceptions only when the caller can realistically recover. Use unchecked ones for programming errors and for failures the caller cannot fix.** Most modern code, including Spring and Hibernate, uses unchecked exceptions because checked ones leak implementation details and do not work with lambdas. Keep a small domain hierarchy with a message and a `cause`. At layer boundaries, translate low-level exceptions into domain ones and keep the original as the cause.

#### [JV2 · Collections and streams](V01-java.md#jv2) (9)

**[JV2.1](V01-java.md#jv2-1)** When would you use `ArrayList` and when `LinkedList`?

> **SHORT ANSWER**
>
> **Use `ArrayList` almost always.** Indexed access is O(1), appending is amortised O(1), and one contiguous array is friendly to the CPU cache.
>
> **`LinkedList` is O(1) to insert only after you already hold the position;** finding the position is O(n), every element is a separate node object, and traversal misses the cache. For queues use `ArrayDeque`.

**[JV2.2](V01-java.md#jv2-2)** How does `HashMap` resize, what are load factor and initial capacity, and how do you presize it?

> **SHORT ANSWER**
>
> **A `HashMap` starts with 16 buckets and doubles the table when the number of entries passes capacity × load factor (0.75 by default).** Doubling moves the entries into the new table, which costs O(n).
>
> **If you know the size, presize it:** `HashMap.newHashMap(expected)` (Java 19) or `new HashMap<>((int) (expected / 0.75f) + 1)`, to avoid repeated resizing.

**[JV2.3](V01-java.md#jv2-3)** How does `HashMap` handle collisions?

> **SHORT ANSWER**
>
> **Entries whose keys land in the same bucket form a chain.** Lookup goes to the bucket, then compares keys with `hashCode` and `equals` along the chain.
>
> **Since Java 8 a bucket with 8 or more entries becomes a red-black tree** (if the table has at least 64 buckets; otherwise the table resizes), so the worst case is O(log n), not O(n). The tree shrinks back at 6 entries.

**[JV2.4](V01-java.md#jv2-4)** What breaks when a `HashMap` key is mutable?

> **SHORT ANSWER**
>
> **The entry becomes unreachable.** The map stored the key in the bucket for its old hash code. After a field used by `hashCode` changes, `get` looks in a different bucket and returns `null`, yet the entry is still there, still counted in `size()` and still shown when you iterate.
>
> Use immutable keys: `String`, boxed numbers, records of immutable parts.

**[JV2.7](V01-java.md#jv2-7)** What are fail-fast and weakly consistent iterators, and why do you get `ConcurrentModificationException`?

> **SHORT ANSWER**
>
> **Iterators of `ArrayList`, `HashMap` and most classic collections are fail-fast.** The collection counts its structural changes (`modCount`); if the count differs from what the iterator expects, the next call throws `ConcurrentModificationException`. It is a best-effort bug detector, also for single-threaded code.
>
> **Remove during iteration with `iterator.remove()` or `removeIf`.** Concurrent collections have weakly consistent iterators that never throw and may or may not show later changes.

**[JV2.8](V01-java.md#jv2-8)** What is the difference between `Comparable` and `Comparator`, and what is the contract?

> **SHORT ANSWER**
>
> **`Comparable` is the natural order inside the class (`compareTo`). `Comparator` is an order you pass from outside,** so you can have many, and it works for classes you cannot change.
>
> **The contract:** antisymmetric, transitive, and ideally consistent with `equals` (`compare(a, b) == 0` iff `a.equals(b)`), because sorted collections use the order, not `equals`, to identify elements.

**[JV2.10](V01-java.md#jv2-10)** How do streams work: lazy evaluation, intermediate and terminal operations, short-circuiting?

> **SHORT ANSWER**
>
> **A stream is a lazy pipeline.** Intermediate operations (`filter`, `map`, `sorted`) only describe the work; nothing runs until a terminal operation (`collect`, `count`, `findFirst`, `forEach`) pulls the elements through, one at a time.
>
> **Short-circuit operations (`limit`, `findFirst`, `anyMatch`) stop early.** A stream can be consumed only once, and `sorted` or `distinct` are stateful: they need to see many elements.

**[JV2.11](V01-java.md#jv2-11)** Which collectors do you use most: `groupingBy`, `partitioningBy`, `toMap`, `teeing`?

> **SHORT ANSWER**
>
> **`groupingBy(classifier, downstream)` builds a `Map<K, List<T>>` (or any downstream result, such as `counting()` or `averagingInt`). `partitioningBy(predicate)` makes a map with the keys `true` and `false`. `toMap(key, value, merge)` builds a map, and throws `IllegalStateException` on a duplicate key unless you pass a merge function.** `teeing` runs two collectors over the same stream and combines the results.

**[JV2.12](V01-java.md#jv2-12)** When do parallel streams hurt?

> **SHORT ANSWER**
>
> **Parallel streams hurt on small data, cheap operations, boxed types, ordered or stateful operations, shared mutable state and blocking calls.** Splitting and merging cost more than the work. They all share the common `ForkJoinPool`, so one slow or blocking task stalls every other parallel stream and `CompletableFuture` in the JVM.
>
> Measure first. Use `parallel()` for large, CPU-bound, independent work on a good-to-split source (arrays, `ArrayList`, ranges).

#### [JV3 · Concurrency](V01-java.md#jv3) (11)

**[JV3.2](V01-java.md#jv3-2)** What does the Java Memory Model guarantee for `volatile`, and what does it not guarantee?

> **SHORT ANSWER**
>
> **`volatile` guarantees visibility and ordering, not atomicity of compound actions.** A write to a volatile field happens-before every later read of it, so the reader sees the new value and everything the writer did before that write. Reads and writes of `long` and `double` also become atomic.
>
> It does not make `count++` or check-then-act atomic, and it gives no mutual exclusion. Use it for flags and for publishing. Use atomics or a lock for read-modify-write.

**[JV3.3](V01-java.md#jv3-3)** What does happens-before mean, which rules create it, and why do compilers and CPUs reorder code?

> **SHORT ANSWER**
>
> **Happens-before is the memory model's visibility rule: if action A happens-before action B, then B sees everything A did.** Edges come from program order, monitor unlock then lock, volatile write then read, `Thread.start()`, `join()`, and the hand-offs in `java.util.concurrent` such as submit, `Future.get`, queue put and take.
>
> **Without an edge, a write and a read form a data race.** Compilers and CPUs may then reorder freely.

**[JV3.6](V01-java.md#jv3-6)** When would you choose `synchronized`, `ReentrantLock` or `StampedLock`?

> **SHORT ANSWER**
>
> **`synchronized` by default.** It is simple, block-scoped, released automatically, and well optimised by the JVM.
>
> **`ReentrantLock`** when you need `tryLock` with a timeout, interruptible waiting, fairness, several `Condition`s, or locking that does not follow block structure.
>
> **`StampedLock`** for read-mostly data with short reads: an optimistic read takes no lock. It is not reentrant and has no conditions.
>
> Move away from `synchronized` only when you can name the feature you miss.

**[JV3.7](V01-java.md#jv3-7)** How do atomic classes and CAS work, what is the ABA problem, and when is `LongAdder` better than `AtomicLong`?

> **SHORT ANSWER**
>
> **An atomic class does a read-modify-write with one hardware compare-and-swap (CAS) instruction.** `compareAndSet(expected, new)` changes the value only if it still equals `expected`, so you loop until it succeeds. No lock is held, so no thread can block the others.
>
> **CAS compares values, not history (ABA), and a hot `AtomicLong` makes every thread retry.** Use a stamp for ABA, and `LongAdder` for a counter that many threads increment.

**[JV3.8](V01-java.md#jv3-8)** What is safe publication, and how does immutability help?

> **SHORT ANSWER**
>
> **Safe publication means another thread sees a fully built object.** Hand it over through a happens-before edge: a `static` initialiser, a `volatile` or atomic field, a lock, a concurrent collection or queue, or a `final` field. Otherwise another thread may see the reference but stale or default field values.
>
> **An immutable object (all fields `final`, no `this` escape) is safe even without an edge, and it never needs a lock.**

**[JV3.9](V01-java.md#jv3-9)** What is a deadlock, how do you detect it, and how do you prevent it?

> **SHORT ANSWER**
>
> **A deadlock is a cycle of threads, each holding a lock the next one needs.** It needs four conditions together: mutual exclusion, hold and wait, no pre-emption, and circular wait. Break one of them. The usual fix is a global lock order.
>
> **Detect it with a thread dump** (`jcmd <pid> Thread.print`, which reports "Found one Java-level deadlock") or `ThreadMXBean.findDeadlockedThreads()`.

**[JV3.10](V01-java.md#jv3-10)** How does `ThreadPoolExecutor` work, and how do you size a pool?

> **SHORT ANSWER**
>
> **The pool runs a task on a core thread; when the core threads are busy it queues the task; when the queue is full it adds threads up to the maximum; then it rejects.** The five parameters are core size, maximum size, keep-alive, work queue and rejection handler.
>
> **Use a bounded queue.** `newFixedThreadPool` has an unbounded queue and `newCachedThreadPool` has no thread limit: both hide overload until memory or threads run out. Size by workload: about the core count for CPU-bound work, more for I/O-bound work.

**[JV3.11](V01-java.md#jv3-11)** How do `Future` and `CompletableFuture` differ, and how do you compose, handle errors and set timeouts?

> **SHORT ANSWER**
>
> **`Future` can only be waited for with a blocking `get()`. `CompletableFuture` lets you chain steps without blocking:** `thenApply` is map, `thenCompose` is flatMap (the step returns another future), `thenCombine` joins two independent futures.
>
> **Handle errors with `exceptionally` (recover) or `handle` (result or error), and bound the wait with `orTimeout` or `completeOnTimeout`.**

**[JV3.14](V01-java.md#jv3-14)** How do you build a producer-consumer pipeline with a `BlockingQueue`?

> **SHORT ANSWER**
>
> **Put a bounded `BlockingQueue` between the threads.** `put` blocks when the queue is full and `take` blocks when it is empty, so the queue does the waiting and gives you back-pressure: a fast producer is slowed down to the speed of the consumers.
>
> **Tell the consumers to stop with a poison pill** (a special item), one per consumer, or by shutting down the executor. The `put` to `take` hand-over is also a happens-before edge.

**[JV3.15](V01-java.md#jv3-15)** How does `ConcurrentHashMap` stay thread-safe, and what can go wrong inside `computeIfAbsent`?

> **SHORT ANSWER**
>
> **Reads are lock-free, and a write locks only one bin (the head node of one bucket), or uses CAS when the bin is empty.** Methods like `merge`, `compute` and `computeIfAbsent` are atomic for one key. A separate `get` then `put` is two steps and is not atomic.
>
> **The function you pass to `compute*` must be short, must not block, and must not touch the same map.** Updating other entries of the map from inside it can throw `IllegalStateException` ("Recursive update"), deadlock, or corrupt the result.

**[JV3.17](V01-java.md#jv3-17)** How are virtual threads scheduled, what is pinning, and when should you not use them?

> **SHORT ANSWER**
>
> **A virtual thread is a cheap Java thread that the JVM runs on a small pool of carrier (platform) threads.** When it blocks on I/O, a lock or `sleep`, it is unmounted and the carrier runs another virtual thread. You can have millions, so use one per task and never pool them.
>
> **They help blocking, I/O-bound code, not CPU-bound loops** (no time slicing). Pinning, where a blocked virtual thread keeps its carrier, is now rare: `synchronized` stopped pinning in Java 24, and native frames still pin.

#### [JV4 · JVM and performance](V01-java.md#jv4) (5)

**[JV4.1](V01-java.md#jv4-1)** What are the JVM memory areas and what lives where?

> **SHORT ANSWER**
>
> **The heap holds objects (young and old generation). Each thread has its own stack for frames and local variables. Metaspace holds class metadata in native memory. The code cache holds JIT-compiled code. Direct buffers and the JVM's own structures use native memory too.**
>
> The container limit covers all of these, not only the heap.

**[JV4.2](V01-java.md#jv4-2)** How do G1 and ZGC differ, and how do you diagnose long pauses?

> **SHORT ANSWER**
>
> **G1 splits the heap into regions and collects the ones with the most garbage first, mostly in short stop-the-world pauses aimed at a target (`-XX:MaxGCPauseMillis`). ZGC does almost all of its work concurrently with the application, so pauses stay very short and do not grow with heap size, at the cost of some CPU and memory.**
>
> **To diagnose a long pause, read the GC log** (`-Xlog:gc*`): find the pause type and cause, the heap before and after, and whether the pause is evacuation, remark or a full GC.

**[JV4.3](V01-java.md#jv4-3)** How do you find a memory leak in production?

> **SHORT ANSWER**
>
> **Confirm the leak first: the heap after each full GC keeps growing over hours.** Then take a heap dump (`jcmd <pid> GC.heap_dump file.hprof`), open it in Eclipse MAT or a similar tool, look at the dominator tree and the biggest retained sizes, and follow the path to the GC roots to see what holds the objects.
>
> Compare two dumps taken some time apart to see which class grows.

**[JV4.4](V01-java.md#jv4-4)** How do container memory and CPU limits affect the JVM?

> **SHORT ANSWER**
>
> **Modern JVMs read the container's cgroup limits.** Heap defaults to 25% of the memory limit (`-XX:MaxRAMPercentage` changes it), and `availableProcessors()` follows the CPU limit, which sizes the GC threads and the common `ForkJoinPool`.
>
> **Set the heap to a share of the limit (for example 60 to 75%)** and leave the rest for metaspace, thread stacks, direct memory and the JVM. With a heap near the limit the kernel kills the process (OOMKilled, exit 137).

**[JV4.7](V01-java.md#jv4-7)** How do you investigate a slow service or high CPU with JFR, thread dumps and profilers?

> **SHORT ANSWER**
>
> **Start with the symptom: high CPU, high latency with low CPU, or a hang.** High CPU: take 2 or 3 thread dumps (`jcmd <pid> Thread.print`) or a flame graph and look for the hot methods. Low CPU but slow: look for threads waiting on locks, I/O or pools (blocked and waiting states). **JFR (`jcmd <pid> JFR.start duration=60s filename=rec.jfr`) is safe in production** and records CPU, allocation, locks, GC and I/O.
>
> Async-profiler gives low-bias flame graphs for CPU, allocation and lock time.

#### [JV5 · Java 17 to 25](V01-java.md#jv5) (5)

**[JV5.1](V01-java.md#jv5-1)** What problems do records, sealed types and pattern matching solve? Show an exhaustive `switch`.

> **SHORT ANSWER**
>
> **Records remove the boilerplate of immutable data classes. Sealed types list every allowed subtype. Pattern matching tests and takes a value apart in one step.** Together they model "one of these shapes" as data, and the compiler checks that a `switch` over a sealed type covers every case, so no `default` is needed.
>
> Adding a new subtype later makes every incomplete `switch` fail to compile.

**[JV5.2](V01-java.md#jv5-2)** How does pattern matching work for `instanceof` and `switch`?

> **SHORT ANSWER**
>
> **`obj instanceof String s` tests the type and binds `s` in one step, with no cast.** In a `switch`, `case Integer i when i > 5 ->` matches by type and an extra condition (a guard); `case null` handles null explicitly. Record patterns such as `case Point(int x, int y)` take a record apart and can be nested.
>
> Order matters: a more general pattern before a specific one is a compile error (dominance).

**[JV5.3](V01-java.md#jv5-3)** What changed in your daily code between Java 8 and Java 21 or 25?

> **SHORT ANSWER**
>
> **Less boilerplate and more safety.** `var`, text blocks, switch expressions, records, sealed types, pattern matching, `List.of`/`Map.of`, `Stream.toList()`, the standard `HttpClient`, helpful NullPointerException messages and UTF-8 by default. **For concurrency:** virtual threads (21) and scoped values (25); `synchronized` no longer pins virtual threads (24).
>
> **For the platform:** modules and strong encapsulation (since 9 and 17), the Security Manager is gone, and ZGC and G1 improved. Library choice changed too: Jakarta EE namespaces, Spring Boot 3 and 4 need Java 17 or newer.

**[JV5.4](V01-java.md#jv5-4)** How do you choose a Java version for production, and what does LTS mean?

> **SHORT ANSWER**
>
> **Choose the newest LTS that your frameworks support, and plan the next upgrade.** Java 25 is the current LTS (September 2025); the earlier ones are 21, 17, 11 and 8. A non-LTS release such as 26 or 27 gets updates for only six months.
>
> **LTS means vendors provide security updates for years,** with different dates per vendor (Oracle, Eclipse Temurin, Amazon Corretto, Red Hat and others). Look up the vendor's own timeline before you promise a date.

**[JV5.6](V01-java.md#jv5-6)** What breaks when you migrate from Java 8 or 11 to 17, 21 or 25, and how do you do it safely?

> **SHORT ANSWER**
>
> **The common breakages are: strong encapsulation of JDK internals (`InaccessibleObjectException`, fix with libraries upgrades or `--add-opens`), removed modules and APIs (Java EE and CORBA in 11, Nashorn), old libraries and bytecode tools that cannot read new class files, and the `javax` to `jakarta` rename in Jakarta EE 9+ frameworks.**
>
> **Migrate in steps:** build and test on the new JDK, upgrade dependencies first, run `jdeps` and `jdeprscan`, fix warnings, then change the language level.

#### [JV6 · I/O, time, reflection and serialisation](V01-java.md#jv6) (2)

**[JV6.1](V01-java.md#jv6-1)** How do you handle money in Java, and what are the `BigDecimal` pitfalls?

> **SHORT ANSWER**
>
> **Never use `double` or `float` for money.** Use `BigDecimal` built from a `String` (or an integer count of the smallest unit), with an explicit scale and rounding mode.
>
> **Pitfalls:** `new BigDecimal(0.1)` carries the binary error; `equals` compares scale as well as value (`1.0` is not equal to `1.00`), so use `compareTo`; `divide` without a scale and rounding mode throws for non-terminating results such as 1/3.

**[JV6.2](V01-java.md#jv6-2)** What is the difference between `Instant`, `LocalDateTime`, `ZonedDateTime` and `OffsetDateTime`, and what are the DST traps?

> **SHORT ANSWER**
>
> **`Instant` is a moment on the UTC time line (use it for timestamps and storage). `LocalDateTime` is a wall-clock reading with no zone: it does not identify a moment. `ZonedDateTime` adds a region ID such as `Europe/Amsterdam` and its daylight-saving rules; `OffsetDateTime` adds only a fixed offset.**
>
> **DST traps:** a local time can fall in a gap (it does not exist) or an overlap (it happens twice). `plusDays(1)` keeps the wall-clock time, `plusHours(24)` keeps elapsed time.

#### [JV7 · Build and test tooling](V01-java.md#jv7) (3)

**[JV7.1](V01-java.md#jv7-1)** How do Maven and Gradle resolve dependency versions, and how do you diagnose a conflict?

> **SHORT ANSWER**
>
> **Maven picks the version that is nearest to your project in the dependency tree (the first declaration wins on a tie). Gradle picks the highest version requested anywhere in the graph.** You can force either: declare the version yourself (Maven `dependencyManagement`, Gradle constraints or `platform`).
>
> **Diagnose with `mvn dependency:tree -Dverbose` or `gradle dependencyInsight --dependency name`,** then align versions with a BOM, and enforce it with the Maven enforcer plugin or Gradle's strict versions.

**[JV7.3](V01-java.md#jv7-3)** JUnit 5 or TestNG: how do they differ?

> **SHORT ANSWER**
>
> **JUnit 5 (Platform, Jupiter, Vintage) has a modular design, `@ParameterizedTest`, nested tests, and an extension model that replaces runners and rules. TestNG has groups, data providers, test dependencies and XML-driven suites built in.**
>
> For new Java code, JUnit 5 is the default and is supported best by Spring Boot, IDEs and CI tools. TestNG remains common in existing codebases.

**[JV7.4](V01-java.md#jv7-4)** How do you use Mockito well: mock, spy, strict stubs, and when not to mock?

> **SHORT ANSWER**
>
> **A mock replaces a collaborator, and you stub its answers and verify its calls. A spy wraps a real object and lets you stub only some methods.** Use strict stubs (`MockitoExtension`) so unused stubbings fail the test.
>
> **Do not mock what you do not own (use an adapter or a fake), value objects, or the class under test. Too many mocks test the implementation, not the behaviour,** and break on every refactoring.

#### [JV8 · Java coding katas](V01-java.md#jv8) (6)

**[JV8.5](V01-java.md#jv8-5)** LRU cache with LinkedHashMap: build a fixed-size cache whose get and put run in O(1) and that removes the least recently used entry when it is full

> **SHORT ANSWER**
>
> **Use a `LinkedHashMap` created with `accessOrder = true` and override `removeEldestEntry` to return `size() > capacity`.**
>
> In access order every `get` and `put` moves the entry to the newest end, and the map drops the eldest entry after an insert.
>
> All operations are O(1) on average. The class is not thread-safe, not even for reads.

**[JV8.7](V01-java.md#jv8-7)** Multi-field Comparator with nulls and ties: sort people by last name, then first name, then age (oldest first), with missing values last and a fully deterministic order

> **SHORT ANSWER**
>
> **Chain `Comparator.comparing(key, keyComparator).thenComparing(...)` and wrap nullable keys in `nullsLast`.**
>
> Reverse a single key with `Comparator.reverseOrder()` for that key. Calling `reversed()` on the whole chain also moves the nulls.
>
> End with a unique key, so the order is total. `List.sort` is stable. Cost: O(n log n).

**[JV8.15](V01-java.md#jv8-15)** Expression evaluator with a sealed interface, records and a switch expression: model arithmetic as a closed type and evaluate it without a default branch

> **SHORT ANSWER**
>
> **Model the expression as a sealed interface with one record per kind of node, and evaluate it with a `switch` over the interface.** Because the interface is sealed, the compiler knows every case, so the switch needs no `default` and a new node type becomes a compile error until you handle it.
>
> Record patterns take the node apart in the `case` label.

**[JV8.19](V01-java.md#jv8-19)** CompletableFuture fan-out and fan-in with a timeout and a fallback: call three services in parallel and still answer when one hangs

> **SHORT ANSWER**
>
> **Start all calls at once, give each its own timeout with a fallback value, and wait for all with `allOf`.** `completeOnTimeout(value, time, unit)` turns a hung call into a default answer, and `exceptionally` turns an error into one.
>
> The total time is the slowest timeout, not the sum of the calls.

**[JV8.20](V01-java.md#jv8-20)** Retry with exponential backoff and jitter as a reusable wrapper: retry a flaky call, wait longer each time, and test it without sleeping

> **SHORT ANSWER**
>
> **Wait `random(0, min(cap, base * 2^attempt))` between attempts ("full jitter"), give up after a maximum number of attempts, and rethrow the last error.** Backoff avoids hammering a struggling service, and jitter stops many clients from retrying at the same moment.
>
> Inject the sleeper and the random source, so the test runs instantly and deterministically.

**[JV8.23](V01-java.md#jv8-23)** A memoizer with `ConcurrentHashMap` that computes each value once: cache an expensive function safely under many threads

> **SHORT ANSWER**
>
> **Store a `FutureTask` in the map with `putIfAbsent`, and let only the thread that won the race run it, outside the map.** Every other thread waits on the same future. The function runs once per key, and no user code runs under the map's internal lock.
>
> Calling an expensive or recursive function inside `computeIfAbsent` holds up other writers and can fail with "Recursive update".

### V13 · Algorithms and coding-round preparation

#### [AL1 · Complexity and collection costs](V13-algorithms.md#al1) (4)

**[AL1.1](V13-algorithms.md#al1-1)** What do Big-O, Big-Theta and Big-Omega mean, and how do worst-case, average-case and amortised cost differ?

> **SHORT ANSWER**
>
> **Big-O is an upper bound, Big-Omega is a lower bound, and Big-Theta is a tight bound that is both.** In an interview "O(n)" usually means the tight bound for a case you name.
>
> The cases are a separate idea. Worst case is the most expensive input, average case assumes a distribution of inputs, and amortised cost is the guaranteed average per operation over a whole sequence of operations.

**[AL1.3](V13-algorithms.md#al1-3)** ArrayList or LinkedList: what do they cost, and where does ArrayDeque fit?

> **SHORT ANSWER**
>
> **Use ArrayList by default, ArrayDeque for stacks and queues, and almost never LinkedList.** ArrayList has O(1) indexed access and amortised O(1) append, and one contiguous array is kind to the CPU cache. LinkedList is O(1) for insert and remove only after you hold the node; finding the position costs O(n). ArrayDeque gives O(1) at both ends.

**[AL1.4](V13-algorithms.md#al1-4)** Why is a HashMap lookup O(1) on average, and when is it not?

> **SHORT ANSWER**
>
> **A hash table is O(1) on average because a good hash spreads keys evenly, so each bucket holds only a few entries, and the table doubles before buckets get crowded.** It degrades when many keys share a bucket, for example with a poor `hashCode` or attacker-chosen keys. A plain chain then costs O(n). Since Java 8 a crowded bucket becomes a tree, which gives O(log n) for Comparable keys.

**[AL1.6](V13-algorithms.md#al1-6)** Which sorting algorithms should you know, what do Java and Python actually use, and does stability matter?

> **SHORT ANSWER**
>
> **Java sorts primitive arrays with dual-pivot quicksort and objects (also `List.sort` and `Collections.sort`) with TimSort, a stable merge sort. Python's `sorted` and `list.sort` use TimSort and are always stable.** All are O(n log n) in the worst case, and TimSort is O(n) on input that is already sorted. A sort is stable if equal keys keep their input order, which matters when you sort objects by one field.

#### [AL2 · Arrays, strings, hashing and prefix sums](V13-algorithms.md#al2) (6)

**[AL2.1](V13-algorithms.md#al2-1)** Two Sum: find the positions of two numbers in an array that add up to a given target

> **SHORT ANSWER**
>
> **Remember each value and its index in a hash map, and look up `target - x` for every new `x`.** If the complement was seen earlier, you have the pair. Look up before you store, so an element never pairs with itself.
>
> O(n) time, O(n) space. The brute force over all pairs is O(n²).

**[AL2.2](V13-algorithms.md#al2-2)** Group anagrams: split a list of words into groups of words that use exactly the same letters

> **SHORT ANSWER**
>
> **Give every word a canonical key that is the same for all its anagrams, then group the words by that key in a hash map.** The key is the sorted letters, or the count of each letter.
>
> O(n·k) time with letter counts (O(n·k log k) with sorting) and O(n·k) space, for n words of length k.

**[AL2.3](V13-algorithms.md#al2-3)** Product of array except self: for each position, compute the product of all the other elements, without division

> **SHORT ANSWER**
>
> **Multiply what lies left of each index by what lies right of it.** Fill the result with the left products in one pass, then sweep from the right with a running suffix product and multiply it in.
>
> O(n) time, O(1) extra space besides the result. There is no division, so zeros need no special case.

**[AL2.4](V13-algorithms.md#al2-4)** Longest consecutive sequence: find the length of the longest run of consecutive integers in an unsorted array

> **SHORT ANSWER**
>
> **Put every number in a hash set, and start counting only from numbers whose predecessor `x - 1` is missing.** From each such start, walk `x + 1`, `x + 2`, ... while the numbers are in the set.
>
> O(n) time, O(n) space. Each number is walked over at most once, so the inner loop is not quadratic.

**[AL2.5](V13-algorithms.md#al2-5)** Subarray sum equals K: count the contiguous subarrays of an integer array whose sum is exactly K

> **SHORT ANSWER**
>
> **Keep a running prefix sum and a hash map that counts how often each prefix sum has occurred.** A subarray ending here sums to `K` once for every earlier prefix equal to `prefix - K`. Seed the map with `{0: 1}`.
>
> O(n) time, O(n) space. It works with negative numbers, where a sliding window does not.

**[AL2.6](V13-algorithms.md#al2-6)** Maximum subarray: find the largest sum of any non-empty contiguous part of an integer array (Kadane's algorithm)

> **SHORT ANSWER**
>
> **Track the best sum of a subarray that ends at the current element: extend the previous one, or start again here.** `cur = max(x, cur + x)`, and the answer is the largest `cur` seen. Start from the first element, not from 0.
>
> O(n) time, O(1) space.

#### [AL3 · Two pointers and sliding window](V13-algorithms.md#al3) (4)

**[AL3.3](V13-algorithms.md#al3-3)** 3Sum: list every distinct triplet of values in an array that adds up to zero

> **SHORT ANSWER**
>
> **Sort the array, fix the first number, then run two pointers from both ends of the rest to find pairs that cancel it.** Skip equal values for the first number and after each hit, so no triplet repeats.
>
> O(n²) time, O(1) extra space apart from the sort and the output.

**[AL3.4](V13-algorithms.md#al3-4)** Container With Most Water: choose two vertical lines that hold the most water between them

> **SHORT ANSWER**
>
> **Start with the widest container and always move the pointer at the shorter line inwards.** The shorter line caps the height, so keeping it while the width shrinks can never give a bigger area.
>
> O(n) time, O(1) space.

**[AL3.5](V13-algorithms.md#al3-5)** Longest substring without repeating characters: find the length of the longest stretch of a string in which no character appears twice

> **SHORT ANSWER**
>
> **Slide a window and remember where each character last appeared.** When the new character is already inside the window, move the left edge just past its previous position.
>
> O(n) time, O(k) space for k distinct characters, which is O(1) for a fixed alphabet.

**[AL3.7](V13-algorithms.md#al3-7)** Minimum Window Substring: find the shortest part of one string that contains every character of another string, counting repeats

> **SHORT ANSWER**
>
> **Expand the right edge until the window covers all of `t`, then shrink from the left as far as possible, recording the smallest window each time.** Track coverage with a per-character `need` count and one `missing` counter.
>
> O(m + n) time, O(alphabet) space.

#### [AL15 · Round playbook and toolkit](V13-algorithms.md#al15) (4)

**[AL15.1](V13-algorithms.md#al15-1)** How do you approach a problem you have never seen?

> **SHORT ANSWER**
>
> **Follow a fixed routine: clarify, write examples, say the brute force, find its bottleneck, choose a data structure or pattern that removes it, code, test by hand, state the complexity.** The routine keeps you calm and shows your thinking, which is what the interviewer scores.
>
> **Say the brute force first, even if it is slow.** It proves you understand the problem and gives you a baseline to improve on.

**[AL15.2](V13-algorithms.md#al15-2)** What do you do when you are stuck?

> **SHORT ANSWER**
>
> **Stay in dialogue; do not go silent.** Say where you are stuck, return to a small example and work it by hand, try a simpler version of the problem (a smaller input, a sorted input, one dimension), and look at your brute force for repeated work.
>
> **Ask for a hint at a sensible moment, about three to five minutes after you stop making progress.** Take the hint, restate it in your own words, and continue.

**[AL15.3](V13-algorithms.md#al15-3)** How do you test your solution before saying you are done?

> **SHORT ANSWER**
>
> **Dry-run your code by hand on your own example, line by line, then on the edge cases.** Check empty input, one element, duplicates, negatives, the maximum size and "no answer". Write down variable values as you go.
>
> **Then state the time and space complexity.** Finding your own bug is a strong signal; being told about it is a weak one.

**[AL15.6](V13-algorithms.md#al15-6)** How do you spend the time in a 45-minute live round and in a 90-minute online assessment?

> **SHORT ANSWER**
>
> **Live round: about 5 minutes to clarify, 10 to agree an approach, 20 to code, 7 to test and 3 to wrap up.** Do not start coding before the approach is agreed, and keep 7 minutes for testing.
>
> **Online assessment: read all problems first, solve the easiest first, give each about 25 minutes, keep about 15 for the hardest and a final check.** Partial credit counts, so submit a working brute force if you run out of time.

### V14 · Shell scripting and Linux

#### [SH1 · Bash fundamentals](V14-shell.md#sh1) (4)

**[SH1.2](V14-shell.md#sh1-2)** Why do you quote variables, and what happens if you do not?

> **SHORT ANSWER**
>
> **Unquoted expansions are split into words on whitespace and then expanded as globs.** A file name with a space becomes two arguments, and a value such as `*` expands to every file in the directory. `"$var"` keeps it as exactly one word.
>
> **Quote every `$var`, `$(cmd)` and `$@`.** Leave quotes off only when you want splitting, and then say so in a comment.

**[SH1.6](V14-shell.md#sh1-6)** How do exit codes work, and what is the difference between `return` and `exit`?

> **SHORT ANSWER**
>
> **Every command returns an exit status 0 to 255; zero means success.** `$?` holds the last one. `if`, `&&` and `||` test it. `return n` leaves a function, `exit n` leaves the whole shell (or subshell).
>
> **In a pipeline the status is the last command's, unless `set -o pipefail` is on;** `${PIPESTATUS[@]}` holds all of them.

**[SH1.7](V14-shell.md#sh1-7)** What does `set -euo pipefail` do, and where does it fail?

> **SHORT ANSWER**
>
> **`-e` exits when a command fails, `-u` treats an unset variable as an error, and `-o pipefail` makes a pipeline fail if any command in it fails.** It catches many mistakes, but it is not a safety net.
>
> **Gaps:** `-e` is ignored in `if` conditions, in the left side of `&&` and `||`, and in `local x=$(failing)` (the status of `local` hides it). Failures in subshells and command substitutions may be lost, and `(( i++ ))` from 0 returns 1.

**[SH1.12](V14-shell.md#sh1-12)** How do you clean up with `trap`?

> **SHORT ANSWER**
>
> **`trap 'commands' EXIT` runs the commands whenever the script exits** (normal end, `exit`, a failure under `set -e`, or after a handled signal). Create temporary files with `mktemp` and remove them in the trap.
>
> **Also trap `INT` and `TERM` to exit cleanly** (`trap 'exit 130' INT TERM`), so the `EXIT` trap runs. `SIGKILL` cannot be trapped.

<a id="top-gotchas"></a>

## Top gotchas

### V01 · Java

#### [JV1 · Language core and OOP traps](V01-java.md#jv1)

[JV1.1](V01-java.md#jv1-1)

**Watch out.** A test with `assertEquals` passes without `hashCode`. Add a test that puts the object into a `HashSet` and looks it up.

[JV1.3](V01-java.md#jv1-3)

**Watch out.** A getter that returns the internal list or array undoes everything. Look for `return items;` in code review.

[JV1.7](V01-java.md#jv1-7)

**Watch out.** Adding a default method to a widely used interface can still clash with a method in someone's class or with another interface. Add defaults carefully.

[JV1.11](V01-java.md#jv1-11)

**Watch out.** Never write an empty `catch`. If you catch `InterruptedException` and do not rethrow it, restore the flag with `Thread.currentThread().interrupt()`.

#### [JV2 · Collections and streams](V01-java.md#jv2)

[JV2.1](V01-java.md#jv2-1)

**Watch out.** Saying "LinkedList is faster for insertion" without "once you hold the node" is the classic wrong answer.

[JV2.2](V01-java.md#jv2-2)

**Watch out.** Rehashing can pause a request in a latency-sensitive path. Presize caches and lookup tables at start-up.

[JV2.3](V01-java.md#jv2-3)

**Watch out.** Equal hash codes do not mean equal objects. `equals` decides.

[JV2.4](V01-java.md#jv2-4)

**Watch out.** A class that lets callers change fields used in `hashCode` while it sits in a hash collection is a latent bug.

[JV2.7](V01-java.md#jv2-7)

**Watch out.** Do not catch `ConcurrentModificationException` to "handle" it. Fix the iteration.

[JV2.8](V01-java.md#jv2-8)

**Watch out.** Return `Integer.compare`, never `a - b`.

[JV2.10](V01-java.md#jv2-10)

**Watch out.** Do not modify the source collection from inside the pipeline.

[JV2.11](V01-java.md#jv2-11)

**Watch out.** `toMap` also throws a `NullPointerException` on a null value.

[JV2.12](V01-java.md#jv2-12)

**Watch out.** "Just add `.parallel()`" is the wrong reflex. Benchmark with JMH on realistic data.

#### [JV3 · Concurrency](V01-java.md#jv3)

[JV3.2](V01-java.md#jv3-2)

**Watch out.** `volatile` on a reference does not make the object thread-safe. If several threads change a `volatile List`, the list itself must be thread-safe.

[JV3.3](V01-java.md#jv3-3)

**Watch out.** "I never saw it fail" is not evidence. x86 hides many races, ARM hardware (Apple silicon, AWS Graviton) is weaker, and the JIT only optimises hot code after warm-up. Adding `System.out.println` can even hide a race, because the stream takes a lock.

[JV3.6](V01-java.md#jv3-6)

**Watch out.** With `ReentrantLock` and `StampedLock`, a missing `unlock` in a `finally` block is the classic bug. With `StampedLock`, calling a method that locks again on the same thread is a self-deadlock, because it is not reentrant.

[JV3.7](V01-java.md#jv3-7)

**Watch out.** `if (counter.get() < max) counter.incrementAndGet();` is a race: the check and the update are two steps. Use `updateAndGet` or a CAS loop that includes the check.

[JV3.8](V01-java.md#jv3-8)

**Watch out.** Letting `this` escape in a constructor (starting a thread, registering a listener, storing `this` in a static field) breaks the final-field guarantee. Use a static factory method that finishes construction first.

[JV3.9](V01-java.md#jv3-9)

**Watch out.** A deadlock that happens once a month usually comes from a rare call order. Reading the lock order in the code review is cheaper than finding it in production.

[JV3.10](V01-java.md#jv3-10)

**Watch out.** A `CallerRunsPolicy` on a pool called from a request thread means the request thread runs the task. That is fine for back-pressure, but it can block an event loop or a server thread. Know who the caller is.

[JV3.11](V01-java.md#jv3-11)

**Watch out.** `thenApply(x -> slowBlockingCall(x))` runs on whichever thread completes the previous step, which may be a pool thread or the caller. Use `thenApplyAsync(f, myExecutor)` for blocking work.

[JV3.14](V01-java.md#jv3-14)

**Watch out.** An unbounded `LinkedBlockingQueue` turns a slow consumer into an `OutOfMemoryError` hours later. Bound it, or monitor its size.

[JV3.15](V01-java.md#jv3-15)

**Watch out.** Do the expensive work outside the map. Store a `CompletableFuture<V>` with `computeIfAbsent`, and complete it after you leave the function.

[JV3.17](V01-java.md#jv3-17)

**Watch out.** "Pool the virtual threads to limit concurrency" is the wrong reflex. A pool of virtual threads only re-creates the problem you wanted to avoid. Use a semaphore.

#### [JV4 · JVM and performance](V01-java.md#jv4)

[JV4.1](V01-java.md#jv4-1)

**Watch out.** "Set -Xmx to the container size" is a recipe for OOMKilled. Leave room for metaspace, stacks and direct memory.

[JV4.2](V01-java.md#jv4-2)

**Watch out.** Check CPU throttling in containers before you blame the collector: a throttled GC thread looks like a long pause.

[JV4.3](V01-java.md#jv4-3)

**Watch out.** Heap dumps contain passwords and personal data. Treat the file as sensitive.

[JV4.4](V01-java.md#jv4-4)

**Watch out.** Check `availableProcessors()` inside the container, not on your laptop. Thread pools sized from it change with the limit.

[JV4.7](V01-java.md#jv4-7)

**Watch out.** A profiler run on your laptop with different data and no load tells you little. Profile a production-like instance under load.

#### [JV5 · Java 17 to 25](V01-java.md#jv5)

[JV5.1](V01-java.md#jv5-1)

**Watch out.** A record is only shallowly immutable. A record with a `List` component needs `List.copyOf` in its compact constructor.

[JV5.2](V01-java.md#jv5-2)

**Watch out.** A `default` with a sealed hierarchy hides new subtypes. Keep it only for open hierarchies such as `Object`.

[JV5.4](V01-java.md#jv5-4)

**Watch out.** Quote dates only after checking the vendor page. Support timelines differ and change.

[JV5.6](V01-java.md#jv5-6)

**Watch out.** A green build on the new JDK is not enough. Run the integration tests and a load test: reflection and bytecode problems appear at run time.

#### [JV6 · I/O, time, reflection and serialisation](V01-java.md#jv6)

[JV6.1](V01-java.md#jv6-1)

**Watch out.** Round only at the end of a calculation and at the boundaries the business defines, not after every step.

[JV6.2](V01-java.md#jv6-2)

**Watch out.** A `LocalDateTime` in a database column of an international system is a bug waiting for the first user in another zone.

#### [JV7 · Build and test tooling](V01-java.md#jv7)

[JV7.1](V01-java.md#jv7-1)

**Watch out.** Excluding a transitive dependency to "fix" a conflict can hide a real incompatibility. Run the tests.

[JV7.4](V01-java.md#jv7-4)

**Watch out.** `verify(mock, times(n))` on everything makes tests brittle. Verify outcomes, not every call.

#### [JV8 · Java coding katas](V01-java.md#jv8)

[JV8.5](V01-java.md#jv8-5)

**Watch out.** Say "access order" out loud when you present the `LinkedHashMap` version. The most common bug is a cache that evicts in insertion order because the third constructor argument is `false`.

[JV8.7](V01-java.md#jv8-7)

**Watch out.** `reversed()` applies to everything built before it. Reverse one key by giving that key a reversed comparator, and keep `nullsLast` on the outside.

### V13 · Algorithms and coding-round preparation

#### [AL1 · Complexity and collection costs](V13-algorithms.md#al1)

[AL1.1](V13-algorithms.md#al1-1)

**Watch out.** Do not write O(2n) or O(n + 5); write O(n). Do not claim O(1) for a hash lookup without saying "on average". Small inputs follow other rules: the JDK sorts ranges of under about 44 elements with insertion sort, which is O(n^2), because the constants win there.

[AL1.3](V13-algorithms.md#al1-3)

**Watch out.** `push` adds at the head and `pop` removes from the head, while `offer` adds at the tail and `poll` removes from the head. If you mix `push` and `offer` on one deque, you get a surprising order. Pick one style per deque.

[AL1.4](V13-algorithms.md#al1-4)

**Watch out.** A mutable key that you change after insertion is lost. An `int[]` key uses identity hashing, so two arrays with equal content are different keys; use a `List<Integer>`, a record or an encoded string instead. If you override `equals`, override `hashCode` too.

[AL1.6](V13-algorithms.md#al1-6)

**Watch out.** `Arrays.sort(int[])` has no comparator and sorts ascending only. To sort descending, box the values to `Integer[]` or sort ascending and walk backwards.

#### [AL2 · Arrays, strings, hashing and prefix sums](V13-algorithms.md#al2)

[AL2.2](V13-algorithms.md#al2-2)

**Watch out.** Do not use the `int[]` or `char[]` itself as the key in Java. Arrays use identity `equals` and `hashCode`, so no two words would ever share a key, and every word would be its own group. In Python a list key fails loudly with `TypeError`; in Java it fails silently.

[AL2.5](V13-algorithms.md#al2-5)

**Watch out.** With a `Map<Long, Integer>`, every lookup key must be a `long`. A lookup with an `int` expression boxes to `Integer`, never matches a `Long` key, and silently returns the default.

#### [AL3 · Two pointers and sliding window](V13-algorithms.md#al3)

[AL3.3](V13-algorithms.md#al3-3)

**Watch out.** Compare `a[i]` with `a[i - 1]`, not with `a[i + 1]`: skipping the first copy of a value loses triplets that use it twice. Removing repeats with a `HashSet` of lists at the end also works, but it costs memory and ignores the sorted order.

[AL3.5](V13-algorithms.md#al3-5)

**Watch out.** The classic bug is `left = last[c] + 1` without the `max` or the `last[c] >= left` test. It passes the easy examples and fails on `abba` and `tmmzuxt`.

[AL3.7](V13-algorithms.md#al3-7)

**Watch out.** Check `need[c] > 0` before you decrement it, and use `while`, not `if`, for the shrink step. With `if`, you shrink only once per new character and miss shorter windows.

#### [AL15 · Round playbook and toolkit](V13-algorithms.md#al15)

[AL15.2](V13-algorithms.md#al15-2)

**Watch out.** Silence for several minutes is the thing interviewers remember. Narrate even small steps.

[AL15.6](V13-algorithms.md#al15-6)

**Watch out.** Reading the statement carelessly (a constraint, "return the index" versus "return the value") is the most expensive mistake of all.

### V14 · Shell scripting and Linux

#### [SH1 · Bash fundamentals](V14-shell.md#sh1)

[SH1.2](V14-shell.md#sh1-2)

**Watch out.** ShellCheck reports unquoted expansions as SC2086. Treat it as an error.

[SH1.7](V14-shell.md#sh1-7)

**Watch out.** Copying `set -euo pipefail` into a script does not make it correct. Test the failure paths.

[SH1.12](V14-shell.md#sh1-12)

**Watch out.** `trap "rm -rf $tmp" EXIT` with double quotes expands `$tmp` immediately: if it was empty, you run `rm -rf ""`; if it was `/`, worse. Use single quotes and set `tmp` first.

<a id="last-24-hours"></a>

## Last 24 hours

- Re-say the ten short answers you missed most often, aloud.
- Re-read the cheat sheets of the two topics the job posting names most.
- Prepare three stories (a hard problem, a disagreement, a failure) in 90 seconds each.
- Write down five questions to ask the interviewer.
- Test your setup: camera, microphone, editor with no autocomplete, a working JDK and Python.
- Stop studying 2 hours before bed. Sleep matters more than one more question.
- On the day: clarify before you code, think aloud, state complexity, test with an example.
