# JV3 · Concurrency
RATING: 3
DEPTH: The most heavily probed Java topic in senior interviews: expect several questions with live follow-ups. Know the memory model, locks, thread pools, CompletableFuture and virtual threads in depth, and be able to code a producer-consumer pipeline.

## Notes
Every concurrency bug comes from one of three problems. **Atomicity**: a read-modify-write is really several steps. **Visibility**: one thread does not see another thread's write. **Ordering**: the compiler or the CPU runs steps in a different order than you wrote them. Each tool in this topic fixes some of these problems. Name the problem first, then pick the tool.

### What each tool gives you
| Tool | Atomic | Visible and ordered | Excludes others |
|---|---|---|---|
| `volatile` field | one read or one write | yes | no |
| `synchronized`, `Lock` | the whole block | yes | yes |
| `Atomic*`, `LongAdder` | one variable | yes | no, it is lock-free |
| `final` field | not needed | yes, after the constructor | not needed |
| Immutable object, or data kept in one thread | not needed | by safe publication | not needed |

### The ladder of choices
Climb only as high as you must.
1. **Do not share.** Use local variables, or keep data inside one thread.
2. **Share immutable data.** Records and objects with only `final` fields need no lock if you publish them safely.
3. **Hand data over.** An executor or a `BlockingQueue` moves work between threads and gives you a happens-before edge.
4. **Use concurrent collections and atomics** for shared maps and counters.
5. **Use a lock** for an invariant that spans several fields. Start with `synchronized`.
6. **Use `volatile` or `VarHandle`** for flags and expert code only.

### Choosing an executor
| Need | Use | Be careful about |
|---|---|---|
| CPU-bound tasks | Fixed pool, about one thread per core | Do not mix in blocking calls |
| Many blocking I/O tasks | One virtual thread per task, a `Semaphore` to limit | CPU-bound work gets no benefit |
| Bounded work with back-pressure | `ThreadPoolExecutor`, bounded queue, rejection policy | The queue of `newFixedThreadPool` is unbounded |
| Divide and conquer | `ForkJoinPool` | The common pool is shared by the whole JVM |
| Delayed or periodic work | `ScheduledThreadPoolExecutor` | One slow task delays the others |

### Where Java 25 and later stand
These points were checked on openjdk.org and in the JDK 25 Javadoc.
- Virtual threads are final since Java 21. `synchronized` stopped pinning them in Java 24 (JEP 491).
- Scoped values are final in Java 25 (JEP 506).
- Structured concurrency is still a preview API: fifth preview in Java 25, sixth in 26, seventh in 27 (JEP 533).
- Since Java 25, `CompletableFuture` async methods without an executor always use the common pool.
- `Thread.stop()` always throws `UnsupportedOperationException`.

### Traps to remember
- A test that passes proves little. Races depend on timing, on the CPU (x86 hides more than ARM) and on the JIT.
- An unbounded queue hides overload until memory runs out. An unbounded thread count does the same.
- A lock protects data, not code. Every access to the shared state must use the same lock.
- Blocking inside a pool that other tasks depend on can stall the whole pool, with no lock involved.

EXAMPLE: Two threads each run `balance++` 100,000 times. The total is often well below 200,000, because `balance++` is read, add, write, and both threads can read the same value. Making the field `volatile` does not help, because visibility is not the problem. `AtomicLong`, `LongAdder` or `synchronized` fix it.

WATCH: Do not answer "it depends" to a concurrency question. Say which problem you are solving (atomicity, visibility, ordering, exclusion, limiting load) and then name the tool for it.

CHEAT:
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

## Questions
### 1. ★★ What are the Java thread states, and how do `Thread`, `Runnable` and `Callable` differ?
KEYWORDS: thread states, Thread.State, BLOCKED, WAITING, Runnable, Callable, Future, thread lifecycle
> **A thread is `NEW`, `RUNNABLE`, `BLOCKED`, `WAITING`, `TIMED_WAITING` or `TERMINATED`.** `BLOCKED` means waiting to enter a `synchronized` block. `WAITING` and `TIMED_WAITING` mean waiting for another thread (`wait`, `join`, `park`, `sleep`).
> **`Runnable` is a task that returns nothing. `Callable` returns a value and may throw a checked exception.** `Thread` is only the worker that runs a task: give tasks to an executor instead of extending `Thread`.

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

EXAMPLE: The program below drives threads into `BLOCKED`, `WAITING` and `TIMED_WAITING` and checks each state. It polls with a deadline, so it cannot hang. The `Callable` that throws an `IOException` shows how a checked exception reaches the caller.

```java run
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

WATCH: `RUNNABLE` does not mean "using CPU". A thread blocked in a native socket read is reported as `RUNNABLE` in a thread dump. When you read a dump, look at the top stack frame, not only at the state.
SEE: JV3.5, JV3.9
READ: [Thread.State Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.State.html) · [Java Tutorials: Concurrency](https://docs.oracle.com/javase/tutorial/essential/concurrency/)

### 2. ★★★ What does the Java Memory Model guarantee for `volatile`, and what does it not guarantee?
KEYWORDS: volatile, visibility, ordering, happens-before, JMM, atomicity, double-checked locking
> **`volatile` guarantees visibility and ordering, not atomicity of compound actions.** A write to a volatile field happens-before every later read of it, so the reader sees the new value and everything the writer did before that write. Reads and writes of `long` and `double` also become atomic.
> It does not make `count++` or check-then-act atomic, and it gives no mutual exclusion. Use it for flags and for publishing. Use atomics or a lock for read-modify-write.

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

EXAMPLE: A stop flag is a correct use, because one thread writes and the others only read. A counter is a wrong use, because the update is a read-modify-write. The program prints how many updates the volatile counter lost, but asserts only what is always true.

```java run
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

**Follow-ups to expect**
- Is `volatile` enough for a counter? No. `count++` loses updates. Use `AtomicInteger`, `LongAdder` or a lock.
- Why does double-checked locking need `volatile`? Without it the reference can become visible before the fields of the new object, so a thread may use a half-built object.
- `volatile` or `synchronized`? `volatile` gives visibility and ordering for one variable and never blocks. `synchronized` also gives mutual exclusion and makes a group of actions atomic.

WATCH: `volatile` on a reference does not make the object thread-safe. If several threads change a `volatile List`, the list itself must be thread-safe.
SAY: "`volatile` fixes visibility and ordering, not atomicity. For a counter I would use `LongAdder` or `AtomicLong`."
SEE: JV3.3, JV3.7, JV3.8
READ: [JLS 17.4 The Java Memory Model](https://docs.oracle.com/javase/specs/jls/se25/html/jls-17.html) · [Using JDK 9 Memory Order Modes (Doug Lea)](https://gee.cs.oswego.edu/dl/html/j9mm.html)

### 3. ★★★ What does happens-before mean, which rules create it, and why do compilers and CPUs reorder code?
KEYWORDS: happens-before, JMM, data race, reordering, memory barrier, sequential consistency, store buffer
> **Happens-before is the memory model's visibility rule: if action A happens-before action B, then B sees everything A did.** Edges come from program order, monitor unlock then lock, volatile write then read, `Thread.start()`, `join()`, and the hand-offs in `java.util.concurrent` such as submit, `Future.get`, queue put and take.
> **Without an edge, a write and a read form a data race.** Compilers and CPUs may then reorder freely.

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

```java run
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

**Follow-ups to expect**
- What is the difference between a data race and a race condition? A data race is a memory-model term: unordered conflicting accesses. A race condition is a logic bug that depends on timing. You can have one without the other.
- Does `synchronized` give visibility as well as exclusion? Yes. The unlock-then-lock edge makes everything done inside the block visible to the next thread that locks the same monitor.
- Is `Thread.sleep()` a happens-before edge? No. A test that sleeps and then "works" is only lucky.

WATCH: "I never saw it fail" is not evidence. x86 hides many races, ARM hardware (Apple silicon, AWS Graviton) is weaker, and the JIT only optimises hot code after warm-up. Adding `System.out.println` can even hide a race, because the stream takes a lock.
SEE: JV3.2, JV3.8, JV3.21
READ: [JLS chapter 17: Threads and Locks](https://docs.oracle.com/javase/specs/jls/se25/html/jls-17.html) · [Memory Consistency Properties in java.util.concurrent](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/package-summary.html) · [Java Memory Model Pragmatics (Shipilev)](https://shipilev.net/blog/2014/jmm-pragmatics/)

### 4. ★ What is false sharing, and how do you avoid it?
KEYWORDS: false sharing, cache line, cache coherence, padding, Contended, LongAdder, performance
> **False sharing is when threads write to different variables that sit on the same CPU cache line, so the line bounces between cores.** The code is correct but slow, because every write invalidates the other core's copy.
> Keep hot variables that different threads write on separate cache lines: pad them, space array slots apart, keep state per thread (as `LongAdder` does), or use the JDK-internal `@Contended`.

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

```java run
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

WATCH: Measure before you pad (JMH, or a profiler). Padding costs memory, and it does nothing for contention on one shared variable.
SEE: JV3.7
READ: [Striped64 source in OpenJDK (padding with @Contended)](https://github.com/openjdk/jdk/blob/jdk-25-ga/src/java.base/share/classes/java/util/concurrent/atomic/Striped64.java)

### 5. ★★ How does `synchronized` work (monitor, reentrancy, what it locks), and why must `wait()` be called in a loop?
KEYWORDS: synchronized, monitor, intrinsic lock, reentrant, wait, notify, notifyAll, spurious wakeup
> **Every object has a monitor. `synchronized` takes it on entry and releases it on exit, even when an exception is thrown.** One thread holds it at a time, the same thread may enter again (reentrancy), and unlock-then-lock is a happens-before edge, so changes are visible.
> **Call `wait()` in a `while` loop that rechecks the condition**, because a thread can wake up spuriously or find that the condition changed again. Hold the monitor, and prefer `notifyAll()`.

**What gets locked.** A `synchronized` instance method locks `this`. A `static synchronized` method locks the `Class` object. A block locks the object in the parentheses. These are different monitors, so an instance method and a static method do not exclude each other.

**Reentrancy.** The monitor remembers its owner and a hold count. A thread that already owns it can enter again without blocking. That is why a `synchronized` method can call another `synchronized` method of the same object, or `super.method()`, without deadlocking on itself.

**Classic mistakes**
- Locking on an object that changes, such as a field you later reassign, or on `new Object()` created per call. Nothing is excluded.
- Locking on a `String` literal or a boxed `Integer`. Other code may share the same object.
- Locking on `this` when outside code can also lock it. A private lock object is safer.

**wait and notify.** You must own the monitor, or you get `IllegalMonitorStateException`. `wait()` releases the monitor and joins the wait set. After it wakes up it must get the monitor back before it returns. A thread leaves the wait set because of `notify`, `notifyAll`, an interrupt, a timeout, or a spurious wake-up, which the JLS (17.2.1) permits. So always write `while (!condition) wait();`, and test the condition and call `wait` inside the same `synchronized` block. Otherwise a notification can arrive between the test and the wait and be lost.

`notify()` wakes one arbitrary waiter. If producers and consumers wait on the same monitor, it can wake the wrong kind, and nobody makes progress. `notifyAll()` is the safe default. A `ReentrantLock` with two `Condition` objects (`notFull`, `notEmpty`) avoids waking the wrong threads.

Since JDK 24 a virtual thread that waits in `wait()` or blocks to enter a monitor is unmounted (JEP 491). Before JDK 24 it kept its carrier thread. In new code, prefer a `BlockingQueue` over hand-written wait and notify.

EXAMPLE: A bounded buffer with `wait` and `notifyAll`, the classic whiteboard exercise. The checks at the end show reentrancy and the exception for a thread that does not own the monitor.

```java run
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

WATCH: With `if` instead of `while`, the buffer breaks as soon as there are two consumers. Both wake up after one `notifyAll()`, the first takes the item, and the second calls `remove()` on an empty queue. The bug does not need a spurious wake-up.
SEE: JV3.6, JV3.14
READ: [JLS 17.2 Wait Sets and Notification](https://docs.oracle.com/javase/specs/jls/se25/html/jls-17.html) · [JEP 491: Synchronize Virtual Threads without Pinning](https://openjdk.org/jeps/491)

### 6. ★★★ When would you choose `synchronized`, `ReentrantLock` or `StampedLock`?
KEYWORDS: synchronized, ReentrantLock, StampedLock, ReadWriteLock, tryLock, Condition, optimistic read, fairness
> **`synchronized` by default.** It is simple, block-scoped, released automatically, and well optimised by the JVM.
> **`ReentrantLock`** when you need `tryLock` with a timeout, interruptible waiting, fairness, several `Condition`s, or locking that does not follow block structure.
> **`StampedLock`** for read-mostly data with short reads: an optimistic read takes no lock. It is not reentrant and has no conditions.
> Move away from `synchronized` only when you can name the feature you miss.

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

EXAMPLE: A point that is read often and moved rarely.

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

```java run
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

**Follow-ups to expect**
- Is `ReentrantLock` faster than `synchronized`? Not by default. They perform alike in most programs. Choose by features.
- Why must `unlock()` be in `finally`? If the code throws, the lock would stay held forever. `synchronized` releases itself, so it cannot have this bug.
- When would you use a read-write lock? When reads are many, long and common, and writes are rare. Often an immutable snapshot behind a `volatile` reference is simpler.

WATCH: With `ReentrantLock` and `StampedLock`, a missing `unlock` in a `finally` block is the classic bug. With `StampedLock`, calling a method that locks again on the same thread is a self-deadlock, because it is not reentrant.
SEE: JV3.5, JV3.9, JV3.17
READ: [ReentrantLock Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/locks/ReentrantLock.html) · [StampedLock Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/locks/StampedLock.html)

### 7. ★★★ How do atomic classes and CAS work, what is the ABA problem, and when is `LongAdder` better than `AtomicLong`?
KEYWORDS: atomic, cas, compare-and-set, aba problem, longadder, atomiclong, lock-free, atomicstampedreference
> **An atomic class does a read-modify-write with one hardware compare-and-swap (CAS) instruction.** `compareAndSet(expected, new)` changes the value only if it still equals `expected`, so you loop until it succeeds. No lock is held, so no thread can block the others.
> **CAS compares values, not history (ABA), and a hot `AtomicLong` makes every thread retry.** Use a stamp for ABA, and `LongAdder` for a counter that many threads increment.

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

EXAMPLE: The program shows the CAS loop, the ABA problem (the plain reference cannot see the change, the stamped one can), and four threads that count 400,000 times with both counters.

```java run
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

**Follow-ups to expect**
- Is CAS always faster than a lock? No. Under heavy contention a CAS loop can spin and waste CPU, and a lock lets waiting threads sleep. Measure.
- Why does `LongAdder.sum()` not give an exact snapshot? Cells are read one by one while other threads keep adding.
- Are two atomic variables updated together atomic? No. Each update is atomic on its own. Put both values in one immutable object behind one `AtomicReference`, or use a lock.

WATCH: `if (counter.get() < max) counter.incrementAndGet();` is a race: the check and the update are two steps. Use `updateAndGet` or a CAS loop that includes the check.
SEE: JV3.2, JV3.4, JV3.8
READ: [java.util.concurrent.atomic package](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/atomic/package-summary.html) · [LongAdder Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/atomic/LongAdder.html)

### 8. ★★★ What is safe publication, and how does immutability help?
KEYWORDS: safe publication, immutability, final field, this escape, happens-before, initialization-on-demand holder, thread-safe
> **Safe publication means another thread sees a fully built object.** Hand it over through a happens-before edge: a `static` initialiser, a `volatile` or atomic field, a lock, a concurrent collection or queue, or a `final` field. Otherwise another thread may see the reference but stale or default field values.
> **An immutable object (all fields `final`, no `this` escape) is safe even without an edge, and it never needs a lock.**

Without an edge, the compiler and the CPU may make the reference visible before the writes to the object's fields. A reader can then see `null` or `0` in a field that the constructor set. This is a data race, and the JMM allows it.

**Safe ways to publish**
1. Put the object in a `static` field with an initialiser. Class initialisation is thread-safe: the lazy "holder class" idiom uses this.
2. Write it to a `volatile` field or an `AtomicReference`.
3. Write it while holding a lock that the reader also takes.
4. Put it in a concurrent collection, a `BlockingQueue`, or hand it to an `Executor`.
5. Store it in a `final` field of an object that is itself built correctly.

**Why `final` fields are special.** The JLS (17.5) gives a `final` field a freeze at the end of the constructor: any thread that sees the object reference also sees the final fields as they were set, and everything reachable from them. That works only if `this` does not escape during construction (for example by registering a listener or starting a thread in the constructor).

**Immutable objects.** Make the class `final` (or use a `record`), make all fields `final`, copy mutable inputs (defensive copies) and never hand out internal mutable state. Such objects can be shared freely, so many concurrency problems disappear. The usual pattern for configuration is a copy on write: build a new immutable snapshot and publish it through one `volatile` reference. Readers never lock.

EXAMPLE: A lazy singleton with the holder idiom. The JVM runs the nested class initialiser once, under a lock, and every thread sees the finished object. The test starts eight threads at once and checks that they all get the same instance, built once.

```java run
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

**Follow-ups to expect**
- Is a `final` field enough if the object holds a mutable `List`? The list reference is safely visible, but the list is not thread-safe. Use `List.copyOf` and never modify it.
- Why does double-checked locking need `volatile`? Without it the reference can become visible before the fields of the new object.
- Are `String` and `record` safe to share? Yes, if their components are immutable too. A record holding an `ArrayList` is only shallowly immutable.

WATCH: Letting `this` escape in a constructor (starting a thread, registering a listener, storing `this` in a static field) breaks the final-field guarantee. Use a static factory method that finishes construction first.
SEE: JV3.2, JV3.3, JV3.15
READ: [JLS 17.5 final Field Semantics](https://docs.oracle.com/javase/specs/jls/se25/html/jls-17.html) · [A Strategy for Defining Immutable Objects](https://docs.oracle.com/javase/tutorial/essential/concurrency/imstrat.html)

### 9. ★★★ What is a deadlock, how do you detect it, and how do you prevent it?
KEYWORDS: deadlock, livelock, starvation, lock ordering, trylock, thread dump, jstack, jcmd, coffman conditions
> **A deadlock is a cycle of threads, each holding a lock the next one needs.** It needs four conditions together: mutual exclusion, hold and wait, no pre-emption, and circular wait. Break one of them. The usual fix is a global lock order.
> **Detect it with a thread dump** (`jcmd <pid> Thread.print`, which reports "Found one Java-level deadlock") or `ThreadMXBean.findDeadlockedThreads()`.

**How it happens.** Thread 1 locks A then waits for B. Thread 2 locks B then waits for A. Neither can proceed, and the program just stops. A deadlock is silent: no exception, no CPU use, and requests start to time out.

**Detecting it.** A thread dump lists each thread's state, the lock it waits for and the locks it holds. For `synchronized` and for `java.util.concurrent` locks (`ReentrantLock`), the JVM finds cycles itself and prints "Found one Java-level deadlock" with the threads and the locks. Take two or three dumps a few seconds apart: a thread that is in the same place every time is stuck. In code, `ThreadMXBean.findDeadlockedThreads()` returns the ids of deadlocked threads, which makes a health check possible. Deadlock detection does not cover threads that wait on a condition that nobody will ever signal: that is a hang, not a deadlock.

**Preventing it**
- **Global lock order.** Always take locks in the same order (for example by account id). A cycle then cannot form.
- **Timeouts.** `tryLock(timeout)` gives up and lets you back off and retry. This is the way out when the order is not known in advance.
- **Fewer locks, shorter locks.** Do not call unknown code (callbacks, listeners) while holding a lock ("open calls").
- **Do not share.** Message passing or a single owner thread removes the need for locks.

**Related problems.** *Livelock*: threads keep reacting to each other and make no progress (two people stepping aside in a corridor). *Starvation*: a thread never gets the lock, for example under an unfair policy or because of a priority problem.

EXAMPLE: Two workers take two `ReentrantLock`s in opposite order and meet at a gate, so the deadlock is certain. The main thread finds it with `ThreadMXBean`, then breaks it by interrupting the workers. This works only because the workers use `lockInterruptibly()`: a thread blocked on `synchronized` cannot be interrupted, which is one more reason to prefer `tryLock` and interruptible locks for code that must recover.

```java run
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

WATCH: A deadlock that happens once a month usually comes from a rare call order. Reading the lock order in the code review is cheaper than finding it in production.
SEE: JV3.5, JV3.6, JV3.21
READ: [Deadlock (Java Tutorials)](https://docs.oracle.com/javase/tutorial/essential/concurrency/deadlock.html) · [ThreadMXBean Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.management/java/lang/management/ThreadMXBean.html)

### 10. ★★★ How does `ThreadPoolExecutor` work, and how do you size a pool?
KEYWORDS: threadpoolexecutor, core pool size, maximum pool size, work queue, rejection policy, newfixedthreadpool, pool sizing, back-pressure
> **The pool runs a task on a core thread; when the core threads are busy it queues the task; when the queue is full it adds threads up to the maximum; then it rejects.** The five parameters are core size, maximum size, keep-alive, work queue and rejection handler.
> **Use a bounded queue.** `newFixedThreadPool` has an unbounded queue and `newCachedThreadPool` has no thread limit: both hide overload until memory or threads run out. Size by workload: about the core count for CPU-bound work, more for I/O-bound work.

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

EXAMPLE: A pool with 1 core thread, a maximum of 2 and a queue of size 1. Four blocking tasks show the order: the first gets the core thread, the second waits in the queue, the third gets an extra thread, and the fourth is rejected.

```java run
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

**Follow-ups to expect**
- What does `shutdown()` do versus `shutdownNow()`? `shutdown()` stops accepting tasks and finishes the queued ones. `shutdownNow()` also interrupts running tasks and returns the tasks that never started.
- A task submitted with `submit()` throws. Where does the exception go? Into the `Future`. If nobody calls `get()`, it is lost. With `execute()` it goes to the thread's uncaught exception handler.
- What happens when a task inside the pool waits for another task of the same pool? With all threads waiting, the pool deadlocks (thread starvation). Use separate pools or non-blocking composition.

WATCH: A `CallerRunsPolicy` on a pool called from a request thread means the request thread runs the task. That is fine for back-pressure, but it can block an event loop or a server thread. Know who the caller is.
SEE: JV3.11, JV3.17, JV3.20
READ: [ThreadPoolExecutor Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ThreadPoolExecutor.html) · [Executors Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/Executors.html)

### 11. ★★★ How do `Future` and `CompletableFuture` differ, and how do you compose, handle errors and set timeouts?
KEYWORDS: completablefuture, future, thencompose, thencombine, thenapply, exceptionally, handle, ortimeout, completeontimeout
> **`Future` can only be waited for with a blocking `get()`. `CompletableFuture` lets you chain steps without blocking:** `thenApply` is map, `thenCompose` is flatMap (the step returns another future), `thenCombine` joins two independent futures.
> **Handle errors with `exceptionally` (recover) or `handle` (result or error), and bound the wait with `orTimeout` or `completeOnTimeout`.**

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

EXAMPLE: The program combines two lookups, chains a dependent one, recovers from a failure, shows the two ways exceptions surface, and applies both timeout styles.

```java run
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

**Follow-ups to expect**
- `thenApply` or `thenCompose`? If your function returns a plain value, `thenApply`. If it returns a `CompletableFuture`, `thenCompose`; otherwise you end up with a nested future.
- How do you run three calls in parallel and wait for all? Start them, then `CompletableFuture.allOf(a, b, c).join()` and read each result.
- Does `cancel(true)` interrupt the running task? No. For a `CompletableFuture`, cancel only completes the future; the code that was running goes on.

WATCH: `thenApply(x -> slowBlockingCall(x))` runs on whichever thread completes the previous step, which may be a pool thread or the caller. Use `thenApplyAsync(f, myExecutor)` for blocking work.
SEE: JV3.10, JV3.12, JV3.19
READ: [CompletableFuture Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/CompletableFuture.html) · [CompletionStage Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/CompletionStage.html)

### 12. ★★ Which executor does `CompletableFuture` use by default, and why does that matter?
KEYWORDS: completablefuture, forkjoinpool, common pool, supplyasync, default executor, blocking, parallel streams
> **`supplyAsync` and the other `*Async` methods without an executor run on `ForkJoinPool.commonPool()`.** That pool is shared by the whole JVM, including parallel streams, and its size is about the core count minus one. Blocking calls in it starve everything else that uses it.
> **Pass your own executor for I/O work.** Dependent stages without `Async` run on the thread that completes the previous stage, or on the caller if it is already complete.

The common pool is designed for short, CPU-bound tasks. Its threads are daemon threads, so the JVM can exit while they are idle. If a task blocks it (a JDBC call, an HTTP call, `Thread.sleep`), one of only a few threads is gone. A handful of slow calls can then freeze every parallel stream and every other `CompletableFuture` in the application. That is the classic production incident.

Before Java 25, if the common pool had parallelism below 2 (a one-core container), `CompletableFuture` silently started a new thread for every async task instead. Since Java 25 async methods without an executor always use the common pool. Container CPU limits therefore matter: with a limit of 1 CPU the common pool has almost no parallelism.

| Method | Runs on |
|---|---|
| `supplyAsync(s)`, `runAsync(r)` | common pool |
| `supplyAsync(s, executor)` | your executor |
| `thenApply(f)` | the completing thread, or the caller if already complete |
| `thenApplyAsync(f)` | common pool |
| `thenApplyAsync(f, executor)` | your executor |

EXAMPLE: The program shows that a plain `supplyAsync` runs on a common-pool thread and that your own executor runs on your named thread.

```java run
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

**Follow-ups to expect**
- How would you do 100 parallel HTTP calls? Use a bounded executor sized for the downstream limit (or virtual threads with a `Semaphore`), not the common pool.
- Can you change the common pool size? Yes, with `-Djava.util.concurrent.ForkJoinPool.common.parallelism=N`, but fixing the blocking code is better.

WATCH: A `CompletableFuture` chain on the default pool looks fine in tests on a 10-core laptop and stalls in a 1-CPU container. Test with the production CPU limit.
SEE: JV3.11, JV3.17, JV3.20
READ: [CompletableFuture Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/CompletableFuture.html) · [ForkJoinPool Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ForkJoinPool.html)

### 13. ★★ How do `CountDownLatch`, `CyclicBarrier`, `Semaphore` and `Phaser` differ?
KEYWORDS: countdownlatch, cyclicbarrier, semaphore, phaser, synchronizer, barrier, permits, rate limiting
> **`CountDownLatch` is a one-shot gate: wait until a count reaches zero.** **`CyclicBarrier` makes a fixed group wait for each other, and can be reused.** **`Semaphore` limits how many threads are inside a section at once (permits).** `Phaser` is a flexible barrier with a changing number of parties and several phases.

| Class | Question it answers | Reusable | Counts |
|---|---|---|---|
| `CountDownLatch` | "has everything I wait for happened?" | no | events (any thread may count down) |
| `CyclicBarrier` | "have all N of us arrived?" | yes | parties (each calls `await`) |
| `Semaphore` | "may I enter? (at most N inside)" | yes | permits |
| `Phaser` | barrier with joining and leaving parties and phases | yes | registered parties |

**Latch.** The main thread waits for N workers (`await`), or workers wait for a start signal (a latch of 1, the "starting gun"). `countDown` happens-before the return of `await`. It cannot be reset.

**Barrier.** All parties call `await`; the last arrival releases everybody and can first run a barrier action. If a thread times out or is interrupted, the barrier breaks and the others get `BrokenBarrierException`. Use it for step-by-step parallel computations.

**Semaphore.** `acquire` takes a permit and blocks when none is left; `release` gives it back. It limits concurrent access to a scarce resource (database connections, a rate-limited API) or caps the number of tasks in flight. Always release in `finally`. `Semaphore(1)` is a lock that is not owned by a thread: another thread may release it.

EXAMPLE: A latch waits for five tasks. A barrier with a barrier action counts two rounds of four threads. A semaphore with three permits is hit by twenty tasks, and the highest number inside at once never passes three.

```java run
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

**Follow-ups to expect**
- Latch or future? Use a latch to wait for events from many threads. Use futures when you also need results.
- Can a semaphore be used to build a bounded queue? Yes, but a `BlockingQueue` is simpler and tested.

WATCH: A `CountDownLatch` whose count never reaches zero because a worker threw before `countDown` hangs the waiter forever. Call `countDown` in `finally`, and wait with a timeout.
SEE: JV3.10, JV3.14, JV3.17
READ: [java.util.concurrent package summary](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/package-summary.html) · [Phaser Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/Phaser.html)

### 14. ★★★ How do you build a producer-consumer pipeline with a `BlockingQueue`?
KEYWORDS: blockingqueue, producer consumer, arrayblockingqueue, back-pressure, poison pill, synchronousqueue, put, take
> **Put a bounded `BlockingQueue` between the threads.** `put` blocks when the queue is full and `take` blocks when it is empty, so the queue does the waiting and gives you back-pressure: a fast producer is slowed down to the speed of the consumers.
> **Tell the consumers to stop with a poison pill** (a special item), one per consumer, or by shutting down the executor. The `put` to `take` hand-over is also a happens-before edge.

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

EXAMPLE: One producer sends 1 to 1000 into a queue of size 4, two consumers add the numbers up. The producer sends two poison pills at the end. The total is exactly 500,500.

```java run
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

**Follow-ups to expect**
- Why not `wait`/`notify`? You can (see the bounded buffer in question 5), but it is easy to get wrong. The queue is tested code.
- How do you pick the queue size? Small enough to cap latency and memory, big enough to smooth bursts. Watch the queue length as a metric.
- What if a consumer is slower than the producer for a long time? The queue fills, the producer blocks, and you have back-pressure. If the producer is a request thread, decide between waiting, rejecting with an error, or shedding load.

WATCH: An unbounded `LinkedBlockingQueue` turns a slow consumer into an `OutOfMemoryError` hours later. Bound it, or monitor its size.
SEE: JV3.5, JV3.10, JV3.13
READ: [BlockingQueue Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/BlockingQueue.html) · [java.util.concurrent package summary](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/package-summary.html)

### 15. ★★★ How does `ConcurrentHashMap` stay thread-safe, and what can go wrong inside `computeIfAbsent`?
KEYWORDS: concurrenthashmap, computeifabsent, merge, check-then-act, atomic, putifabsent, weakly consistent, null keys
> **Reads are lock-free, and a write locks only one bin (the head node of one bucket), or uses CAS when the bin is empty.** Methods like `merge`, `compute` and `computeIfAbsent` are atomic for one key. A separate `get` then `put` is two steps and is not atomic.
> **The function you pass to `compute*` must be short, must not block, and must not touch the same map.** Updating other entries of the map from inside it can throw `IllegalStateException` ("Recursive update"), deadlock, or corrupt the result.

**How it works (Java 8 and later).** The table is an array of bins. An empty bin is filled with a CAS. A non-empty bin is changed under `synchronized` on its first node, so threads that touch different bins never wait for each other. Long bins become red-black trees. `get` does not lock at all, because node values are `volatile`. Resizing is done cooperatively by the threads that notice it. Older versions (Java 7) used segments, which are gone.

**Rules and traps**
- No `null` keys or values. A `null` result would be ambiguous: "absent" or "mapped to null"?
- `size()` is an estimate while other threads are writing. Use `mappingCount()` for a `long`. Iterators and streams are *weakly consistent*: they never throw `ConcurrentModificationException`, and may or may not show concurrent changes.
- **Check-then-act is still a race.** `if (!map.containsKey(k)) map.put(k, v)` can overwrite another thread's value. Use `putIfAbsent`, `computeIfAbsent`, `merge` or `compute`.
- `computeIfAbsent(key, f)` runs `f` at most once per key, under the bin lock. While it runs, other writers to that bin wait. So `f` must be quick. A remote call inside it blocks unrelated keys in the same bin.
- A recursive memoiser (`computeIfAbsent` calling itself for a smaller key, such as Fibonacci) is the classic trap: in Java 8 it could loop forever, and since Java 9 it may throw `IllegalStateException`. The Javadoc says the function must not update any other mapping of the map.
- Compound actions over several keys are not atomic. Lock outside the map or redesign.
- Values stored in the map must be thread-safe themselves, or immutable: `map.get(k).add(x)` on a plain `ArrayList` value is a race.

EXAMPLE: Eight threads each call `merge` 5,000 times on one key and `computeIfAbsent` for ten keys. The count is exact, and the factory ran once per key.

```java run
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

**Follow-ups to expect**
- `ConcurrentHashMap` or `Collections.synchronizedMap`? The synchronised wrapper has one lock for everything and needs external locking for iteration. `ConcurrentHashMap` scales and has atomic compound methods.
- Does `ConcurrentHashMap` make `map.get(k).add(x)` safe? No, only the map operations are safe, not the value.
- How would you build a cache of expensive objects? `computeIfAbsent` with a cheap function that returns a lazy holder (a `Future` or `Supplier`), so the real work happens outside the bin lock.

WATCH: Do the expensive work outside the map. Store a `CompletableFuture<V>` with `computeIfAbsent`, and complete it after you leave the function.
SEE: JV3.2, JV3.7, JV3.8
READ: [ConcurrentHashMap Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ConcurrentHashMap.html) · [Memory Consistency Properties](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/package-summary.html)

### 16. ★★ What is a `ThreadLocal`, how does it leak in thread pools, and what replaces it?
KEYWORDS: threadlocal, scopedvalue, thread pool leak, inheritablethreadlocal, request context, remove, virtual threads
> **A `ThreadLocal` gives each thread its own copy of a variable.** It is used for per-request context such as a user or a transaction. In a thread pool the threads live on, so a value that is not removed stays and is seen by the next task.
> **Call `remove()` in `finally`.** In new code prefer `ScopedValue` (final in Java 25): an immutable value bound for the duration of a call, which cannot leak.

**How it works.** Each `Thread` holds a map from `ThreadLocal` objects to values. The keys are weak references, the values are strong. In a pool the worker thread lives for the life of the application, so a value set by one task survives into the next task and keeps everything it references alive. In an application server, a value that references a class from a web application can keep the whole class loader in memory after a redeploy.

**Problems in practice.** (1) *Leaks and wrong data*: the next request sees the previous user's context, which is also a security problem. (2) *Memory*: millions of virtual threads, each with its own copies, cost real memory. (3) *Hidden dependency*: code reads context that is not in its parameters, which makes testing hard. (4) *Inheritance*: `InheritableThreadLocal` copies the value only when a child thread is created, which does not fit pools.

**`ScopedValue`.** Final in Java 25 (JEP 506). You bind a value for a block of code, `ScopedValue.where(KEY, value).run(() -> ...)`, and code called inside can read `KEY.get()`. When the block ends, the binding is gone. The value is immutable, and bound only for the call, so it cannot leak or be changed by callees. Structured concurrency can pass the bindings to the threads it forks.

EXAMPLE: A single worker thread shows the leak: the second task still sees the first task's user until `remove()` is called. Then a scoped value is bound for one call only.

```java run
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

**Follow-ups to expect**
- Where does Spring use `ThreadLocal`? Security context, transaction synchronisation and request attributes. That is why they must be propagated to other threads explicitly.
- How do you pass context to an async task? Capture it and pass it as a parameter, or wrap the task (a decorator that copies the context and clears it in `finally`).

WATCH: `InheritableThreadLocal` does not help in a pool. The value is copied when the worker is created, not when the task is submitted, so tasks see stale data.
SEE: JV3.17, JV3.18
READ: [JEP 506: Scoped Values](https://openjdk.org/jeps/506) · [ThreadLocal Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/ThreadLocal.html)

### 17. ★★★ How are virtual threads scheduled, what is pinning, and when should you not use them?
KEYWORDS: virtual threads, project loom, pinning, carrier thread, jep 444, jep 491, thread per task, semaphore
> **A virtual thread is a cheap Java thread that the JVM runs on a small pool of carrier (platform) threads.** When it blocks on I/O, a lock or `sleep`, it is unmounted and the carrier runs another virtual thread. You can have millions, so use one per task and never pool them.
> **They help blocking, I/O-bound code, not CPU-bound loops** (no time slicing). Pinning, where a blocked virtual thread keeps its carrier, is now rare: `synchronized` stopped pinning in Java 24, and native frames still pin.

**Scheduling.** Virtual threads are scheduled by a `ForkJoinPool` in FIFO mode (parallelism equal to the CPU count by default). A virtual thread runs until it blocks, then its stack is copied to the heap and it is unmounted; when it can continue, it is scheduled again, possibly on another carrier. Blocking I/O in the JDK (sockets, files via NIO, `Thread.sleep`, `java.util.concurrent` locks and queues) is written to unmount the thread. There is no time slicing: a virtual thread that computes for a long time keeps its carrier until it finishes or blocks.

**Pinning.** A pinned virtual thread cannot unmount, so a blocking call blocks the carrier too. Up to Java 23 that happened inside `synchronized` blocks, which made `synchronized` plus blocking I/O a throughput trap. JEP 491 (Java 24) removed that case, including `Object.wait`. Pinning remains while a native method or a foreign function call is on the stack, and while a class initialiser runs. Watch for the JFR event `jdk.VirtualThreadPinned`.

**How to use them**
- One virtual thread per task: `Executors.newVirtualThreadPerTaskExecutor()` or `Thread.ofVirtual().start(task)`. Do not pool them: the point is that they are cheap.
- **Limit concurrency with a `Semaphore`,** not with a pool size. The limit protects the downstream resource (a database, an API), because a million virtual threads will happily overload it.
- Prefer `ReentrantLock` or the higher-level classes over `synchronized` if you must support Java 21 to 23.
- Avoid heavy `ThreadLocal` use: each virtual thread has its own copies.

**When not to use them.** CPU-bound work (no benefit, and no fairness), code that depends on pinned native calls, and code that relies on a fixed pool size for rate limiting. In a framework that already runs on an event loop, they add little.

EXAMPLE: 2,000 tasks run on virtual threads, each waits 5 ms, and a semaphore lets only 50 of them work at the same moment. All tasks complete, and every task ran on a virtual thread.

```java run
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

**Follow-ups to expect**
- Do virtual threads replace reactive programming? For many services, yes: you keep simple blocking code with similar scalability. Reactive streams still fit back-pressure pipelines.
- How do you see them in a thread dump? `jcmd <pid> Thread.dump_to_file -format=json file` includes virtual threads. The classic `Thread.print` lists only platform threads.
- Does a virtual thread get faster I/O? No. It lets you wait for a lot of I/O at once without a lot of memory.

WATCH: "Pool the virtual threads to limit concurrency" is the wrong reflex. A pool of virtual threads only re-creates the problem you wanted to avoid. Use a semaphore.
SEE: JV3.10, JV3.16, JV3.18
READ: [JEP 444: Virtual Threads](https://openjdk.org/jeps/444) · [JEP 491: Synchronize Virtual Threads without Pinning](https://openjdk.org/jeps/491) · [Virtual Threads (dev.java)](https://dev.java/learn/new-features/virtual-threads/)

### 18. ★ What are structured concurrency and scoped values, and what is their status?
KEYWORDS: structured concurrency, structuredtaskscope, scoped values, jep 505, jep 506, preview, fork join, cancellation
> **Structured concurrency treats a group of subtasks as one unit of work:** you start them in a scope, wait for them, and the scope does not end until they are done. If one fails, the others can be cancelled. **It is still a preview API** (fifth preview in Java 25), so it needs `--enable-preview` and the API can still change. **Scoped values are final in Java 25.**

**The idea.** With `ExecutorService`, a subtask can outlive the method that started it, and an error in one subtask does not stop the others (they leak). Structured concurrency gives concurrent code the same shape as ordinary code: a task starts, forks its subtasks inside a block, and the block ends only when they all have. That makes cancellation, error handling and thread dumps (parent and child are linked) much easier.

**Status (checked on openjdk.org for this document).** Virtual threads are final (Java 21). Scoped values are final in Java 25 (JEP 506). Structured concurrency is in preview: JEP 505 is the fifth preview in Java 25, and the notes of this topic list further previews in 26 and 27. The API has changed between previews (for example how a scope is created and how results are joined), so do not copy examples from older articles.

**What to say in an interview.** The concept (a parent owns its children, fail-fast, no leaked tasks), that it fits virtual threads because forking is cheap, that scoped values let child tasks inherit context safely, and that you would not put a preview API into production code. You can mention `CompletableFuture.allOf` and `ExecutorService.invokeAll` as the stable alternatives today.

**Follow-ups to expect**
- What is the difference from `invokeAll`? `invokeAll` waits for all tasks and returns futures. A structured scope can cancel the siblings as soon as one fails, and ties the lifetime of the tasks to the block.
- How does it relate to Kotlin coroutines or Go? Similar goals: a scope owns its child tasks. Java adds it on top of threads.

WATCH: Mixing up "final" and "preview" costs credibility. Say: virtual threads final in 21, scoped values final in 25, structured concurrency still preview.
SEE: JV3.16, JV3.17
READ: [JEP 505: Structured Concurrency](https://openjdk.org/jeps/505) · [JEP 506: Scoped Values](https://openjdk.org/jeps/506)

### 19. ★★ How should you handle interrupts and cancel work properly?
KEYWORDS: interrupt, interruptedexception, cancellation, thread.interrupted, future.cancel, shutdownnow, cooperative, restore interrupt flag
> **Interruption is a request, not a command.** `interrupt()` sets a flag, and blocking methods (`sleep`, `wait`, `take`, `await`) throw `InterruptedException` and clear it. Your code must react: stop its work and either rethrow, or restore the flag with `Thread.currentThread().interrupt()`.
> **Never swallow it** with an empty catch block. `Future.cancel(true)` and `shutdownNow()` work only by interrupting.

**Rules**
1. A method that blocks should declare `throws InterruptedException` and let it pass, if it can.
2. If you must catch it (inside a `Runnable`), restore the flag and return, so the code above you can see that the thread was asked to stop.
3. A long computation that never blocks must poll `Thread.currentThread().isInterrupted()` in its loop. Otherwise there is nothing to deliver the request to.
4. `Thread.interrupted()` *clears* the flag; `isInterrupted()` only reads it. Mixing them up loses the request.
5. Blocked I/O on classic sockets and `synchronized` entry do not react to interrupts. NIO channels, `lockInterruptibly` and `Lock.tryLock(timeout)` do.
6. Cancel pools with `shutdown()` then `awaitTermination`, and call `shutdownNow()` as the last resort. Tasks must be written to stop when interrupted.

**With futures.** `future.cancel(true)` interrupts the thread that runs the task, and the future reports `isCancelled()`. `cancel(false)` only prevents a task that has not started. For a `CompletableFuture`, `cancel` completes the future but does not interrupt the code behind it.

EXAMPLE: A worker sleeps, gets interrupted, sees the flag cleared by the exception, and restores it. A second task is cancelled with `cancel(true)` and observes the interrupt.

```java run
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

**Follow-ups to expect**
- What does `Thread.stop()` do now? It always throws `UnsupportedOperationException` in recent Java versions. Use interrupts.
- How do you stop a thread blocked on a socket read? Close the socket from another thread (the read then fails), or use NIO with interruptible channels.
- What is a good shutdown sequence for a service? Stop accepting work, `shutdown()`, `awaitTermination` with a time limit, then `shutdownNow()`, then log what was lost.

WATCH: `catch (InterruptedException e) { }` or only logging the error makes a thread impossible to stop. It is one of the most common causes of services that "hang on shutdown".
SEE: JV3.10, JV3.11, JV3.14
READ: [Interrupts (Java Tutorials)](https://docs.oracle.com/javase/tutorial/essential/concurrency/interrupt.html) · [Thread Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html)

### 20. ★★ What are the `ForkJoinPool` and work stealing, and what does Amdahl's law say about parallel speed-up?
KEYWORDS: forkjoinpool, work stealing, recursivetask, parallelism, concurrency, amdahl's law, common pool, parallel streams
> **`ForkJoinPool` splits a big task into subtasks (`fork`), waits for them (`join`) and combines the results.** Each worker has its own deque, and idle workers steal from the busy ones, so the load balances itself. It is the engine of parallel streams and of the common pool.
> **Concurrency is dealing with many things at once; parallelism is doing many at once on many cores.** **Amdahl's law:** speed-up ≤ 1 ÷ ((1 − p) + p ÷ n). The part that stays serial sets a ceiling.

**How it works.** A `RecursiveTask<V>` (returns a value) or `RecursiveAction` splits itself in `compute()` until the pieces are small, forks one half, computes the other in the current thread, then joins. Idle workers take tasks from the *tail* of another worker's deque while the owner works on the *head*, which keeps contention low. It suits CPU-bound, divisible work with no blocking. The *common pool* (`ForkJoinPool.commonPool()`) has a parallelism of about cores − 1 and is shared by the JVM.

**What makes parallelism pay.** The work must be big enough (splitting costs), divisible, free of shared mutable state and CPU-bound. A threshold stops splitting when pieces become small; without one, task overhead eats the gain.

**Amdahl's law.** If a fraction p of the work can run in parallel and n workers do it, the best speed-up is 1 ÷ ((1 − p) + p ÷ n). With p = 0.95 and 8 cores the speed-up is about 5.9, and with unlimited cores it can never exceed 20. So find the serial part (locks, I/O, merging results) before you add cores. Gustafson's law is the optimistic view: with more cores you tackle bigger problems.

EXAMPLE: A `RecursiveTask` sums the numbers 1 to 1,000,000 with a threshold, and the result matches the closed formula. Then the speed-up figures from Amdahl's law are checked.

```java run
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

**Follow-ups to expect**
- Why is a parallel stream sometimes slower? Small data, a splitting cost, boxing, shared state and blocking calls in the common pool. See the collections topic.
- Should a `ForkJoinTask` block on I/O? No. If it must, use `ForkJoinPool.managedBlock` so the pool can add a compensating thread.

WATCH: Do not run blocking I/O in the common pool: it is shared with parallel streams and `CompletableFuture`. Give I/O its own executor.
SEE: JV3.10, JV3.12
READ: [ForkJoinPool Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ForkJoinPool.html) · [Fork/Join (Java Tutorials)](https://docs.oracle.com/javase/tutorial/essential/concurrency/forkjoin.html)

### 21. ★★ How do you find and test a race condition?
KEYWORDS: race condition, data race, jcstress, stress test, thread dump, jfr, spotbugs, testing concurrency
> **Make it fail on purpose: start many threads at the same moment, repeat thousands of times, and check an invariant at the end.** Then diagnose with thread dumps and Java Flight Recorder (JFR) lock and park events, and prevent with code review, `@GuardedBy` annotations and static analysis.
> **A passing test proves little.** Races depend on timing, the CPU architecture and the JIT: use `jcstress` for memory-model questions.

**Finding the bug**
1. *Reproduce.* A "start gun" (`CountDownLatch`) releases N threads together; each does the suspect operation many times; the main thread then checks an invariant (a count, a sum, no duplicate ids). Repeat in a loop, with more threads than cores.
2. *Read the code for the patterns.* Check-then-act on shared data, a read-modify-write on a non-atomic field, a lock that does not cover all accesses, a collection that is not thread-safe, a mutable object that is published without an edge, iteration while another thread modifies.
3. *Observe the live system.* Thread dumps (`jcmd <pid> Thread.print`) show who holds and who waits. JFR events (`jdk.JavaMonitorEnter`, `jdk.ThreadPark`) show contention. Logs with thread names and sequence numbers show orderings.
4. *Prove memory-model effects.* `jcstress` (OpenJDK) runs tiny concurrent tests millions of times and counts every outcome, including the "impossible" ones. It is the tool for questions about `volatile`, `final` and reordering.

**Preventing the bug**
- Prefer designs without shared mutable state (immutable data, message passing, one owner thread).
- Document the locking: `@GuardedBy("lock")` (from annotations used by SpotBugs and Error Prone) turns a convention into something a tool can check.
- Use static analysis (SpotBugs, Error Prone) and review concurrency code with a checklist: what is shared, who writes, which lock or edge protects it?

EXAMPLE: A stress harness for a counter. Eight threads wait at a start gun, each increments 20,000 times, and the harness repeats five rounds. The `AtomicLong` version always reaches the exact total. The same harness would expose an unsynchronised `long` (it prints a smaller number most of the time, but nothing guarantees it, so the program asserts only on the correct version).

```java run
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

**Follow-ups to expect**
- A bug that only appears in production under load: what do you do? Capture thread dumps and a JFR recording during the problem, look for threads blocked on the same monitor or spinning, and reproduce with a stress harness at the same concurrency.
- Is `Thread.sleep` a way to make a test deterministic? No. Use latches and barriers to force the interleaving you want to test.

WATCH: Adding logging or a debugger often hides the race, because it changes the timing. Reason about the code first, then reproduce.
SEE: JV3.3, JV3.7, JV3.9
READ: [jcstress (OpenJDK)](https://github.com/openjdk/jcstress) · [JFR event reference (JDK 25)](https://sap.github.io/SapMachine/jfrevents/) · [Java Concurrency in Practice](https://jcip.net/)

## Practice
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

## Further reading
- [JLS chapter 17: Threads and Locks](https://docs.oracle.com/javase/specs/jls/se25/html/jls-17.html) - the memory model, happens-before and final field semantics, as the specification states them
- [java.util.concurrent package summary](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/package-summary.html) - the classes, and the memory consistency properties of each
- [Lesson: Concurrency (Java Tutorials)](https://docs.oracle.com/javase/tutorial/essential/concurrency/) - threads, synchronisation, liveness, guarded blocks, executors
- [JEP 444: Virtual Threads](https://openjdk.org/jeps/444) - the design, with the rules for use
- [JEP 491: Synchronize Virtual Threads without Pinning](https://openjdk.org/jeps/491) - what changed in Java 24 and what still pins
- [JEP 506: Scoped Values](https://openjdk.org/jeps/506) - final in Java 25
- [JEP 505: Structured Concurrency (Fifth Preview)](https://openjdk.org/jeps/505) - the preview API and its motivation
- [Java Concurrency in Practice](https://jcip.net/) - the standard book; the chapters on publication and the memory model are still the reference
