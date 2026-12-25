# JVQ · Self-check quiz
RATING: 2
DEPTH: Take this cold at the end of the Java volume and again a week later. Each question is one fact you should be able to say in a sentence; target at least 16 correct out of 20, and re-read the linked full answer for every miss.

## Notes
This quiz samples the whole Java volume: language basics, collections and streams, concurrency, the JVM, modern Java, and the library traps. Cover the short answer, say yours aloud, then compare. Score 1 for correct without notes. Anything below 16 means you should repeat the weakest topic before moving on.

Use it as a diagnostic too: the topic of each miss tells you which chapter to review first. The linked questions hold the full reasoning and the code.

CHEAT:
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

## Questions
### 1. ★★★ What is the contract between `equals` and `hashCode`?
KEYWORDS: equals, hashcode, contract, hash collections, override
> **If two objects are equal, they must return the same `hashCode`.** The reverse is not required. Override both together, using the same fields, or hash-based collections will not find your objects.

If you override `equals` but not `hashCode`, two equal objects usually land in different buckets, so `HashMap.get` and `HashSet.contains` return the wrong answer. `hashCode` must also stay the same while the object is in a collection.

### 2. ★★ Why is `String` immutable, and what is the string pool?
KEYWORDS: string, immutability, string pool, intern, thread safety
> **Because a `String` never changes, it can be shared safely, cached (hash code), used as a map key and passed between threads.** Literals are stored once in the string pool, so `"a" == "a"` is true, while `new String("a") == "a"` is false.

Immutability also makes strings safe for security-sensitive values such as class names and file paths, because nobody can change them after a check. Use `equals` to compare content and `StringBuilder` to build text in a loop.

### 3. ★★★ Is Java pass-by-value or pass-by-reference?
KEYWORDS: pass by value, reference, method arguments, parameters
> **Always pass-by-value.** For an object, the value that is copied is the reference. A method can change the object it points to, but it cannot make the caller's variable point somewhere else.

A swap method for two `Integer` variables does not work, which proves it. Changing a field of a passed object is visible to the caller, because both references point to the same object. Reassigning the parameter inside the method is not.

### 4. ★★ Why can `Integer a == Integer b` be true for 100 and false for 1000?
KEYWORDS: integer cache, boxing, equals, autoboxing, ==
> **`Integer.valueOf` caches the values -128 to 127, so boxing them gives the same object, and `==` compares references.** Outside that range each boxing creates a new object. Compare boxed numbers with `equals`.

Unboxing a `null` `Integer` throws a `NullPointerException`, a second trap of autoboxing. Prefer primitives for arithmetic and loops.
Autoboxing hides this trap: the same code works in a small test and fails with real values, so never compare boxed numbers with `==`.


### 5. ★★ What is the difference between checked and unchecked exceptions?
KEYWORDS: checked exception, unchecked exception, runtimeexception, exception design
> **Checked exceptions (subclasses of `Exception`, not `RuntimeException`) must be caught or declared; unchecked ones (`RuntimeException` and `Error`) need not be.** Use checked for recoverable conditions the caller can handle, unchecked for programming errors and for failures the caller cannot fix.

Many modern libraries (Spring) wrap checked exceptions into unchecked ones, so business code stays free of `throws` clauses. Never swallow an exception with an empty `catch`.

### 6. ★★★ What are the default capacity and load factor of a `HashMap`, and when does it resize?
KEYWORDS: hashmap, capacity, load factor, resize
> **16 buckets and load factor 0.75.** When the number of entries passes capacity times load factor (12 at first), the table doubles and the entries are redistributed. Presize with `HashMap.newHashMap(n)` when you know the size.

A bucket with 8 or more entries turns into a tree if the table has at least 64 buckets.
Resizing is expensive because every entry is rehashed, so a map that grows during request handling can cause a latency spike at the moment of the resize.

SEE: JV2.2, JV2.3

### 7. ★★★ What happens if a `HashMap` key is mutated after insertion?
KEYWORDS: mutable key, hashmap, hashcode, lost entry
> **The entry becomes unreachable by key.** It was stored in the bucket for the old hash code; after the change `get` looks in another bucket and returns `null`. The entry still counts in `size()`. Use immutable keys.

The same happens with a `HashSet` element and with the ordering fields of a `TreeMap` key.
The only safe design is an immutable key class, for example a record of immutable components, so the hash code can never change while the key is in the map.

SEE: JV2.4

### 8. ★★★ How do you remove items from a list while iterating?
KEYWORDS: concurrentmodificationexception, iterator remove, removeif, fail-fast
> **Use `Iterator.remove()` or `list.removeIf(predicate)`.** Calling `list.remove` inside a for-each loop changes the modification count behind the iterator's back, so the next step throws `ConcurrentModificationException`.

`CopyOnWriteArrayList` and `ConcurrentHashMap` iterate safely during changes, with weaker guarantees about what the iteration sees.
Under the hood the enhanced for loop uses an iterator, and the list's own `remove` invalidates it, which is why the failure appears on the next iteration.

SEE: JV2.7

### 9. ★★ Why is comparing with `a - b` in a comparator wrong?
KEYWORDS: comparator, integer overflow, compare, subtraction
> **Subtraction overflows for large values and gives the wrong sign.** `Integer.MAX_VALUE - (-1)` is negative. Use `Integer.compare(a, b)` or `Comparator.comparingInt`.

A broken comparator can make `List.sort` fail with "Comparison method violates its general contract!".
A correct comparator is antisymmetric and transitive, and the factory methods `Comparator.comparing` and `thenComparing` give you that without hand-written arithmetic.

SEE: JV2.8

### 10. ★★ What happens when `Collectors.toMap` meets a duplicate key?
KEYWORDS: tomap, duplicate key, merge function, collectors
> **It throws `IllegalStateException`.** Pass a merge function as the third argument (`Integer::sum`, or `(a, b) -> a`) to decide what to do. Use `groupingBy` when a key can have several values.

`toMap` also throws a `NullPointerException` for a `null` value and returns a `HashMap` with no order guarantee.
In practice `toMap` is for unique keys and `groupingBy` for one-to-many data; the exception message names the duplicate key, which helps you find the bad row.

SEE: JV2.11

### 11. ★★★ What does `volatile` guarantee, and what does it not?
KEYWORDS: volatile, visibility, ordering, atomicity, happens-before
> **It guarantees visibility and ordering for that variable: a write happens-before later reads.** It does not make compound actions atomic: `count++` is read, add, write, and can lose updates. Use `AtomicInteger`, `LongAdder` or a lock.

It suits flags and the safe publication of an immutable object.
Visibility means other threads see the new value; ordering means writes made before the volatile write are visible to a thread that reads it afterwards, which is why it can publish an object safely.

SEE: JV3.2

### 12. ★★★ In which order does a `ThreadPoolExecutor` use its threads and queue?
KEYWORDS: threadpoolexecutor, core pool size, queue, maximum pool size, rejection
> **Core threads first, then the queue, then extra threads up to the maximum, then rejection.** Extra threads appear only when the queue is full, so an unbounded queue means the maximum size never matters.

`Executors.newFixedThreadPool` uses an unbounded queue; build the pool yourself with a bounded queue and a rejection policy.
Because extra threads appear only after the queue is full, a pool with two core threads and an unbounded queue never grows, and slow tasks simply queue up until memory runs out.

SEE: JV3.10

### 13. ★★★ What is the difference between `thenApply` and `thenCompose`?
KEYWORDS: completablefuture, thenapply, thencompose, flatmap
> **`thenApply` maps the result with a plain function (like `map`). `thenCompose` is for a function that returns another `CompletableFuture`, and it flattens it (like `flatMap`).** With `thenApply` you would get a nested future.

`thenCombine` joins two independent futures, and `exceptionally` or `handle` deals with errors.
A typical use is chaining dependent calls: fetch a user, then compose a call that fetches that user's orders, without blocking a thread in between.

SEE: JV3.11

### 14. ★★★ How many virtual threads should you use, and how do you limit concurrency?
KEYWORDS: virtual threads, semaphore, thread per task, pooling, pinning
> **One virtual thread per task, never pooled.** Limit the load on a downstream resource with a `Semaphore`, not with a pool size. Virtual threads help blocking I/O work, not CPU-bound loops.

Since Java 24, `synchronized` no longer pins the carrier thread; native frames still do.
A thousand virtual threads waiting for a slow service still overload it, so the number of permits should match what the downstream service can take.

SEE: JV3.17

### 15. ★★★ What are the four conditions of a deadlock, and what is the usual fix?
KEYWORDS: deadlock, lock ordering, coffman conditions, circular wait
> **Mutual exclusion, hold and wait, no pre-emption and circular wait.** The usual fix removes circular wait with a global lock order; `tryLock` with a timeout is the alternative. Detect with `jcmd <pid> Thread.print`.

Thread dumps list "Found one Java-level deadlock" with the threads and locks involved.
Breaking any one of the four conditions prevents deadlock, but in code the practical choices are a lock order, a timeout, or removing the shared lock altogether.

SEE: JV3.9

### 16. ★★★ The heap after each full GC keeps growing. What does that mean and what do you do?
KEYWORDS: memory leak, heap after gc, heap dump, dominator tree
> **It means a leak: objects stay reachable and cannot be collected.** Take a heap dump (`jcmd <pid> GC.heap_dump`), open it in Eclipse MAT, and follow the biggest retained sizes to the GC root that holds them.

Enable `-XX:+HeapDumpOnOutOfMemoryError`, and treat the dump as sensitive data.
Also read the allocation rate and pause times in the GC log, because heavy allocation without a leak looks different: the heap after each collection stays flat.

SEE: JV4.3

### 17. ★★ What is the difference between `ClassNotFoundException` and `NoClassDefFoundError`?
KEYWORDS: classnotfoundexception, noclassdeffounderror, classloader, classpath
> **`ClassNotFoundException` is a checked exception when you load a class by name and it is not found. `NoClassDefFoundError` is an error: the class was present at compile time but is missing at run time, or its static initialiser failed earlier.** Look for an earlier `ExceptionInInitializerError`.

Both usually come from the class path or a version conflict.
The first line of the stack trace is often misleading; read the 'Caused by' chain and the earlier log lines to find the real problem, such as a missing JAR.

SEE: JV4.6

### 18. ★★★ Which Java releases are LTS, and what are the final versus preview features?
KEYWORDS: lts, java 25, preview, structured concurrency, scoped values
> **LTS: 8, 11, 17, 21 and 25; Java 27 is out but not LTS.** Final: records, sealed classes, pattern matching for `switch`, virtual threads, scoped values (25). Still preview: structured concurrency.

Use the newest LTS your frameworks support.
Say 'final' or 'preview' for every feature you mention; mixing the two up is the most common slip in this topic, and interviewers notice it.

SEE: JV5.4, JV5.5

### 19. ★★★ How do you handle money in Java?
KEYWORDS: bigdecimal, money, double, compareto, rounding
> **Use `BigDecimal` built from a `String` (or integer cents), with an explicit scale and `RoundingMode`.** Never `double`. Compare with `compareTo`, because `equals` also compares the scale (`1.0` is not `1.00`).

`divide` without a scale throws for non-terminating results such as 1/3.
Round only where the business rules say so, usually at the end of a calculation, and store the value in a database `NUMERIC` column, never in a floating-point type.

SEE: JV6.1

### 20. ★★ How does Maven choose a version when two dependencies need different ones, and how do you find out?
KEYWORDS: maven, gradle, dependency mediation, dependency tree, bom
> **Maven takes the version nearest to your project in the dependency tree; Gradle takes the highest.** Find it with `mvn dependency:tree -Dverbose` or `gradle dependencyInsight`, and fix it with a BOM or a managed version.

Symptoms of a conflict are `NoSuchMethodError` or `ClassNotFoundException` at run time.
To pin the choice, declare the version yourself in dependency management or import a BOM, and add the enforcer plugin so that a conflict breaks the build.

SEE: JV7.1

## Practice
**Take it twice.** Cold at the end of week 2, then again one week later. Log the score and the topics of the misses in the tracker. Done when two runs in a row score at least 16.

## Further reading
- [Java SE 25 API documentation](https://docs.oracle.com/en/java/javase/25/docs/api/index.html) - the reference behind every answer
- [Java Tutorials](https://docs.oracle.com/javase/tutorial/) - the language and core libraries, lesson by lesson
- [dev.java](https://dev.java/learn/) - the official learning site for modern Java

