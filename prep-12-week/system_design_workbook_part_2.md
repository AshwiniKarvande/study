# V09 (Part 2) · System Design Workbook (`SE9.13`–`SE9.19`)

| Topic | Title | Rating | Questions | Status |
|---|---|---|---|---|
| [**SE9 (Part 2)**](#se9-part2) | Advanced product, streaming & infra case studies (`SE9.13`–`SE9.19`) | ★★★ Must have | 7 | Ready |
| [**SDQ2**](#sdq2) | Self-check architectural trade-off quiz (Part 2) | ★★ Should have | 7 | Ready |

---

<a id="se9-part2"></a>

## SE9 (Part 2) · Advanced Case Studies (★★★ Must have)

<a id="se9-13"></a>

#### SE9.13 · ★★★ · Case Study 12: Design a Global **Video Streaming & Live Broadcast Platform** (`YouTube` / `Netflix` / `Twitch`) — Resumable 50 GB Uploads, Parallel DAG Transcoding, Adaptive Bitrate (`HLS`/`DASH`), and `10M` Concurrent Live Viewers!

> **SHORT ANSWER**
>
> **Video platforms separate a heavy asynchronous *Upload & DAG Transcoding Pipeline* from an edge-offloaded *Adaptive Bitrate (ABR) Delivery Plane*: creators upload raw 4K files directly to **S3 Multipart Pre-signed URLs**, an orchestrator splits the video on keyframe (**GOP — Group of Pictures**) boundaries into independent 4-second chunks so 100 Spot workers transcode `1080p/720p/480p` (`AV1` / `H.265` / `H.264`) in parallel in seconds rather than hours, and outputs static `.m4s`/`.ts` segments + an **HLS (`.m3u8`) / MPEG-DASH (`.mpd`) manifest** served **99%+ directly from Multi-Tier Edge CDNs (ISP PoPs like Netflix Open Connect + Origin Shielding)**!** For live broadcasts (`Twitch` / IPL cricket), ingest via **WebRTC / SRT / RTMP**, transcode rolling 1–2s chunks in real-time memory, and deliver via **Low-Latency HLS (`LL-HLS`)**!

**DETAILED ANSWER**

**1. Capacity & Bandwidth Reality Check**
- Suppose `50M DAU` watch `1 hour/day` at an average `4 Mbps` (`0.5 MB/s` = `1.8 GB/hr`):
  - **Egress Bandwidth:** $50\text{M} \times 1.8\text{ GB} = \mathbf{90\text{ PB/day}}$ ($\sim 8.3\text{ Tbps}$ average, $25+\text{ Tbps}$ peak evening!). **No cloud origin data center can serve 25 Tbps directly without going bankrupt on egress fees**—serving bytes from **ISP-colocated Edge CDN caches** is the entire economic survival of video streaming!
- **Uploads:** `500 hours` of video uploaded every minute $\rightarrow$ transcoding sequentially on 1 CPU takes $2\times$ real-time; parallelizing at **GOP chunk level** cuts processing latency of a 1-hour video to `< 60 seconds`!

**2. End-to-End VOD & Live Streaming Architecture**

```text
1. RESUMABLE UPLOAD & PARALLEL DAG TRANSCODING (VOD):
   Creator ──► API Svc (creates `video_id`, returns S3 Multipart Pre-signed URLs + ETag tracking for resume)
   Creator ══(Direct binary chunks)══► [ Raw S3 Bucket ] ──(S3 Event)──► [ Kafka `video.uploaded` ]
                                                                                │
                                                                                ▼
                                         [ DAG Transcode Orchestrator (Temporal / Step Functions) ]
                                           ├─ Step 1: Demux Audio/Subtitles & Split Video at **GOP Keyframes** (4s chunks)
                                           ├─ Step 2: Parallel Spot Worker Fleet:
                                           │    • Video Encoders: `2160p AV1`, `1080p H.265`, `720p/360p H.264` (Per-Title Encoding!)
                                           │    • Thumbnails / Sprite Sheets + Content Safety CSAM/Copyright Fingerprint
                                           │    • Audio Tracks (Multi-language AAC/Opus + Whisper AI Auto-Captions `.vtt`)
                                           └─ Step 3: Package CMAF segments + Master `manifest.m3u8` / `.mpd` ──► [ CDN Origin S3 ]

2. PLAYBACK & ADAPTIVE BITRATE (ABR) STREAMING:
   Player ──► Metadata Svc (`GET /v1/videos/{id}` -> signed short-TTL CDN URL for Master Manifest + DRM License URL)
   Player ══► [ Tier-1 ISP Edge PoP CDN ] ──(miss)──► [ Tier-2 Regional Origin Shield ] ──(miss)──► [ Origin S3 ]
   (Client Player ABR loop measures local buffer + throughput every 2s segment and switches `480p <-> 1080p` seamlessly!)
```

**3. Four High-Signal Engineering Deep Dives**
1. **Why Split on GOP (Group of Pictures / `I-frame`) Boundaries?**
   Video compression uses **`I-frames`** (full image keyframes) followed by delta **`P/B-frames`** referencing adjacent frames. Slicing at arbitrary byte/time offsets without aligning on an `I-frame` produces un-decodable corrupted chunks and causes player glitches whenever ABR switches from `720p` Chunk #14 to `1080p` Chunk #15!
2. **Per-Title / Per-Scene Convex-Hull Encoding + Codec Tiering:**
   A simple 2D cartoon looks crystal-clear at `1.2 Mbps` for `1080p`, whereas fast-motion confetti sports needs `6 Mbps`. **Per-Title Encoding** runs quick complexity probes to pick custom bitrate ladders per video—and **Codec Tiering** encodes **100% of uploads in cheap fast `H.264`** immediately so long-tail videos (`< 100` views) don't waste GPU dollars, while spending `10x` compute on **`AV1` / `VP9`** (`40%` smaller bandwidth!) **only for popular videos generating `> 10,000` views**!
3. **Origin Shielding Against Viral Live Events (`10M` IPL Cricket / Twitch Viewers):**
   When a live `2-second` segment `seg_9042.m4s` becomes ready, `5,000` global Edge PoP servers simultaneously miss cache at the exact same millisecond! Without a **Regional Origin Shield + Request Coalescing (*Collapsed Forwarding*)**, `5,000` concurrent requests hammer S3/Origin. With Request Coalescing at the Shield tier, **only 1 upstream fetch** pulls `seg_9042.m4s` from Origin while the other `4,999` edge nodes stream from that single in-flight buffer!
4. **DRM & Anti-Hotlinking Security:**
   Sign CDN manifest/segment URLs with short-lived HMAC tokens scoped to viewer subnet/session, and encrypt premium content via **CMAF Common Encryption (`AES-128`)** unlocking decryption keys inside hardware-backed **Widevine / FairPlay / PlayReady** CDMs.

**Watch out.** Mentioning **selective `AV1` encoding only for popular top-10% videos (saving massive transcode compute on the 80% of YouTube uploads that get `< 50` views!)** + **Origin Shield Collapsed Forwarding for live segments** demonstrates true hyperscale media-platform judgment.

**See also:** [SE9.1](#se9-1) · [SE9.11](#se9-11)

**Read more:** [Netflix Tech Blog — Per-Title Encode Optimization & Open Connect CDN](https://netflixtechblog.com/)

---

<a id="se9-14"></a>

#### SE9.14 · ★★★ · Case Study 13: Design a Real-Time **Top-K Heavy Hitters** (`Trending Hashtags / Songs`) AND a Global **Gaming Leaderboard** (`25M` Concurrent Players)!

> **SHORT ANSWER**
>
> **Notice that *Top-K Trending Stream Heavy Hitters* and *Exact Player Rank Leaderboards* look similar on the surface, yet require **completely different data structures**!** For **Top-K Heavy Hitters** across `1,000,000` unbounded events/sec (trending hashtags, DDoS source IPs, most-played songs in the last 15m/1h/24h), maintaining exact counters per unique string over sliding windows blows up RAM and network shuffle—combine a **Fast Path** (**`Count-Min Sketch` fixed-size probabilistic frequency matrix + a bounded `Size-K Min-Heap`** inside Flink tumbling/sliding windows, delivering sub-second approximate Top-K in `< 10 MB` RAM!) with an optional **Exact Batch/Stream Aggregation Path** partitioned by `hash(item)`. For **Exact Gaming Leaderboards** (`"You are Rank #14,892 out of 25M players"`), use **Redis Sorted Sets (`ZADD`, `ZREVRANK`, `ZREVRANGE` in $O(\log N)$)**—scaling past 1 Redis node via **Score-Range Sharding** or **Segment-Tree Bucket Prefix Sums**!

**DETAILED ANSWER**

Interviewers frequently pair or pivot between these two problems specifically to test whether you know when **probabilistic sketches** beat exact trees!

**1. Problem A: Real-Time Top-K Trending Heavy Hitters (`1M` events/sec, billions of distinct keys)**

```text
Events (`hashtag`, `song_id`, `search_term`) ──► [ Edge Local Pre-Aggregator (1s flush Map -> cuts Kafka traffic 20x!) ]
                                                       │
                                                       ▼
                                           [ Kafka (Partitioned by `item_key`) ]
                                             ├──► Fast Path (< 2s latency): Flink `Count-Min Sketch + Top-K Min-Heap` per 1m window
                                             │      ──► Merge window Top-K lists in Coordinator ──► Redis `trending:15m`
                                             └──► Exact Path (1m–1h billing/charts): Flink Keyed Tumbling `1m` Counts
                                                    ──► ClickHouse Rollup Tables (`ORDER BY (window_start, count DESC)`)
```

- **How `Count-Min Sketch (CMS)` + `Min-Heap (Size K)` Works in $O(1)$ Space:**
  - A `CMS` is a 2D integer array of $d = 5$ hash rows $\times$ $w = 20,000$ columns (`400 KB` total RAM—even for **10 billion** unique hashtags!).
  - On event `item`: hash `item` with $h_1..h_5$, increment `cms[row][h_row(item)]++`, and take `estCount = min(cms[0..4])` (taking the `min` across 5 independent hash functions minimizes hash-collision overestimation; `CMS` **never underestimates**!).
  - Compare `estCount` against the root of a local **`Min-Heap` of size $K = 100$**: if `item` is already in the heap, update its count; else if `estCount > heap.peek().count`, pop the minimum and insert `(item, estCount)`!
- **Multi-Horizon Sliding Windows (`Last 1 Hour` = sum of sixty `1-Minute` panes):**
  Don't retain individual raw events for 24 hours in memory! Emit compact `1-minute` Top-$5K$ panes (e.g., Top 5,000 per minute) and merge 60 panes to compute Top 100 for the hour! *(Bonus product insight: True **"Trending"** isn't raw volume—otherwise `#love` or `#the` sits at `#1` every day forever! Rank by **Velocity / Z-Score Surge**: `(current_15m_rate - historical_ewma_baseline) / stddev`!)*

**2. Problem B: Global Exact Gaming Leaderboard (`25M` Active Monthly Players)**
- **Up to `~5M–10M` players (`< 100k` updates/sec):** **1 Single Primary Redis Node (+ Read Replicas)** holds `25M` `(8B userId + 8B float64 score)` entries inside **1 `ZSET` in `~2.5 GB` RAM**!
  - `ZADD lb:season_4 1950 "u_42"` ($O(\log N)$), `ZREVRANK lb:season_4 "u_42"` (exact 0-indexed global rank in `< 0.2ms`!), `ZREVRANGE lb:season_4 0 9 WITHSCORES` (Top 10).
  - *Tie-Breaking Timestamp Trick:* Redis `ZSET` sorts equal scores lexicographically by `member` string! To ensure the **player who reached `1950` points FIRST ranks higher**, pack the inverted timestamp into the lower decimal/mantissa bits of the 64-bit IEEE-754 score: `compositeScore = (points * 1e10) + (MAX_EPOCH_SEC - achievedEpochSec)` (watching the 53-bit integer precision ceiling, or storing `BIGINT` in DB and scaling fixed-range scores)!
- **Scaling Beyond 1 Redis Shard (`100M+` players / `500k` score updates/sec):**
  - *Why Hash-Sharding by `user_id` hurts `ZREVRANK`:* Fetching Top 10 works via scatter-gather across 10 shards, **but asking *"What is Alice's exact global rank (`#4,192,011`)?"* requires querying `ZCOUNT(alice_score, +inf)` across ALL 10 shards on every read!**
  - **Better Sharding: Fixed Score-Bucket / Tier Partitioning!** Partition players by score range (`Shard 1: [0..999]`, `Shard 2: [1000..1999]`, ..., `Shard 10: [9000+]`), maintaining a tiny atomic **`total_players_in_shard`** counter per shard! Alice (`score = 2450`, in `Shard 3`) computes her exact global rank in **1 single local Redis call**:
    $$\text{GlobalRank}(\text{Alice}) = \text{Count}(\text{Shard}_{10}..\text{Shard}_4) + \texttt{ZREVRANK}_{\text{Shard}_3}(\text{Alice}) + 1$$

**Watch out.** Mentioning **Z-Score Velocity vs Raw Volume for "Trending"** on Heavy Hitters, and **Score-Range Sharding + Prefix Counts + Timestamp Tie-Breaking** on Redis Leaderboards, instantly elevates your answer to Principal caliber.

**See also:** [SE9.1](#se9-1) · [SE9.10](#se9-10) · [SE9.18](#se9-18)

**Read more:** [Count-Min Sketch Paper — Cormode & Muthukrishnan](http://dimacs.rutgers.edu/~graham/pubs/papers/cm-full.pdf)

---

<a id="se9-15"></a>

#### SE9.15 · ★★★ · Case Study 14: Design a **Distributed Job Scheduler & Delayed Task Queue** (` Cron-as-a-Service` / `Airflow` / `Uber Cherami` / *"Execute Webhook in 37 Minutes"*) — `10,000` Jobs/Sec, At-Least-Once Execution, and Crash Recovery!

> **SHORT ANSWER**
>
> **Split *Durable Storage* from *Real-Time Triggering* using a **Two-Tier Bucketed Architecture**: persist scheduled tasks in a partitioned relational/wide-column store (`PostgreSQL` / `Cassandra`) indexed by `(time_bucket_minute, shard_id, next_run_at)`, have sharded **Scheduler Poller** nodes claim upcoming `1-minute` buckets via `SELECT ... FOR UPDATE SKIP LOCKED` (or lease ownership via etcd/ZooKeeper) and load near-term tasks (`< 60s` away) into an ultra-fast in-memory **Hierarchical Timing Wheel** (or Redis `ZSET` delayed queue), which fires ready tasks onto **Kafka / SQS** at millisecond precision!** Worker pods execute tasks with a **Visibility Lease (`heartbeat` renewal) + monotonically increasing `execution_attempt_token` (fencing token)** so crashed workers get retried automatically while downstream targets stay idempotent!

**DETAILED ANSWER**

Many distributed workflows need delayed execution (*"Cancel unpaid order if still pending after 15m"*, *"Run tenant payroll cron `0 0 1 * *`"*, *"Retry failed webhook in `2m, 8m, 32m`"*).

**1. Why Single-Mechanism Designs Fail at Scale**
- **Naive SQL Polling alone (`SELECT * FROM jobs WHERE status='PENDING' AND run_at <= NOW()`):** Scanning a 500M-row table across 50 poller pods every 500ms hammers B-Tree indexes and suffers lock contention unless carefully time-bucketed + `SKIP LOCKED` sharded.
- **Kafka alone:** Kafka topics are strict FIFO logs—you **cannot** hold a `37-minute` delayed message on a partition while consuming a `5-second` message behind it (unless creating fixeddiscrete delay-tier topics `delay-5s`, `delay-1m`, `delay-30m`, which cannot support arbitrary user cron times!).
- **Redis `ZSET` alone:** Fast $O(\log N)$ `ZRANGEBYSCORE jobs 0 <now>`, *but* holding 500 million future tasks purely in DRAM is expensive and risks data loss on primary failover before AOF/replica sync!

**2. Production Two-Tier Scheduler + Worker Lease Architecture**

```text
Client (`POST /v1/jobs` — one-off `runAt` OR recurring `cronExpr` + `Idempotency-Key`)
  │
  ▼
[ Job API Svc ] ──► Compute `next_run_at`, assign `shard_id = hash(job_id) % 256`
                ──► Persist in **Partitioned `scheduled_jobs` DB** (`PK: (shard_id, next_run_bucket_min, job_id)`)

[ Sharded Scheduler Nodes (etcd assigns disjoint `shard_id` ranges `0..31`, `32..63` to active pods!) ]
  ├── Every 10s: Pre-fetch assigned shard's next 60s window into in-memory **Hierarchical Timing Wheel** ($O(1)$ insert/tick!)
  └── On exact `run_at` tick:
        1. Atomically transition DB `job_executions(exec_id, job_id, attempt=1, status=DISPATCHED, lease_until=NOW()+60s)`
        2. Publish `{job_id, exec_id, attempt_fencing_token}` to **Kafka / SQS Ready Queue**!
        3. If recurring `cron`: compute *next* `next_run_at` (respecting `misfirePolicy: SKIP | FIRE_ONCE` & `concurrencyPolicy: FORBID`)!
              │
              ▼
[ Stateless Execution Worker Fleet (Autoscaled on Queue Depth via KEDA) ]
  ├── Renew `lease_until` heartbeat every 20s if job runs long
  ├── Pass `X-Job-Execution-Id` + `X-Fencing-Token` to target HTTP/gRPC endpoint (Target deduplicates!)
  └── Report `SUCCEEDED` or schedule exponential backoff retry (`attempt + 1`, up to `maxRetries` -> `DEAD_LETTER`)!
```

**3. Three Critical Corner Cases Interviewers Always Ask**
1. **What if a Worker Pod crashes (`kill -9`) halfway through executing a 2-minute job?**
   - Its `20s` heartbeat stops; `lease_until` (`NOW() + 60s`) expires!
   - A **Lease Reaper / Visibility Timeout Scanner** finds `status = DISPATCHED AND lease_until < NOW()`, increments `attempt = 2` (new **Fencing Token = 2**!), extends `lease_until`, and re-enqueues to Kafka (`At-Least-Once` guarantee!).
2. **How does a Hierarchical Timing Wheel beat a `PriorityQueue` (`DelayQueue`) in RAM?**
   - Java's `DelayQueue` / binary heap takes $O(\log N)$ per insert/cancel across 5M queued timers. Netty/Kafka's **Hierarchical Timing Wheel** (circular array of 60 `1s` slots $\rightarrow$ cascading 60 `1m` slots $\rightarrow$ 24 `1h` slots, like a mechanical clock!) performs timer insert and cancellation in **$O(1)$ amortized time**!
3. **Cron Misfire & Overlapping Execution Policies (`concurrencyPolicy: FORBID`):**
   - Suppose a 5-minute cron (`*/5 * * * *`) takes `8 minutes` to finish today. At minute 5, the scheduler sees `active_execution_id IS NOT NULL`:
     - `ALLOW`: Run concurrently.
     - `FORBID` (safest default for financial reconciliations!): Skip/defer the `00:05` tick until `00:08` completes.

**Watch out.** Explicitly defining **`shard_id` ownership via etcd (eliminating cross-poller DB lock contention!)**, **`lease_until` heartbeats for crashed workers**, and **`concurrencyPolicy: FORBID` for overlapping crons** hits every mark of a battle-tested platform design.

**See also:** [SE9.3](#se9-3) · [SE9.8](#se9-8)

**Read more:** [Hashed and Hierarchical Timing Wheels — Varghese & Lauck](https://dl.acm.org/doi/10.1145/41457.37504)

---

<a id="se9-16"></a>

#### SE9.16 · ★★★ · Case Study 15: Design a Distributed **Web Crawler** (`Googlebot` / `Common Crawl` / `AI Training Data Crawler`) — `10 Billion` Pages/Month, Politeness vs Priority, Spider Traps, and Near-Duplicate Detection!

> **SHORT ANSWER**
>
> **A web crawler's hardest constraint is NOT raw download bandwidth—it is *Politeness* (never hammering any single target hostname with more than 1 concurrent request every `1–5s` while respecting `robots.txt` `Crawl-delay`, otherwise target sites crash or IP-ban you!) balanced against *Priority* (crawling breaking news hourly vs static archives monthly).** Solve both with a **Two-Stage URL Frontier**: a **Front Priority Queue** (`PageRank + Freshness` score assigning URLs into $F$ priority bias queues) feeds a **Back Politeness Router** that hashes **`hostname` consistently into dedicated per-host FIFO queues** mapped 1-to-1 to worker threads gated by a min-heap of `next_allowed_fetch_time(host)`! Deduplicate exact URLs with canonicalization + sharded **Bloom Filters / RocksDB**, and skip near-duplicate scraped pages (mirrors, session-ID URLs) using **64-bit `SimHash` Hamming distance ($\le 3$ bits)**!

**DETAILED ANSWER**

**1. Throughput Math**
- `10 Billion` pages / `2.6M` seconds $\approx$ **`4,000 pages/sec`** average (`~12,000 pages/sec` peak).
- Average compressed HTML size `~100 KB` $\rightarrow$ `400 MB/s` (`3.2 Gbps` ingress bandwidth); `1 PB/month` compressed raw HTML stored in **S3 WARC archives**.

**2. Complete Crawler Pipeline & Two-Stage URL Frontier**

```text
           ┌─────────────────── TWO-STAGE URL FRONTIER ───────────────────┐
Seed URLs ─► [ Front Queues: Priority Scorer ]                            │
           │   (Q1: High PageRank/News ... Qk: Long-tail)                 │
           │        │ (Weighted biased selector)                          │
           │        ▼                                                     │
           │ [ Back Queues: Politeness Hostname Router ]                  │
           │   (Hash `domain` -> 1 Host = 1 Queue; Heap of `nextFetchTs`) │
           └────────┼─────────────────────────────────────────────────────┘
                    ▼
        [ Fetcher Worker Fleet (Async Netty / Virtual Threads; Headless Chromium ONLY for 5% SPA pages!) ]
          ├── 1. Local + Distributed **Async DNS Cache** (standard OS `getaddrinfo` blocks & becomes bottleneck at 10k/s!)
          ├── 2. **`robots.txt` Cache** (Redis + S3, TTL 24h; honor `Disallow` & `Crawl-delay`!)
          └── 3. Bounded Stream Download (Hard cap `maxSize = 10 MB`, `timeout = 10s`, block SSRF private IPs!)
                    │
                    ▼
        [ Content Dedup & HTML Link Extractor ]
          ├── Exact Content Hash (`SHA-256`) + **Near-Duplicate `SimHash` (64-bit fingerprint, Hamming dist <= 3)**!
          │    (If duplicate of existing doc -> store alias pointer only, skip re-indexing!)
          ├── Archive raw WARC to S3 + emit parsed text to Search / LLM Pre-Training Pipeline
          └── Extract `<a href>` -> **URL Canonicalizer** -> **Spider-Trap Filter** -> **URL Seen? (Sharded RocksDB + Bloom Filter)** -> Back to Frontier!
```

**3. Four Classic Crawler Failure Traps & Defenses**
1. **URL Canonicalization (Before Deduplication!):**
   `HTTP://Example.COM:80/a/b/../c?utm_source=x&b=2&a=1#top` and `http://example.com/a/c?a=1&b=2` are the **exact same page**! Lowercase scheme/host, strip default ports (`:80`/`:443`) & `#fragments`, resolve `../`, sort query params alphabetically, and strip known tracking params (`utm_*`, `fbclid`).
2. **Spider Traps (Infinite Dynamic URLs!):**
   An unguarded calendar widget `/calendar/2027/01` $\rightarrow$ `/calendar/2027/02` $\rightarrow$ `/calendar/9999/12` (or infinite faceted filter combinations `/shoes?color=red&size=9&sort=...`) traps crawlers indefinitely!
   - **Defenses:** Cap max URL string length (`<= 512` chars), cap max directory depth (`<= 12` slashes), enforce **per-domain crawl budgets**, and immediately throttle domains whose `SimHash` near-duplicate ratio spikes above `80%`!
3. **How `SimHash` Catches Near-Duplicates (Unlike `SHA-256`!):**
   Changing 1 timestamp ("Page rendered at 12:04:01") changes 50% of bits in `SHA-256` (avalanche effect), making two 99.9%-identical mirror articles look completely unrelated! **Charikar's `SimHash`** hashes weighted 3-word shingles and sums `+w / -w` across 64 bit positions: two pages differing by a timestamp or header ad produce 64-bit fingerprints differing in **at most 2–3 bits (Hamming distance $\le 3$)**, searchable in microseconds via pigeonhole bit-chunk tables!
4. **Static HTML Fetcher vs Headless Browser (`Playwright`/`Chromium`) Tiering:**
   Rendering JS in headless Chrome costs **$50\times$ more CPU & RAM** than a raw HTTP `GET`! Fetch raw HTML first (`95%` of pages / SSR sites); route *only* empty SPA shells (`<div id="root"></div>`) to an isolated sandboxed Headless Browser pool!

**Watch out.** Highlighting the **Front-Priority / Back-Politeness Two-Stage Frontier** + **`SimHash` vs `SHA-256` for near-duplicate mirror pages** + **50x cost tiering between raw HTTP fetch and headless JS rendering** nails every crawler rubric point.

**See also:** [SE9.10](#se9-10) · [SE9.12](#se9-12)

**Read more:** [Mercator / Google Web Crawler Architecture & Charikar SimHash](https://nlp.stanford.edu/IR-book/html/htmledition/web-crawling-and-indexes-1.html)

---

<a id="se9-17"></a>

#### SE9.17 · ★★★ · Case Study 16: Design Real-Time **Collaborative Document Editing** (`Google Docs` / `Notion` / `Figma`) — Concurrent Keystrokes, Offline Edits, Cursor Presence, and `OT` vs `CRDT`s!

> **SHORT ANSWER**
>
> **Concurrent collaborative editing requires *Strong Eventual Consistency* (any two clients applying concurrent edits in different arrival orders must converge mathematically to the *exact same document state* without locking paragraphs!).** Compare the two convergence engines: **Operational Transformation (`OT` — Google Docs)** transforms positional index offsets (`insert(pos=5, 'X')`) through a **single authoritative Document Room Server** assigning total sequence order (compact wire/memory overhead, *hard* to support peer-to-peer or weeks-long offline merges), whereas **CRDTs (*Conflict-Free Replicated Data Types* — `Yjs` / `Automerge` / `Figma`)** assign every character/property a **globally unique fractional/causal ID (`(clientId, clock)`)** so operations commute mathematically in *any* arrival order—making **multi-day offline editing + instant merge trivial**, at the cost of tombstone metadata compaction!

**DETAILED ANSWER**

**1. Why Naive Positional Edits Corrupt Text Immediately**
Suppose initial text is `"CAT"` (indices `0:C, 1:A, 2:T`). Concurrently at `t=0`:
- **Alice** inserts `'H'` at index `1` (`insert(1, 'H')` $\rightarrow$ intends `"CHAT"`).
- **Bob** deletes `'T'` at index `2` (`delete(2)` $\rightarrow$ intends `"CA"`).
- If Bob applies his `delete(2)` locally (`"CA"`), and *then* receives Alice's untransformed `insert(1, 'H')`, Bob gets `"CHA"`.
- If Alice applies her `insert(1, 'H')` locally (`"CHAT"`, shifting `'T'` from index `2` to **`3`**!), and *then* applies Bob's untransformed `delete(2)`, Alice deletes `'A'` instead of `'T'`, getting **`"CHT"`**! **Document diverged permanently!**

**2. Comparing `OT` vs `CRDT`s (Guaranteed Senior/Staff Deep Dive!)**

| Dimension | Operational Transformation (`OT` — Google Docs) | Sequence / Map `CRDT`s (`Yjs` RGA/YATA, `Automerge`, `Figma` LWW-Element-Set) |
|---|---|---|
| **Core Mechanism** | Keeps numeric array indices; central server sequences ops (`rev 1, 2, 3`) and runs `transform(opB, opA)` (`delete(2)` $\rightarrow$ `delete(3)`!). | Gives each element an **immutable logical ID + left/right neighbor pointers** (never shifts integer positions!). Operations are commutative & idempotent by algebra. |
| **Server Topology** | **Requires 1 Single Authoritative Room Coordinator** per active document to serialize revisions! | Works over central WebSocket relay, **multi-day Offline Local-First tabs**, or P2P seamlessly! |
| **Memory & Tombstones** | **Very compact** (stores plain string + linear op revision log). | Deleted items stay as hidden **Tombstones** until compacted (`Yjs` compresses contiguous runs of characters `"hello world"` into a single `Item` struct so RAM stays tiny!). |
| **Best Fit** | Server-centric rich text editors requiring minimal client memory footprint. | **Modern Local-First apps (`Notion`, `Linear`, `Figma` canvas object graphs, offline mobile editors).** |

**3. Production Architecture (Stateful Document Room Gateway + Snapshotting)**

```text
Clients (Alice, Bob — Local IndexedDB buffer for instant 0ms keystroke echo & offline resilience!)
   ║
   ║ WebSocket (Routed via Consistent-Hash / Directory Registry on `doc_id` to ONE active Collaboration Room Pod!)
   ▼
[ Stateful Document Collaboration Pod (Holds `doc_id` CRDT / OT state warm in RAM) ]
  ├── **Ephemeral Channel (Unpersisted UDP/WS Memory Only!):** Live mouse cursors, text selection highlights, "Alice is typing"
  │     (Throttled to 20 Hz; NEVER write cursor movements to PostgreSQL/Kafka!)
  ├── **Durable Mutation Channel:**
  │     1. Validate edit ACL (`VIEWER` vs `COMMENTER` vs `EDITOR` — revoke live WS write scope immediately if shared permission drops!)
  │     2. Append compact binary op delta (`revision++`) to **Write-Ahead Operation Log** (PostgreSQL / DynamoDB / Kafka `doc_ops`)
  │     3. Broadcast delta to all connected room sockets (`< 30ms`) + ACK sender!
  └── **Background Compactor / Snapshotter:**
        Every `500` ops (or when last user leaves room after 2m idle): fold op log into an immutable **Compressed Document Snapshot (`S3`)**,
        record named Version History checkpoints, and unload `doc_id` from pod RAM!
```

**4. What Happens When Collaboration Pod #4 Crashes Mid-Session?**
1. Clients reconnect with their `last_acked_rev` / CRDT State Vector (`sv`).
2. Directory assigns `doc_id` to surviving **Pod #9** (using an `etcd`/DB lease **fencing token** so split-brain Pod #4 can no longer append to `doc_ops`!).
3. Pod #9 loads latest `S3 Snapshot (rev 4500)` + replays `doc_ops (4501..4582)` from DB in `< 40ms`, syncs any un-acked offline client CRDT deltas via state-vector diff, and editing continues with **zero lost keystrokes**!

**Watch out.** Separating the **Ephemeral Cursor/Awareness Plane (in-memory broadcast only)** from the **Durable Document Op-Log + Periodic S3 Snapshot Compaction** + **Room-Pod Single-Writer Lease Fencing** is the exact blueprint interviewers at Notion, Figma, Google, and Atlassian look for.

**See also:** [SE9.6](#se9-6) · [SE9.11](#se9-11)

**Read more:** [How Figma's Multiplayer Technology Works](https://www.figma.com/blog/how-figmas-multiplayer-technology-works/) · [CRDTs & Yjs Internals](https://crdt.tech/)

---

<a id="se9-18"></a>

#### SE9.18 · ★★ · Case Study 17: Design a Real-Time **Ad Click Aggregator & Billing Attribution Pipeline** (`Google Ads` / `Meta Ads`) — `2M` Impressions/Sec, `100k` Clicks/Sec, Click-Fraud Dedup, Late Events, and Exact Billing Reconciliation!

> **SHORT ANSWER**
>
> **Ad-tech aggregation balances *two conflicting business SLAs*: advertisers demand `< 15-second` real-time campaign dashboards & budget-exhaustion cutoffs, while finance demands **100% exact, fraud-filtered, zero-double-billed invoices** despite mobile offline delays delivering clicks hours late!** Solve this with a **Kappa / Hybrid Streaming + Batch Reconciliation Architecture**: assign a server-signed **`impression_id` token** when serving each ad, join the `Click Stream` against the `Impression Stream` in **Apache Flink** (co-partitioned on `impression_id` with **Event-Time Watermarks + RocksDB state TTL**) to deduplicate bot double-clicks, feed real-time `1-minute` aggregates into **ClickHouse / OLAP** (and trigger budget-cutoff signals when `spend >= campaign_daily_cap`), and run an immutable **hourly/daily Iceberg/Spark Settlement Batch** over raw S3 logs as the authoritative financial invoice source!

**DETAILED ANSWER**

**1. Scale & Data Integrity Threats**
- `2,000,000` ad impressions/sec + `100,000` clicks/sec (`5% CTR`).
- **Adversarial environment:** Competitor bots click an advertiser's `$15 CPC` ad 5,000 times to drain their budget, or a user double-taps an ad twice in 300ms!
  - **Cryptographic `impression_id` Token Defense:** Never let clients just `POST /click?ad_id=99` (trivial for scripts to forge millions of fake clicks without ever viewing an ad!). When the Ad Server renders an impression, it mints a short-lived HMAC-signed `impression_token(imp_id, ad_id, campaign_id, user_hash, served_ts)`. Only clicks presenting a valid signed `impression_token` *and* matching an actual served impression **at most once** are billable!

**2. End-to-End Streaming Attribution & Budget Cutoff Pipeline**

```text
User Clicks Ad (`GET /r?imp_token=...` -> `302 Redirect` to Advertiser Landing Page in `< 5ms`!)
  │
  ▼ (Async non-blocking produce — partitioned by `impression_id`!)
[ Kafka `ad.clicks` ] + [ Kafka `ad.impressions` ( also partitioned by `impression_id`!) ]
  │
  ▼
[ Stage 1 Flink Job: Stream-to-Stream Attribution Join & Deduplication (RocksDB State Backend) ]
  ├── Verify `imp_token` HMAC + Bot/IP velocity heuristics
  ├── Check RocksDB `seen_click_for_imp_id` state (24h TTL): **Drop duplicate clicks on same `impression_id`!**
  ├── Join Click with matching Impression metadata (`campaign_id`, `bid_price`, `country`, `device`)
  └── Emit verified `BillableClickEvent` ──► [ Kafka `ad.clicks.verified` (Re-partitioned by **`campaign_id`**!) ]
                                                  │
            ┌─────────────────────────────────────┼─────────────────────────────────────────┐
            ▼                                     ▼                                         ▼
[ Stage 2 Flink: 1m Event-Time Windows ]   [ Real-Time Budget Pacer ]             [ Raw S3 / Apache Iceberg Lake ]
  (Watermarks + 1h Allowed Lateness)        (Decrements Campaign Redis/Memory      (Hourly/T+1 Exact Reconciliation
            │                                Budget -> Pauses Ad Server when 0!)    -> Authoritative Financial Ledger!)
            ▼
  [ ClickHouse OLAP (`SummingMergeTree`) ] ──► Advertiser Live Dashboard (`< 10s` freshness!)
```

**3. Three Crucial Streaming Systems Deep Dives**
1. **Notice the Two-Stage Kafka Partition Key Change (`impression_id` $\rightarrow$ `campaign_id`)!**
   - Stage 1 **must** partition both `impressions` and `clicks` by **`impression_id`** so matching pairs always land on the **exact same Flink task slot** without network shuffle!
   - Stage 2 **must** re-partition verified clicks by **`campaign_id`** (`+ salt 0..7` if a Super Bowl mega-campaign is hot!) so 1-minute spend totals per campaign aggregate locally!
2. **Event Time vs Processing Time & Watermarks for Late Mobile Events:**
   - A subway commuter sees an ad at `13:58`, clicks it offline/in-tunnel, and the packet arrives at `14:07`. Always aggregate by **`event_time` (`served_ts` / `click_ts`), NEVER server `processing_time`**!
   - Flink **Watermarks** track event-time progress (`max_event_ts - 30s`), emitting fast results at `14:00:30` while `allowedLateness(1 hour)` emits incremental delta upserts into ClickHouse (`SummingMergeTree` / `AggregatingMergeTree` sums delta rows automatically!).
3. **Fault-Tolerant Exactly-Once Flink State (`Chandy-Lamport` Distributed Checkpoints):**
   - Flink injects asynchronous **Checkpoint Barriers** into the Kafka input streams, snapshotting RocksDB incremental SSTables to S3 and committing Kafka offsets atomically—if a Flink worker dies, it rewinds Kafka offsets to the last barrier with zero double-counted clicks!

**Watch out.** Calling out the **two-hop re-partitioning (`impression_id` for stream-stream join & dedup $\rightarrow$ `campaign_id` for spend aggregation & budget cutoff)** + **signed `impression_token` preventing forged un-served clicks** is an instant `Strong Hire` in data-intensive interviews.

**See also:** [SE9.4](#se9-4) · [SE9.11](#se9-11) · [SE9.14](#se9-14)

**Read more:** [Apache Flink Event-Time, Watermarks & Stateful Stream Processing](https://nightlies.apache.org/flink/flink-docs-stable/docs/concepts/time/)

---

<a id="se9-19"></a>

#### SE9.19 · ★★★ · Case Study 18: Design a **Distributed Key-Value Storage Engine from Scratch** (`Amazon Dynamo` / `Cassandra` / `RocksDB` Cluster) — LSM-Tree Storage, Tunable Quorums, Hinted Handoff, Merkle Trees, and Gossip!

> **SHORT ANSWER**
>
> **A high-write distributed KV store combines two orthogonal layers: (1) a *Single-Node Storage Engine* built on an **LSM-Tree** (*append-only `WAL` on disk + sorted in-memory `MemTable` (`SkipList`) flushing immutable sorted `SSTables` compacted in background + `Bloom Filters` + sparse block index*—turning random writes into sequential disk I/O!), and (2) a *Leaderless Distributed Cluster Layer* built on **Consistent Hashing with Virtual Nodes** (replicating each key clockwise to $N=3$ distinct physical racks/AZs), **Tunable Quorum (`W + R > N`)**, **Gossip Protocol** for decentralized membership/failure detection, **Sloppy Quorum + Hinted Handoff** for write availability during outages, and **Merkle Trees** for low-bandwidth background anti-entropy replica repair!**

**DETAILED ANSWER**

Infrastructure-track loops at AWS, Google, Uber, Databricks, and Confluent love asking you to build a KV store *without* saying "I put it in DynamoDB"—because *you are building DynamoDB*!

**1. Layer 1: Single-Node Storage Engine (Why `LSM-Tree` Beats `B+Tree` for Heavy Writes)**

```text
WRITE(`put(k, v)`):
  1. Append sequentially to disk **Write-Ahead Log (`WAL`)** (crash recovery)
  2. Insert into sorted in-memory **`MemTable`** (e.g., concurrent `SkipList`) ──► Return `OK` in microseconds!
  3. When `MemTable` hits `64 MB`: freeze & flush sequentially as an immutable **`Level-0 SSTable`** on SSD (+ delete old WAL)!
  4. Background **Leveled / Size-Tiered Compaction** merges overlapping SSTables, discarding overwritten values & **Delete Tombstones**!

READ(`get(k)`):
  1. Check active/immutable `MemTable`s in RAM (newest wins!).
  2. Check each SSTable's in-memory **Bloom Filter** (skips 99% of SSTables that definitely don't contain `k` with **zero disk I/O**!).
  3. Binary-search in-memory **Sparse Index** -> do **1 single SSD block read** into the matching SSTable!
```
*(Notice how deletes work in immutable SSTables: `delete(k)` **cannot** mutate old SSTable files in place—it appends a **`Tombstone` marker `(k, <TOMBSTONE>, ts)`**! Compaction physically purges both the value and the tombstone only after `gc_grace_seconds` once replicas have synced—otherwise a dead node coming back online without seeing the deleted tombstone would **resurrect deleted "zombie" data**!)*

**2. Layer 2: Distributed Cluster Partitioning, Replication & Healing**
- **Partitioning & Rack-Aware Replication:** Consistent Hash Ring (`MurmurHash3`, `128–256 vnodes` per node). Coordinator walks clockwise from `hash(key)` picking $N = 3$ **distinct physical servers across 3 distinct Availability Zones** (skipping vnodes belonging to an already-chosen server/AZ!).
- **Tunable Consistency (`N = 3`):**
  - Strong overlap: `W = 2, R = 2` (`QUORUM`).
  - Fast AP writes: `W = 1, R = 1` + **Sloppy Quorum & Hinted Handoff**: If Node C is temporarily unreachable during a network blip, Node D temporarily accepts C's write tagged with a *"hint for Node C"* in a local hints folder and replays it to Node C the moment gossip marks C healthy again!
- **Conflict Resolution on Concurrent Writes:**
  - *Option 1 (`LWW` — Cassandra):* Highest timestamp wins (simple, fast, *loses concurrent sibling updates under clock skew*).
  - *Option 2 (`Vector Clocks` / Version Vectors — original Dynamo / Riak):* Detects concurrent causally unrelated writes (`[A:1]` vs `[B:1]`) and returns **both siblings** (`shopping_cart_items`) to the client/CRDT to union cleanly without losing items!
- **Healing Stale Replicas: Read Repair + Merkle Tree Anti-Entropy:**
  - *Read Repair (Hot keys):* When Coordinator reads from $R=2$ (or async digests from all $3$) and sees Node A has `v5` while Node C has stale `v4`, Coordinator returns `v5` to client and asynchronously pushes `v5` to Node C!
  - *Merkle Trees (Cold keys unread for months!):* Each node maintains a **Hash Tree (Merkle Tree)** over each key-range vnode bucket (`root_hash -> branch_hashes -> leaf_key_hashes`). Two replicas exchange just the **32-byte `root_hash`**: if equal, **100 GB of keys are 100% identical with zero further network transfer**! If unequal, they descend $O(\log K)$ tree branches to pinpoint and stream *only* the exact 4KB block that diverged!
- **Decentralized Membership (`SWIM / Gossip Protocol`):** Zero single-point-of-failure master! Every 1 second each node gossips heartbeat generation counters (`Phi Accrual Failure Detector` computing continuous suspicion score $\Phi$ rather than brittle binary timeouts!) with 3 random peers, converging cluster state in $O(\log M)$ rounds!

**Watch out.** Explaining the **"Zombie Data Resurrection Bug"** (*"If compaction deletes a Tombstone before an offline replica syncs via Merkle-tree anti-entropy within `gc_grace_seconds`, the returning replica treats its old value as valid and resurrects deleted data across the cluster!"*) will make any distributed-storage interviewer smile ear to ear.

**See also:** [SE9.1](#se9-1) · [SE9.6](#se9-6) · [SE9.17](#se9-17)

**Read more:** [Dynamo: Amazon's Highly Available Key-Value Store (SOSP 2007)](https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf)

---

<a id="sdq2"></a>

## SDQ2 · Self-check architectural trade-off quiz (Part 2) (★★ Should have)

Practice defending these 7 advanced design trade-offs against pointed interviewer follow-ups!

---

<a id="sdq2-1"></a>

#### SDQ2.1 · ★★★ · Pushback: "In your Video Platform (`SE9.13`), AV1 cuts CDN bandwidth bills by 35–40% over H.264! Why not encode 100% of all uploaded videos into AV1 immediately on upload?"

> **SHORT ANSWER**
>
> **Because video views follow an extreme *Power-Law (Pareto) distribution*: ~80% of uploaded user videos get fewer than 50 lifetime views, while software/GPU `AV1` encoding costs **$5\times$–$10\times$ more compute** than fast `H.264`!**

**DETAILED ANSWER**

Spending $1.50 of `AV1` transcoding compute on a 40-minute home video that is watched twice wastes millions of dollars in compute while saving pennies in CDN egress! Always encode a fast baseline **`H.264` ladder immediately** (universal device compatibility + fast time-to-publish), track rolling view velocity, and trigger background **`AV1` / `VP9` Per-Title optimization** *only* once a video crosses a popularity threshold where projected CDN egress savings outweigh transcode compute cost!

**See also:** [SE9.13](#se9-13)

---

<a id="sdq2-2"></a>

#### SDQ2.2 · ★★★ · Pushback: "In your Top-K Trending Hashtags system (`SE9.14`), why can't we just store every hashtag in a global Redis Sorted Set (`ZINCRBY trending 1 '#ipl'`) instead of using a `Count-Min Sketch` in Flink?"

> **SHORT ANSWER**
>
> **Two reasons: (1) A single Redis `ZSET` counts *all-time cumulative totals*—you cannot expire or subtract *individual 15-minute-old clicks* from a `ZSET` score to compute a rolling *"Trending in Last 15 Minutes"* window without creating dozens of duplicate multi-gigabyte `ZSET`s per minute, and (2) `1,000,000` writes/sec on viral keys (`#ipl`) overwhelms a single Redis shard while billions of long-tail typos bloat Redis DRAM!**

**DETAILED ANSWER**

A `Count-Min Sketch + Size-K Min-Heap` inside stream-partitioned Flink windows caps memory at a **fixed `< 1 MB` per 1-minute window regardless of whether 10,000 or 10 billion unique strings arrive**, cleanly expires old 1-minute window panes as the 15-minute window slides forward, and compares current window velocity against historical EWMA baselines to surface *surging* trends rather than static high-volume words!

**See also:** [SE9.14](#se9-14)

---

<a id="sdq2-3"></a>

#### SDQ2.3 · ★★★ · Pushback: "In your Distributed Job Scheduler (`SE9.15`), Worker Pod A claims Job `#77` (`lease_until = 12:01:00`), experiences a 75-second network/GC freeze, and at `12:01:05` your Reaper re-dispatches Job `#77` to Worker Pod B. How do you stop Pod A and Pod B from BOTH executing the job's side effect?"

> **SHORT ANSWER**
>
> **Every lease claim/retry increments a monotonically increasing `attempt` counter (**Fencing Token**: Pod A holds `token = 1`, Pod B receives `token = 2`), which is passed in the job payload/headers (`X-Fencing-Token: 2`) and enforced atomically at the target storage/API (`WHERE last_executed_token < :incomingToken`)!**

**DETAILED ANSWER**

Additionally, for long-running multi-step jobs, Worker Pod A checks its own heartbeat lease renewal return value before committing final outputs: when Pod A unfreezes at `12:01:15` and tries to renew its lease (`UPDATE job_executions SET lease_until = ... WHERE job_id = 77 AND attempt = 1`), `0` rows match—telling Pod A immediately that it was fenced out and must abort!

**See also:** [SE9.15](#se9-15)

---

<a id="sdq2-4"></a>

#### SDQ2.4 · ★★ · Pushback: "In your Web Crawler (`SE9.16`), we hashed page HTML with `SHA-256` to skip duplicate pages, yet our index is still flooded with 50 copies of the exact same news article syndicated across regional mirror domains with different header timestamps! Why didn't `SHA-256` catch them?"

> **SHORT ANSWER**
>
> **Cryptographic hashes like `SHA-256` are designed for the *avalanche effect*—changing a single character (a timestamp, ad banner, or mirror footer) flips ~50% of the output bits completely at random, giving zero similarity signal!**

**DETAILED ANSWER**

For **near-duplicate detection**, extract the main article body text (stripping nav/ads boilerplate) and compute a **locality-sensitive fingerprint (`64-bit Charikar SimHash` or `MinHash` Jaccard shingle sketches)**! With `SimHash`, two documents that are 98% identical produce 64-bit integers differing in **$\le 3$ bit positions (Hamming distance $\le 3$)**, catching mirrored/syndicated pages cleanly in microseconds!

**See also:** [SE9.16](#se9-16)

---

<a id="sdq2-5"></a>

#### SDQ2.5 · ★★★ · Pushback: "In your Collaborative Document Editor (`SE9.17`), if Notion/Figma users can work offline on an airplane for 6 hours and merge cleanly on landing, why choose `CRDT`s over `Operational Transformation (OT)`?"

> **SHORT ANSWER**
>
> **Classic `OT` relies on transforming positional integer indices against a *single linear server-assigned revision history*—transforming two branches of 5,000 offline operations accumulated independently without a central server requires quadratic cross-transformation trees that are notoriously fragile (`TP2` puzzle failures), whereas `CRDT`s assign immutable causal element IDs whose merge function is mathematically *commutative, associative, and idempotent* across arbitrary offline divergence!**

**DETAILED ANSWER**

With a `CRDT` (`Yjs` / `Automerge`), Airplane User A and Office User B each append local edits to IndexedDB offline for hours. When User A lands on Wi-Fi, the client exchanges compact **State Vectors** with the room server and streams missing binary CRDT updates in *either* direction—converging deterministically to the exact same byte-for-byte document state with zero index-transformation conflicts!

**See also:** [SE9.17](#se9-17)

---

<a id="sdq2-6"></a>

#### SDQ2.6 · ★★★ · Pushback: "In your Ad Click Aggregator (`SE9.18`), why partition the raw `impressions` and `clicks` Kafka topics by `impression_id` first and then re-partition by `campaign_id`, instead of just partitioning everything by `campaign_id` from the very start?"

> **SHORT ANSWER**
>
> **Because a single viral Super Bowl `campaign_id` can generate `40%` of global traffic (`800,000` impressions/sec)—partitioning the raw firehose by `campaign_id` creates a catastrophic *Hot Partition* that overwhelms 1 Kafka broker and 1 Flink worker!**

**DETAILED ANSWER**

Partitioning Stage 1 by high-entropy **`impression_id`** spreads all `2,000,000` impressions/sec and `100,000` clicks/sec **100% evenly across every Kafka partition and Flink RocksDB slot** while keeping each click co-located with its matching impression for stream-stream join & deduplication! Once filtered down to verified clicks (`20x` smaller volume!), Stage 2 safely re-partitions by `campaign_id` (adding a tiny sub-key salt `campaign_id#(0..7)` for mega-campaigns if needed) for fast per-campaign window aggregation!

**See also:** [SE9.18](#se9-18)

---

<a id="sdq2-7"></a>

#### SDQ2.7 · ★★★ · Pushback: "In your Distributed KV Store (`SE9.19`), a user deletes key `user:99` at `10:00 AM` while Replica Node 3's rack is offline for maintenance. If Compaction immediately purges `user:99` from SSTables on Nodes 1 & 2 at `10:30 AM`, what happens when Node 3 comes back online at `11:00 AM`?"

> **SHORT ANSWER**
>
> **Deleted data *resurrects from the dead ("Zombie Data")*!** When Merkle-tree anti-entropy compares Nodes 1/2 (which now have *zero* record of `user:99`) against Node 3 (which still holds `user:99 = "Alice"` from `09:00 AM`), Nodes 1 & 2 cannot tell that `user:99` was deleted at `10:00 AM`—they assume *they* missed Node 3's write and replicate `"Alice"` right back across the whole cluster!

**DETAILED ANSWER**

That is why LSM-based distributed stores (`Cassandra`, `ScyllaDB`, `Dynamo`) write explicit **timestamped Tombstones `(user:99, TOMBSTONE, 10:00)`** and forbid SSTable compaction from garbage-collecting tombstones until **`gc_grace_seconds` (e.g., 10 days)** has elapsed—giving offline nodes ample time to either sync the tombstone via anti-entropy repair or be permanently decommissioned/replaced from fresh snapshots before the tombstone expires!

**See also:** [SE9.19](#se9-19)