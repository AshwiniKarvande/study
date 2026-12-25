# JV4 · JVM and performance
RATING: 3
DEPTH: Asked at senior level as "a service is slow or runs out of memory: what do you do?". Know the memory areas, how G1 and ZGC differ, how to read a GC log, how to find a leak, and how container limits change JVM behaviour.

## Notes
A JVM process has more memory than the heap. Knowing where each kind of memory lives tells you which flag, which tool and which error message belong to a problem.

### Where memory lives
| Area | Holds | Sized by | Typical error |
|---|---|---|---|
| Heap | objects and arrays | `-Xmx`, `-XX:MaxRAMPercentage` | `OutOfMemoryError: Java heap space` |
| Thread stacks | frames, locals | `-Xss` per thread | `StackOverflowError`, "unable to create native thread" |
| Metaspace | class metadata (native memory) | `-XX:MaxMetaspaceSize` | `OutOfMemoryError: Metaspace` |
| Code cache | JIT-compiled code | `-XX:ReservedCodeCacheSize` | JIT stops, slower code |
| Direct memory | `ByteBuffer.allocateDirect`, Netty | `-XX:MaxDirectMemorySize` | `OutOfMemoryError: Direct buffer memory` |
| GC and JVM internals | collector data, symbols | automatic | container killed (OOMKilled) |

The container sees heap plus all the other areas. A JVM with `-Xmx` equal to the container limit is killed by the kernel (exit code 137), because the other areas need memory too.

### A diagnosis method
1. Is it CPU, memory, latency or a hang? Look at metrics first (CPU, heap after GC, GC pause time, thread count).
2. Take evidence: thread dumps (`jcmd <pid> Thread.print`), a JFR recording, a heap dump (`jcmd <pid> GC.heap_dump file`) or a GC log.
3. Form one hypothesis, change one thing, measure again.

### Collectors in one table
| Collector | Goal | Notes |
|---|---|---|
| Serial | smallest footprint | single thread, tiny containers |
| Parallel | throughput | long pauses, batch jobs |
| G1 | balance of pause and throughput | default; heap split in regions; pause target `-XX:MaxGCPauseMillis` |
| ZGC | pauses under a millisecond or so, almost independent of heap size | generational mode is the default since Java 23 |
| Shenandoah | low pauses, concurrent compaction | generational mode is final in Java 25 |

EXAMPLE: A service has long pauses once a day. The GC log shows full collections after the old generation fills, and the heap after each collection climbs. That is a leak, not a collector problem: take a heap dump and find what holds the objects.

WATCH: Do not tune flags before you know the problem. Most "GC problems" are allocation or leak problems in the application.

CHEAT:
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

## Questions
### 1. ★★★ What are the JVM memory areas and what lives where?
KEYWORDS: heap, metaspace, stack, code cache, direct memory, young generation, old generation, jvm memory
> **The heap holds objects (young and old generation). Each thread has its own stack for frames and local variables. Metaspace holds class metadata in native memory. The code cache holds JIT-compiled code. Direct buffers and the JVM's own structures use native memory too.**
> The container limit covers all of these, not only the heap.

New objects are allocated in the young generation (a thread-local allocation buffer makes this very fast). Objects that survive several collections are promoted to the old generation. Objects that do not escape a method can be removed by escape analysis and never reach the heap. A thread stack is created per thread (about 1 MB by default on 64-bit Linux), so 5,000 threads cost gigabytes outside the heap. Metaspace replaced PermGen in Java 8, and grows until its limit or the machine limit.

**Follow-ups to expect**
- Where do `static` fields live? Their values are on the heap (as part of the class's mirror object); the class metadata is in metaspace.
- Stack or heap for a local object? Conceptually the heap; escape analysis may allocate it in registers.

WATCH: "Set -Xmx to the container size" is a recipe for OOMKilled. Leave room for metaspace, stacks and direct memory.
SEE: JV4.4, JV4.10
READ: [Java Virtual Machine Guide: Memory](https://docs.oracle.com/en/java/javase/25/vm/) · [HotSpot GC Tuning Guide](https://docs.oracle.com/en/java/javase/25/gctuning/)

### 2. ★★★ How do G1 and ZGC differ, and how do you diagnose long pauses?
KEYWORDS: g1, zgc, gc pause, garbage collection, low latency, shenandoah, gc log, maxgcpausemillis
> **G1 splits the heap into regions and collects the ones with the most garbage first, mostly in short stop-the-world pauses aimed at a target (`-XX:MaxGCPauseMillis`). ZGC does almost all of its work concurrently with the application, so pauses stay very short and do not grow with heap size, at the cost of some CPU and memory.**
> **To diagnose a long pause, read the GC log** (`-Xlog:gc*`): find the pause type and cause, the heap before and after, and whether the pause is evacuation, remark or a full GC.

G1 is the default and fits most services. Choose ZGC when pause time is a service-level target and the heap is large (many gigabytes), or Shenandoah for similar goals. A long G1 pause usually has one of these causes: a big live set that must be copied, humongous allocations (arrays larger than half a region), a to-space exhaustion or a full GC after the old generation fills, or the machine being starved (swap, CPU throttling, a noisy neighbour: look at "real" versus "user and sys" time in the log).

Diagnosis steps: turn on the log, find the longest pauses, check their cause, then look at the allocation rate and at heap after GC. If the heap after GC grows, you have a leak. If pauses grow with the live set, tune the heap size or switch collector. Pause time and throughput trade off, so state your target first.

```text
java -Xlog:gc*:file=gc.log:time,uptime,level,tags -XX:+UseZGC -jar app.jar
```

**Follow-ups to expect**
- What is a humongous object in G1? An allocation of at least half a region; it goes straight to the old generation and can cause fragmentation.
- Is ZGC always better? No. It uses more memory and CPU for the concurrent work; throughput-oriented batch jobs often prefer G1 or Parallel.

WATCH: Check CPU throttling in containers before you blame the collector: a throttled GC thread looks like a long pause.
SEE: JV4.3, JV4.8
READ: [HotSpot GC Tuning Guide](https://docs.oracle.com/en/java/javase/25/gctuning/) · [JEP 439: Generational ZGC](https://openjdk.org/jeps/439)

### 3. ★★★ How do you find a memory leak in production?
KEYWORDS: memory leak, heap dump, eclipse mat, dominator tree, jcmd, gc.heap_dump, heap after gc, retained size
> **Confirm the leak first: the heap after each full GC keeps growing over hours.** Then take a heap dump (`jcmd <pid> GC.heap_dump file.hprof`), open it in Eclipse MAT or a similar tool, look at the dominator tree and the biggest retained sizes, and follow the path to the GC roots to see what holds the objects.
> Compare two dumps taken some time apart to see which class grows.

Typical leaks: a static or long-lived collection that only grows (a cache without eviction, a listener list), `ThreadLocal` values in pools, unclosed resources (connections, streams), class loaders that cannot be unloaded after a redeploy, and large per-session objects. A leak is "memory that is reachable but no longer needed", so the garbage collector cannot help.

Practical points: a heap dump pauses the JVM and writes a file as large as the live heap, so do it on one instance and make sure there is disk space. Set `-XX:+HeapDumpOnOutOfMemoryError -XX:HeapDumpPath=...` so the evidence exists when the crash comes. In JFR, the old-object sample event can point to leak candidates with little overhead. Watch the live set metric, not the heap used (which includes garbage).

**Follow-ups to expect**
- How do you tell a leak from a big but stable heap? A leak grows without bound; a stable live set plateaus after warm-up.
- A native memory leak? The heap is stable but the process grows: use Native Memory Tracking (`-XX:NativeMemoryTracking=summary` and `jcmd VM.native_memory`).

WATCH: Heap dumps contain passwords and personal data. Treat the file as sensitive.
SEE: JV4.1, JV4.9
READ: [Troubleshooting Guide: memory leaks](https://docs.oracle.com/en/java/javase/25/troubleshoot/) · [Eclipse Memory Analyzer](https://eclipse.dev/mat/)

### 4. ★★★ How do container memory and CPU limits affect the JVM?
KEYWORDS: container, cgroup, maxrampercentage, oomkilled, cpu limit, availableprocessors, kubernetes, xmx
> **Modern JVMs read the container's cgroup limits.** Heap defaults to 25% of the memory limit (`-XX:MaxRAMPercentage` changes it), and `availableProcessors()` follows the CPU limit, which sizes the GC threads and the common `ForkJoinPool`.
> **Set the heap to a share of the limit (for example 60 to 75%)** and leave the rest for metaspace, thread stacks, direct memory and the JVM. With a heap near the limit the kernel kills the process (OOMKilled, exit 137).

CPU: a limit of 1 CPU makes the JVM choose the serial collector in old versions and gives the common pool almost no parallelism, so code that works on a laptop can stall in the cluster. CPU limits also throttle (the kernel stops the container for part of each 100 ms period), which shows as latency spikes and long GC pauses even when average CPU is low. Many teams set CPU requests but no CPU limit for latency-sensitive services; that is a policy decision, so know both sides.

```java run
public class Main {
    public static void main(String[] args) {
        Runtime rt = Runtime.getRuntime();
        assert rt.availableProcessors() >= 1;                         // follows the container CPU limit
        assert rt.maxMemory() > 0;                                    // the heap limit the JVM chose
        System.out.println("cpus=" + rt.availableProcessors() + " maxHeapMB=" + rt.maxMemory() / (1024 * 1024));
    }
}
```

**Follow-ups to expect**
- How do you see what the JVM decided? `java -XX:+PrintFlagsFinal -version` shows the values, and `jcmd <pid> VM.flags` shows them for a running process.
- What about the Kubernetes `requests` and `limits`? The limit is the hard cap (kill); the request is for scheduling.

WATCH: Check `availableProcessors()` inside the container, not on your laptop. Thread pools sized from it change with the limit.
SEE: JV4.1, JV4.2
READ: [Java in containers (Oracle docs)](https://docs.oracle.com/en/java/javase/25/docs/specs/man/java.html) · [Kubernetes: resource management for containers](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/)

### 5. ★★ How does the JIT compiler work, and why does a benchmark need warm-up?
KEYWORDS: jit, c1, c2, tiered compilation, inlining, deoptimisation, warm-up, hotspot
> **The JVM first interprets bytecode, counts how often methods and loops run, and compiles hot ones: C1 quickly with light optimisation, then C2 with heavy optimisation (inlining, escape analysis, loop unrolling) based on the profile (tiered compilation).** If an assumption turns out wrong, it deoptimises back to the interpreter.
> **So the first seconds are slow and noisy;** a fair benchmark warms up and measures many iterations (use JMH).

The JIT optimises on observed behaviour: if a call site has always seen one class, it inlines the call and guards the assumption. Loading a second class later invalidates it. This is why a method that was fast in a test can slow down in production when the data mix changes. Start-up and warm-up cost matter for short-lived processes (serverless, CLI tools), which is where AppCDS and native image help.

**Follow-ups to expect**
- What is OSR? On-stack replacement: switching a running loop from interpreted to compiled code.
- Can you see what is compiled? `-XX:+PrintCompilation`, or the JFR compilation events.

WATCH: A `main` method with a loop and a `System.nanoTime()` pair is not a benchmark.
SEE: JV4.12
READ: [JEP 197: Segmented Code Cache](https://openjdk.org/jeps/197) · [HotSpot JIT: tiered compilation](https://docs.oracle.com/en/java/javase/25/vm/)

### 6. ★★ How do class loaders work, and what is the difference between `ClassNotFoundException` and `NoClassDefFoundError`?
KEYWORDS: classloader, delegation model, classnotfoundexception, noclassdeffounderror, classpath, class loading, linkage
> **Class loaders form a parent-first hierarchy (bootstrap, platform, application): a loader asks its parent before it loads a class itself.** `ClassNotFoundException` is a checked exception thrown when code asks for a class by name (`Class.forName`, `loadClass`) and it cannot be found. **`NoClassDefFoundError` is an error: the class was there at compile time but is missing at run time, or its static initialiser failed earlier.**
> Look at the cause: a missing JAR, a version conflict, or an `ExceptionInInitializerError` before it.

Frameworks and application servers use their own loaders to isolate applications. A class is identified by its name and its loader, so the same class loaded by two loaders gives `ClassCastException: X cannot be cast to X`. A loader that is still referenced (by a thread, a static, a `ThreadLocal`) keeps all of its classes alive, which is the classic redeploy leak.

```java run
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

**Follow-ups to expect**
- What does a custom class loader let you do? Plug-ins, hot reload, isolation. Child-first loading breaks the parent-first rule on purpose (servlet containers).
- How do you debug it? `-verbose:class`, or print `X.class.getProtectionDomain().getCodeSource()`.

WATCH: `NoClassDefFoundError` after an earlier `ExceptionInInitializerError` hides the first, real failure. Search the log for it.
SEE: JV4.3
READ: [ClassLoader Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/ClassLoader.html)

### 7. ★★★ How do you investigate a slow service or high CPU with JFR, thread dumps and profilers?
KEYWORDS: jfr, flight recorder, async-profiler, thread dump, jstack, jcmd, flame graph, profiling, high cpu
> **Start with the symptom: high CPU, high latency with low CPU, or a hang.** High CPU: take 2 or 3 thread dumps (`jcmd <pid> Thread.print`) or a flame graph and look for the hot methods. Low CPU but slow: look for threads waiting on locks, I/O or pools (blocked and waiting states). **JFR (`jcmd <pid> JFR.start duration=60s filename=rec.jfr`) is safe in production** and records CPU, allocation, locks, GC and I/O.
> Async-profiler gives low-bias flame graphs for CPU, allocation and lock time.

Method: find the thread that uses the CPU (`top -H -p <pid>`), convert its id to hex, and find the `nid` in the thread dump. Several dumps seconds apart show whether the same threads sit in the same place. In JFR Mission Control look at hot methods, allocation by class and stack, lock contention (`jdk.JavaMonitorEnter`), and GC pauses. For latency, also measure outside the JVM: the downstream calls and the database, because most slow services wait for something else.

```text
jcmd <pid> Thread.print > dump1.txt
jcmd <pid> JFR.start name=rec duration=60s filename=/tmp/rec.jfr settings=profile
jcmd <pid> GC.heap_info
```

**Follow-ups to expect**
- JFR or a heap dump? JFR for behaviour over time; a heap dump for "what holds memory right now".
- Overhead of JFR? Low, in the order of a percent or two with default settings.

WATCH: A profiler run on your laptop with different data and no load tells you little. Profile a production-like instance under load.
SEE: JV4.2, JV4.5
READ: [JDK Flight Recorder (Oracle docs)](https://docs.oracle.com/en/java/javase/25/jfapi/) · [async-profiler](https://github.com/async-profiler/async-profiler)

### 8. ★★ What kinds of `OutOfMemoryError` exist and what do you do for each?
KEYWORDS: outofmemoryerror, heap space, metaspace, direct buffer, unable to create native thread, gc overhead limit
> **The message after `OutOfMemoryError:` tells you which area is full.** *Java heap space*: a leak or a heap that is too small. *Metaspace*: too many classes (class loader leak, dynamic proxies). *Direct buffer memory*: off-heap buffers not freed. *Unable to create native thread*: too many threads or an OS limit. *GC overhead limit exceeded*: the JVM spends almost all time in GC.
> Always enable `-XX:+HeapDumpOnOutOfMemoryError`.

Fix by cause, not by size. A bigger heap only delays a leak. For "native thread", reduce the number of threads (use pools or virtual threads) or the stack size, and check ulimits and container pid limits. For metaspace, look for repeated class generation (scripting engines, reflection proxies, redeploys). An `OutOfMemoryError` can happen in any thread, and the JVM may continue in a damaged state: many teams use `-XX:+ExitOnOutOfMemoryError` and let the orchestrator restart the process.

```java run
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

**Follow-ups to expect**
- Should you catch `OutOfMemoryError`? Rarely; maybe to log and exit. Do not carry on.
- "GC overhead limit exceeded" fix? Same as heap space: find the retention or the allocation rate.

WATCH: Container OOMKilled is not a Java `OutOfMemoryError`. It is the kernel, and there is no Java stack trace.
SEE: JV4.1, JV4.3, JV4.4
READ: [Troubleshooting OutOfMemoryError](https://docs.oracle.com/en/java/javase/25/troubleshoot/)

### 9. ★★ What are strong, soft, weak and phantom references, and when do you use them?
KEYWORDS: weak reference, soft reference, phantom reference, weakhashmap, strong reference, reference queue, cache
> **A strong reference keeps an object alive. A soft reference is cleared only when memory is short (a memory-sensitive cache). A weak reference is cleared at the next GC once no strong reference remains (canonical maps, `WeakHashMap`, listeners). A phantom reference is for cleanup actions after an object is collected (`Cleaner`).**
> Most leaks are strong references that nobody removed.

`WeakHashMap` holds its keys weakly, so an entry disappears when the key is no longer used anywhere else. It is a trap if the value references the key, because then the key stays reachable. For real caches use a library (Caffeine) with size limits and expiry. `java.lang.ref.Cleaner` replaces `finalize()`, which is deprecated for removal.

```java run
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

**Follow-ups to expect**
- Why is `finalize()` bad? Unpredictable timing, can resurrect objects, slows GC; use try-with-resources or `Cleaner`.
- `SoftReference` caches? Behaviour depends on the collector and heap pressure, so prefer explicit limits.

WATCH: `System.gc()` is a request. Never rely on it in production code.
SEE: JV4.3
READ: [java.lang.ref package](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/ref/package-summary.html)

### 10. ★★ How do you reduce start-up time and footprint: CDS, AppCDS and native image?
KEYWORDS: cds, appcds, native image, graalvm, startup time, footprint, aot cache, project leyden
> **Class Data Sharing (CDS) maps pre-parsed JDK classes from an archive; AppCDS adds your application's classes,** which cuts start-up by a noticeable share with no code change. **A GraalVM native image compiles ahead of time into a native executable:** start-up in milliseconds and a small footprint, but longer builds, restrictions on reflection and dynamic features, and usually lower peak throughput than a warmed-up JIT.
> Recent JDKs add ahead-of-time caches (Project Leyden) that keep the JIT and reduce warm-up; their status changes by release, so check the current JEPs.

Choose by need. Long-running services: JIT is fine, and AppCDS is cheap. Serverless functions and CLI tools: native image or AOT caches pay off. Spring Boot supports AOT processing and native images, with extra configuration for reflection, proxies and resources.

**Follow-ups to expect**
- What does native image give up? Dynamic class loading, some reflection without hints, and peak optimisation from runtime profiles.
- How do you try AppCDS? Run once with `-XX:ArchiveClassesAtExit=app.jsa`, then start with `-XX:SharedArchiveFile=app.jsa`.

SEE: JV4.5
READ: [JEP 514: Ahead-of-Time Command-Line Ergonomics](https://openjdk.org/jeps/514) · [Class Data Sharing (Java docs)](https://docs.oracle.com/en/java/javase/25/vm/class-data-sharing.html)

### 11. ★★ What do compact object headers and the other recent memory features change?
KEYWORDS: compact object headers, jep 519, jep 534, object header, memory footprint, generational zgc, shenandoah
> **Compact object headers (JEP 519, product feature in Java 25, on by default in Java 27 through JEP 534) shrink the header of every object from 12 to 8 bytes on typical 64-bit JVMs.** Services with many small objects use less heap, and GC gets lighter.
> Generational ZGC arrived in 21 and became ZGC's only mode later; generational Shenandoah is final in 25 (JEP 521).

Why it matters: a header is paid per object, so a heap with hundreds of millions of small objects can shrink by a visible amount without code changes. In Java 25 enable it with `-XX:+UseCompactObjectHeaders`; measure on your own workload. Libraries that rely on the old layout (some agents and serialisation tricks) need to be compatible.

**Follow-ups to expect**
- Any risk? Compatibility with tools that read object layouts; test with your libraries.

WATCH: Quote the exact figure from the JEP for your platform, and say you measured your own service.
SEE: JV4.1
READ: [JEP 519: Compact Object Headers](https://openjdk.org/jeps/519) · [JEP 534: Compact Object Headers by Default](https://openjdk.org/jeps/534)

### 12. ★★ Why are hand-written Java benchmarks wrong, and what is JMH?
KEYWORDS: jmh, microbenchmark, dead code elimination, constant folding, warm-up, blackhole, coordinated omission
> **A loop with `System.nanoTime()` mostly measures the JIT, not your code:** it may be interpreted at first, the result may be unused so the JIT removes the work (dead-code elimination), constants may be folded, and GC and other threads add noise. **JMH (Java Microbenchmark Harness) handles warm-up, forks a fresh JVM, and gives you `Blackhole` to consume results.**
> For load tests of services, beware coordinated omission: a tool that waits for each response hides the delays of requests that should have started.

Use JMH for algorithm and data-structure choices, and a load-testing tool (Gatling, k6, wrk2) for services. Report percentiles (p50, p95, p99), not averages, and the test conditions: hardware, JVM flags, data size, number of threads. A benchmark that cannot be repeated is an anecdote.

**Follow-ups to expect**
- What is coordinated omission? A load generator that sends the next request only after the previous reply under-counts the latency of a stall.
- What is false sharing? Threads writing to different variables that share a cache line slow each other down (see the concurrency topic).

SEE: JV4.5
READ: [JMH (OpenJDK Code Tools)](https://github.com/openjdk/jmh) · [How NOT to measure latency (Gil Tene)](https://www.youtube.com/watch?v=lJ8ydIuPFeU)

## Practice
**Exercise 1: read a GC log (30 minutes).** Run a small program that allocates in a loop with `-Xlog:gc*:file=gc.log` and `-Xmx64m`. Find the pause times, the heap before and after, and the cause of each collection. Done when you can explain one line of the log word by word.

**Exercise 2: leak and find it (45 minutes).** Write a program with a static list that grows. Run it with `-XX:+HeapDumpOnOutOfMemoryError -Xmx64m`. Open the dump in Eclipse MAT and find the leak from the dominator tree. Done when you can show the path to the GC root.

**Exercise 3: flight recording (30 minutes).** Start any CPU-bound program, record 30 seconds with `jcmd <pid> JFR.start`, open the file in JDK Mission Control or run `jfr print --events jdk.ExecutionSample`. Done when you can name the hottest method.

## Further reading
- [HotSpot Virtual Machine Garbage Collection Tuning Guide (JDK 25)](https://docs.oracle.com/en/java/javase/25/gctuning/) - collectors, sizing and tuning
- [JDK Flight Recorder (JDK 25)](https://docs.oracle.com/en/java/javase/25/jfapi/) - recording and events
- [Troubleshooting Guide (JDK 25)](https://docs.oracle.com/en/java/javase/25/troubleshoot/) - memory leaks, hangs and crashes
- [JEP 439: Generational ZGC](https://openjdk.org/jeps/439) - how and why ZGC became generational
- [JEP 519: Compact Object Headers](https://openjdk.org/jeps/519) - the memory saving, with measurements
- [async-profiler](https://github.com/async-profiler/async-profiler) - flame graphs for CPU, allocation and locks
- [Eclipse Memory Analyzer (MAT)](https://eclipse.dev/mat/) - heap dump analysis
