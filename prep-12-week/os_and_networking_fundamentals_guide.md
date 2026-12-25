# X4 · OS and Networking Fundamentals Interview Guide

| Topic | Title | Rating | Questions | Status |
| ----- | ----- | ----- | ----- | ----- |
| [**X4.1**](#x4-1) | Processes, threads, scheduling & context switches | ★★★ Must have | 1 | Ready |
| [**X4.2**](#x4-2) | Virtual memory, page cache, `mmap` & OOM killer | ★★★ Must have | 1 | Ready |
| [**X4.3**](#x4-3) | I/O multiplexing (`epoll`/`io_uring`) & zero-copy | ★★ Should have | 1 | Ready |
| [**X4.4**](#x4-4) | TCP/IP internals, congestion control & `TIME_WAIT` | ★★★ Must have | 1 | Ready |
| [**X4.5**](#x4-5) | DNS, NAT, load balancing & Linux network stack | ★★ Should have | 1 | Ready |
| [**X4Q**](#x4q) | Self-check quiz | ★★ Should have | 5 | Ready |

## X4 · OS and networking fundamentals (★ Good to have)

#### X4.1 · ★★★ · How do OS processes, kernel threads, CFS/EEVDF scheduling, and context switches affect JVM and container workloads?

> **SHORT ANSWER**
>
> **Processes isolate address spaces and file descriptors; kernel threads share an address space (`mm_struct`) and are scheduled across cores by Linux's scheduler (EEVDF in modern kernels), incurring both *direct* (syscall/mutex) and *indirect* (TLB/L1-L2 cache eviction) context-switch costs.** Over-subscribing OS threads far past CPU cores triggers run-queue delays and tail-latency spikes—which is why bounded pools or virtual threads (and cgroup awareness) matter.

**DETAILED ANSWER**

A context switch saves/restores CPU registers and swaps execution state, while the hidden tax often comes from **microarchitectural state**: flushing L1/L2 caches, invalidating TLB entries (especially across address spaces), and contending on run-queue locks.

**Key operational implications**

* **Run queue vs CPU utilization:** High `load average` with low idle CPU can mean runnable threads waiting behind lock/scheduler contention—or `D`-state (uninterruptible I/O) tasks.
* **Thread-per-request vs multiplexing:** Platform threads consume stack memory and kernel scheduling overhead; Java 25 virtual threads decouple concurrency from OS threads for I/O-bound work, though carrier threads and native/JNI sections still bind to kernel threads.
* **CPU quotas in containers:** CFS/cgroup bandwidth limits can throttle bursty GC/JIT threads even when host CPUs look partly idle ([SE7.2](distributed_systems_platform_prep.md#se7-2)).

```bash
# Inspect runnable tasks, context switches, and interrupts per second
vmstat 1 5
# Per-thread voluntary vs non-voluntary context switches
pidstat -wt 1 3
```

**Watch out.** Treating thread count as a substitute for fixing slow downstream I/O or lock contention only inflates stack memory and scheduler churn.

**See also:** [SE7.1](distributed_systems_platform_prep.md#se7-1) · [SE7.2](distributed_systems_platform_prep.md#se7-2) · [SE8.2](distributed_systems_platform_prep.md#se8-2)

#### X4.2 · ★★★ · How do virtual memory, page tables/TLB, the Linux page cache, `mmap`, and the OOM killer interact with databases and JVMs?

> **SHORT ANSWER**
>
> **Virtual memory maps process addresses to physical frames via multi-level page tables cached in the TLB, while Linux uses unused RAM as a *page cache* for disk blocks—meaning low "free" memory is normal, whereas `MemAvailable` exhaustion triggers swapping or the OOM killer.** Databases often rely on OS page cache/file-system buffering (or `mmap` with care), while JVMs manage a large heap internally and can be `OOMKilled` (`exit 137`) by **cgroup memory limits** before `OutOfMemoryError` fires.

**DETAILED ANSWER**

**Memory pressure signals to separate**

* **Anon pages (heap, stacks, native allocations):** Cannot simply be dropped; must swap out (if swap is enabled) or be OOM-killed.
* **Page cache / clean file pages:** Cheap to reclaim by dropping clean buffers—unless dirty writeback is throttled or thrashing.
* **Swap & NUMA:** Enabling swap on latency-sensitive JVMs can introduce multi-hundred-millisecond stalls; cross-socket NUMA accesses add latency if memory and threads drift across nodes.

```bash
free -h
grep -E 'MemTotal|MemAvailable|AnonPages|Buffers|Cached|SwapTotal|SwapFree' /proc/meminfo
dmesg -T | grep -iE 'oom-killer|killed process' | tail -n 10
```

**Watch out.** `mmap` can trigger `SIGBUS` if the backing file is truncated underneath a mapping, and large mappings can cause unpredictable page-fault latency spikes if not faulted/tuned carefully.

**See also:** [SE7.1](distributed_systems_platform_prep.md#se7-1) · [SH6.1](V14-shell-planned.md#sh6-1) · [SQ4.2](sql_databases_interview_prep.md#sq4-2)

#### X4.3 · ★★ · How do `epoll`, `io_uring`, and zero-copy transfers (`sendfile` / `splice`) scale high-throughput servers?

> **SHORT ANSWER**
>
> **`epoll` scales readiness notifications to tens of thousands of sockets in $O(1)$ amortized time (unlike `select`/`poll` $O(N)$ scans), while `io_uring` adds submission/completion ring buffers to amortize syscall overhead and support true async I/O.** Zero-copy paths (`sendfile`, `splice`, DMA) move bytes between storage/page cache and NIC buffers without copying payloads through user-space buffers.

**DETAILED ANSWER**

* **Level-triggered vs edge-triggered `epoll`:** Level-triggered is safer against missed drain loops; edge-triggered requires draining until `EAGAIN`/`EWOULDBLOCK` to avoid starvation.
* **Blocking vs non-blocking reality:** Even in event-driven runtimes, DNS lookups, TLS handshakes, or synchronous file/DB calls can stall unless offloaded.
* **Encryption caveat:** Application-layer TLS encryption often requires reading/transforming buffers in user space, limiting pure kernel zero-copy unless kTLS or hardware offload is in place.

**Watch out.** Event loops buy efficiency under high fan-out, not extra CPU cores; CPU-heavy serialization or compression still needs worker pools or offloading.

**See also:** [SE5.1](distributed_systems_platform_prep.md#se5-1) · [PY5.2](python_interview_prep.md#py5-2)

#### X4.4 · ★★★ · Walk through TCP 3-way handshake, flow vs congestion control, `TIME_WAIT`, keepalives, and why timeouts must align with retries.

> **SHORT ANSWER**
>
> **TCP establishes state via `SYN` / `SYN-ACK` / `ACK`, regulates sender rate via *flow control* (receiver window) and *congestion control* (CUBIC/BBR), and places the active closer in `TIME_WAIT` for $2 \times \text{MSL}$ to handle delayed duplicate segments.** Connection pools reuse sockets to amortize handshakes, while mismatched L4/L7 idle timeouts cause silent half-open resets (`RST` / `EOF`) during retries.

**DETAILED ANSWER**

**Operational failure modes**

* **`SYN` backlog / `accept` queue drops:** Spikes in new connections without enough workers or backlog tuning cause drops/retries.
* **`TIME_WAIT` vs ephemeral ports:** Short-lived outbound connections without pooling exhaust local ports; reusing `TIME_WAIT` sockets (`SO_REUSEADDR` / `tw_reuse` where appropriate) has strict rules.
* **Idle timeout mismatch:** If a NAT gateway or ALB drops idle TCP connections at 60 s and a client pool keeps them for 120 s, the next pooled request can hit a dead socket—pair keepalives/pooling bounds with idempotent retries ([RE1.2](rest_openapi_interview_prep.md#re1-2)).

```bash
ss -s
ss -tan state time-wait | wc -l
```

**Watch out.** Retrying non-idempotent writes after a TCP read timeout can still cause duplicate side effects even when the socket layer reports a clean error ([RE1.2](rest_openapi_interview_prep.md#re1-2), [SE9.4](system_design_workbook_prep.md#se9-4)).

**See also:** [RE6.1](rest_openapi_interview_prep.md#re6-1) · [SH6.3](V14-shell-planned.md#sh6-3)

#### X4.5 · ★★ · How do DNS caching, NAT/conntrack tables, and L4 vs L7 load balancers behave under Kubernetes scale?

> **SHORT ANSWER**
>
> **Name resolution layers stub/node caches, CoreDNS, and upstream resolvers (honoring TTLs and negative caching), while stateful NAT/firewalls track flows in `conntrack` tables that can drop packets if full or fragmented.** L4 balancers route packets/connections by IP/port (fast, blind to HTTP/2 streams), whereas L7 proxies terminate/inspect protocol frames for per-request routing, retries, and observability.

**DETAILED ANSWER**

* **DNS & JVM pitfalls:** Respect JVM network address cache TTLs, avoid overly aggressive `ndots` search-domain amplification in Kubernetes pods, and watch UDP-to-TCP fallback under large DNS answers.
* **`conntrack` & hairpin NAT:** High-churn short connections or asymmetric routing can exhaust `conntrack` entries, manifesting as intermittent packet drops rather than clean `Connection refused`.
* **HTTP/2 multiplexing quirk:** A single long-lived L4 connection pins all streams to one backend pod until L7 balancing or connection rotation intervenes ([RE6.1](rest_openapi_interview_prep.md#re6-1)).

```bash
dig +noall +answer +stats api.internal
cat /proc/sys/net/netfilter/nf_conntrack_count /proc/sys/net/netfilter/nf_conntrack_max 2>/dev/null || true
```

**Watch out.** Do not blame application code for "random 500s" before checking `conntrack` drops, CoreDNS throttling, and upstream idle-timeout mismatches.

**See also:** [SE6.3](V14-shell-planned.md#sh6-3) · [SE7.3](distributed_systems_platform_prep.md#se7-3) · [RE6.1](rest_openapi_interview_prep.md#re6-1)

## X4Q · Self-check quiz (★★ Should have)

#### X4Q.1 · ★★★ · A pod is `OOMKilled` (`exit 137`) even though `free -h` on the worker node shows plenty of RAM. Why?

> **SHORT ANSWER**
>
> **Container memory enforcement is scoped to the cgroup memory limit, not the whole host's physical RAM.**

**DETAILED ANSWER**

Exceeding the pod's `memory.max` (cgroups v2) limit triggers an in-cgroup OOM kill regardless of spare capacity on other pods or the node.

**See also:** [X4.2](#x4-2) · [SE7.1](distributed_systems_platform_prep.md#se7-1)

#### X4Q.2 · ★★★ · Why does a client sometimes get `Connection reset by peer` on the first request over a pooled HTTP connection?

> **SHORT ANSWER**
>
> **The server or an intervening firewall/LB closed the idle TCP socket while the client pool still thought it was reusable.**

**DETAILED ANSWER**

Configure pool max-lifetime/idle eviction below upstream idle timeouts, enable health checks/eviction, and keep retries scoped to idempotent operations.

**See also:** [X4.4](#x4-4)

#### X4Q.3 · ★★ · When is `epoll` edge-triggered mode more likely to hang a connection than level-triggered mode?

> **SHORT ANSWER**
>
> **When the handler stops reading/writing before exhausting the socket buffer (`EAGAIN`), because no new edge transition fires for unread bytes.**

**DETAILED ANSWER**

Edge-triggered sockets require draining in a loop until `EAGAIN`/`EWOULDBLOCK` is observed.

**See also:** [X4.3](#x4-3)

#### X4Q.4 · ★★ · Why can a high-throughput service see intermittent packet drops with zero CPU saturation on its NIC?

> **SHORT ANSWER**
>
> **Kernel ring buffers, `conntrack` tables, or socket `backlog` queues can overflow from bursty traffic or slow consumers.**

**DETAILED ANSWER**

Inspect `netstat -s` / `ethtool -S` / `conntrack` counters alongside application thread-pool saturation.

**See also:** [X4.5](#x4-5) · [SH6.3](V14-shell-planned.md#sh6-3)

#### X4Q.5 · ★★ · Does closing a TCP socket immediately free its local `(ip, port)` tuple for brand-new connections?

> **SHORT ANSWER**
>
> **Not necessarily—the active closer typically enters `TIME_WAIT` for $2 \times \text{MSL}$ to absorb stray/delayed packets.**

**DETAILED ANSWER**

For outbound client connections, port reuse and connection pooling keep ephemeral port usage bounded.

**See also:** [X4.4](#x4-4)