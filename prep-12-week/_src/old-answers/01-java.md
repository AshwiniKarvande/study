# 8.1 Java

## 1. What does the Java Memory Model guarantee for `volatile`, and what does it not?

> **Guarantees visibility and ordering.** A write to a `volatile` field *happens-before* every later read of that field, so the reader sees the new value and also everything the writer did before it. Reads and writes of `long` and `double` become atomic.
> **Does not guarantee atomicity of compound actions** (`count++`, check-then-act) or mutual exclusion.
> Use it for flags and for publishing an immutable reference. Use `AtomicInteger`, `LongAdder` or a lock for read-modify-write.

Without `volatile`, a thread may keep a stale copy of a field in a register or CPU cache, and the compiler and CPU may reorder instructions. The Java Memory Model (JMM) defines **happens-before** edges that say what one thread is guaranteed to see of another thread's actions.

**What `volatile` gives you**
- **Visibility.** Once thread A writes a volatile field, any thread that later reads it sees that value or a newer one.
- **Ordering.** Ordinary writes made before the volatile write cannot be moved after it, and ordinary reads after a volatile read cannot be moved before it. So a thread that reads the new value also sees the earlier ordinary writes.
- **Atomic single access.** A plain `long` or `double` may be read half-written on some JVMs. A volatile one cannot.

**What it does not give you**
- **Atomic read-modify-write.** `count++` is read, add, write. Two threads can both read 5 and both write 6.
- **Mutual exclusion.** Nothing stops two threads running the same block at once.
- **Consistency across several fields.** Each volatile access is atomic by itself, not a group of them.

EXAMPLE: A stop flag is a correct use because one thread writes and others only read. A counter is a wrong use because the update is a read-modify-write.

```java
class Worker implements Runnable {
    private volatile boolean running = true;   // correct: a single writer flips it
    void stop() { running = false; }
    public void run() { while (running) { doWork(); } }
}

class Counter {
    private volatile int count;                // wrong for counting
    void inc() { count++; }                    // lost updates under contention
    // fix: AtomicInteger.incrementAndGet(), LongAdder.increment(), or synchronized
}
```

WATCH: Double-checked locking for a lazy singleton only works if the field is `volatile`. Without it another thread can see a non-null reference to a half-constructed object.

## 2. When would you choose `synchronized`, `ReentrantLock` or `StampedLock`?

> **`synchronized` by default.** Simple, block-scoped, released automatically, and well optimised by the JVM.
> **`ReentrantLock`** when you need `tryLock` with a timeout, interruptible waiting, fairness, several `Condition`s, or locking that does not follow block structure.
> **`StampedLock`** for read-mostly data with short reads: optimistic reads take no lock. It is not reentrant and has no conditions.

Start with `synchronized` and move only when you can name the feature you are missing. Prefer higher-level tools first (`ConcurrentHashMap`, atomics, immutable objects).

| Feature | `synchronized` | `ReentrantLock` | `StampedLock` |
|---|---|---|---|
| Release | Automatic at end of block | Manual, in `finally` | Manual, in `finally` |
| Reentrant | Yes | Yes | No (a second acquire by the same thread deadlocks) |
| Timeout or interruptible | No | `tryLock(timeout)`, `lockInterruptibly()` | Try and timed variants |
| Fairness option | No | Yes (costs throughput) | No |
| Conditions | One wait set (`wait`/`notify`) | Many `Condition` objects | None |
| Read/write modes | No | Via `ReentrantReadWriteLock` | Built in, plus optimistic read |
| Virtual threads | Pinned on JDK 21 to 23, fixed in 24 | Never pinned | Never pinned |

EXAMPLE: A point that is read often and moved rarely. The optimistic read takes no lock and falls back to a real read lock only if a writer got in between.

```java
class Point {
    private final StampedLock sl = new StampedLock();
    private double x, y;

    double distanceFromOrigin() {
        long stamp = sl.tryOptimisticRead();      // no lock taken
        double cx = x, cy = y;
        if (!sl.validate(stamp)) {                // a writer intervened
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

WATCH: With `ReentrantLock` and `StampedLock`, a missing `unlock` in a `finally` block is the classic bug. `synchronized` cannot have it.

## 3. How does `ConcurrentHashMap` stay thread-safe, and what can go wrong inside `computeIfAbsent`?

> **Reads are lock-free** (volatile reads). **Writes** use a CAS to insert into an empty bin and a `synchronized` lock on the first node of the bin otherwise, so only writers to the same bin contend. Resizing is shared between threads, and `size()` uses striped counters.
> **`computeIfAbsent` runs your function while holding the bin lock.** Slow or blocking code stalls other writers. Touching the same map from inside can livelock or throw `IllegalStateException("Recursive update")`. Keep the function short and free of I/O.

**How it works (Java 8 and later)**
- The table is an array of bins. An empty bin is filled with a compare-and-swap, with no lock.
- A non-empty bin is updated while holding `synchronized` on its head node. Different bins never block each other.
- Reads take no lock. Node values and `next` pointers are volatile.
- A long bin (8 or more nodes, table of 64 or more) becomes a red-black tree.
- When the table grows, threads that touch the map help to move bins.
- `size()` adds up striped counters and is only an estimate while updates are running.
- No `null` keys or values, so `get` returning `null` always means absent.

**What goes wrong in `computeIfAbsent`**
- The function is atomic with respect to that key, but it runs under the bin lock. A slow call (HTTP, JDBC) blocks all other updates to that bin, including unrelated keys that share it.
- Modifying the same map inside the function is forbidden. On older JDKs it can loop forever. Newer ones sometimes detect it and throw.
- Taking another lock inside the function risks deadlock with a thread that holds that lock and calls into the map.

EXAMPLE: Cache a slow remote lookup without running it under the bin lock. Store a future, and do the slow work after the cheap insert.

```java
ConcurrentHashMap<String, CompletableFuture<Price>> cache = new ConcurrentHashMap<>();

CompletableFuture<Price> price(String sku) {
    CompletableFuture<Price> existing = cache.get(sku);
    if (existing != null) return existing;
    CompletableFuture<Price> mine = new CompletableFuture<>();
    existing = cache.putIfAbsent(sku, mine);
    if (existing != null) return existing;      // another thread is loading it
    try {
        mine.complete(loadFromRemote(sku));     // slow work, outside any map lock
    } catch (Exception e) {
        cache.remove(sku, mine);                // do not cache failures
        mine.completeExceptionally(e);
    }
    return mine;
}
```

## 4. How are virtual threads scheduled, what is pinning, and when should you not use them?

> **Scheduling.** The JVM runs virtual threads on a small `ForkJoinPool` of carrier (platform) threads, one per CPU by default. When a virtual thread blocks on I/O, `sleep` or a `java.util.concurrent` lock, it is unmounted, its stack is kept on the heap, and the carrier runs something else.
> **Pinning.** The virtual thread stays stuck to its carrier while blocked. On JDK 21 to 23 this happens inside `synchronized`. It still happens with a native frame on the stack and during class initialisation.
> **Do not use them** for CPU-bound work (no time slicing), do not pool them, and watch limited resources such as DB connections.

**Details**
- One virtual thread per task is the intended model. They are cheap (a few KB), so create millions and never pool them. Limit concurrency to a downstream resource with a `Semaphore`, not with pool size.
- **Pinning in practice.** If a virtual thread blocks while pinned, the carrier blocks too. With few carriers, a handful of pinned threads can freeze the service. JDK 24 (JEP 491) removed the `synchronized` case. Find the rest with the JFR event `jdk.VirtualThreadPinned` (older JDKs also had `-Djdk.tracePinnedThreads`).
- **CPU-bound work.** There is no time slicing. A virtual thread that computes for a long time keeps its carrier, and many such threads starve the others. Use a bounded platform-thread pool for CPU work.
- **Other cautions.** Heavy `ThreadLocal` use multiplies memory with millions of threads (prefer `ScopedValue`, final in JDK 25). The database pool becomes the new bottleneck, since 10,000 virtual threads still share, say, 20 connections. Thread dumps from `jcmd Thread.dump_to_file` show virtual threads, while a plain `jstack` does not.

EXAMPLE: One virtual thread per task. The blocking calls are fine here because they unmount the thread.

```java
try (var executor = Executors.newVirtualThreadPerTaskExecutor()) {
    List<Future<Customer>> futures = ids.stream()
        .map(id -> executor.submit(() -> customerClient.fetch(id)))   // blocking HTTP call
        .toList();
    for (var f : futures) results.add(f.get());
}   // close() waits for all tasks
```

## 5. Which executor does `CompletableFuture` use by default, and why does that matter?

> **`ForkJoinPool.commonPool()`** for the `*Async` methods that are not given an executor. (If the machine has fewer than 2 CPUs, a new thread per task is used instead.)
> It matters because the pool is **small (cores − 1), shared across the whole JVM** (with parallel streams), and meant for short CPU tasks. Blocking calls in it starve everything else. Pass your own executor (or virtual threads) for I/O.

**Details**
- `supplyAsync(supplier)` and `runAsync(runnable)` use the common pool. Pass an `Executor` as the second argument to use your own.
- Non-async methods (`thenApply`, `thenAccept`) run on the thread that completes the future, or on the calling thread if it is already complete. The `*Async` variants hop to the executor. Be aware which thread your lambda runs on.
- **Starvation.** Four cores give a pool of three workers. Three blocked HTTP calls stop every other `CompletableFuture` and parallel stream in the application.
- **Lost context.** MDC (log correlation), the `SecurityContext` and the current transaction are thread-bound and do not follow the work to another thread. Wrap the executor (for example Spring's `DelegatingSecurityContextExecutor` or a task decorator) to propagate them.
- Add `orTimeout` / `completeOnTimeout` so a stuck dependency cannot hang the pipeline, and handle errors with `exceptionally` or `handle`.

EXAMPLE: Bad and good side by side.

```java
// Bad: blocking JDBC call on the shared common pool
CompletableFuture.supplyAsync(() -> repo.findSlow(id));

// Better: dedicated executor for blocking I/O, with a timeout
var io = Executors.newVirtualThreadPerTaskExecutor();   // or a bounded ThreadPoolExecutor
CompletableFuture.supplyAsync(() -> repo.findSlow(id), io)
                 .thenApplyAsync(this::toDto, io)
                 .orTimeout(2, TimeUnit.SECONDS);
```

## 6. How do G1 and ZGC differ, and how do you diagnose long pauses?

> **G1** (default): region-based, mostly stop-the-world young and mixed collections that aim for a pause target (default 200 ms). Good throughput, fine for most services.
> **ZGC**: nearly all work is concurrent, pauses stay around a millisecond whatever the heap size, at some cost in throughput and CPU. Generational mode is the default since JDK 23.
> **Diagnose** by turning on GC logs (`-Xlog:gc*,safepoint`), checking what the long pause was (type, cause, user/sys/real time), then JFR. Rule out CPU throttling and swapping before blaming the collector.

| | G1 | ZGC (generational) |
|---|---|---|
| Pause time | Tens to hundreds of ms, grows with live set | Typically under 1 ms, independent of heap size |
| Throughput | Higher | A few percent lower (load barriers) |
| Memory and CPU | Lower overhead | Needs headroom (more memory, more CPU for concurrent work) |
| Tuning | `MaxGCPauseMillis`, region size, IHOP | Mostly set the heap and leave it |
| Choose when | General services, batch, small to mid heaps | Latency-critical services, very large heaps |

**Diagnosing a long pause, in order**
1. **Is it GC at all?** Compare the pause in the GC log with the latency spike. Check the safepoint log too, since time-to-safepoint is not GC.
2. **Read the pause line.** Type (Young, Mixed, Full, Remark), cause (`G1 Evacuation Pause`, `Humongous Allocation`, `Metadata GC Threshold`, `Allocation Failure`) and the timings. `real` much larger than `user+sys` points to CPU starvation, container throttling or swapping.
3. **Look for the usual causes.** Full GCs (heap too small or leak), humongous allocations (objects over half a G1 region), evacuation failure, a very high allocation rate, or an oversized live set.
4. **Use tools.** JFR (`jdk.GarbageCollection`, `jdk.GCPhasePause`), a GC log viewer, and `jcmd <pid> GC.heap_info`.
5. **Fix at the cause.** Cut allocation, raise the heap or region size, break up huge arrays, give the container more CPU, or move to ZGC when pauses must stay tiny.

EXAMPLE: Flags for a first investigation.

```
java -Xlog:gc*,safepoint:file=gc.log:time,uptime,level,tags:filecount=5,filesize=20m \
     -XX:StartFlightRecording=filename=rec.jfr,settings=profile  -jar app.jar
```

## 7. How do you find a memory leak in production?

> **Confirm** that the heap after each full GC keeps rising (or container memory rises with a flat heap, which is a native leak). **Capture** two class histograms or a heap dump from one instance, plus a JFR recording with `OldObjectSample`. **Analyse** in Eclipse MAT: dominator tree and path to GC roots. **Fix, then verify** the old-gen floor stays flat.

**Steps**
1. **Prove it is a leak.** Plot the memory used right after GC (the "live set"). A rising floor is a leak, while a sawtooth with a flat floor is just allocation. If container RSS rises while the heap is flat, suspect native memory (direct buffers, thread stacks, metaspace).
2. **Make evidence cheap and safe.** Run with `-XX:+HeapDumpOnOutOfMemoryError -XX:HeapDumpPath=/dumps`. To inspect a live instance, take it out of rotation and run `jcmd <pid> GC.heap_dump /tmp/h.hprof` (it pauses the JVM and the file is as big as the heap).
3. **Compare over time.** `jcmd <pid> GC.class_histogram` twice, ten minutes apart. The class whose instance count keeps growing is the suspect.
4. **Find who holds it.** Open the dump in Eclipse MAT. Use *Leak Suspects*, the *dominator tree* and *Path to GC Roots (exclude weak references)*. JFR's `jdk.OldObjectSample` with path-to-gc-roots does this with low overhead on a running service.
5. **Native leaks.** Start with `-XX:NativeMemoryTracking=summary` and compare with `jcmd <pid> VM.native_memory summary.diff`.
6. **Fix and prove it.** Redeploy and check the floor stays flat across several GC cycles.

**Usual culprits:** unbounded caches and static maps, listeners or callbacks never removed, `ThreadLocal` values in pooled threads, per-request objects kept in a metrics registry (high-cardinality tags), classloader leaks on redeploy, and unclosed streams or connections.

EXAMPLE: An in-memory cache keyed by request ID with no eviction. The histogram shows `byte[]` and `CacheEntry` counts growing every minute, and MAT's dominator tree shows one `static Map` retaining 70% of the heap. The fix is a bounded cache (Caffeine with `maximumSize` and `expireAfterWrite`).

## 8. What problems do records, sealed types and pattern matching solve? Give an exhaustive `switch`.

> **Records** remove the boilerplate for immutable data carriers (constructor, accessors, `equals`, `hashCode`, `toString`).
> **Sealed types** restrict who can implement an interface, so the compiler knows every case.
> **Pattern matching** replaces `instanceof` plus cast and lets `switch` take apart records.
> Together they model a closed set of alternatives, and **adding a new case turns every non-exhaustive `switch` into a compile error**.

**Problems solved**
- **Boilerplate and mutability.** A record is a final class with final fields. Compact constructors validate input.
- **Open hierarchies.** A normal interface can be implemented by anyone, so a `switch` over it always needs a `default` that hides missed cases. A `sealed` interface lists its `permits`.
- **Cast chains.** `if (o instanceof A) ((A) o).x()` becomes `if (o instanceof A a) a.x()`. Switch patterns add guards (`when`) and record deconstruction.

EXAMPLE: A payment result as a closed set of alternatives. There is no `default`. If someone adds `Refunded`, this method no longer compiles until it handles it.

```java
sealed interface PaymentResult permits Approved, Declined, Pending {}
record Approved(String authCode, BigDecimal amount) implements PaymentResult {}
record Declined(String reason) implements PaymentResult {}
record Pending(String reference) implements PaymentResult {}

String describe(PaymentResult r) {
    return switch (r) {
        case Approved(var code, var amount)            -> "Approved " + amount + " (" + code + ")";
        case Declined(var reason) when reason.isBlank() -> "Declined";
        case Declined(var reason)                      -> "Declined: " + reason;
        case Pending p                                 -> "Pending " + p.reference();
    };
}
```

SAY: "I use sealed interfaces with records for results and events, so the compiler tells me every place that must change when a new case appears. That is safer than an enum plus a `default` branch."

## 9. What breaks when a `HashMap` key is mutable?

> If a field used by `hashCode()` changes after the key is inserted, the entry sits in the **old bucket** while lookups go to the **new bucket**. `get`, `containsKey` and `remove` miss it, the entry cannot be reached but still uses memory (a leak), and the same logical key can be inserted twice.
> **Fix:** use immutable keys (`String`, records, value objects), or remove the entry before changing the key and re-insert afterwards.

**Why:** `HashMap` picks the bucket from `hashCode()` at insertion time. It does not recompute the hash later.

**Typical real-world cases**
- A key class with a mutable field in `hashCode`/`equals` that someone later updates (a `List` as a key).
- A JPA entity whose `hashCode` uses the generated ID. The ID is `null` before `persist` and set after, so an entity added to a `HashSet` before saving is lost afterwards. Base `equals`/`hashCode` on a business key or stay with a constant `hashCode`.

EXAMPLE:

```java
class Key { String name; Key(String n){name=n;}
    @Override public boolean equals(Object o){ return o instanceof Key k && k.name.equals(name); }
    @Override public int hashCode(){ return name.hashCode(); } }

Map<Key, String> map = new HashMap<>();
Key k = new Key("a");
map.put(k, "value");
k.name = "b";                      // hash changes after insertion
map.get(k);                        // normally null: looks in the bucket for "b"
map.get(new Key("a"));             // null: right bucket, but equals() now fails
map.size();                        // 1: the entry is still there, unreachable
```

## 10. How does `HashMap` handle collisions?

> The key's hash selects a **bucket** (`(n-1) & hash`, with the high bits mixed in). Entries in the same bucket form a **linked list**. Since Java 8, a bucket with 8 or more entries (when the table has at least 64 slots) is converted to a **red-black tree**, which turns the worst case from O(n) to O(log n).
> The table doubles when it is 75% full.

**Details**
- **Hash spreading.** `h ^ (h >>> 16)` mixes high bits into the low bits, because the table size is a power of two and only the low bits pick the bucket.
- **Lookup.** Find the bucket, compare hashes first, then `equals`. Treeified buckets order by hash, then by `compareTo` when the keys are `Comparable`, so give your keys a good `hashCode`.
- **Treeify and untreeify.** At 8 nodes, a small table (under 64) resizes instead of treeifying. Trees shrink back to lists at 6 nodes.
- **Resize.** At load factor 0.75 the table doubles and each entry goes to the same index or to `index + oldCapacity`. Size the map up front (`new HashMap<>(expected / 0.75 + 1)`) to avoid resizes.
- **Attack angle.** Deliberate collisions turned the old list into a CPU attack. The tree bin limits that.
- **Not thread-safe.** Concurrent writes can lose entries. On old JDKs concurrent resize could loop forever. Use `ConcurrentHashMap`.

## 11. What is safe publication, and how does immutability help?

> **Safe publication** means making an object reachable by other threads in a way that gives them a happens-before edge, so they see its fully constructed state. Do it through a `volatile` or `final` field, a lock, a static initializer, or a concurrent collection.
> **Immutability helps** because `final` fields of a properly constructed object are visible to every thread, even if the reference was published carelessly.

**The problem.** Thread A writes `holder = new Holder(42)` into a plain field. Thread B may read the reference but still see `value == 0`, because the writes to the object's fields and the write to the reference can be reordered or not yet visible.

**Safe ways to publish**
- Initialise it in a **static initializer** (class loading is synchronised).
- Store the reference in a **`volatile` field** or an `AtomicReference`.
- Store it in a **`final` field** of a properly constructed object.
- Publish through a lock (`synchronized`, `Lock`) or a **thread-safe collection** (`ConcurrentHashMap`, `BlockingQueue`).

**Why immutability makes this easy.** The JMM gives `final` fields a freeze at the end of the constructor, provided `this` does not escape during construction. Any thread that sees the reference then sees the final fields correctly, with no extra synchronisation. This is why `String`, records and well-built value objects are safe to share.

EXAMPLE: A broken lazy singleton and two fixes.

```java
// Broken: another thread can see a non-null 'instance' with uninitialised fields
class Config { private static Config instance;
    static Config get() { if (instance == null) instance = new Config(); return instance; } }

// Fix 1: initialisation-on-demand holder (class loading provides the happens-before)
class Config { private static class Holder { static final Config INSTANCE = new Config(); }
    static Config get() { return Holder.INSTANCE; } }

// Fix 2: volatile field (also needed for double-checked locking)
private static volatile Config instance;
```

WATCH: Do not let `this` escape in a constructor (starting a thread or registering a listener from it). That breaks the `final` field guarantee.

## 12. When do parallel streams hurt?

> They hurt when the work is **blocking or I/O-bound** (it starves the shared common pool), when the data is **small or cheap per element** (splitting costs more than it saves), when the source **splits badly** (`LinkedList`, `Stream.iterate`), when operations are **order-dependent** (`limit`, `findFirst`, `sorted`), or when lambdas **share mutable state**. Measure with JMH before you use one.

**Why each case hurts**
- **Shared pool.** Parallel streams run on `ForkJoinPool.commonPool()`, shared with `CompletableFuture` and every other parallel stream. One slow I/O stream slows unrelated requests.
- **Overhead.** Splitting, scheduling and merging cost microseconds. Under a few thousand cheap elements the sequential loop wins.
- **Poor sources.** `ArrayList`, arrays and ranges split evenly. Linked structures and `iterate` do not.
- **Ordering.** Ordered terminal operations make threads wait for each other.
- **Shared state.** `forEach(list::add)` on a non-thread-safe list loses elements. Use `collect`.
- **Boxing.** `Stream<Integer>` allocates heavily. Prefer `IntStream`.
- **Containers.** With 1 or 2 CPUs there is nothing to parallelise.

**Use one when:** the work is CPU-bound, the data set is large, the source splits well, and every operation is stateless and non-interfering. For I/O fan-out, use virtual threads or an explicit executor instead.

EXAMPLE:

```java
// Hurts: HTTP calls on the common pool, 3 workers on a 4-core box
orders.parallelStream().map(o -> pricingClient.fetch(o)).toList();

// Wrong: shared mutable state
List<Order> out = new ArrayList<>();
orders.parallelStream().filter(Order::isOpen).forEach(out::add);   // race

// Fine: CPU-bound, large, array-backed, stateless
long hits = Arrays.stream(bigArray).parallel().filter(Main::expensiveTest).count();
```

## 13. How do `ClassNotFoundException` and `NoClassDefFoundError` differ?

> **`ClassNotFoundException`** is a checked *exception* thrown when your code asks to load a class by name (`Class.forName`, `loadClass`, reflection, JDBC driver lookup) and the classloader cannot find it.
> **`NoClassDefFoundError`** is an *error* thrown by the JVM when a class that was present at compile time is missing at runtime during normal linking (`new Foo()`), **or when its static initialiser failed earlier**.

**Common causes and fixes**
- **Missing or wrong-scope dependency.** `provided` or `test` scope, a thin jar missing its libraries, or a shading mistake. Check the runtime classpath with `mvn dependency:tree`.
- **Version conflicts.** Two versions of a library, and the one loaded lacks a class.
- **Classloader boundaries.** A class visible to one loader (web app, plugin) but not to another.
- **Failed static initialiser.** The first failure is an `ExceptionInInitializerError`. Later uses give `NoClassDefFoundError: Could not initialize class X`. Search the logs for the *first* error.

**How to diagnose:** run with `-verbose:class` to see what loads and from where, and read the full stack trace and cause chain.

EXAMPLE:

```java
Class.forName("com.acme.MissingDriver");   // ClassNotFoundException, you asked by name
new LegacyHelper().run();                   // NoClassDefFoundError if the class file is gone at runtime
```

## 14. How do container memory and CPU limits affect the JVM?

> **Memory.** The JVM reads the container limit, but the default max heap is only **25%** of it. Set `-XX:MaxRAMPercentage` (about 70 to 75). The process also needs metaspace, thread stacks, code cache and direct buffers, so heap = limit leads to **OOMKilled** (exit 137) with no Java error.
> **CPU.** The JVM sizes GC and compiler threads and `availableProcessors()` from the CPU limit. A tight limit causes **CFS throttling** (latency spikes, slow warm-up). With under 2 CPUs or under about 1.8 GB, the JVM treats the machine as "client class" and picks SerialGC instead of G1.

**Memory details**
- **Total footprint** = heap + metaspace + code cache + thread stacks (about 1 MB per platform thread) + direct and native memory + GC structures. Leave 25% to 30% of the limit for the non-heap part.
- **Two different out-of-memory events.** `java.lang.OutOfMemoryError: Java heap space` in the log means the heap is too small or there is a leak. `OOMKilled` in `kubectl describe pod` means the kernel killed the process for exceeding the container limit.
- **Settings.** `-XX:MaxRAMPercentage=75`, optionally `-XX:InitialRAMPercentage`, and `-XX:+ExitOnOutOfMemoryError` so Kubernetes restarts a broken pod.

**CPU details**
- A limit of 1.5 CPUs gives `availableProcessors() = 2`. Common pool parallelism, GC threads and JIT threads scale from that.
- **Throttling.** CPU limits are enforced per 100 ms period. A multi-threaded JVM at startup or during GC can spend its quota early and then be frozen for the rest of the period. Watch `container_cpu_cfs_throttled_periods_total`. Many teams set a CPU request and no CPU limit for latency-sensitive Java services.
- **Warm-up.** JIT compilation needs CPU, so a low limit means slow startup, which is why you want a startup probe.

EXAMPLE: A pod with `limits.memory: 1Gi` and the default 25% heap gets a 256 MB heap and fails under load with heap errors. Setting `-XX:MaxRAMPercentage=75` gives about 768 MB heap and leaves about 256 MB for everything else.

## 15. What changed in your daily code between Java 8 and Java 21 or 25?

> **Language:** `var`, switch expressions, text blocks, records, sealed classes, pattern matching for `instanceof` and `switch`, record patterns.
> **Libraries:** `List.of`/`Map.of`, `Stream.toList()`, the `HttpClient`, sequenced collections, stream gatherers.
> **Runtime:** virtual threads (21), generational ZGC, `ScopedValue` and flexible constructor bodies (25), better GC and startup. **25 is the current LTS.**

| Version | What you use day to day |
|---|---|
| 9 to 11 | `List.of`, `Map.of`, `var` (10), `String` helpers (`isBlank`, `strip`, `lines`, `repeat`), standard `HttpClient` (11), Java Flight Recorder in OpenJDK |
| 12 to 17 | Switch expressions, text blocks, records, `instanceof` patterns, sealed classes, `Stream.toList()`, helpful `NullPointerException` messages |
| 18 to 21 | Pattern matching for `switch`, record patterns, **virtual threads**, **sequenced collections** (`getFirst`, `reversed`), generational ZGC |
| 22 to 25 | Unnamed variables `_`, **stream gatherers** (24), class-file and FFM APIs, **`ScopedValue`**, flexible constructor bodies, module imports and compact source files (25), no pinning in `synchronized` (24) |

EXAMPLE: The same code, old and new.

```java
// Java 8
String label;
switch (order.getStatus()) {
    case NEW:  label = "New"; break;
    case PAID: label = "Paid"; break;
    default:   label = "Other";
}
List<String> names = orders.stream().map(Order::getName).collect(Collectors.toList());

// Java 21+
var label = switch (order.status()) {
    case NEW  -> "New";
    case PAID -> "Paid";
    default   -> "Other";
};
var names = orders.stream().map(Order::name).toList();
record Order(String name, Status status) {}
```

**Where it changes design, not only syntax:** records and sealed types for domain results, virtual threads in place of reactive code for blocking I/O, and `ScopedValue` instead of `ThreadLocal` for request context. Mention one or two you actually use.
