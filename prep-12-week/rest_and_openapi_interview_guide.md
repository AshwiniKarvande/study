# V05 · REST and OpenAPI / Swagger Interview Preparation Guide

| Topic | Title | Rating | Questions | Status |
|---|---|---|---|---|
| [**RE1**](#re1) | REST fundamentals | ★★★ Must have | 4 | Ready |
| [**RE2**](#re2) | API design | ★★★ Must have | 4 | Ready |
| [**RE3**](#re3) | OpenAPI and Swagger | ★★★ Must have | 4 | Ready |
| [**RE4**](#re4) | Contract-first and tooling | ★★ Should have | 3 | Ready |
| [**RE5**](#re5) | API styles compared | ★★ Should have | 2 | Ready |
| [**RE6**](#re6) | HTTP and TLS deep dive | ★ Good to have | 2 | Ready |
| [**REQ**](#req) | Self-check quiz | ★★ Should have | 8 | Ready |

---

<a id="re1"></a>

## RE1 · REST fundamentals (★★★ Must have)

<a id="re1-1"></a>

#### RE1.1 · ★★★ · What are Roy Fielding's 6 REST architectural constraints, what is the Richardson Maturity Model, and why do most production APIs stop at Level 2?

> **SHORT ANSWER**
>
> **REST defines six constraints: Client-Server, Statelessness, Cacheability, Layered System, Uniform Interface (resource identification, manipulation through representations, self-descriptive messages, HATEOAS), and optional Code-on-Demand.** The Richardson Maturity Model grades HTTP APIs from **Level 0** (single RPC URI tunneling over `POST`), **Level 1** (distinct resource URIs), **Level 2** (proper HTTP methods + status codes), to **Level 3** (HATEOAS hypermedia links driving state transitions). Most pragmatic JSON microservices target **Level 2** (strictly speaking "HTTP/JSON Resource APIs") because mobile/SPA clients couple tightly to typed OpenAPI schemas rather than dynamically parsing hypermedia link relations at run time.

**DETAILED ANSWER**

Interviewers ask this to separate developers who say "REST means JSON over HTTP" from engineers who understand *why* HTTP's uniform interface makes the web scalable.

**1. The Two Constraints That Actually Matter Most in Microservices**
- **Statelessness:** Every request from a client must carry *all* context needed to process it (e.g., `Authorization: Bearer <jwt>`, pagination cursor, `Accept-Language`). The server stores **zero client session state** in memory between requests—meaning any pod behind a load balancer can serve any request, horizontal autoscaling is trivial, and crashes don't lose active sessions. *(Note: Server-side *resource* state lives in the database; client *application/conversational* state stays on the client!)*
- **Uniform Interface & Cacheability:** Because `GET /catalog/products/42` has standardized read-only semantics (`Safe`, `Idempotent`, `Cache-Control`), intermediate CDNs (Cloudflare/CloudFront), API Gateways, and browser caches can serve responses without knowing anything about your Java business domain!

**2. Richardson Maturity Model (RMM)**

| Level | Pattern | Example | Verdict |
|---|---|---|---|
| **Level 0** *(Swamp of POX)* | 1 endpoint, `POST` for everything, `200 OK` even on errors (`{"success": false}`). | `POST /api` `{"action": "getOrder", "id": 42}` | Anti-pattern for REST (note: GraphQL & gRPC intentionally choose RPC trade-offs—see [RE5.1](#re5-1)). |
| **Level 1** *(Resources)* | Noun URIs per resource, but still tunneling operations via `POST`. | `POST /orders/42/cancel`, `POST /orders/42/get` | Transitional; breaks HTTP caching and idempotency proxies. |
| **Level 2** *(HTTP Verbs & Statuses)* | Standard HTTP verbs (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`) + semantic status codes (`201`, `404`, `409`, `422`). | `DELETE /orders/42` $\rightarrow$ `204 No Content` | **Industry standard sweet spot**, paired with OpenAPI 3.1 contracts. |
| **Level 3** *(HATEOAS)* | Responses embed hypermedia controls (`_links`, RFC 9512 HAL / JSON:API) telling the client valid next actions. | `{"id": 42, "status": "PENDING", "_links": {"cancel": {"href": "/orders/42", "method": "DELETE"}}}` | Useful when server drives dynamic workflow permissions (e.g., hiding `"cancel"` link once shipped so UI doesn't hardcode state machines). |

**Watch out.** In an interview, show pragmatic nuance: *"Strictly by Roy Fielding's dissertation, an API without HATEOAS isn't pure REST. In practice, we build Level 2 HTTP APIs documented via OpenAPI 3.1, and selectively borrow Level 3 hypermedia links for pagination (`next`/`prev` cursors) or complex workflow state machines where we don't want frontends duplicating backend business rules."*

**See also:** [RE1.2](#re1-2) · [RE2.1](#re2-1) · [RE5.1](#re5-1)

**Read more:** [HTTP Semantics — RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html)

---

<a id="re1-2"></a>

#### RE1.2 · ★★★ · Contrast Safe vs Idempotent HTTP methods (`GET`, `HEAD`, `OPTIONS`, `PUT`, `PATCH`, `DELETE`, `POST`), and explain how to make `POST` idempotent!

> **SHORT ANSWER**
>
> **A *Safe* method (`GET`, `HEAD`, `OPTIONS`) promises read-only semantics with zero client-requested state mutation; an *Idempotent* method (`GET`, `HEAD`, `OPTIONS`, `PUT`, `DELETE`) guarantees that sending the exact same request $1$ time or $N$ times leaves the server resource in the *exact same state* (even if the HTTP status code differs on repeats, e.g., `DELETE` returning `204` first and `404` or `204` second!).** Neither `POST` nor `PATCH` is guaranteed idempotent by RFC 9110 (`PATCH` can carry relative instructions like `{"op": "increment", "by": 5}`). Make non-idempotent `POST` endpoints (payments, order creation) safely retryable using a client-generated **`Idempotency-Key` header** stored atomically in Redis/PostgreSQL!

**DETAILED ANSWER**

Understanding idempotency is foundational to **distributed systems reliability**: whenever a client experiences a read timeout (`SocketTimeoutException`), it *cannot know* whether the server crashed before processing the request or crashed while sending the response back! Automatic retries are **only safe on idempotent operations**.

| Method | Safe? | Idempotent (by RFC 9110)? | Semantics & Pitfalls |
|---|---|---|---|
| **`GET`** | **Yes** | **Yes** | Retrieve representation. Never mutate business state in `GET` (crawlers/prefetches will trigger it; audit access logs don't count as client-requested mutation). |
| **`PUT`** | No | **Yes** | **Full replacement** of target resource at a client-known URI (`PUT /users/42`). Omitted fields are reset to `null`/defaults! |
| **`PATCH`** | No | **No** *(Can be designed to be, not guaranteed)* | **Partial modification**. JSON Merge Patch (`application/merge-patch+json`, RFC 7396: `{"phone": "+91..."}`) *is* idempotent; JSON Patch (`application/json-patch+json`, RFC 6902: `[{"op": "add", "path": "/tags/-", "value": "vip"}]`) appends duplicates on retry! |
| **`DELETE`** | No | **Yes** | Deletes resource. Note: Idempotency refers to **server state**, not necessarily identical response codes (`204` then `404` is still 100% idempotent, though many APIs return `204` on both so retry middleware succeeds cleanly!). |
| **`POST`** | No | **No** | Creates subordinate resource, triggers process, or submits payment. Retrying blindly charges a credit card twice! |

**Production Pattern: Implementing `Idempotency-Key` for `POST /v1/payments`**
1. Client generates a UUIDv4/v7 per distinct user intent: `Idempotency-Key: 8e03978e-40d5-43e8-bc93-6894a57f9324`.
2. Server hashes the request payload (`request_hash`) and atomically inserts `(tenant_id, idempotency_key, request_hash, status = 'IN_PROGRESS')` into PostgreSQL/Redis (`UNIQUE (tenant_id, idempotency_key)` with e.g. 24h TTL):
   - **New key:** Process payment, store serialized `response_status` + `response_body` in the idempotency row inside the same DB transaction, and return `201 Created`.
   - **Duplicate key + DIFFERENT `request_hash`:** Client reused a key for a *different* payload! Return **`422 Unprocessable Content`** (or `409 Conflict`).
   - **Duplicate key + `status = 'IN_PROGRESS'` (concurrent in-flight retry):** Return **`409 Conflict`** (with `Retry-After: 1`) so the client backs off briefly instead of double-executing.
   - **Duplicate key + `status = 'COMPLETED'`:** Short-circuit business logic and return the stored `201 Created` response body verbatim!

**Watch out.** Interviewers love the trick question: *"If `DELETE /items/9` returns `200 OK` on the first call and `404 Not Found` on the second call, did that violate REST idempotency?"* Answer immediately: **"No! RFC 9110 defines idempotency by the *intended effect on server state*, not identical HTTP status codes—after 1 call or 10 calls, item #9 does not exist."**

**See also:** [RE1.3](#re1-3) · [RE2.3](#re2-3) · [RE2.4](#re2-4)

**Read more:** [Idempotent Methods — RFC 9110 §9.2.2](https://www.rfc-editor.org/rfc/rfc9110.html#name-idempotent-methods)

---

<a id="re1-3"></a>

#### RE1.3 · ★★★ · Distinguish the easily confused HTTP Status Codes: `200/201/202/204`, `400` vs `422` vs `409`, `401` vs `403` vs `404`, and `502` vs `503` vs `504`.

> **SHORT ANSWER**
>
> **Use `201 Created` (with a `Location` header!) when synchronous creation succeeds, `202 Accepted` (with a status-polling `Location` link) for async background jobs, and `204 No Content` for updates/deletes returning an empty body.** On errors: **`400`** = malformed syntax/JSON/types, **`422`** = syntactically valid JSON violating semantic domain validation, **`409`** = valid request conflicting with current resource state (optimistic lock / duplicate state), **`401`** = unauthenticated (missing/expired credentials, even though RFC names the text "Unauthorized"!), **`403`** = authenticated user lacks permission, **`502`** = upstream returned garbage/reset TCP, **`503`** = server overloaded/maintenance (`Retry-After`), and **`504`** = gateway timed out waiting for upstream.

**DETAILED ANSWER**

Using precise status codes lets HTTP clients, API gateways, and retry libraries make automated decisions without parsing custom JSON strings.

**1. The `2xx` Success Nuances**
- **`200 OK`:** Standard response carrying a representation body (`GET`, synchronous `PUT`/`PATCH` returning updated resource).
- **`201 Created`:** Resource created synchronously. **Always include `Location: /api/v1/orders/ord_99`** pointing to the newly created resource!
- **`202 Accepted`:** Request accepted into a queue/workflow for **asynchronous** processing (see [RE2.4](#re2-4)). Include `Location: /api/v1/jobs/job_77` + `Retry-After: 2`.
- **`204 No Content`:** Succeeded; response **MUST NOT** contain a message body (standard for `DELETE` or fire-and-forget `PUT`).

**2. The `4xx` Client Error Decision Tree**
- **`400 Bad Request` vs `422 Unprocessable Content` (RFC 9110 §15.5.21):**
  - `400`: Malformed JSON (`{"amount": 100,}`), wrong wire type (`"amount": "abc"`), missing required header/query param.
  - `422`: JSON parsed cleanly into your DTO, but semantic/domain validation failed (`startDate > endDate`, `transferAmount > dailyLimit`, invalid ISO country code). *(Note: returning `400` for Bean Validation is also acceptable if consistent across your org, as long as your RFC 9457 `ProblemDetail` lists field errors—just know the distinction!)*
- **`409 Conflict` vs `412 Precondition Failed`:**
  - `409`: State conflict (`POST /orders/42/cancel` when order `42` is already `SHIPPED`, or unique email already registered).
  - `412`: Conditional header precondition failed (`If-Match: "v3"` failed because current resource `ETag` is `"v4"`—optimistic concurrency over HTTP! See [RE1.4](#re1-4)).
- **`401` vs `403` vs Intentional `404` (Anti-Enumeration Security!):**
  - `401 Unauthorized`: *"Who are you?"* Missing, malformed, or expired JWT/API key. Must include `WWW-Authenticate: Bearer` header per RFC!
  - `403 Forbidden`: *"I know who you are (`alice`), and re-authenticating won't help—you aren't allowed to touch `/admin`."*
  - *Security subtlety:* If `alice` queries `GET /api/v1/tenants/bob-corp/invoices/999`, returning `403` leaks the fact that `invoice 999` actually exists! Multi-tenant APIs intentionally return **`404 Not Found`** whenever an authenticated user lacks visibility on a specific resource ID!
- **`429 Too Many Requests`:** Rate limit exceeded. Always attach `Retry-After: <seconds>` (and IETF `RateLimit` headers) so well-behaved SDKs back off!

**3. The `5xx` Upstream / Server Failure Trio**
- **`500 Internal Server Error`:** Unhandled `NullPointerException` / DB crash inside your service. *(Never retry `500` aggressively without backoff; never leak Java stack traces!)*
- **`502 Bad Gateway`:** Your API Gateway / BFF connected to an upstream service and got an invalid HTTP response or mid-flight `TCP RST`.
- **`503 Service Unavailable`:** Pod shutting down, circuit breaker `OPEN`, or readiness overloaded. Safe to retry after `Retry-After` if method is idempotent!
- **`504 Gateway Timeout`:** Gateway waited past its configured read timeout for an upstream service—**danger zone for non-idempotent `POST`s** because upstream may still finish and commit!

**Watch out.** Never return `200 OK` with `{"status": "ERROR", "code": 404}`! Doing so breaks CDN/browser caches (caching an error as a valid `200`!), blinds Prometheus/Envoy/API Gateway HTTP status metrics (`5xx` error-rate alerts stay at `0%` during a total outage!), and breaks generated OpenAPI clients.

**See also:** [RE1.2](#re1-2) · [RE1.4](#re1-4) · [RE2.2](#re2-2)

**Read more:** [Status Codes — RFC 9110 §15](https://www.rfc-editor.org/rfc/rfc9110.html#name-status-codes)

---

<a id="re1-4"></a>

#### RE1.4 · ★★ · How do HTTP Caching (`Cache-Control`, `ETag` + `If-None-Match`), Optimistic Concurrency (`If-Match`), and Content Negotiation work?

> **SHORT ANSWER**
>
> **`Cache-Control` (`max-age=60, private` vs `public, s-maxage=300`) eliminates network roundtrips completely while fresh; once stale, conditional `ETag` + `If-None-Match` revalidates cheaply, returning an empty `304 Not Modified` if unchanged.** For writes (`PUT`/`PATCH`), `ETag` + **`If-Match`** prevents **Lost Updates** across concurrent clients, returning **`412 Precondition Failed`** if another client modified the resource first! Content Negotiation uses `Accept`, `Accept-Encoding`, and `Accept-Language` headers—and cached responses **must** return `Vary: Accept, Accept-Encoding` so a CDN never serves a gzipped or German response to a client asking for uncompressed English JSON!

**DETAILED ANSWER**

`ETag` solves **two completely separate problems** over HTTP—bandwidth optimization on reads, and distributed optimistic locking on writes:

```text
1. CONDITIONAL READ (Bandwidth & Serialization Savings):
   Client ──► GET /products/42
   Server ◄── 200 OK | ETag: "v5-a91f" | Cache-Control: private, max-age=60 | { ...50KB JSON... }
   (61 seconds later...)
   Client ──► GET /products/42 | If-None-Match: "v5-a91f"
   Server ◄── 304 Not Modified (0-byte body! Client reuses local 50KB cached JSON!)

2. CONDITIONAL WRITE (Distributed Optimistic Locking — Prevents Lost Updates!):
   Client A & Client B both GET /contracts/99 ──► both receive ETag: "7" (maps straight to JPA @Version = 7!)
   Client A ──► PUT /contracts/99 | If-Match: "7" ──► 200 OK | ETag: "8"
   Client B ──► PUT /contracts/99 | If-Match: "7" ──► 412 Precondition Failed! (Lost update prevented!)
```

**Strong vs Weak ETags & Key `Cache-Control` Directives**
- **Strong ETag (`"7"`):** Byte-for-byte identical representation. Required for `If-Match` write concurrency and byte-range requests.
- **Weak ETag (`W/"7"`):** Semantically equivalent JSON (even if gzip compression or whitespace differs). Valid for `If-None-Match` `GET` caching; Spring's `ShallowEtagHeaderFilter` computes an MD5 hash of the rendered response buffer to save bandwidth (though computing the ETag directly from your DB `@Version` or `updated_at` in the controller is even better because you can skip rendering/querying heavy payloads altogether!).
- **`Cache-Control` directives you must distinguish:**
  - `private` vs `public`: **CRITICAL SECURITY RULE!** Any endpoint authenticated with `Authorization` or user-specific data **must** use `private` (or `no-store`) so shared CDN proxies never cache Alice's bank statement and serve it to Bob!
  - `no-cache` vs `no-store`: **`no-cache` DOES cache the response**—it just forces `If-None-Match` revalidation with the origin server before reusing it! **`no-store`** forbids writing the response to any cache or disk at all (use for sensitive tokens/PII).

```java
// Clean Spring MVC Controller connecting JPA @Version directly to HTTP ETag + If-Match!
@RestController
@RequestMapping("/api/v1/contracts")
public class ContractController {
    private final ContractService service;
    public ContractController(ContractService service) { this.service = service; }

    @GetMapping("/{id}")
    public ResponseEntity<ContractDto> get(@PathVariable Long id, WebRequest request) {
        ContractDto dto = service.findMetadataAndDto(id);
        String etag = "\"" + dto.version() + "\"";
        if (request.checkNotModified(etag)) {
            return ResponseEntity.status(HttpStatus.NOT_MODIFIED).eTag(etag).build();
        }
        return ResponseEntity.ok()
                .cacheControl(CacheControl.maxAge(Duration.ofSeconds(30)).cachePrivate())
                .eTag(etag)
                .body(dto);
    }

    @PutMapping("/{id}")
    public ResponseEntity<ContractDto> update(
            @PathVariable Long id,
            @RequestHeader(HttpHeaders.IF_MATCH) String ifMatch,
            @Valid @RequestBody UpdateContractRequest body) {
        long expectedVersion = Long.parseLong(ifMatch.replace("\"", ""));
        ContractDto updated = service.updateWithVersion(id, expectedVersion, body); // Throws 412 on mismatch!
        return ResponseEntity.ok().eTag("\"" + updated.version() + "\"").body(updated);
    }
}
```

**Watch out.** Calling out the difference between **`Cache-Control: no-cache`** (*"cache it, but always revalidate via `ETag` before serving"*) and **`Cache-Control: no-store`** (*"never store a single byte anywhere"*) catches out 80% of candidates in web interviews.

**See also:** [RE1.1](#re1-1) · [RE1.3](#re1-3) · [RE6.1](#re6-1)

**Read more:** [HTTP Caching — RFC 9111](https://www.rfc-editor.org/rfc/rfc9111.html)

---

<a id="re2"></a>

## RE2 · API design (★★★ Must have)

<a id="re2-1"></a>

#### RE2.1 · ★★★ · What are best practices for Resource URI modeling, Sub-resources vs Filtering, Custom Action verbs, and Bulk operations?

> **SHORT ANSWER**
>
> **Model URIs around plural lowercase kebab-case nouns (`/v1/payment-methods/{id}`), keep hierarchy shallow (max 2 levels like `/orders/{orderId}/items`; promote deeper items to top-level `/order-items/{itemId}`), and use query parameters (`?status=OPEN&sort=-createdAt`) for filtering, sorting, and sparse fieldsets.** When a domain workflow doesn't map cleanly to CRUD, reframe the action as a **sub-resource noun** (`POST /orders/{id}/cancellation` or `PUT /users/{id}/lock`) or use Google AIP custom action notation (`POST /orders/{id}:cancel`) rather than twisting ambiguous boolean `PATCH` flags!

**DETAILED ANSWER**

Clean API surface design makes wrong usage difficult and evolution painless:

**1. Resource Hierarchy & Avoiding Deep Nesting**
- **Bad:** `GET /v1/organizations/12/departments/8/teams/4/projects/99/tasks/501` (Brittle 5-level URL; moving a project across teams breaks every client bookmark and requires passing 5 IDs everywhere!).
- **Good:** Nest *only* when creating or listing children scoped to a parent (`POST /v1/projects/99/tasks`, `GET /v1/projects/99/tasks`), and address individual entities directly by their globally unique ID at top level (`GET /v1/tasks/tsk_501`, `PATCH /v1/tasks/tsk_501`)!
- **Never expose raw auto-increment `1, 2, 3` integer IDs on public external APIs!** Sequential integers enable trivial competitor scraping ("German Tank Problem" leaks your exact daily order volume!) and Broken Object Level Authorization (BOLA/IDOR) enumeration. Use prefixed opaque IDs like Stripe (`ord_01JFX...` backed by UUIDv7 or ULID!).

**2. Handling Non-CRUD Business Actions (State Transitions, Transfers, Calculations)**
Suppose you need to "approve a loan", "transfer money", or "archive a project":
1. **Model the action as a concrete Noun Resource (Best REST fit!):**
   - "Transfer money" $\rightarrow$ **`POST /v1/transfers`** `{"fromAccount": "...", "toAccount": "...", "amount": ...}` (Returns `201 Created` with a durable `Transfer` receipt resource you can later `GET /v1/transfers/tr_88`!).
   - "Lock user" $\rightarrow$ **`PUT /v1/users/{id}/lock`** (Naturally idempotent! `DELETE /v1/users/{id}/lock` unlocks!).
2. **Google AIP-136 Custom Method (`:verb`):**
   - When no durable sub-resource exists (e.g., triggering a dry-run validation or clearing cache): **`POST /v1/invoices/{id}:send`** or **`POST /v1/reports:export`**. Explicit, unambiguous, and vastly cleaner than overloading `PATCH /v1/invoices/{id}` with magic side-effect booleans like `{"triggerEmailNow": true}`!

**3. Bulk / Batch Endpoints & Partial Failure (`207` vs All-or-Nothing)**
- **Atomic Batch (`POST /v1/orders:batchCreate`):** Either all 50 items validate and commit together (`201 Created`), or all roll back with `422` listing the offending item indices (`/items/14/sku`). Simplest mental model whenever transactionally feasible!
- **Partial-Success Batch:** Return `200 OK` (or WebDAV `207 Multi-Status`) with an explicit envelope containing `results: [{index: 0, status: 201, id: "..."}, {index: 1, status: 422, error: {...}}]`—and document clearly that clients **must** inspect per-item status rather than just the outer HTTP `200`!

**Watch out.** Watch out for **PII / Secrets in Query Parameters or Path Variables** (`GET /v1/users?ssn=123-45-6789` or `?api_key=...`)! Even over HTTPS/TLS, full URLs are routinely logged in plaintext inside Nginx/Envoy access logs, browser history, `Referer` headers, and APM traces! Pass sensitive lookup filters inside a **`POST /v1/users:search`** JSON request body instead!

**See also:** [RE1.2](#re1-2) · [RE2.2](#re2-2) · [RE2.4](#re2-4)

**Read more:** [Google API Improvement Proposals (AIP-121 Resource-oriented design & AIP-136 Custom methods)](https://google.aip.dev/general)

---

<a id="re2-2"></a>

#### RE2.2 · ★★★ · How should production REST APIs structure Error Responses (RFC 9457 `ProblemDetail`) and enforce Validation without leaking internals?

> **SHORT ANSWER**
>
> **Standardize every error across every microservice on RFC 9457 (*Problem Details for HTTP APIs*, `Content-Type: application/problem+json`), which defines five canonical fields (`type`, `title`, `status`, `detail`, `instance`) plus structured extension members (like `errors: [{field, code, message}]` and `traceId`).** Validate inputs at the perimeter (syntactic/schema limits like max string length, array size bounds `@Size(max = 100)`, and unknown-property policy) and in the domain layer, while guaranteeing stack traces, SQL table names, and internal hostnames **never** escape to clients.

**DETAILED ANSWER**

Before RFC 7807 / **RFC 9457** (which obsoleted RFC 7807 in 2023), 10 teams in the same company invented 10 incompatible error JSON formats (`{"error": "..."}`, `{"messages": [...]}`, `{"fault": {"msg": "..."}}`), forcing mobile/frontend and API Gateway teams to write brittle per-service parsers.

**Canonical RFC 9457 `application/problem+json` Payload**
```json
{
  "type": "https://api.acme.com/errors/validation-failed",
  "title": "Request Validation Failed",
  "status": 422,
  "detail": "2 fields failed validation constraints.",
  "instance": "/api/v1/transfers",
  "traceId": "4bf92f3577b34da6a3ce929d0e0e4736",
  "errors": [
    {
      "pointer": "#/amount",
      "code": "MINIMUM_AMOUNT",
      "message": "Transfer amount must be at least 1.00 INR."
    },
    {
      "pointer": "#/beneficiaryIban",
      "code": "INVALID_FORMAT",
      "message": "Must match valid ISO 13616 IBAN format."
    }
  ]
}
```

**Why Each Field Earns Its Place**
- **`type` (URI):** Stable machine-readable error taxonomy! Clients switch on `type` (or extension `code`), **never on `detail` human text** (so fixing a typo or localizing `detail` via `Accept-Language` never breaks client `if` statements!).
- **`status`:** Mirrors the HTTP status code in case an intermediate proxy strips or wraps headers.
- **`traceId` (Extension):** Correlates directly with OpenTelemetry / Micrometer distributed trace logs so support engineers can look up the exact server exception in Grafana/Datadog in 2 seconds without exposing raw Java stack traces to attackers!
- **`errors` array with JSON Pointer (`#/items/2/quantity`):** Pinpoints exact nested array/object failures cleanly.

**Three Defensive Deserialization Rules (OWASP API Security)**
1. **Bound every collection and string (`@Size(max = 100)` + `spring.servlet.multipart.max-request-size`):** Without `@Size(max = ...)` on an input `List<OrderItem>`, an attacker sending a 500,000-element JSON array causes an instant CPU/memory Denial of Service!
2. **Prevent Mass Assignment:** Bind `@RequestBody` strictly to dedicated input `record` DTOs (`CreateUserRequest`), **never** directly to JPA `@Entity` classes (where an attacker adding `"role": "ADMIN"` or `"balance": 999999` into JSON mutates internal columns!).
3. **Postel's Law on JSON Evolution (`FAIL_ON_UNKNOWN_PROPERTIES = false` on *responses*; strict or explicit on *requests*):** Clients **must** ignore unknown new JSON fields returned by servers so adding a field is never a breaking change! On incoming server requests, either reject unknown fields (`400`) on strict financial APIs so typos like `"ammount": 50` don't silently default to `0`, or document lenient behavior explicitly.

**Watch out.** Mentioning **Spring Boot 3 / Spring Framework 6's native `ProblemDetail` class** (`spring.mvc.problemdetails.enabled=true`) and citing **RFC 9457** (noting it superseded RFC 7807) immediately signals modern, standards-driven API craftsmanship.

**See also:** [RE1.3](#re1-3) · [RE2.3](#re2-3) · [RE3.2](#re3-2)

**Read more:** [Problem Details for HTTP APIs — RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html)

---

<a id="re2-3"></a>

#### RE2.3 · ★★★ · Compare API Versioning strategies (URI Path, Header / Media-Type, Query Param), define what constitutes a Breaking Change, and explain Sunset / Deprecation headers.

> **SHORT ANSWER**
>
> **The best versioning strategy is minimizing major version bumps by evolving additively (adding optional fields/endpoints without breaking existing consumers).** When breaking changes are unavoidable, **URI Path versioning (`/api/v1/orders` $\rightarrow$ `/api/v2/orders`)** is the pragmatic industry winner for public/partner APIs (explicit in logs, curl, browser bar, API Gateway routing, and OpenAPI docs), whereas **Media-Type / Header versioning (`Accept: application/vnd.acme.order.v2+json` or `Acme-Version: 2026-10-01` like Stripe)** keeps resource URIs pure and allows fine-grained per-resource or date-pinned evolution. Manage retirements via RFC 8594 **`Sunset`** and **`Deprecation`** HTTP response headers!

**DETAILED ANSWER**

Interviewers almost always follow "How do you version APIs?" with **"What exactly counts as a breaking vs non-breaking change?"**

**1. Breaking vs Non-Breaking Changes Cheat Sheet**

| Non-Breaking (Additive — NO `v2` needed!) | Breaking (Requires `v2` + parallel deprecation window!) |
|---|---|
| Adding a new endpoint or supporting a new HTTP verb on an endpoint. | Removing or renaming an endpoint, path structure, or **any response JSON field**. |
| Adding a **new optional** request field or query parameter (with sensible default). | Adding a **new required** request field/header, or tightening validation (`max: 100` $\rightarrow$ `50`). |
| Adding a **new response JSON field** *(assuming clients disable `FAIL_ON_UNKNOWN_PROPERTIES`!)*. | Changing a field's JSON type (`"123"` string $\rightarrow$ `123` number, or object $\rightarrow$ array) or nullability (`non-null` $\rightarrow$ `nullable`). |
| Relaxing a request constraint (`max: 50` $\rightarrow$ `100`). | **Adding a new `enum` value in a *response*!** *(Subtle trap: generated Java/Kotlin/Swift client SDKs crash deserializing an unknown enum constant unless configured with `READ_UNKNOWN_ENUM_VALUES_AS_DEFAULT_VALUE`!)* |

**2. Comparing the Three Versioning Mechanics**
1. **URI Path (`/v1/...`):** Used by Google Cloud, Kubernetes (`apis/apps/v1`), Twilio. Trivial API Gateway routing (`/v1/*` $\rightarrow$ service-v1 or adapter), trivial CDN cache keying. *Downside:* Bumping `/v1` to `/v2` across an entire monolith API when only 2 of 80 endpoints changed feels heavy unless versioned per bounded-context domain.
2. **Date-Pinned Header (`Stripe-Version: 2026-06-01`, GitHub `X-GitHub-Api-Version`):** Brilliant for developer platforms! Each client account pins its default version date; request/response transformation middleware adapts old wire shapes to the single clean internal domain model without maintaining 5 duplicated controller trees! *Downside:* Must add `Vary: Stripe-Version` on every cached `GET` response!
3. **Content Negotiation (`Accept: application/vnd.acme.v2+json`):** Purest REST theory (the *Order resource* URI `/orders/42` hasn't changed, only its *representation* changed!). *Downside:* Harder to test in browsers, easy to misconfigure CDN `Vary: Accept` caches, heavier friction for external developers.

**3. Graceful Deprecation Lifecycle (`Deprecation` + `Sunset` Headers)**
Never drop `v1` overnight! Instrument `v1` traffic by client API key / `User-Agent`, emit standard HTTP lifecycle headers:
```http
Deprecation: @1782864000
Sunset: Wed, 30 Sep 2026 23:59:59 GMT
Link: <https://docs.acme.com/migrations/v1-to-v2>; rel="sunset"
```
Monitor Prometheus counters per client until traffic drops near zero, run scheduled brownouts (brief 10-minute `410 Gone` windows to wake up dormant scripts!), and finally return **`410 Gone`** pointing to the migration guide.

**Watch out.** Calling out that **adding a new value to a response `enum` is frequently a breaking change in strongly-typed generated OpenAPI SDKs** (Java Jackson / TypeScript / Swift) immediately marks you as someone who has shipped real SDKs to external consumers!

**See also:** [RE1.4](#re1-4) · [RE3.2](#re3-2) · [RE4.2](#re4-2)

**Read more:** [The Sunset HTTP Header Field — RFC 8594](https://www.rfc-editor.org/rfc/rfc8594.html)

---

<a id="re2-4"></a>

#### RE2.4 · ★★★ · Design Pagination (Cursor vs Offset) and Long-Running Asynchronous Operations (`202 Accepted` + Polling / Webhooks) in REST APIs.

> **SHORT ANSWER**
>
> **Prefer opaque Cursor-based (Keyset) Pagination (`?limit=25&cursor=eyJ...` returning `{data, pageInfo: {nextCursor, hasMore}}`) over `?page=500&size=25` offset pagination: cursors prevent skipped/duplicate items under concurrent inserts, run in $O(\log N)$ constant DB index time, and let you evolve underlying sort keys without breaking clients!** For operations taking `>2–3 seconds` (PDF generation, ML batch scoring, ledger exports), never hold an HTTP thread open risking `504 Gateway Timeout`—return **`202 Accepted`** immediately with `Location: /v1/operations/{opId}` + `Retry-After`, transitioning to `303 See Other` (or `resultUrl`) once complete, paired with signed **Webhooks** for push notifications!

**DETAILED ANSWER**

Both patterns show up in almost every Backend API Design interview round:

**1. Designing a Clean Cursor-Paginated Response Envelope**
Never return a bare top-level JSON array `[{...}, {...}]` from collection endpoints! Why? Because you can **never add top-level metadata fields** (`nextCursor`, `hasMore`, `asOf`) to a bare JSON array `[...]` later without breaking every client (`JSONObject` vs `JSONArray` wire break)! Always wrap collections in a root object `{"data": [...]}`:

```json
{
  "data": [
    { "id": "tx_01JG8X9P", "amount": "250.00", "currency": "INR", "createdAt": "2026-12-24T12:00:00Z" }
  ],
  "page": {
    "limit": 25,
    "hasMore": true,
    "nextCursor": "eyJjcmVhdGVkQXQiOiIyMDI2LTEyLTI0VDEyOjAwOjAwWiIsImlkIjoidHhfMDFKRzhYOVAifQ"
  }
}
```
- **Why encode the cursor as an opaque Base64URL string?** If clients see `?afterCreatedAt=...&afterId=...`, they hardcode assumptions about your database primary key structure. Encoding `{"createdAt":"...","id":"..."}` (optionally HMAC-signed or validated against current filter parameters!) lets you switch storage engines (Postgres $\rightarrow$ Elasticsearch) while keeping the public `?cursor=...` contract unchanged!
- **Enforce hard ceiling limits:** Always validate `1 <= limit <= 100` (default `25`) so a client passing `?limit=10000000` cannot trigger an `OutOfMemoryError`!

**2. The Asynchronous `202 Accepted` Operation Resource Pattern**
```text
1. Client ──► POST /v1/reports (Idempotency-Key: uuid-1)
2. Server ◄── 202 Accepted
              Location: /v1/operations/op_991
              Retry-After: 3
              {"operationId": "op_991", "status": "RUNNING", "createdAt": "..."}

3. Client ──► GET /v1/operations/op_991  (while still running)
   Server ◄── 200 OK | Retry-After: 5 | {"operationId": "op_991", "status": "RUNNING", "progressPct": 65}

4. Client ──► GET /v1/operations/op_991  (once finished!)
   Server ◄── 200 OK
              {"operationId": "op_991", "status": "SUCCEEDED", "resourceUrl": "/v1/reports/rep_442"}
   (Or HTTP 303 See Other with Location: /v1/reports/rep_442 for automatic redirect on GET!)
```

**Hardening Outbound Webhooks (Push Completion Notifications):**
Polling wastes requests across thousands of clients. When offering Webhooks (`report.completed`):
1. **HMAC-SHA256 Signature (`X-Acme-Signature: t=1766580000,v1=<hmac>`):** Sign `timestamp + "." + rawBody` using a per-endpoint shared secret so receivers can verify authenticity *and* reject replay attacks older than 5 minutes!
2. **At-least-once retry with Exponential Backoff + Event ID:** Include a unique `eventId` so webhook consumers can process events idempotently, and auto-disable dead endpoints after e.g. 72 hours of `5xx`/timeouts.

**Watch out.** Explaining *why* collection endpoints must return `{"data": [...]}` instead of a top-level `[...]` JSON array (extensibility without breaking wire type + preventing legacy JSON hijacking) is a classic API design interview winner.

**See also:** [RE1.2](#re1-2) · [RE1.3](#re1-3) · [RE2.1](#re2-1)

**Read more:** [AIP-151 Long-running operations & AIP-158 Pagination](https://google.aip.dev/151)

---

<a id="re3"></a>

## RE3 · OpenAPI and Swagger (★★★ Must have)

<a id="re3-1"></a>

#### RE3.1 · ★★★ · Clarify OpenAPI vs Swagger, and what changed across OpenAPI 2.0 (Swagger 2.0) $\rightarrow$ 3.0 $\rightarrow$ 3.1 (JSON Schema 2020-12 alignment, `null` types, `webhooks`)!

> **SHORT ANSWER**
>
> **OpenAPI is the vendor-neutral Linux Foundation specification (`openapi.yaml`) describing HTTP APIs; Swagger is SmartBear's suite of tools (`Swagger UI`, `Swagger Editor`, `Swagger Codegen`) built around that spec (Swagger 2.0 was donated and renamed OpenAPI 3.0 in 2017).** OpenAPI 3.0 replaced `host`/`basePath` with multi-environment `servers`, unified `components/schemas`, and added `oneOf`/`anyOf`/`links`/`callbacks`. **OpenAPI 3.1** achieved **100% compatibility with JSON Schema Draft 2020-12**—replacing `nullable: true` with standard JSON Schema type arrays (`type: [string, "null"]`), supporting `examples` arrays, arbitrary `$ref` siblings, and top-level `webhooks`!

**DETAILED ANSWER**

Many candidates confuse `Swagger 2`, `OpenAPI 3.0`, and `OpenAPI 3.1` syntax—especially around `nullable` fields and `$ref` behavior.

| Feature | Swagger 2.0 (`swagger: "2.0"`) | OpenAPI 3.0.x (`openapi: 3.0.3`) | OpenAPI 3.1.x (`openapi: 3.1.0`) |
|---|---|---|---|
| **JSON Schema Dialect** | Custom subset of Draft 4 | Custom "subset/superset" divergence (broke standard JSON Schema validators!) | **100% valid JSON Schema 2020-12!** |
| **Nullable Properties** | Not supported natively (`x-nullable`) | `type: string` + **`nullable: true`** | **`type: [string, "null"]`** *(or `oneOf` with `{type: "null"}`; `nullable` keyword removed!)* |
| **Siblings next to `$ref`** | Ignored! (`description` next to `$ref` silently dropped!) | Ignored! Required awkward `allOf: [$ref: ...]` workaround. | **Allowed natively!** (`$ref` + `description` / `examples` works cleanly!) |
| **Exclusive Min/Max** | Boolean modifier (`exclusiveMinimum: true`) | Boolean modifier (`minimum: 0`, `exclusiveMinimum: true`) | **Numeric value** (`exclusiveMinimum: 0`)! |
| **File Uploads / Binary** | `type: file` in formData | `type: string`, `format: binary` inside `requestBody.content` | Raw `contentMediaType` / `application/octet-stream` (no base schema hack needed). |
| **Top-Level Webhooks** | None | Only `callbacks` attached to an inbound path | **Top-level `webhooks:`** section alongside `paths:`! |

**Why OpenAPI 3.1's JSON Schema Alignment Matters in Practice**
In OpenAPI 3.0, teams had to maintain two subtly incompatible schema worlds: JSON Schema validators (Ajv / networknt `json-schema-validator`) choked on `nullable: true`, while OpenAPI 3.0 linters rejected `type: [string, "null"]`! In OpenAPI 3.1, the **exact same schema definition** inside `components/schemas` can be loaded directly by standard JSON Schema runtime validators, Kafka Schema Registry JSON schemas, and OpenAPI documentation generators without translation hacks!

**Watch out.** If you run **Spring Boot 3.x with `springdoc-openapi`**, remember that **SpringFox (`io.springfox`) is long dead/unmaintained** (incompatible with Jakarta EE 9+ / Spring Boot 3)! Always name **`springdoc-openapi-starter-webmvc-ui`** (which supports both OpenAPI 3.0 and OpenAPI 3.1 via `springdoc.api-docs.version=OPENAPI_3_1`) when discussing Spring Boot OpenAPI tooling.

**See also:** [RE3.2](#re3-2) · [RE3.3](#re3-3) · [RE4.1](#re4-1)

**Read more:** [Migrating from OpenAPI 3.0 to 3.1.0 (OpenAPI Initiative)](https://www.openapis.org/blog/2021/02/16/migrating-from-openapi-3-0-to-3-1-0)

---

<a id="re3-2"></a>

#### RE3.2 · ★★★ · Write a production-grade OpenAPI 3.1 component schema using `$ref`, Polymorphism (`oneOf` + `discriminator`), `readOnly`/`writeOnly`, and RFC 9457 error responses.

> **SHORT ANSWER**
>
> **Structure specs modularly under `components` (`schemas`, `parameters`, `responses`, `headers`, `securitySchemes`) so endpoints stay DRY via `$ref`.** Model polymorphic payloads (e.g., `CardPayment` vs `UpiPayment`) with **`oneOf` + an explicit `discriminator`** (so code generators emit clean Java `sealed interface`s / TypeScript discriminated unions instead of untyped `Object` maps!), use `allOf` for schema composition, and separate request/response DTOs explicitly rather than relying solely on `readOnly`/`writeOnly` when nullability requirements diverge.

**DETAILED ANSWER**

Here is a compact, interview-ready OpenAPI 3.1 YAML specification demonstrating polymorphic `oneOf` + `discriminator`, reusable `Idempotency-Key` parameters, and RFC 9457 `ProblemDetail`:

```yaml
openapi: 3.1.0
info:
  title: Payments API
  version: 1.2.0
servers:
  - url: https://api.acme.com/v1

paths:
  /payments:
    post:
      operationId: createPayment
      summary: Initiate an idempotent payment
      security:
        - bearerAuth: []
      parameters:
        - $ref: '#/components/parameters/IdempotencyKey'
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/PaymentRequest'
      responses:
        '201':
          description: Payment created
          headers:
            Location:
              schema: { type: string, format: uri }
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PaymentResponse'
        '422':
          $ref: '#/components/responses/ValidationProblem'

components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
      bearerFormat: JWT

  parameters:
    IdempotencyKey:
      name: Idempotency-Key
      in: header
      required: true
      schema:
        type: string
        format: uuid

  responses:
    ValidationProblem:
      description: RFC 9457 Problem Details validation error
      content:
        application/problem+json:
          schema:
            $ref: '#/components/schemas/ProblemDetail'

  schemas:
    # Polymorphic Discriminated Union (Generates Java sealed interface / TypeScript union!)
    PaymentInstrument:
      oneOf:
        - $ref: '#/components/schemas/CardInstrument'
        - $ref: '#/components/schemas/UpiInstrument'
      discriminator:
        propertyName: method
        mapping:
          CARD: '#/components/schemas/CardInstrument'
          UPI:  '#/components/schemas/UpiInstrument'

    CardInstrument:
      type: object
      required: [method, token]
      additionalProperties: false
      properties:
        method: { type: string, const: CARD }
        token:  { type: string, minLength: 10, maxLength: 128 }

    UpiInstrument:
      type: object
      required: [method, vpa]
      additionalProperties: false
      properties:
        method: { type: string, const: UPI }
        vpa:    { type: string, pattern: '^[a-zA-Z0-9._-]+@[a-zA-Z0-9]+$' }

    PaymentRequest:
      type: object
      required: [amountMinor, currency, instrument]
      properties:
        amountMinor: { type: integer, format: int64, minimum: 100 }
        currency:    { type: string, pattern: '^[A-Z]{3}$', examples: [INR] }
        note:        { type: [string, "null"], maxLength: 280 } # OpenAPI 3.1 nullable!
        instrument:  { $ref: '#/components/schemas/PaymentInstrument' }

    PaymentResponse:
      type: object
      required: [id, status, amountMinor, currency, createdAt]
      properties:
        id:          { type: string, examples: [pay_01JFX92K] }
        status:      { type: string, enum: [PENDING, CAPTURED, FAILED] }
        amountMinor: { type: integer, format: int64 }
        currency:    { type: string }
        createdAt:   { type: string, format: date-time }

    ProblemDetail:
      type: object
      required: [type, title, status]
      properties:
        type:     { type: string, format: uri }
        title:    { type: string }
        status:   { type: integer, format: int32 }
        detail:   { type: string }
        instance: { type: string, format: uri-reference }
        traceId:  { type: string }
```

**`oneOf` vs `anyOf` vs `allOf` Quick Distinction**
- **`oneOf`:** Payload must validate against **exactly 1** sub-schema (XOR). Always pair with `discriminator` so validators and SDK generators know in $O(1)$ which branch to deserialize without trial-and-error parsing!
- **`anyOf`:** Payload must validate against **1 or more** sub-schemas (OR).
- **`allOf`:** Payload must satisfy **all** sub-schemas simultaneously (AND / composition). *Warning:* Never mix `additionalProperties: false` onto individual `allOf` sub-schemas—in JSON Schema, `additionalProperties: false` inside Subschema A rejects properties declared only in Subschema B! (JSON Schema 2020-12 / OpenAPI 3.1 solves this with `unevaluatedProperties: false` on the composed schema!).

**Watch out.** Always define an explicit, descriptive **`operationId`** (e.g., `createPayment`, `listCustomerInvoices`) on every path operation! Code generators (`openapi-generator`, `Kiota`, TypeScript `openapi-typescript`) use `operationId` directly as the generated method name—omitting it produces ugly fragile method names like `apiV1CustomersCustomerIdInvoicesGet()`!

**See also:** [RE2.2](#re2-2) · [RE3.1](#re3-1) · [RE4.1](#re4-1)

**Read more:** [OpenAPI Specification v3.1.1](https://spec.openapis.org/oas/v3.1.1.html)

---

<a id="re3-3"></a>

#### RE3.3 · ★★★ · How do you model Security Schemes in OpenAPI (`bearerAuth`, `oauth2` scopes, `apiKey`, `mutualTLS`), and why MUST you harden Swagger UI in production?

> **SHORT ANSWER**
>
> **Declare authentication mechanisms under `components.securitySchemes` (`http` Bearer JWT, `oauth2` flows with scopes, `apiKey`, `openIdConnect`, or `mutualTLS`), apply a default global `security:` block at the root of the document, and override individual public endpoints (like `/health` or `/auth/token`) with `security: []` (an empty array!).** In production internal microservices, **disable Swagger UI and `/v3/api-docs` by default** (`springdoc.swagger-ui.enabled=false`) or guard them behind internal authentication/VPN, because public `/v3/api-docs` hands attackers a complete blueprint of every hidden admin endpoint and parameter schema—and unpatched Swagger UI instances with remote `?configUrl=` loading enabled suffer Stored/Reflected XSS!

**DETAILED ANSWER**

Pay special attention to the subtle syntax difference between **root-level `security`**, **`security: []`**, and **AND vs OR** combinations in OpenAPI:

```yaml
components:
  securitySchemes:
    oauth2Auth:
      type: oauth2
      flows:
        authorizationCode:
          authorizationUrl: https://auth.acme.com/oauth2/authorize
          tokenUrl: https://auth.acme.com/oauth2/token
          scopes:
            orders:read: Read customer orders
            orders:write: Create and cancel orders
    apiKeyHeader:
      type: apiKey
      in: header
      name: X-API-Key
    partnerSignature:
      type: apiKey
      in: header
      name: X-Signature

# Global default: requires OAuth2 token with 'orders:read' OR an API key!
# (Multiple list items = Logical OR; multiple keys inside ONE list item = Logical AND!)
security:
  - oauth2Auth: [orders:read]       # Option 1: OAuth2 alone
  - apiKeyHeader: []                # Option 2: API Key AND Signature together!
    partnerSignature: []

paths:
  /public/ping:
    get:
      operationId: ping
      security: []                  # Empty array explicitly removes global auth requirement!
      responses:
        '200': { description: OK }
```

**Notice the AND vs OR YAML rule (frequent quiz question!):**
- Separate `-` list elements under `security:` mean **Logical OR** (accept *either* OAuth2 *or* API Key).
- Two keys inside the **same** `-` map item mean **Logical AND** (caller must send *both* `X-API-Key` *and* `X-Signature` together).

**Production Security Checklist for `springdoc-openapi` & Swagger UI**
1. **Disable in Production unless strictly an external Developer Portal:**
   ```yaml
   # application-prod.yml
   springdoc:
     api-docs:
       enabled: false
     swagger-ui:
       enabled: false
   ```
   Publish static, build-time generated OpenAPI docs to your internal developer portal (Backstage / Redocly / Mintlify) from CI rather than serving runtime reflection endpoints on live customer-facing pods!
2. **If Swagger UI IS intentionally exposed:**
   - Disable external spec URL injection (`springdoc.swagger-ui.disable-swagger-default-url=true` and block `?url=` / `?configUrl=` query params—historically CVE-2020-5407 / DOM XSS vector where attackers tricked victims into clicking `.../swagger-ui/index.html?configUrl=https://evil.com/xss.json`!).
   - Never hardcode production client secrets in `springdoc.swagger-ui.oauth.*`—use **Authorization Code Flow + PKCE** (`use-pkce-with-authorization-code-grant: true`)!
   - Filter out internal/admin controllers using **OpenAPI Groups (`GroupedOpenApi`)** so public `/v3/api-docs/public` never reveals `/internal/admin/**` routes!

**Watch out.** Remember: OpenAPI `security:` blocks are **documentation and API Gateway metadata**—declaring `security:` in `openapi.yaml` or `@SecurityRequirement` in Java **does NOT enforce runtime security inside Spring Boot on its own**! You must still enforce authentication and scopes in `SecurityFilterChain` / `@PreAuthorize` (or validate at your API Gateway).

**See also:** [RE3.1](#re3-1) · [RE3.4](#re3-4) · [RE4.2](#re4-2)

**Read more:** [Security Requirement Object (OpenAPI 3.1 Specification)](https://spec.openapis.org/oas/v3.1.1.html#security-requirement-object)

---

<a id="re3-4"></a>

#### RE3.4 · ★★ · How does `springdoc-openapi` generate OpenAPI specs in Spring Boot 3, and how do you eliminate `@Operation` / `@ApiResponses` annotation clutter from Controllers?

> **SHORT ANSWER**
>
> **`springdoc-openapi` inspects Spring MVC/WebFlux controller mappings (`@GetMapping`, `@PathVariable`, `ResponseEntity<T>`), Jackson annotations, and Jakarta Bean Validation constraints (`@NotNull`, `@Size`, `@Pattern`) at runtime (or build time via `springdoc-openapi-maven-plugin`) to synthesize `/v3/api-docs` automatically—including mapping `@RestControllerAdvice` `@ExceptionHandler` return types to global error responses!** Eliminate controller annotation noise by relying on Bean Validation + Javadoc extraction (`therapi-runtime-javadoc`), extracting complex Swagger annotations onto a dedicated **Java Controller Interface**, or adopting **Contract-First generation** (`openapi-generator-maven-plugin`) so your controller simply implements a clean generated interface!

**DETAILED ANSWER**

Nothing ruins controller readability faster than 45 lines of `@Operation`, `@ApiResponses`, `@Content`, and `@ExampleObject` annotations burying a 4-line `@PostMapping` method!

**Three Ways to Keep Spring Controllers Clean**

1. **Let Jakarta Bean Validation & `@RestControllerAdvice` Do 80% of the Work Automatically:**
   `springdoc-openapi` automatically translates `@NotBlank`, `@Min(100)`, `@Size(max = 50)`, `@Pattern`, and Java `record` non-null types directly into OpenAPI `required`, `minimum`, `maxLength`, and `pattern` schema constraints! Similarly, putting `@ResponseStatus(HttpStatus.UNPROCESSABLE_ENTITY)` on an `@ExceptionHandler` returning `ProblemDetail` inside `@RestControllerAdvice` auto-registers `422` across controllers without copy-pasting `@ApiResponse(responseCode = "422", ...)` on 60 methods!
2. **Interface Separation Pattern (When Code-First):**
   Put all `@Tag`, `@Operation`, and `@ApiResponse` annotations on an `OrdersApi` Java interface; `@RestController class OrdersController implements OrdersApi` contains **zero** Swagger annotations—pure Spring & domain delegation!
3. **Contract-First Interface Generation (`interfaceOnly = true` — Best for multi-team APIs!):**
   Write `openapi.yaml` first; `openapi-generator-maven-plugin` generates `OrdersApi.java` + immutable `record` DTOs with `@Valid` annotations at `mvn generate-sources` time! Your `@RestController` simply implements `OrdersApi`—guaranteeing **zero drift** between `openapi.yaml` and your Java implementation at compile time!

```java
// Clean Java Record DTO: springdoc auto-infers required fields, min/max, regex, and description without bloat!
public record CreateTransferRequest(
    @NotBlank @Pattern(regexp = "^ACC-[0-9]{8}$")
    @Schema(description = "Destination account identifier", example = "ACC-10293847")
    String destinationAccount,

    @NotNull @Positive @Digits(integer = 12, fraction = 2)
    @Schema(description = "Transfer amount in major currency units", example = "1250.50")
    java.math.BigDecimal amount
) {}
```

**Watch out.** Watch out for two `springdoc` gotchas in Spring Boot:
1. Returning raw `ResponseEntity<?>` or `ResponseEntity<Object>` erases generic type info, producing an useless empty `{}` response schema in OpenAPI! Always return concrete typed `ResponseEntity<TransferResponse>` (and let `@RestControllerAdvice` handle `ProblemDetail` error types separately!).
2. Leaving `Pageable` naked in controller signatures exposes Spring internal fields unless `springdoc` pageable support (`@ParameterObject Pageable pageable`) is used properly!

**See also:** [RE3.1](#re3-1) · [RE3.2](#re3-2) · [RE4.1](#re4-1)

**Read more:** [springdoc-openapi v2 Documentation for Spring Boot 3](https://springdoc.org/)

---

<a id="re4"></a>

## RE4 · Contract-first and tooling (★★ Should have)

<a id="re4-1"></a>

#### RE4.1 · ★★ · Compare Contract-First (Design-First) vs Code-First API development—when does each win, and how do you prevent specification drift?

> **SHORT ANSWER**
>
> **In *Contract-First*, engineers design and review `openapi.yaml` *before* writing business logic, enabling parallel frontend/mobile mocking, automated style governance, and compile-time server/client stub generation.** In ***Code-First***, developers write Spring controllers/DTOs and generate `openapi.yaml` from code annotations (`springdoc`), reducing ceremony for fast-moving internal BFFs at the risk of accidental breaking wire changes whenever someone renames a Java field or enum! Prevent spec drift in Contract-First by generating server interfaces at build time (`interfaceOnly=true`), and in Code-First by exporting `/v3/api-docs` during CI builds and failing PRs via `oasdiff`!

**DETAILED ANSWER**

Interviewers want to hear balanced trade-offs based on team topology, not dogma:

| Dimension | Contract-First (Design-First `openapi.yaml`) | Code-First (`springdoc-openapi` from Java) |
|---|---|---|
| **Parallel Team Velocity** | **High!** Mobile, Web, Partner, and QA teams mock and code against Prism/WireMock on Day 1 before backend DB tables even exist. | **Low.** Consumers wait until backend PRs deploy to dev environment to see the final JSON contract. |
| **Refactoring Risk** | **Safe!** Renaming an internal Java service class cannot accidentally rename a public JSON field because DTOs/interfaces come from `openapi.yaml`. | **Dangerous!** An IDE `Shift+F6` rename on a DTO record component silently changes the public JSON wire property unless gated by `oasdiff` in CI! |
| **Developer Friction** | Higher initial YAML learning curve; tuning generator templates (`openapi-generator`). *(Mitigated by concise IDLs like **TypeSpec** compiling to OpenAPI 3.1!)* | Lowest initial friction for single-team internal APIs or rapid prototypes. |
| **Best Fit** | Public/Partner APIs, cross-team microservice contracts, polyglot orgs (Java + Go + TypeScript + Swift). | Internal BFF (Backend-for-Frontend) owned by the exact same full-stack squad, internal admin tools. |

**Spring Boot 3 `openapi-generator-maven-plugin` Configuration (Clean Interface Pattern)**
The secret to loving `openapi-generator` in Spring is **never letting it generate `@RestController` implementation classes or a full `pom.xml` project**! Configure:
- `<generatorName>spring</generatorName>`
- `<configOptions>`:
  - `<interfaceOnly>true</interfaceOnly>` (Generates only clean `PaymentsApi` interface + DTOs in `target/generated-sources/openapi`!)
  - `<useSpringBoot3>true</useSpringBoot3>` (Uses `jakarta.*` packages and RFC 9457 support)
  - `<useBeanValidation>true</useBeanValidation>`
  - `<openApiNullable>false</openApiNullable>` (Avoids viral `JsonNullable<T>` wrappers unless doing explicit `null`-vs-omitted RFC 7396 `PATCH` differentiation!)

**Watch out.** Mentioning **`JsonNullable<T>`** for distinguishing `"field": null` (explicitly clear column to `NULL`) vs *field omitted* (leave column untouched) in `PATCH` endpoints—while turning `JsonNullable` *off* everywhere else so normal DTOs stay clean—shows battle-tested OpenAPI code-generation experience!

**See also:** [RE1.2](#re1-2) · [RE3.4](#re3-4) · [RE4.2](#re4-2)

**Read more:** [OpenAPI Generator — Spring Generator Options](https://openapi-generator.tech/docs/generators/spring/)

---

<a id="re4-2"></a>

#### RE4.2 · ★★ · Build a bulletproof OpenAPI CI/CD Governance Pipeline: Linting (`Spectral` / `Vacuum`), Breaking-Change Detection (`oasdiff`), and Mocking (`Prism` / `WireMock`).

> **SHORT ANSWER**
>
> **Treat `openapi.yaml` like production source code with three automated CI gates on every Pull Request: (1) *Style & Security Linting* via `Spectral` or `Vacuum` (enforcing naming conventions, pagination caps, `ProblemDetail` errors, and OWASP array/string bounds), (2) *Breaking-Change Diffing* via `oasdiff breaking main.yaml pr.yaml` (blocking accidental field removals, new required inputs, or narrowed enums), and (3) *Contract Verification / Mocking* via `Prism`, `WireMock`, or `Schemathesis` property-based fuzz testing!**

**DETAILED ANSWER**

Manual PR reviews consistently miss subtle OpenAPI regressions (like changing an optional query parameter to `required: true` or forgetting `maxLength` on a string input). Automating API governance in GitHub Actions / GitLab CI takes 15 seconds per PR:

```text
PR Opened ──► [1. Spectral / Vacuum Lint] ──► [2. oasdiff Breaking Check vs main] ──► [3. Schemathesis / Contract Tests] ──► Publish Docs & SDKs
```

**1. Automated Style & OWASP API Linting (`Spectral` / `Vacuum`)**
Write a shared organizational `.spectral.yaml` ruleset (note: `Vacuum` is a Go drop-in Spectral-compatible linter that runs 10–50x faster on huge specs!):
- Enforce kebab-case plural paths, mandatory `operationId`, mandatory `401`/`403`/`422` `application/problem+json` responses.
- **OWASP Security ruleset (`@stoplight/spectral-owasp-ruleset`):** Automatically fails CI if any input `array` lacks `maxItems`, any `string` lacks `maxLength`, any numeric ID lacks `format`/`minimum`/`maximum`, or global `security` is missing!

**2. Semantic Breaking-Change Detection (`oasdiff`)**
Unlike `git diff` (which only sees text lines), **`oasdiff breaking origin/main:openapi.yaml HEAD:openapi.yaml`** understands **HTTP variance** (contravariant inputs, covariant outputs!):
- Adding a property to a **Response** schema $\rightarrow$ `oasdiff` passes (Non-breaking!).
- Adding a **required** property to a **Request** schema $\rightarrow$ `oasdiff` **FAILS CI** (`request-property-became-required`)!
- Making a non-nullable **Response** property `nullable` $\rightarrow$ `oasdiff` **FAILS CI** (`response-property-became-nullable`, which crashes Kotlin/Swift non-null fields)!

**3. Contract Mocking (`Prism` / `WireMock`) & Fuzzing (`Schemathesis`)**
- **Stoplight `Prism` (`prism mock openapi.yaml`):** Spins up a live validating mock HTTP server directly from `openapi.yaml`—not only returning valid dynamic example responses to frontend devs, but also acting as a **validation proxy (`prism proxy`)** in QA that flags whenever your real Spring Boot server returns a response violating its own `openapi.yaml`!
- **`Schemathesis`:** Property-based testing tool (powered by Python Hypothesis) that reads `openapi.yaml` and automatically bombards your staging/Testcontainers Spring app with boundary edge cases (Unicode, empty arrays, boundary integers, missing headers), catching `500 Internal Server Error` bugs in minutes!

**Watch out.** Explaining **input contravariance vs output covariance** in API evolution (*"Inputs can only become MORE permissive without breaking clients; outputs can only become MORE specific/additive without breaking clients"*)—and naming **`oasdiff`** as the CI gate enforcing it—is Staff-Engineer-tier communication.

**See also:** [RE2.3](#re2-3) · [RE4.1](#re4-1) · [RE4.3](#re4-3)

**Read more:** [oasdiff — OpenAPI Breaking Changes Detector](https://github.com/oasdiff/oasdiff)

---

<a id="re4-3"></a>

#### RE4.3 · ★★ · How does Consumer-Driven Contract Testing (Pact / Spring Cloud Contract) complement OpenAPI schema validation?

> **SHORT ANSWER**
>
> **OpenAPI validates *provider-declared structural capability* ("my `/orders/{id}` endpoint returns an object conforming to this JSON Schema"), whereas Consumer-Driven Contracts (CDC via Pact or Spring Cloud Contract) verify *actual consumer expectations and behavioral interactions* ("`BillingService` specifically sends `GET /orders/42` with these headers and relies on `status` and `totalMinor` behaving this exact way when an order is unpaid")!** OpenAPI alone cannot tell a provider *which* consumers actually use which fields, nor catch semantic behavioral mismatches when both sides mock `openapi.yaml` differently.

**DETAILED ANSWER**

A classic microservices failure happens when **both** Producer and Consumer pass 100% of their OpenAPI unit tests—and production still breaks on deploy!

**How Both Pass OpenAPI While Breaking Production**
Suppose `InventoryService`'s `openapi.yaml` defines `warehouseCode: { type: string }` on `GET /stock/{sku}`.
- Consumer `FulfillmentService` writes a WireMock stub assuming `warehouseCode` returns `"BLR-01"` (and parses the `"-01"` suffix).
- Producer `InventoryService` updates its database migration to return `"BANGALORE_NORTH"`—which is **100% valid `type: string` in `openapi.yaml`**, so `oasdiff` and OpenAPI schema validators stay completely green!
- Production crashes on `FulfillmentService` right after deploy!

**How Consumer-Driven Contracts (Pact / PactFlow Bi-Directional Contracts) Close the Gap**
1. **Consumer Side (`FulfillmentService` CI):** Runs fast JUnit tests against a local Pact mock provider, recording the exact request + minimal subset of response fields/regex matchers it *actually depends on* into a `pact.json` contract file, and publishes it to the **Pact Broker**.
2. **Provider Side (`InventoryService` CI):** Downloads all active consumers' pacts from the Pact Broker and replays every request against the real `InventoryController` (with mocked `@MockitoBean` service state via `@State("sku ABC is in stock")`).
3. **`can-i-deploy` Gate:** Before deploying `InventoryService` v1.4 to production, CI queries Pact Broker (`pact-broker can-i-deploy`) to verify v1.4 passed verification against every version of every consumer currently running in production!
   - Bonus benefit: If **zero consumers** in the Pact Broker assert on the deprecated `legacyTaxCode` field, the provider team knows with **100% mathematical certainty** they can safely remove `legacyTaxCode`!
4. **Bi-Directional Contract Testing (PactFlow + OpenAPI):** Modern pragmatic alternative when teams can't adopt full provider-state tests everywhere: Providers publish `openapi.yaml` + Prism/Schemathesis verification proof, Consumers publish consumer pacts, and PactFlow cross-verifies that every consumer pact is a valid subset of the provider's verified OpenAPI spec!

**Watch out.** Use CDC (**Pact**) for **internal microservice-to-microservice boundaries** where you know all your consumers inside the organization. You *cannot* ask 10,000 external public API customers to upload Pact files to your broker—for public/external APIs, rely on **OpenAPI + `oasdiff` + API Versioning + Sunset telemetry** ([RE2.3](#re2-3))!

**See also:** [RE2.3](#re2-3) · [RE4.1](#re4-1) · [RE4.2](#re4-2)

**Read more:** [Contract Testing vs Schema Testing (Pact Documentation)](https://docs.pact.io/getting_started/what_is_pact)

---

<a id="re5"></a>

## RE5 · API styles compared (★★ Should have)

<a id="re5-1"></a>

#### RE5.1 · ★★ · Compare REST (OpenAPI), GraphQL, and gRPC (Protobuf)—when should an architect choose each, and what hidden traps come with GraphQL and gRPC?

> **SHORT ANSWER**
>
> **Choose REST + OpenAPI for public/partner APIs, standard CRUD/resource domains, and HTTP-cacheable workloads; choose gRPC (HTTP/2 + Protobuf binary serialization) for high-throughput, low-latency internal service-to-service RPC and bi-directional streaming; and choose GraphQL as a Backend-for-Frontend (BFF) aggregation layer when diverse mobile/web UIs traverse deep relational graphs and suffer severe over-/under-fetching.** Beware GraphQL's **N+1 resolver problem** (requires `DataLoader` batching), **broken HTTP CDN caching** (`POST /graphql`), and **malicious deep-query DoS** (requires query depth/complexity limits), and gRPC's lack of direct native browser `fetch()` support without a `gRPC-Web` / Envoy proxy!

**DETAILED ANSWER**

Compare all three across the exact engineering dimensions interviewers evaluate in System Design rounds:

| Dimension | REST + OpenAPI 3.1 (JSON) | GraphQL | gRPC (Protocol Buffers over HTTP/2) |
|---|---|---|---|
| **Payload & Wire Efficiency** | Text JSON (human-readable; larger, fast enough with gzip/zstd for external I/O). | Text JSON (transfers *only* client-requested fields). | **Compact binary Protobuf** (3–10x smaller, 5–10x faster CPU serialization/deserialization!). |
| **Schema & Evolution** | `openapi.yaml` (JSON Schema). Field-name stability required. | Strongly typed SDL (`schema.graphql`). Field-level `@deprecated` telemetry! | `.proto` IDL. **Field tag numbers (`= 1, 2`)** wire-encoded—renaming a field is 100% free; never reuse deleted field numbers (`reserved 4;`)! |
| **HTTP Caching** | **First-class** (`GET`, `Cache-Control`, `ETag`, CDNs work out of the box!). | **Hard** (Queries use `POST /graphql`; requires Persisted Queries over `GET` or client normalized caches like Apollo). | None at HTTP layer (RPC semantics). |
| **Streaming** | Unidirectional SSE (`text/event-stream`) or WebSockets upgrade. | Subscriptions (over WebSockets / SSE). | **Native 4 modes:** Unary, Server-streaming, Client-streaming, and **Full-Duplex Bi-directional streaming**! |
| **Browser Support** | Universal (`fetch`). | Universal (`fetch`). | Requires **gRPC-Web / ConnectRPC** proxy translation for browser JS. |

**Critical Production Defenses If You Pick GraphQL**
1. **The N+1 Resolver Trap $\rightarrow$ `DataLoader` (`@BatchMapping` in Spring for GraphQL):** If a query fetches 50 `Post`s and each `Post.author` resolver runs `userRepo.findById(authorId)`, one HTTP request fires 51 DB queries! Always batch and deduplicate keys per tick using `DataLoader` (`SELECT * FROM users WHERE id IN (...)`).
2. **Nested Query Depth & Complexity Bomb:** Because types can cycle (`User -> friends -> posts -> comments -> author -> friends...`), a malicious 12-level query can amplify into millions of resolver calls! Enforce **Max Query Depth (e.g., `<= 7`)**, **Query Cost/Complexity budgets**, disable GraphQL Introspection in public production if untrusted, or allow *only* **Trusted / Persisted Queries**!

**Watch out.** A winning architectural pattern at Netflix, Uber, and fintechs is combining all three where each shines: **gRPC** internally between high-QPS backend microservices $\rightarrow$ **GraphQL BFF** powering the complex consumer mobile/web app $\rightarrow$ **REST + OpenAPI 3.1** exposed at the public B2B partner API gateway!

**See also:** [RE1.1](#re1-1) · [RE1.4](#re1-4) · [RE5.2](#re5-2)

**Read more:** [Spring for GraphQL Batching & Security](https://docs.spring.io/spring-graphql/reference/)

---

<a id="re5-2"></a>

#### RE5.2 · ★★ · Compare Real-Time & Async HTTP patterns: Short/Long Polling, Server-Sent Events (SSE), WebSockets, Webhooks, and AsyncAPI.

> **SHORT ANSWER**
>
> **For server-to-client push streams (live LLM token streaming, stock tickers, build logs, order status updates), prefer *Server-Sent Events (`text/event-stream`)* over WebSockets whenever communication is primarily unidirectional: SSE runs over standard HTTP/2–HTTP/3, passes cleanly through corporate proxies/firewalls/load balancers, inherits standard HTTP auth/headers, and has built-in browser auto-reconnection via `Last-Event-ID`!** Reserve **WebSockets** for low-latency **bi-directional** traffic (multiplayer games, collaborative cursor editing, chat), use **Webhooks** for server-to-server async notifications, and document event-driven/streaming contracts with **AsyncAPI** (the OpenAPI sibling for Kafka, WebSockets, and MQTT)!

**DETAILED ANSWER**

Many engineers reflexively jump to WebSockets whenever a product manager says "real-time updates," taking on massive operational complexity they didn't need:

| Pattern | Direction | Protocol & Infra Complexity | Sweet Spot |
|---|---|---|---|
| **Short Polling (+ `ETag`)** | Client pulls every $T\text{ s}$ | Trivial stateless HTTP; scales effortlessly behind CDNs. | `202 Accepted` job polling, dashboards updating every 15–60s. |
| **Server-Sent Events (SSE)** | **Server $\rightarrow$ Client push** *(Client sends occasional actions via normal REST `POST`!)* | Standard HTTP (`Content-Type: text/event-stream`). Multiplexes over a single HTTP/2 TCP connection! Built-in `id:` + `Last-Event-ID` resume! | **ChatGPT/LLM token streaming**, live sports scores, CI log tails, toast notifications. |
| **WebSockets (`wss://`)** | **Full-Duplex Bi-directional** | HTTP/1.1 `101 Switching Protocols` stateful TCP upgrade (or RFC 8441 over H2). Needs sticky/Redis PubSub fan-out across pods, custom heartbeats (`ping`/`pong`), custom message-level auth refresh, and explicit backpressure! | Collaborative docs (Figma/Google Docs), high-frequency trading order entry, gaming. |
| **Webhooks** | **Server $\rightarrow$ Server push** | Standard outbound `POST` with HMAC signature + exponential retry queue. | Payment gateway callbacks (Stripe/Razorpay), GitHub CI triggers, B2B partner integrations. |

**Why SSE Beat WebSockets for GenAI / LLM Streaming APIs (OpenAI, Anthropic, Gemini REST)**
When a client sends `POST /v1/chat/completions` (`"stream": true`), the request is a single rich JSON payload authenticated with standard `Authorization: Bearer ...` headers, and the response is a unidirectional stream of token chunks (`data: {"delta": "..."}\n\n`). Using SSE over standard HTTP means zero WebSocket handshake latency, standard API Gateway rate-limiting/auth filters work unchanged, and HTTP/2 multiplexes multiple streams over 1 TLS connection (fixing HTTP/1.1's old 6-connection-per-domain browser limit on SSE!).

**Scaling Stateful Streams (SSE / WebSockets) Across 20 Pods:**
Because Pod 4 holds User Alice's open SSE/WebSocket TCP socket while Pod 11 might process the REST event meant for Alice, pods **cannot** push only in local JVM memory—fan out events across pods via **Redis Pub/Sub**, **Kafka**, or a dedicated edge push gateway!

**Watch out.** Mentioning **HTTP/2 multiplexing removing the old HTTP/1.1 6-SSE-connections-per-browser-tab-group limit**, **`Last-Event-ID` automatic replay**, and **AsyncAPI 3.0** for documenting event/streaming schemas alongside OpenAPI 3.1 demonstrates modern full-spectrum API architecture knowledge.

**See also:** [RE2.4](#re2-4) · [RE5.1](#re5-1) · [RE6.1](#re6-1)

**Read more:** [AsyncAPI Initiative Specification](https://www.asyncapi.com/)

---

<a id="re6"></a>

## RE6 · HTTP and TLS deep dive (★ Good to have)

<a id="re6-1"></a>

#### RE6.1 · ★ · Trace the evolution of HTTP/1.1 $\rightarrow$ HTTP/2 $\rightarrow$ HTTP/3 (QUIC), Head-of-Line Blocking, and Connection Pooling implications!

> **SHORT ANSWER**
>
> **HTTP/1.1 is text-based and processes requests serially per TCP connection (forcing clients to maintain pools of 6–200 parallel TCP connections to avoid *application-layer Head-of-Line (HoL) blocking*).** **HTTP/2** introduces binary framing, HPACK header compression, and **stream multiplexing** over a single TCP connection—eliminating HTTP-layer HoL blocking, *but introducing **TCP-layer HoL blocking*** (1 lost TCP packet stalls *all* 100 multiplexed streams on that socket until kernel retransmission!). **HTTP/3** replaces TCP with **QUIC over UDP**, giving every stream independent packet loss recovery (zero cross-stream HoL blocking!), built-in 1-RTT / 0-RTT TLS 1.3 handshake, and seamless Wi-Fi $\leftrightarrow$ 5G IP connection migration via Connection IDs!

**DETAILED ANSWER**

Understanding how HTTP transport versions work prevents real microservice load-balancing bugs in Kubernetes:

```text
HTTP/1.1 (TCP):  [Conn 1: Req A ───────►]  (1 slow request blocks Conn 1; requires huge connection pools)
                 [Conn 2: Req B ──►]

HTTP/2 (TCP):    [Single TCP Conn: Stream 1 (frame) | Stream 2 (frame) | Stream 1 (frame)]
                 *Trap: 1 dropped TCP packet freezes BOTH Stream 1 and Stream 2 in OS TCP receive buffer!*

HTTP/3 (QUIC/UDP): [Single QUIC Conn (TLS 1.3 built-in): Independent Stream 1 | Independent Stream 2]
                   *Dropped packet in Stream 1 ONLY pauses Stream 1; Stream 2 delivers immediately!*
```

**The Classic Kubernetes + HTTP/2 (and gRPC) Load-Balancing Trap!**
Suppose Service A talks to Service B (`10 replicas`) over HTTP/2 or gRPC inside Kubernetes using a standard Kubernetes ClusterIP `Service` (`kube-proxy` operates at **L4 TCP connection level**!):
1. Service A opens **1 single long-lived HTTP/2 TCP connection**, which `kube-proxy` routes to **Pod B-1**.
2. Because HTTP/2 multiplexes *all* subsequent requests over that single open TCP connection, **100% of Service A's traffic hammers Pod B-1 while Pods B-2 through B-10 sit at 0% CPU**—even when Horizontal Pod Autoscaler scales up new pods!
3. **Fixes:** Use an **L7 HTTP/2-aware proxy / Service Mesh** (Envoy / Istio / Linkerd), configure client-side headless DNS load balancing, or enforce `max_connection_age` on the server so clients periodically reconnect and rebalance across pods!

**HTTP/3 `0-RTT` Replay Caveat:**
QUIC + TLS 1.3 `0-RTT` lets returning mobile clients send their first HTTP request inside the *very first cryptographic packet* (`0` handshake roundtrips wasted!). **Security catch:** An eavesdropper on public Wi-Fi could capture and **replay** that `0-RTT` packet! Therefore, servers **must reject non-idempotent requests (`POST`) sent in `0-RTT` Early Data** (returning HTTP **`425 Too Early`**, RFC 8470, prompting the client to resend safely after the 1-RTT handshake completes!).

**Watch out.** Bringing up **Kubernetes L4 `ClusterIP` load-balancing skew with HTTP/2 & gRPC**—and **HTTP `425 Too Early` on TLS 1.3 / QUIC `0-RTT` replays**—instantly impresses infrastructure and Staff backend interviewers.

**See also:** [RE1.2](#re1-2) · [RE5.1](#re5-1) · [RE6.2](#re6-2)

**Read more:** [HTTP/3 — RFC 9114](https://www.rfc-editor.org/rfc/rfc9114.html)

---

<a id="re6-2"></a>

#### RE6.2 · ★ · Walk through CORS Preflight (`OPTIONS`), TLS 1.3 vs mTLS (Mutual TLS), and Zero-Trust Microservice Authentication.

> **SHORT ANSWER**
>
> **CORS (*Cross-Origin Resource Sharing*) is a *browser-enforced* Same-Origin Policy relaxation (never a substitute for server authentication—`curl` ignores CORS completely!): before sending cross-origin JSON requests or custom headers like `Authorization`, browsers send an `OPTIONS` preflight checking `Access-Control-Allow-Origin` (cache preflights via `Access-Control-Max-Age` to cut latency in half!).** Standard **TLS 1.3** authenticates only the *server* to the client in 1-RTT with mandatory Forward Secrecy (ECDHE); **mTLS (Mutual TLS)** verifies X.509 certificates in *both* directions, establishing cryptographic workload identity (`SPIFFE` ID) between internal microservices or B2B Open Banking partners!

**DETAILED ANSWER**

Both CORS misunderstandings and TLS vs mTLS architecture come up constantly in security-focused backend interviews:

**1. Three Critical CORS Rules Every Backend Engineer Must Know**
1. **Why `Access-Control-Allow-Origin: *` + `Access-Control-Allow-Credentials: true` Fails:** Browsers explicitly **block** wildcard `*` whenever `credentials: 'include'` (cookies / TLS client certs) is active—otherwise any malicious site `evil.com` could read authenticated JSON responses using the victim's cookies! Always echo an explicit allowlisted origin (`https://app.acme.com`) and include **`Vary: Origin`** so CDNs don't serve `app.acme.com`'s CORS header to `partner.acme.com`!
2. **Preflight Latency Tax (`Access-Control-Max-Age`):** If a React SPA on `https://app.acme.com` calls `https://api.acme.com/v1/orders` with `Authorization: Bearer ...`, the browser fires **2 sequential network roundtrips (`OPTIONS` preflight $\rightarrow$ `GET`)** on every uncached call, doubling API latency! Return `Access-Control-Max-Age: 7200` (or host SPA and API under the same origin path `/api/...` behind your ingress/CDN to eliminate CORS preflights completely!).
3. **Spring Security CORS Trap:** If your Spring Security filter chain rejects unauthenticated `OPTIONS` requests with `401` *before* `CorsFilter` runs, the browser sees a `401` lacking `Access-Control-Allow-Origin` and reports a cryptic CORS error! Always enable `.cors(Customizer.withDefaults())` inside `SecurityFilterChain` so `CorsFilter` handles `OPTIONS` preflights cleanly prior to JWT validation.

**2. mTLS + OAuth2 JWT Defense-in-Depth (Zero-Trust Microservices)**
- **Standard TLS 1.3:** Drops legacy RSA key exchange (no forward secrecy!) and vulnerable ciphers, completing the cryptographic handshake in **1-RTT** using ephemeral Diffie-Hellman (ECDHE)—so even if a server's private key is stolen 3 years later, past recorded traffic can *never* be decrypted (**Perfect Forward Secrecy**)!
- **mTLS (`ClientHello` $\leftarrow$ `ServerCertificate` + `CertificateRequest` $\rightarrow$ `ClientCertificate` + `CertificateVerify`):**
  - *Machine-to-Machine Identity:* Service Mesh sidecars (Istio/Linkerd) or cert-manager automatically rotate short-lived (24-hour) mTLS X.509 certificates carrying `spiffe://prod.acme/ns/payments/sa/checkout-service`.
  - *User + Workload Context Together:* In Zero-Trust architectures, **mTLS proves *which service* is calling** (`checkout-service`), while a **JWT / OAuth2 Token Exchange (RFC 8693) header proves *on behalf of which end-user*** (`user: alice`, `scope: payments:charge`)—and **RFC 8705 Certificate-Bound Access Tokens** even cryptographically bind the OAuth2 access token to the caller's mTLS certificate thumbprint (`cnf.x5t#S256`) so a stolen Bearer token is useless without the client's mTLS private key!

**Watch out.** Never say *"We configured CORS to secure our REST API from attackers."* Say: **"CORS only protects *end-users' browsers* from malicious third-party websites reading cross-origin responses; non-browser clients like `curl` or Python scripts completely ignore CORS, so server-side authentication, authorization, and rate limiting must stand completely on their own."**

**See also:** [RE1.4](#re1-4) · [RE3.3](#re3-3) · [RE6.1](#re6-1)

**Read more:** [TLS 1.3 — RFC 8446](https://www.rfc-editor.org/rfc/rfc8446.html)

---

<a id="req"></a>

## REQ · Self-check quiz (★★ Should have)

Test your readiness with 8 realistic API design and production troubleshooting scenarios. Formulate your answer out loud before reading the solution!

---

<a id="req-1"></a>

#### REQ.1 · ★★★ · Scenario: Your mobile app calls `POST /api/v1/orders` to place a ₹4,500 order. After 5 seconds on spotty 4G, the client hits a `ReadTimeoutException` and automatically retries `POST /api/v1/orders`. The customer's bank card is charged ₹9,000 for two duplicate orders! How do you fix the API contract and backend cleanly?

> **SHORT ANSWER**
>
> **`POST` is not naturally idempotent, and a client read timeout leaves the client blind to whether the server committed the first request!** Require an **`Idempotency-Key: <uuid>`** HTTP header generated once per checkout attempt on the mobile client, and persist `(user_id, idempotency_key, request_hash, response_snapshot)` with a `UNIQUE` constraint inside the **same database transaction** (or atomic Redis lock + DB ledger) on the server!

**DETAILED ANSWER**

When the retry arrives with the exact same `Idempotency-Key`:
1. If the first request is still in-flight (`status = IN_PROGRESS`), return `409 Conflict` with `Retry-After: 1`.
2. If the first request already committed (`status = COMPLETED`) and `request_hash` matches, skip charging the payment gateway and replay the cached `201 Created` response verbatim!
3. If the client accidentally sent a *different* cart payload under the same key, reject with `422 Unprocessable Content`.

**See also:** [RE1.2](#re1-2) · [RE3.2](#re3-2)

---

<a id="req-2"></a>

#### REQ.2 · ★★★ · Scenario: Two support agents open Ticket `#88` in their browsers at 10:00 AM (`priority: LOW`, `assignee: null`). Agent A sets `assignee: "A"` and saves via `PUT /api/v1/tickets/88`. Ten seconds later, Agent B sets `priority: "HIGH"` (with `assignee` still `null` in B's stale browser form!) and sends `PUT /api/v1/tickets/88`—silently wiping out Agent A's assignment! Give TWO complementary REST fixes.

> **SHORT ANSWER**
>
> **Fix 1 (Concurrency Control): Use `ETag` + `If-Match` conditional headers!** Both agents receive `ETag: "1"` on `GET`; Agent A's `PUT` with `If-Match: "1"` succeeds and bumps to `ETag: "2"`; Agent B's `PUT` with stale `If-Match: "1"` is rejected with **`412 Precondition Failed`**, alerting B to refresh! **Fix 2 (Partial Update Semantics): Use `PATCH` (`application/merge-patch+json`)** instead of full-replacement `PUT` when updating only modified fields (`{"priority": "HIGH"}`), still paired with `If-Match` when field invariants interact!

**DETAILED ANSWER**

Remember that `PUT` means **complete replacement** of the target representation (so sending `"assignee": null` legitimately tells the server to overwrite `assignee` with `null`!). Combining partial `PATCH` payloads for independent UI edits with `ETag` / `If-Match` backed by JPA `@Version` eliminates both accidental full-form overwrites and concurrent Lost Updates.

**See also:** [RE1.2](#re1-2) · [RE1.4](#re1-4)

---

<a id="req-3"></a>

#### REQ.3 · ★★★ · Scenario: A backend developer adds a new enum constant `AWAITING_CUSTOMS` to the `ShipmentStatus` enum returned in `GET /api/v1/shipments/{id}` (`[PENDING, IN_TRANSIT, DELIVERED]` $\rightarrow$ `[PENDING, IN_TRANSIT, AWAITING_CUSTOMS, DELIVERED]`) and deploys without bumping the API version, arguing "it's purely additive!" Within minutes, iOS and partner Java clients start crashing with `500` / deserialization exceptions! Why, and how do you prevent this?

> **SHORT ANSWER**
>
> **Adding a new enum value to a *Request* is non-breaking, whereas adding a new enum value to a *Response* IS a breaking change for any strongly-typed client SDK (Jackson, Kotlinx, Swift `Codable`) that fails on unrecognized enum strings!**

**DETAILED ANSWER**

Prevent this with three habits:
1. Run **`oasdiff breaking`** in CI (which flags new response enum values or warns based on policy!).
2. Configure generated client SDK templates with an explicit `UNKNOWN_DEFAULT_OPEN_API` fallback enum constant (`DeserializationFeature.READ_UNKNOWN_ENUM_VALUES_USING_DEFAULT_VALUE` in Jackson) and document in your API contract that response enums are **open/extensible sets** (`x-extensible-enum`)!
3. If strict closed enums were already shipped in `v1` without fallback handling, map `AWAITING_CUSTOMS` to `IN_TRANSIT` (plus an additive `subStatus: "AWAITING_CUSTOMS"` string field!) on `v1`, and expose the new enum constant cleanly in `v2`.

**See also:** [RE2.3](#re2-3) · [RE4.2](#re4-2)

---

<a id="req-4"></a>

#### REQ.4 · ★★ · Scenario: You upgrade an API specification from `openapi: 3.0.3` to `openapi: 3.1.0`. Your linter immediately throws warnings/errors on dozens of properties written like `middleName: { type: string, nullable: true }` and `amount: { type: number, minimum: 0, exclusiveMinimum: true }`. How must both be rewritten in OpenAPI 3.1?

> **SHORT ANSWER**
>
> **OpenAPI 3.1 aligns 100% with JSON Schema Draft 2020-12, which removed OpenAPI 3.0's custom `nullable: true` boolean and changed `exclusiveMinimum` from a boolean modifier into a numeric value!** Rewrite them as **`middleName: { type: [string, "null"] }`** and **`amount: { type: number, exclusiveMinimum: 0 }`**.

**DETAILED ANSWER**

If a nullable property references a `$ref` object schema in OpenAPI 3.1 (where `type:` array syntax doesn't apply directly to `$ref`), write:
```yaml
shippingAddress:
  oneOf:
    - $ref: '#/components/schemas/Address'
    - type: "null"
```

**See also:** [RE3.1](#re3-1) · [RE3.2](#re3-2)

---

<a id="req-5"></a>

#### REQ.5 · ★★★ · Scenario: To speed up `GET /api/v1/profile`, a developer adds `Cache-Control: public, max-age=300` to the controller response. Everything looks fast in single-user QA testing, then in production behind Cloudflare CDN, User Bob opens his profile and sees User Alice's full name, email, and address! What went wrong and what headers fix it?

> **SHORT ANSWER**
>
> **`Cache-Control: public` tells shared intermediate caches (CDNs / reverse proxies) that the response for `/api/v1/profile` can be stored and served to *any* user requesting that URL—ignoring the fact that content depended on Alice's `Authorization` cookie/header!**

**DETAILED ANSWER**

*(Note: RFC 9111 states shared caches must ignore responses to requests with an `Authorization` header UNLESS the response explicitly specifies `public`, `s-maxage`, or `must-revalidate`—by explicitly adding `public`, the developer forced the CDN to cache Alice's private response globally! Also cookie-authenticated requests don't even have that default `Authorization` safeguard!)*
- **Fix:** For authenticated user-specific data, use **`Cache-Control: private, max-age=60, must-revalidate`** (allows *only* Alice's local browser cache to store it, forbidding CDNs) or **`Cache-Control: no-store`** for highly sensitive PII/financial data!

**See also:** [RE1.4](#re1-4)

---

<a id="req-6"></a>

#### REQ.6 · ★★ · Scenario: Your internal KYC microservice exposes `GET /api/v1/customers?pan=ABCDE1234F&aadhaarLast4=9988` over HTTPS (TLS 1.3). Security audit flags this endpoint as a High-Severity PII Leak even though TLS 1.3 encrypts the entire URL on the wire! Why did Security fail it, and how should you redesign the endpoint?

> **SHORT ANSWER**
>
> **While TLS encrypts the URL *in transit*, full request URLs (including query parameters!) are routinely recorded in plaintext across API Gateway/Nginx access logs, APM distributed traces, browser history, and `Referer` headers!**

**DETAILED ANSWER**

Never put PII, passwords, tokens, or tax IDs in URI path segments or query strings! Redesign the lookup as **`POST /api/v1/customers:search`** (or `POST /api/v1/customer-searches`) passing `{"pan": "ABCDE1234F"}` inside the **JSON request body** (which access logs never record by default, and payload loggers mask selectively).

**See also:** [RE2.1](#re2-1) · [RE6.2](#re6-2)

---

<a id="req-7"></a>

#### REQ.7 · ★★ · Scenario: In your OpenAPI 3.1 file, you configured a global `security: [ - bearerAuth: [] ]` block at the root, and now want `/api/v1/auth/login` to be public, while `/api/v1/partner/webhook` requires BOTH an `X-API-Key` header AND an `X-HMAC-Signature` header simultaneously. How do you write the two endpoint `security:` blocks?

> **SHORT ANSWER**
>
> **For the public `/login` endpoint, write `security: []` (an empty array overrides and clears the root requirement). For `/partner/webhook`, place BOTH scheme keys inside the *same* YAML list item (`security: [ { apiKeyAuth: [], hmacAuth: [] } ]`), because keys in one map object mean Logical AND whereas separate `-` list items mean Logical OR!**

**DETAILED ANSWER**

```yaml
paths:
  /api/v1/auth/login:
    post:
      security: [] # Public! (Omitting 'security' completely would inherit root bearerAuth!)
  /api/v1/partner/webhook:
    post:
      security:
        - apiKeyAuth: [] # Logical AND: single '-' item with two keys!
          hmacAuth: []
```

**See also:** [RE3.3](#re3-3)

---

<a id="req-8"></a>

#### REQ.8 · ★★ · Scenario: Your Spring Boot analytics service connects to an internal Reporting microservice (`8 pods` in Kubernetes) using HTTP/2 (`RestClient` over JDK `HttpClient` with HTTP/2 enabled) via its standard Kubernetes ClusterIP URL `http://reporting-svc:8080`. Under peak load, 1 of the 8 Reporting pods hits 100% CPU and crashes while the other 7 pods sit at 2% CPU! Why?

> **SHORT ANSWER**
>
> **HTTP/2 multiplexes all concurrent requests over a *single persistent TCP connection*, while a default Kubernetes ClusterIP `Service` (`kube-proxy`) load-balances only at *L4 TCP connection establishment time*—pinning 100% of all multiplexed HTTP/2 streams onto whichever single pod accepted that initial TCP handshake!**

**DETAILED ANSWER**

Fix this in one of three ways:
1. Route via an **L7 HTTP/2-aware proxy / Service Mesh** (Envoy / Istio / Linkerd / Spring Cloud Gateway) that load-balances individual HTTP/2 streams across all backend pod endpoints.
2. Configure **server-side `max-connection-age`** (e.g., 2–5 minutes with graceful `GOAWAY` frames) so clients periodically establish fresh connections across newly scaled pods.
3. Use a Kubernetes **Headless Service (`clusterIP: None`)** with client-side L7 load balancing (`Spring Cloud LoadBalancer`).

**See also:** [RE5.1](#re5-1) · [RE6.1](#re6-1)