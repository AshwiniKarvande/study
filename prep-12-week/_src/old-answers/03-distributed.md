# 8.3 Distributed systems and Kafka

## 1. How does Kafka guarantee ordering, and how do you choose a key?

> Kafka orders records **only within a partition**. The producer picks the partition from the **key** (hash of the key modulo the partition count), so all records with the same key go to the same partition and are read in order. There is **no ordering across partitions**.
> **Choose the key** as the entity whose events must stay in order (`orderId`, `accountId`). It needs high cardinality for even spread and should avoid hot keys.

**Details**
- A partition is an append-only log, and each record has an offset. One consumer in a group reads a partition at a time, so processing within a partition is sequential.
- **Idempotent producer** (`enable.idempotence=true`, the default in modern clients) keeps order and removes duplicates when the producer retries. Without it, retries with several in-flight requests can reorder records.
- **Hot keys.** If one tenant produces 80% of the traffic and the key is `tenantId`, one partition does most of the work. Use a finer key (`tenantId + entityId`) when you only need per-entity ordering.
- **Changing the partition count** changes the key-to-partition mapping, so ordering for a key is broken across the change. Over-provision partitions at the start.
- A `null` key spreads records with no ordering guarantee.
- If you need a global order, you have a single partition and a throughput limit. Usually the answer is to rethink what really needs ordering.

EXAMPLE: Events of one order must be applied in order, but different orders can run in parallel.

```java
kafkaTemplate.send("orders", order.id(), new OrderPlaced(order.id(), ...));   // key = orderId
kafkaTemplate.send("orders", order.id(), new OrderPaid(order.id(), ...));   // same partition, read later
```

## 2. What happens in a consumer rebalance, and how do you avoid processing twice?

> A rebalance **reassigns partitions** among the consumers of a group when one joins, leaves, crashes or stops polling in time. With the classic eager protocol everybody stops and gives up all partitions. The cooperative protocol moves only the affected ones.
> **Duplicates** happen because offsets are committed after processing: if a rebalance hits before the commit, the new owner re-reads from the last committed offset. **Make processing idempotent** and commit offsets deliberately.

**Triggers:** a consumer starts or stops, the heartbeat times out (`session.timeout.ms`), the consumer does not call `poll()` within `max.poll.interval.ms` (slow processing), or partitions are added.

**What happens:** the group coordinator starts a new generation, partitions are revoked and reassigned, and each consumer resumes from the last **committed** offset for its partitions. In the eager protocol, processing stops for the whole group during that time.

**Ways to reduce the damage**
- Use the **cooperative sticky assignor** (or the new consumer group protocol in Kafka 4), which moves only the necessary partitions.
- Use **static membership** (`group.instance.id`) so a restart within the session timeout causes no rebalance.
- Keep processing time per batch well under `max.poll.interval.ms` (lower `max.poll.records`, move slow work off the poll thread carefully).
- Commit offsets for finished work when partitions are revoked (`ConsumerRebalanceListener`, or Spring Kafka's ack modes).

**Avoiding the double effect**
- **Idempotent consumer.** Keep a processed-message table (unique `event_id`) or use natural idempotency (upsert by key, set a status instead of incrementing).
- **Offset and effect together.** Store the offset in the same database transaction as the business change.
- Kafka transactions only cover reads and writes inside Kafka (see the next question).

EXAMPLE: An idempotent handler. The insert into `processed_event` and the business change share one transaction.

```java
@Transactional
void handle(PaymentRequested e) {
    if (processed.insertIfAbsent(e.eventId()) == 0) return;   // unique key: duplicate delivery, skip
    ledger.recordPayment(e.orderId(), e.amount());
}
```

## 3. What do Kafka transactions give you, and what do they not?

> **They give** atomic writes to several topics and partitions *plus* the consumer's offset commit, so a read-process-write loop inside Kafka takes effect all or nothing. Consumers with `isolation.level=read_committed` never see aborted records.
> **They do not give** exactly-once effects on anything outside Kafka (a database write, an HTTP call, an email). For those, use an outbox and idempotent consumers.

**How they work**
- The producer has a stable `transactional.id`. It calls `beginTransaction`, sends records, calls `sendOffsetsToTransaction` for the input offsets, then `commitTransaction`. A new producer with the same id fences the old one (zombie protection through the epoch).
- Consumers set `isolation.level=read_committed` and skip aborted data. They also wait at the *last stable offset*, so one long-open transaction delays readers.
- Combined with the idempotent producer, this is "exactly-once semantics" within Kafka. Kafka Streams enables it with `processing.guarantee=exactly_once_v2`.

**Limits**
- A database or an external system is not a participant. A crash between the database commit and the Kafka commit gives a duplicate or a loss, depending on the order.
- Extra latency and operational care (unique transactional ids, timeouts).
- It does not make a consumer's *own* side effects idempotent.

**What to say:** "Exactly once is an effect you build: at-least-once delivery plus idempotent processing, with Kafka transactions for pipelines that stay inside Kafka."

EXAMPLE: Read from `orders`, write to `payments`, and move the offsets atomically.

```java
producer.beginTransaction();
for (ConsumerRecord<String, Order> r : records) {
    producer.send(new ProducerRecord<>("payments", r.key(), toPayment(r.value())));
}
producer.sendOffsetsToTransaction(offsetsFor(records), consumer.groupMetadata());
producer.commitTransaction();
```

## 4. What is the dual-write problem, and how does an outbox solve it? Polling or change data capture?

> **Dual write:** updating a database and publishing to Kafka in one request, two systems with no shared transaction. A crash between them loses the event, or publishes an event for data that rolled back.
> **Outbox:** in the *same database transaction*, write the business row and an `outbox` row. A separate **relay** publishes the outbox rows to Kafka and marks them sent. Delivery is at-least-once, so consumers must be idempotent.
> **Polling** is simple but adds latency and load. **CDC** (for example Debezium on the WAL) has low latency and keeps commit order but adds infrastructure.

**The failure it prevents**
- Save then publish: crash after the save, and the event is lost, so downstream systems never hear about the order.
- Publish then save: the save fails, and the event describes something that never happened.

**Outbox flow**
1. One local transaction inserts the order and an outbox row (`id`, `aggregate_id`, `type`, `payload`, `created_at`).
2. The relay reads unsent rows in order, publishes with the aggregate id as the key, then marks them sent or deletes them.
3. A crash after publishing but before marking sends the event again, so the consumer's idempotency handles it.

| | Polling relay | CDC (Debezium) |
|---|---|---|
| Setup | A scheduled job in your app | Kafka Connect plus connector, replication slot |
| Latency | Poll interval (for example 100 ms to 1 s) | Near real time |
| Load | Repeated queries on the outbox table | Reads the log, no extra queries |
| Ordering | Needs care: a transaction with a lower id can commit after one with a higher id and be skipped | Commit order is preserved |
| Risks | Table growth, many relays need coordination | A stuck connector makes the WAL grow. Schema coupling |

**Choice:** start with polling (with `FOR UPDATE SKIP LOCKED` so several relays do not conflict). Move to CDC when volume or latency requires it and you can run the platform.

EXAMPLE:

```java
@Transactional
public void placeOrder(Order o) {
    orders.save(o);
    outbox.save(new OutboxEvent(o.getId().toString(), "OrderPlaced", json(o)));   // same transaction
}

// Relay (scheduled)
// SELECT * FROM outbox WHERE sent_at IS NULL ORDER BY id LIMIT 100 FOR UPDATE SKIP LOCKED;
// for each row: kafka.send(topic, row.aggregateId, row.payload).get(); row.sentAt = now();
```

## 5. Orchestration or choreography for a saga? How do you design compensation?

> **Choreography:** services react to each other's events, with no coordinator. It is loosely coupled and good for 2 to 3 steps, but the flow is implicit and hard to follow and change.
> **Orchestration:** a coordinator holds the saga state and tells each service what to do. It is explicit, testable and easier to monitor, so it suits longer or branching flows.
> **Compensation** is a business-level undo (refund, release stock), idempotent and retryable, ordered so the hardest-to-undo step comes last.

**Choosing**
- Choreography: simple flows, few participants, teams that want independence. Risk: cyclic event chains and "where is this order stuck?"
- Orchestration: more than 3 or 4 steps, timeouts, branching, compliance needs a visible history. Cost: the orchestrator is a central component. Keep it persistent and highly available, and keep business logic in the services.

**Designing compensation**
- A saga has no rollback. Each completed step needs a **compensating action** that is a business operation (`ReleaseStock`, `RefundPayment`), not a database undo.
- Compensations must be **idempotent** and **retried until they succeed**, with alerting and a manual path if they cannot.
- Put steps that are hard to compensate **last** (the pivot step), and use *reserve then confirm* for the early ones (a reservation with an expiry).
- Persist the saga state (`STARTED`, `STOCK_RESERVED`, `PAID`, `COMPENSATING`, ...) and use timeouts.
- Expect temporary inconsistency (no isolation). Use status fields (`PENDING`) and semantic locks.

EXAMPLE: Order saga.

```
Reserve stock  -> Authorise payment -> Create shipment -> Capture payment
    |                  |                    |
Release stock      Void authorisation   Cancel shipment + refund
```

If payment fails, only "release stock" runs. If shipment creation fails after payment was captured, refund and release. The orchestrator records every transition so you can see where an order is.

## 6. Design idempotency keys for a payment API.

> The client sends a unique **`Idempotency-Key`** (a UUID) per logical payment. The server stores the key with a **hash of the request** and the **result**, scoped per merchant, under a **unique constraint**. A repeat with the same key and body returns the **stored response**. The same key with a different body is rejected (422). A repeat while the first is running gets 409.

**Flow**
1. `INSERT INTO idempotency (merchant_id, key, request_hash, status) VALUES (...) ON CONFLICT DO NOTHING`.
2. Inserted: this is the first request. Execute the payment and save the status and response with the business change in one transaction where possible.
3. Conflict, finished, same hash: return the stored status code and body (mark with a header such as `Idempotent-Replayed: true`).
4. Conflict, different hash: reject, since the key was misused.
5. Conflict, in progress: return 409 or wait briefly.

**Design points**
- **Scope** the key per merchant or account so two customers cannot collide.
- **Keep keys for a limited time** (for example 24 hours to 7 days), and delete expired ones.
- **Pass the key downstream** to the payment provider so a retry between you and the provider is also safe.
- **Crash windows.** If the service dies after the provider charged but before saving the result, you need the provider's own idempotency plus reconciliation, or recovery steps ("atomic phases") recorded as you go.
- Store errors that are final and do not store failures that happened before any work started (validation errors).
- Make the key a header, not part of the body.

EXAMPLE:

```sql
CREATE TABLE idempotency (
  merchant_id  uuid        NOT NULL,
  key          text        NOT NULL,
  request_hash bytea       NOT NULL,
  status       text        NOT NULL,        -- STARTED | COMPLETED
  response     jsonb,
  created_at   timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (merchant_id, key)
);
```

```
POST /payments  Idempotency-Key: 6f1c  {"amount": 2500, "currency": "EUR"}  -> 201 pay_123
POST /payments  Idempotency-Key: 6f1c  (same body, network retry)            -> 201 pay_123 (replayed)
POST /payments  Idempotency-Key: 6f1c  {"amount": 9900, ...}                 -> 422 key reused, new body
```

## 7. Why is a Redis lock not enough for correctness, and what is a fencing token?

> A Redis lock (`SET key value NX PX ttl`) is a **lease based on time**. If the holder pauses (GC, network delay) beyond the TTL, the lock expires, a second client takes it, and **both think they hold it**. A failover can also lose the lock because replication is asynchronous.
> A **fencing token** is a number that increases with every lock grant. The client sends it with each write, and the **protected resource rejects writes with a lower token** than one it has already seen.

**Failure walk-through**
1. Client A gets the lock with a 10-second lease.
2. A pauses for 15 seconds (stop-the-world GC, a slow network).
3. The lease expires and client B gets the lock and writes.
4. A wakes up, still believes it holds the lock, and writes stale data over B's.

The lock service cannot fix this because A cannot know it is paused. The check must be done where the data lives.

**Fencing:** the lock service returns a token (1 for A, 2 for B). Storage accepts a write only if the token is at least the highest seen. A's write with token 1 is refused after B wrote with 2. ZooKeeper (zxid) and etcd (revision) give such numbers. Redis alone does not enforce it on the resource.

**Practical advice**
- Use a Redis lock for **efficiency** (avoid doing the same work twice) where an occasional double run is harmless.
- For **correctness**, rely on the database: unique constraints, `SELECT ... FOR UPDATE`, optimistic versions (`WHERE version = ?`), or a fence column that only moves forward.
- Redlock (several Redis nodes) tries to improve this, but it still assumes bounded pauses and clock drift.
- A per-tenant lock combined with idempotent work and a conditional write is a strong design.

EXAMPLE: A fence column in the resource.

```sql
UPDATE tenant_state
   SET data = :data, fence = :token
 WHERE tenant_id = :id AND fence < :token;      -- 0 rows updated: a newer lock holder has already written
```

## 8. Explain CAP and PACELC with systems you have used.

> **CAP:** when a network **partition** happens, a system must choose between **consistency** (linearizable reads) and **availability** (every live node answers). Partitions cannot be avoided, so the real question is what you give up *during* one.
> **PACELC** adds the normal case: if **P**artition then **A** or **C**; **E**lse, **L**atency or **C**onsistency. Replication always trades latency against consistency.

| System and setting | During a partition | Normal operation |
|---|---|---|
| PostgreSQL primary with synchronous replica | Primary stops accepting writes if it cannot reach the replica: favours **C** | Higher write latency for stronger durability (**EC**) |
| PostgreSQL primary with asynchronous replicas, read from replicas | Writes continue on the primary | Replica reads are fast but can be stale (**EL**) |
| Kafka `acks=all`, `min.insync.replicas=2`, no unclean election | Produce fails when too few replicas are in sync: **C** | Waits for replicas (higher latency) |
| Kafka `acks=1` | Keeps accepting, possible data loss on failover: **A** | Lower latency (**EL**) |
| Redis primary with async replicas (Sentinel or Cluster) | Can lose acknowledged writes on failover: leans **A** | Fast (**EL**) |
| etcd, ZooKeeper | Minority side stops: **C** | Consensus round trip (**EC**) |
| Cassandra, DynamoDB (default reads) | Serve requests, resolve later: **A** | Eventual reads are quick, quorum or strong reads cost more |

**Points that show depth**
- CAP's "consistency" means **linearizability**, not the "C" in ACID.
- It is not "pick two of three". You can be consistent and available while the network is healthy.
- Most real systems are tunable per operation (Kafka acks, DynamoDB read type, Cassandra quorum).
- Choose per use case: money and inventory lean consistent, feeds and counters lean available.

SAY: "For payments I want the ledger consistent even if that means refusing writes during a partition. For product search I accept stale results in return for low latency."

## 9. How do retries cause outages, and how do backoff, jitter and circuit breakers help?

> Retries **multiply load on a struggling dependency**. Three retries mean four times the traffic, and across layers the multiplier compounds (3 x 3 x 3 = 27). Clients that fail together also retry together in waves. The dependency never recovers (a **retry storm**).
> **Backoff** spaces retries out, **jitter** randomises them so clients do not synchronise, a **retry budget** caps the extra load, and a **circuit breaker** stops calling a failing dependency and fails fast.

**Rules for safe retries**
- **Retry only what is safe:** idempotent operations and transient failures (timeouts, 503, connection reset). Never retry 4xx errors.
- **Exponential backoff with full jitter:** `sleep = random(0, min(cap, base * 2^attempt))`.
- **Limit attempts and total time.** Propagate a deadline so you do not retry after the caller gave up.
- **Retry in one layer only.** If every layer retries, the load explodes.
- **Retry budget:** allow retries up to a share of traffic (for example 10%).
- **Circuit breaker:** closed (normal), open after the failure rate passes a threshold (fail fast, return a fallback), then half-open (let a few probes through to test recovery).
- **Bulkheads** (separate thread or connection pools per dependency) and **load shedding** keep one slow dependency from taking down everything.

EXAMPLE: Resilience4j configuration.

```java
RetryConfig retry = RetryConfig.custom()
    .maxAttempts(3)
    .intervalFunction(IntervalFunction.ofExponentialRandomBackoff(200, 2.0, 0.5))   // base 200 ms, jitter
    .retryOnException(e -> e instanceof IOException || e instanceof TimeoutException)
    .build();

CircuitBreakerConfig cb = CircuitBreakerConfig.custom()
    .failureRateThreshold(50)
    .slidingWindowSize(20)
    .waitDurationInOpenState(Duration.ofSeconds(30))
    .permittedNumberOfCallsInHalfOpenState(3)
    .build();
```

## 10. How do you invalidate a cache, and how do you prevent a stampede?

> **Invalidate** with a TTL (bounded staleness), by **deleting the key after the database commit** on every write, or by event-driven invalidation (from a change event). Use versioned keys when you can, so nothing needs invalidating.
> **Stampede:** a hot key expires and many requests hit the database at once. Prevent it with **single-flight loading** (one loader per key), **jittered TTLs**, **stale-while-revalidate** or early refresh, and negative caching.

**Invalidation strategies**
- **TTL only:** simplest, and staleness is bounded by the TTL.
- **Cache-aside with delete on write:** after the DB commit, delete the key (delete, do not update). There is still a race (a reader loads old data after your delete). A short TTL as a safety net, or versioned keys, covers it.
- **Event-driven:** consume change events (outbox, CDC) and evict. Good across many instances.
- **Versioned keys:** `product:42:v17`. A new version is a new key, and old ones expire.
- **Two levels (local plus Redis):** local caches need invalidation messages or very short TTLs.

**Stampede prevention**
- **Single-flight / request coalescing:** only one caller loads the value and the others wait for it. Caffeine's `LoadingCache` does this per key within a JVM, and a distributed lock does it across instances.
- **Jittered TTL:** `ttl = base + random(0, 10%)` so keys do not all expire at once.
- **Stale-while-revalidate and `refreshAfterWrite`:** serve the old value while one thread refreshes.
- **Negative caching:** cache "not found" briefly so repeated misses do not hammer the database.
- **Pre-warm** known hot keys, and protect the database with a rate limit or bulkhead.

EXAMPLE:

```java
LoadingCache<Long, Product> cache = Caffeine.newBuilder()
    .maximumSize(100_000)
    .expireAfterWrite(Duration.ofMinutes(10))
    .refreshAfterWrite(Duration.ofMinutes(2))     // refresh in the background, serve stale meanwhile
    .build(id -> repo.load(id));                  // concurrent misses for the same key share one load
```

## 11. Which anomalies does each PostgreSQL isolation level allow?

> PostgreSQL has three real levels. **Read Committed** (default): each statement sees data committed before it started, so non-repeatable reads, phantoms and write skew are possible. **Repeatable Read**: one snapshot for the whole transaction, so no non-repeatable reads or phantoms, but **write skew** is still possible. **Serializable**: also prevents write skew, but may abort a transaction (error `40001`), so you must retry. Dirty reads never happen, and Read Uncommitted behaves like Read Committed.

| Anomaly | Read Committed | Repeatable Read | Serializable |
|---|---|---|---|
| Dirty read | No | No | No |
| Non-repeatable read | Possible | No | No |
| Phantom read | Possible | No (stricter than the SQL standard) | No |
| Lost update (read, modify, write) | Possible | Prevented: error `could not serialize access due to concurrent update` | Prevented |
| Write skew | Possible | **Possible** | No |

**Notes**
- **Lost update at Read Committed:** two transactions read `balance = 100` and each write `100 - 30`. Avoid with an atomic `UPDATE ... SET balance = balance - 30`, `SELECT ... FOR UPDATE`, or a version column.
- **Write skew:** two transactions read overlapping data and write *different* rows, so row-level conflict detection misses it. Serializable (SSI) detects the dependency cycle and aborts one transaction.
- Higher levels need **retry logic** for serialization failures.

EXAMPLE: Write skew. The rule is "at least one doctor must stay on call".

```
T1: SELECT count(*) FROM on_call;      -- 2
T2: SELECT count(*) FROM on_call;      -- 2
T1: UPDATE on_call SET active=false WHERE doctor='alice';
T2: UPDATE on_call SET active=false WHERE doctor='bob';
-- both commit under Repeatable Read: nobody is on call. Serializable aborts one of them.
```

## 12. How do you migrate a large tenant's data with no downtime?

> Copy in the background, keep the copy in sync, then **cut over quickly with a verified switch and a way back**. Phases: **bulk copy** in resumable chunks, **catch-up** of changes made during the copy (CDC, events or an `updated_at` high-water mark), **verify** (counts and checksums), **cutover** (brief write pause or queue, final delta, flip tenant routing), then **keep the old side** for rollback before cleanup.
> Make every step **idempotent, re-runnable and gated**, with one migration at a time per tenant.

**Plan**
1. **Prepare.** Target environment and schema ready, tenant flagged "migrating", per-tenant lock so only one operation runs at a time.
2. **Bulk copy.** Chunk by primary-key range, upsert (so a chunk can be re-run), throttle to protect production, and checkpoint progress to resume after a failure.
3. **Catch-up.** While the tenant keeps working on the source, capture changes (CDC from the log, application events, or rows changed since a timestamp) and apply them to the target until the lag is near zero.
4. **Verify.** Row counts and checksums per table or chunk, spot comparisons, and optionally shadow reads against the target.
5. **Cutover (gate).** Pause or queue writes for that tenant (seconds), apply the final delta, re-verify, then switch the routing entry for the tenant. Resume writes on the target.
6. **Safety net.** Keep the source as the fallback, with reverse replication if the rollback window is long. Watch error rates and latency.
7. **Clean up** after a soak period.

**Honest wording:** "no downtime" really means no visible outage for the tenant, with writes paused for a few seconds, and reads continuing. State that clearly.

SAY: "In our tenant migration I made each step transactional or re-runnable and put a gate before the cutover. A failure then meant re-running a step, not untangling a half-migrated tenant."
