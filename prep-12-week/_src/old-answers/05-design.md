# 8.5 System design prompts

Each prompt below is answered with the same frame the plan asks for: requirements and what is out of scope, the API, the data model, the main flow, the one or two hard parts in depth, failure handling, and the trade-offs. Treat each answer as a model outline to redraw from memory in 10 minutes. The short answer is the one-minute version to say first.

## 1. A rate limiter for a public API (Day 11)

> **Token bucket per API key**, stored in **Redis** and updated by one **atomic Lua script**, checked at the **gateway**. Each request takes a token. Tokens refill at a steady rate and the bucket size allows bursts. Over the limit: **HTTP 429** with `Retry-After`. Decide up front what happens if Redis is down (usually **fail open** with a coarse local limit).

**Requirements.** Limit per API key (and per IP for anonymous traffic, and per endpoint), for example 100 requests a minute with a burst of 20. Different limits per plan. Under 5 ms added latency. Works across many gateway instances. Out of scope: billing and long-term quotas.

**Algorithms**
| Algorithm | Good | Bad |
|---|---|---|
| Fixed window | Trivial | Up to 2x the limit around a window edge |
| Sliding window log | Exact | Stores every timestamp |
| Sliding window counter | Cheap, close to exact | Approximate |
| **Token bucket** | Allows bursts, O(1) state (tokens and last-refill time) | Slightly more logic |
| Leaky bucket | Smooth output | Queueing, no bursts |

**Main flow.** The gateway extracts the key, loads the limit for that key and route (cached config), calls Redis, and allows or rejects. Responses carry `RateLimit-Limit`, `RateLimit-Remaining`, `RateLimit-Reset` and, on 429, `Retry-After`.

**The hard part: correctness under concurrency.** Read-modify-write from many gateways races, so do the refill and take in a single Lua script, which Redis runs atomically. Use the Redis clock inside the script, so gateway clock skew does not matter.

```lua
-- KEYS[1]=bucket  ARGV[1]=capacity  ARGV[2]=refill per second  ARGV[3]=cost
local t   = redis.call('TIME'); local now = t[1] * 1000 + math.floor(t[2] / 1000)
local b   = redis.call('HMGET', KEYS[1], 'tokens', 'ts')
local tokens = tonumber(b[1]) or tonumber(ARGV[1])
local ts     = tonumber(b[2]) or now
tokens = math.min(tonumber(ARGV[1]), tokens + (now - ts) / 1000 * tonumber(ARGV[2]))
local ok = tokens >= tonumber(ARGV[3])
if ok then tokens = tokens - tonumber(ARGV[3]) end
redis.call('HSET', KEYS[1], 'tokens', tokens, 'ts', now)
redis.call('PEXPIRE', KEYS[1], 120000)
return { ok and 1 or 0, math.floor(tokens) }
```

**Scale and failure**
- Redis Cluster shards by key. Each key's operation is O(1), so even a heavy customer is one hot key, not a hot spot of work.
- To cut round trips, a gateway can take a small batch of tokens at a time (less exact, much cheaper).
- **Redis down:** fail open with a per-instance in-memory limiter, or fail closed for sensitive routes such as login. Alert either way.
- Multi-region: per-region limits are simple. A global limit needs asynchronous synchronisation and is approximate.

**Trade-offs:** accuracy against latency, central against local state, fail open against fail closed, limiting by IP (NATs share one) against by key, and request count against a cost per request for expensive endpoints.

## 2. A payment service for a marketplace (Day 13)

> **Payment state machine** (created, authorised, captured, refunded or failed) behind an **idempotent API**, with a **double-entry ledger** as the source of truth, an **adapter to the payment provider** that treats timeouts as "unknown" and resolves them by query, webhooks and **daily reconciliation**. Events go out through an **outbox**.

**Requirements.** Authorise, capture (full or partial), refund, void. Marketplace: the buyer pays the platform, the seller gets a payout minus a fee. Strong correctness (no double charge), auditability, PCI scope kept small. Out of scope: building a card processor, fraud scoring.

**API.** `POST /payments` (with `Idempotency-Key`), `POST /payments/{id}/capture`, `POST /payments/{id}/refunds`, `GET /payments/{id}`, and webhooks to merchants.

**Data model**
- `payment(id, buyer, amount, currency, status, provider_ref, version)`.
- `payment_attempt(id, payment_id, provider_request_id, result)`.
- `ledger_entry(id, txn_id, account, debit, credit, currency)`, append-only. Every transaction's debits equal its credits.
- Money as integer minor units plus currency, never floating point.

**State machine.** `CREATED -> AUTHORIZED -> CAPTURED -> PARTIALLY_REFUNDED / REFUNDED`, with `FAILED`, `VOIDED`, `EXPIRED`. Enforce transitions in code and with a version column (optimistic locking). Refunds can never exceed the captured amount.

**Hard parts**
- **Idempotency** at three levels: client to you (the idempotency key), you to the provider (your own provider request id on every call), and webhook or event consumers (dedupe by event id).
- **Unknown outcomes.** A timeout from the provider does not mean failure. Mark the attempt `UNKNOWN`, query the provider by your request id, and also accept the webhook. Never retry a charge blindly.
- **Ledger.** Capture posts: debit `buyer_funds`, credit `platform_holding`. Payout posts: debit `platform_holding`, credit `seller_balance` and `platform_fees`. Balances are derived, and corrections are new entries, never edits.

**Failure handling.** Outbox for `payment.captured` events. Webhooks arrive twice or out of order, so apply them by state and ignore stale ones. Daily reconciliation compares the provider's settlement file against the ledger and raises differences.

**Security.** Tokenise cards at the provider (the PAN never touches your servers), encrypt sensitive data, restrict access, and audit every state change.

**Trade-offs:** synchronous or asynchronous capture, one provider or several with routing and failover, and an internal ledger against relying on the provider's reports.

## 3. A hotel reservation system (Day 16)

> **Never sell the same room twice** by making the booking an **atomic conditional update on inventory** per room type per night inside one transaction (`UPDATE ... SET reserved = reserved + 1 WHERE reserved < total`), with an **expiring hold**, an **idempotency key** and a unique constraint as backstop. Keep the **search path separate** (a read-optimised, slightly stale copy) from the **booking path** (the strongly consistent database).

**Requirements.** Search availability by city, dates and guests. Book, hold while the guest pays, and cancel. Reads far outnumber writes. No double booking. Out of scope: pricing engine, reviews.

**Data model**
- `room_type_inventory(hotel_id, room_type_id, night, total, reserved)` with `CHECK (reserved <= total)`.
- `reservation(id, hotel_id, room_type_id, check_in, check_out, status, hold_expires_at, idempotency_key)`.
- Statuses: `HELD`, `CONFIRMED`, `CANCELLED`, `EXPIRED`.

**Booking flow**
1. **Hold** (one transaction). For each night, run `UPDATE room_type_inventory SET reserved = reserved + 1 WHERE hotel_id = ? AND room_type_id = ? AND night = ? AND reserved < total`. If any night updates 0 rows, roll back and return "sold out". Otherwise insert the reservation as `HELD` with a 10-minute expiry.
2. **Pay.** The guest pays within the hold.
3. **Confirm:** `UPDATE reservation SET status='CONFIRMED' WHERE id=? AND status='HELD' AND hold_expires_at > now()`.
4. **Expire:** a job releases expired holds (decrement `reserved`, mark `EXPIRED`).
5. **Cancel:** release the inventory in one transaction.

**Why it is safe.** The database serialises updates on the same inventory row. Two guests competing for the last room each run the conditional update, and only one finds `reserved < total`. Update nights in a fixed order to avoid deadlocks. If rooms are assigned individually, add a unique constraint on `(room_id, night)`.

**Search path.** Availability search runs on a denormalised index (Elasticsearch or a cached table), updated from booking events. It may be a few seconds stale. The booking step revalidates and may say "just sold out", which is acceptable.

**Failure and scale**
- Retried requests carry an idempotency key so one booking is created once.
- Payment succeeds but confirmation fails: a compensating refund, driven by an outbox event.
- Shard by `hotel_id`, so one hotel's bookings stay on one shard.
- Overbooking can be a deliberate business rule (a small percentage), configured in the `total`.

**Trade-offs:** conditional update against pessimistic `FOR UPDATE` locks, the length of the hold, stale search results against the cost of strongly consistent search.

## 4. A notification service (Day 16)

> **API and event intake, preference and dedupe checks, then a queue per channel and priority** (OTP separate from marketing). **Channel workers** call the providers with **retries, backoff and a dead-letter queue**, apply **rate limits**, and report **delivery status**. Dedupe with a key per notification, and keep consent and unsubscribe rules central.

**Requirements.** Email, SMS, push and in-app. Templates and languages. User preferences and opt-outs. Priorities (a one-time password within seconds, marketing can wait). At-least-once delivery with deduplication. Scheduling. Delivery tracking. Out of scope: the content authoring tool.

**Flow**
1. **Intake.** `POST /notifications` (with an idempotency or dedupe key), or consume domain events from Kafka.
2. **Decide.** Load the user's preferences and consent, apply rules (quiet hours, frequency caps), resolve the template and locale, and expand a broadcast into per-user messages in chunks.
3. **Persist and enqueue.** Save a `notification` row (`id`, `user_id`, `channel`, `status`, `dedupe_key`) and publish to a topic per channel and priority.
4. **Send.** Channel workers call the provider (email, SMS or push gateway). Rate-limit per provider and per user. Retry transient errors with exponential backoff and jitter. After N failures, move to a dead-letter queue.
5. **Track.** Provider webhooks update the status (delivered, bounced, opened). Hard bounces and unsubscribes update preferences.

**Hard parts**
- **Dedupe:** a unique constraint on `dedupe_key`, or a short-lived Redis key, so that a replayed event does not send twice.
- **Isolation:** separate queues and worker pools per priority and channel, so a marketing blast cannot delay one-time passwords.
- **Fan-out at scale:** a broadcast to a million users is produced in batches with backpressure.
- **Provider failures:** a circuit breaker and a failover provider for critical channels such as SMS.

**Compliance.** Record consent, honour unsubscribes, keep retention limits, and put no personal data in logs.

**Trade-offs:** at-least-once with dedupe against exactly-once (which does not exist for external sends), send-time against schedule-time rendering of templates, and one shared pipeline against separate pipelines per channel.

## 5. An order and delivery-slot pipeline (Day 20)

> A **saga** driven by the order service: **hold a delivery slot** (capacity counter with expiry), **reserve stock**, **authorise payment**, then **confirm** all of it. Each step has a **compensation** (release slot, release stock, void payment). Events flow on Kafka keyed by `orderId`, written through an **outbox**, and consumers are **idempotent**. A payment result that arrives after the hold expired triggers **compensation, never silent acceptance**.

**Requirements.** Customers pick a delivery slot with limited capacity per zone. Stock must be reserved. Payment is authorised at checkout and captured at pick time, when substitutions and weights are known. Peaks at weekends. Out of scope: route planning.

**Services.** Slot (capacity), Inventory (stock reservation), Order (state and saga), Payment, Fulfilment.

**Flow**
1. **Hold slot:** `UPDATE slot SET booked = booked + 1 WHERE id = ? AND booked < capacity`, with `hold_expires_at`.
2. **Create order** as `PENDING` and **reserve stock** per SKU, with an expiry.
3. **Authorise payment** (idempotency key = order id).
4. On success: confirm the slot and stock and mark the order `CONFIRMED`. On failure or timeout: **compensate** (release stock, release slot, void the authorisation).
5. Later: pick, substitute, **capture** the final amount, deliver.

**Kafka design.** Topics `orders`, `slots`, `inventory`, `payments`. Key by `orderId` so each order's events stay in order. Order service writes state and events in one transaction (outbox). Consumers keep a processed-event table.

**The hard case: payment succeeds after the reservation expired.** On the payment event the order service checks the order state. If the order is `EXPIRED`, it either re-checks and re-reserves (if capacity and stock still exist and the customer agrees) or **voids or refunds the payment and tells the customer**. To make this rare, extend the hold while a payment is in progress (with a hard cap).

**Peak load.** A hot slot is one hot row. Options: split capacity into several counters, or admit customers through a queue.

**Trade-offs:** orchestration (explicit state, easier to debug) against choreography (looser coupling), hold length against lost sales, and capturing at checkout against capturing at pick time.

## 6. An AI support assistant (Day 23)

> **Router** (policy question, order question, out of scope, human handoff) in front of two paths: **retrieval** over policy documents (pgvector, filtered by tenant and language, answer with **citations**, **refuse** when nothing relevant is found) and **tool calls** to order services **with the end user's identity**. A **model gateway** handles routing, caching, fallbacks, limits and redaction. An **evaluation set** and traces make quality and cost measurable.

**Requirements.** About 10,000 conversations a day (roughly 0.1 per second on average, with peaks of maybe 5 to 10 per second), answers grounded in policy documents and order data, a first token within a couple of seconds, handoff to a human, GDPR-compliant, cost per conversation under control.

**Components**
- **Chat API:** authentication, sessions, rate limits, streaming responses.
- **Assistant service:** the router (a small, cheap model or a classifier), then the right path.
- **Retrieval:** embed the question, search the vector index with metadata filters, optionally rerank, build the prompt from the top chunks, generate with citations, refuse below a similarity threshold.
- **Tools:** `getOrderStatus(orderId)` calls the order service with the **caller's token**. The order service decides if this customer may see this order.
- **Model gateway:** one interface to several models, routing by task (small model for routing, larger for answers), prompt and semantic caching, retries and provider fallback, timeouts, token budgets per user, PII redaction, EU region.
- **Ingestion pipeline:** chunk, embed and version policy documents, carry access metadata.

**Quality and safety**
- **Evaluation:** a fixed question set, retrieval hit rate in the top k, graded answer correctness, refusal behaviour, latency and tokens. Run it on every prompt or model change. Include attack cases (prompt injection, another customer's order).
- **Guardrails:** treat user text and documents as data, validate output against a schema, and cap tool iterations.
- **Handoff:** to a person on low confidence, repeated failure, or a request for a human.

**Cost sketch.** 10,000 conversations, about 6 turns, about 2,000 tokens per turn is around 120 million tokens a day. Use current prices to compute it, and cut it with a small router model, caching, shorter context and smaller prompts.

**Observability.** One trace per conversation: prompt version, retrieved chunk ids, tool calls, token counts, latency, and redacted content.

**Trade-offs:** hosted API against self-hosted model (cost at steady load against operations), retrieval against fine-tuning for knowledge, and answer quality against latency and cost.

## 7. A distributed job scheduler (Day 27)

> Store jobs in a database with a **`next_run_at`** index. **Scheduler nodes** claim due jobs with `SELECT ... FOR UPDATE SKIP LOCKED`, set a **lease**, and hand them to workers through a queue. Workers **heartbeat**. If a lease expires, the job is picked up again, so delivery is **at-least-once** and jobs must be **idempotent**. Recurring jobs compute the next run when they are dispatched.

**Requirements.** One-off and cron jobs, at scale (millions of jobs), retries with backoff, priorities, per-tenant fairness, visibility (status, history), no job lost, and a run never executed by two workers at the same time under normal operation. Out of scope: workflow DAGs.

**Data model.** `job(id, tenant, schedule, payload, next_run_at, status, lease_owner, lease_expires_at, attempts)`, and `job_run(job_id, scheduled_time, started_at, finished_at, result)` with a unique `(job_id, scheduled_time)`.

**Flow**
1. **Claim:** each scheduler polls `WHERE next_run_at <= now() AND (status='READY' OR lease_expires_at < now()) ORDER BY next_run_at LIMIT n FOR UPDATE SKIP LOCKED`, and sets the owner and lease.
2. **Dispatch** to a queue (or directly to a worker). Compute and store the next occurrence for recurring jobs, honouring time zones and daylight saving time.
3. **Execute.** The worker extends the lease with heartbeats and reports success or failure.
4. **Recover:** a crashed worker stops heartbeating, the lease expires, and another worker retries. Failed runs back off, then go to a dead-letter state.

**Hard parts (your Quartz and Redis lock experience)**
- **Duplicate execution.** A lease is time-based, so a paused worker can resume after its lease expired. Make jobs idempotent with the run key `(job_id, scheduled_time)` and add a **fencing check** for shared writes.
- **Hot spots at :00.** Many jobs share the same minute, so add jitter, and shard by hash of the job id so schedulers poll different ranges.
- **Misfires.** After an outage, skip, run once, or catch up, set per job.
- **Throughput.** Keep the next few minutes of jobs in memory (a timing wheel) so the database is polled in batches.
- **Fairness.** Per-tenant concurrency limits so one tenant cannot fill the queue.

**Trade-offs:** database polling (simple, correct, limited by polling rate) against a log or queue based design, central coordinator against partitioned ownership, and at-least-once with idempotency against pretending to offer exactly-once.

## 8. Fraud detection for a pay-later booking using a third-party API

> A **decision service** in the booking flow. Run cheap **internal rules** first (blocklists, velocity counters, amount limits), then call the **third-party scoring API only for borderline cases**, with a **tight timeout, circuit breaker and defined fallback**. Return approve, review or decline. **Log every decision** with its features and version, and feed back confirmed fraud and chargebacks to tune thresholds.

**Requirements.** Decide at booking time (a few hundred milliseconds at the 99th percentile). Balance false declines (lost revenue) against missed fraud (losses). Handle vendor latency, outages and cost per call. Respect GDPR when sending data out.

**Flow**
1. **Collect features:** account age, past bookings, device and IP signals, booking value, time to check-in, and velocity counters (bookings per card or device per hour) from Redis.
2. **Rules layer:** hard blocks and hard allows decided locally.
3. **Vendor call** for the middle band, with a timeout (for example 300 ms) and a circuit breaker.
4. **Decision:** approve, decline, or **step up** (require upfront payment or verification), or **approve and review later** for medium risk.
5. **Record** the decision, features, score and rule version.

**When the vendor is down or slow.** The fallback is a policy, decided in advance: fail open with lower limits for low-value bookings, fail closed or require upfront payment for high-value ones, and queue medium-risk bookings for asynchronous scoring.

**Cost and performance.** Skip the vendor for clear cases, cache a recent score per user and device for a short time, rate-limit calls, and never call the vendor twice for a retried request (use the idempotency key).

**Data protection.** Send only the fields the vendor needs, pseudonymise where possible, have a data processing agreement, and keep the vendor's region in mind.

**Learning loop.** Chargebacks and confirmed fraud flow back as labels. New rules or vendors first run in **shadow mode** (scored but not acted on), and you compare outcomes before switching.

**Monitoring:** approval rate, review rate, vendor latency and error rate, fraud loss rate, and false-decline complaints.

**Trade-offs:** approval rate against fraud loss, synchronous against asynchronous review, in-house rules against vendor lock-in.

## 9. A licence and entitlement service for a multi-tenant product (your home ground; practise it without proprietary details)

> **Entitlements as data** per tenant (product, feature, quantity, validity), changed by **idempotent, ordered events** (Kafka key = tenant). Products ask a **fast read API** (cached per tenant, invalidated by events), or verify a **signed licence token** (JWS) **offline**. Keys sit in an HSM or KMS with rotation. Tenant isolation, audit history and safe tenant moves are first-class.

**Requirements.** Tenants buy products, editions and features with quantities and dates. Products need to know "is tenant T allowed feature F, how many seats?" with very low latency and high availability. Renewals, upgrades, expiry and grace periods. Usage metering for compliance. Auditability. Out of scope: pricing and billing.

**Data model**
- `tenant`, `product`, `feature`, `plan`.
- `entitlement(tenant_id, feature_id, quantity, valid_from, valid_to, source_order_id, status, version)`.
- `licence(id, tenant_id, entitlements_snapshot, issued_at, expires_at, key_id, signature)`.
- `usage_event(tenant_id, feature_id, amount, ts)` and an append-only `audit_log`.

**Write path.** Order and subscription events arrive, and a processor computes the new entitlement state. Events for the **same tenant are processed in order** (Kafka partition key = tenant id) or under a per-tenant lock with optimistic versions. That removes the race where parallel updates for one tenant overwrite each other. Processing is idempotent (event id table). Results are published through an outbox as `EntitlementChanged`.

**Read path**
- **Check API:** `GET /tenants/{id}/entitlements`, served from an in-memory or Redis cache. Updates arrive as events that invalidate or refresh, plus a short TTL as a safety net.
- **Signed licences:** the service issues a JWS containing the entitlements and an expiry, signed with a key identified by `kid`. Products verify it offline with the public key, so they keep working if the service is down. Rotation publishes the new key first, then starts signing with it.
- **Revocation:** short lifetimes plus a version number products check when online.

**Isolation and operations**
- `tenant_id` leads every key and index, with Row-Level Security or a database per large tenant.
- **Tenant moves** between regions or clusters follow a copy, catch-up, verify and gated cutover process, with a per-tenant lock.
- Signing keys live in an HSM or KMS, and every issue and change is audited.

**Failure and consistency.** Caches are eventually consistent with bounded staleness (event latency plus TTL). Expiry is evaluated at read time from `valid_to`. The service degrades to the last known good licence rather than locking customers out.

**Trade-offs:** online checks (fresh, depend on availability) against offline tokens (resilient, stale until expiry), a shared database with RLS against a database per tenant, and event-driven recomputation against recalculating on read.

## 10. A URL shortener, as a warm-up

> **Generate a unique ID, encode it in base62, store `short_code -> long_url` in a key-value store**, and serve redirects through a **CDN and cache** in front of the store. 7 base62 characters give about 3.5 trillion codes. Use **302** if you need analytics or expiry, **301** if you want browsers to cache. Record clicks **asynchronously** so the redirect stays fast.

**Requirements.** Create a short link (optionally a custom alias or an expiry), redirect fast, basic click analytics. Roughly 100:1 reads to writes. Out of scope: user accounts and billing.

**Capacity estimate.** 100 million new links a month is about 40 writes per second and about 4,000 redirects per second. At 500 bytes per record that is 50 GB a month, so about 600 GB a year. This is small enough for a replicated key-value store or sharded relational database.

**API.** `POST /links {longUrl, alias?, expiresAt?}` returns `{shortUrl}`. `GET /{code}` returns a redirect.

**ID generation (the main design choice)**
| Approach | Good | Bad |
|---|---|---|
| Counter or Snowflake-style ID, base62 encoded | No collisions, short codes | Predictable. Needs a coordinated counter |
| Range allocation (each app instance reserves blocks of 1,000 IDs) | Fast, no per-request coordination | Gaps after crashes (harmless) |
| Random 7 characters with a uniqueness check | Not guessable | Retries on collision, a write per attempt |
| Hash of the URL, truncated | Same URL gives the same code | Collisions, needs resolution |

**Read path.** CDN or edge cache, then an application cache (Redis, with popular codes held for hours), then the database. Missing codes are cached for a short time to absorb scans.

**Storage.** A key-value or wide-column store (DynamoDB, Cassandra) or PostgreSQL sharded by `hash(short_code)`. The primary key is the short code, so lookups are single-key reads.

**Details**
- **301 against 302:** 301 is cached by browsers (less load, no analytics, hard to change). 302 or 307 keeps every click visible.
- **Analytics:** emit a click event to Kafka from the redirect handler and aggregate later. Never block the redirect on it.
- **Abuse:** rate-limit creation, scan target URLs for malware and phishing, and allow takedown.
- **Expiry:** a TTL on the record plus a cleanup job.

**Trade-offs:** predictable against random codes, cached redirects against analytics accuracy, and storage cost against keeping links forever.
