# X5 · Company Dossiers Interview Guide

| Topic | Title | Rating | Questions | Status | 
| ----- | ----- | ----- | ----- | ----- | 
| [**X5.1**](#x5-1) | Dossier methodology & calibration | ★★★ Must have | 1 | Ready | 
| [**X5.2**](#x5-2) | Dutch fintech & payments (`Adyen`, `Mollie`, `Bunq`) | ★★★ Must have | 1 | Ready | 
| [**X5.3**](#x5-3) | Dutch travel, commerce & logistics (`Booking.com`, `Picnic`, `bol`) | ★★★ Must have | 1 | Ready | 
| [**X5.4**](#x5-4) | Big Tech & cloud platforms (`Meta`, `Google`, `AWS`, `Databricks`, `Uber`) | ★★ Should have | 1 | Ready | 
| [**X5.5**](#x5-5) | Pre-loop research & debrief template | ★★ Should have | 1 | Ready | 
| [**X5Q**](#x5q) | Self-check quiz | ★★ Should have | 5 | Ready | 

## X5 · Company dossiers (★ Good to have)

#### X5.1 · ★★★ · How do you build a lightweight, accurate **Company Dossier** before a loop without over-indexing on stale blog posts or hearsay?

> **SHORT ANSWER**
>
> **Treat company dossiers as *loop-shape hypotheses*, not fixed scripts—anchor on official engineering blogs, job-spec stacks, regulatory context, and verified candidate reports, then confirm exact round count and focus with the recruiter upfront.** Prioritize **domain invariants** (money/idempotency, availability/latency, privacy/audit) over guessing exact internal vendor names.

**DETAILED ANSWER**

Public engineering posts often describe *one* team's architecture from 2–3 years ago, while another squad may be mid-migration.

**5-point dossier checklist**

1. **Loop topology:** Recruiter screen, coding/DSA, practical/LLD, system design, résumé deep-dive, Bar Raiser / values.

2. **Core domain failure modes:** Duplicate charges, inventory races, stale caches, authz leaks, schema drift.

3. **Language & runtime expectations:** Java 25 / Spring Boot, Python, SQL/PostgreSQL, Kotlin/Go, Kubernetes.

4. **Cultural calibration:** Directness, ownership scope, incident posture, hybrid/relocation norms.

5. **Open questions for the recruiter:** Exact duration, IDE/compiler setup, leveling bar, compensation structure.

**Watch out.** Never quote an internal architecture from a blog post as if you already know their current production setup—ask *"How has that evolved since the post?"* instead.

**See also:** [X5.5](#x5-5) · [BH4.2](behavioural_career_interview_prep.md#bh4-2) · [X3.1](X3-mock-interview-kit.md#x3-1)

#### X5.2 · ★★★ · What should you emphasize for **Dutch fintech & payments** loops (`Adyen`, `Mollie`, `Bunq`, EU banking/PSP peers)?

> **SHORT ANSWER**
>
> **Lead with *correctness, idempotency, exact money math, clean OOP/domain modeling, and operational discipline*—fintech loops punish hand-waved retries, floating-point balances, and sloppy edge-case handling far more than clever trivia.** Expect pragmatic live coding, state-machine/ledger trade-offs, and calm direct pushback.

**DETAILED ANSWER**

* **Coding & practical tasks:** Idempotency keys, exact minor-unit allocation (`long`/integer cents or `BigDecimal` rounding rules), BIN/prefix routing, concurrency without lost updates ([AL14.2](V13-algorithms-planned.md#al14-2)).

* **System design:** Double-entry ledgers, outbox/dedup, reconciliation (`T+1` / settlement mismatches), webhook delivery & replay, PCI/GDPR boundaries ([SE9.4](system_design_workbook_prep.md#se9-4)).

* **Behavioural & culture:** High ownership, low-ego peer debate, blameless incident follow-through, clear `"I"` accountability.

**Watch out.** Treating a timed payment timeout as "safe to roll back and retry immediately" is one of the fastest ways to lose a fintech round.

**See also:** [BH5.1](behavioural_career_interview_prep.md#bh5-1) · [SC6.2](security_interview_prep.md#sc6-2) · [SE9.4](system_design_workbook_prep.md#se9-4)

#### X5.3 · ★★★ · What should you emphasize for **Dutch travel, commerce & logistics** loops (`Booking.com`, `Picnic`, `bol`)?

> **SHORT ANSWER**
>
> **Anchor on *messy real-world domain constraints, high-read/high-concurrency funnels, experimentability, and cross-team pragmatism*—interval/calendar math, inventory holds, search/ranking trade-offs, and resilient APIs come up constantly.** Be ready to decompose ambiguous product requirements into clean types and tests.

**DETAILED ANSWER**

* **Coding & practical tasks:** Half-open `[checkIn, checkOut)` intervals, multi-night availability & pricing, tie-breaking, streaming/top-$K$ ranking, clean refactoring under evolving requirements ([AL14.1](V13-algorithms-planned.md#al14-1), [AL16.2](V13-algorithms-planned.md#al16-2)).

* **System design:** Flash-sale/seat holds, cache invalidation & stampedes, search/autocomplete, multi-channel notifications, progressive rollouts ([SE9.7](system_design_workbook_prep.md#se9-7), [SE9.8](system_design_workbook_prep.md#se9-8)).

* **Behavioural & culture:** Experimentation mindset, shipping incrementally behind flags, collaborative consensus (*poldermodel*).

**Watch out.** Over-engineering distributed microservices on a prompt where clear modular boundaries and locking/indexing discipline are the real test.

**See also:** [BH5.2](behavioural_career_interview_prep.md#bh5-2) · [SE9.7](system_design_workbook_prep.md#se9-7)

#### X5.4 · ★★ · What should you emphasize for **Big Tech & cloud platform** loops (`Meta`, `Google`, `AWS`, `Databricks`, `Uber`)?

> **SHORT ANSWER**
>
> **Expect *higher variance in depth and stricter signal separation*: clean optimal DSA/concurrency execution, quantitative back-of-the-envelope capacity math, multi-bottleneck system design deep dives, and explicit Staff-level multiplier scope.** State assumptions early and defend trade-offs with numbers.

**DETAILED ANSWER**

* **Algorithms & concurrency:** Bug-free complexity analysis, overflow/boundary safety, lock-free or fine-grained synchronization, clear dry runs ([V13-blind75-java-python.md](V13-blind75-java-python.md), [AL13.1](V13-algorithms-planned.md#al13-1)).

* **Systems & AI:** Sharding/hot-key mitigation, consensus & fencing tokens, storage/query plans, evals & guardrails for RAG/agents ([SE4.2](distributed_systems_platform_prep.md#se4-2), [AI6.1](ai_and_agents_interview_prep.md#ai6-1)).

* **Leveling:** Distinguish single-service execution (`L5`) from multi-team standards, RFCs, and paved roads (`L6`) ([BH3.1](behavioural_career_interview_prep.md#bh3-1)).

**Watch out.** Giving a "menu of buzzwords" instead of committing to a concrete design and explaining when it breaks.

**See also:** [SE9.1](system_design_workbook_prep.md#se9-1) · [X3.3](X3-mock-interview-kit.md#x3-3)

#### X5.5 · ★★ · How do you run a **48-Hour Pre-Loop Refresh & Post-Loop Debrief** using this dossier?

> **SHORT ANSWER**
>
> **48 hours out, map the company's loop to 2–3 core volumes (no cramming everything); within 2 hours after each round, log exact prompts, surprises, and two follow-up gaps while memory is fresh.** Use those notes to adjust both your story bank and your next loop's reverse questions.

**DETAILED ANSWER**

```text
Company: ____________   Role/Level: __________   Target Market: _________
Rounds:  [ ] Coding  [ ] Practical/LLD  [ ] SysDesign  [ ] Behavioural  [ ] Bar Raiser
Top 3 Focus Areas: 1) ____________  2) ____________  3) ____________
Visa / Notice / Comp Notes: ____________________________________________
Post-Round Surprises & Action Items: ___________________________________
```

**Watch out.** Do not rewrite your entire story bank after one tough interviewer—calibrate whether the miss was technical depth, pacing, or cultural framing.

**See also:** [BH4.3](behavioural_career_interview_prep.md#bh4-3) · [BH6.2](behavioural_career_interview_prep.md#bh6-2) · [X3.5](X3-mock-interview-kit.md#x3-5)

## X5Q · Self-check quiz (★★ Should have)

#### X5Q.1 · ★★★ · You have an Adyen-style practical round in 3 days. Which two drills should take priority?

> **SHORT ANSWER**
>
> **Idempotent payment/ledger coding with exact minor-unit math, and concurrency-safe state transitions with clear tests.**

**DETAILED ANSWER**

Fintech practical rounds heavily weight correctness, edge-case discipline, and readable domain modeling over obscure tricks.

**See also:** [X5.2](#x5-2) · [AL14.2](V13-algorithms-planned.md#al14-2)

#### X5Q.2 · ★★★ · Why should you verify exact loop format with the recruiter even if you know the company's reputation?

> **SHORT ANSWER**
>
> **Teams vary in coding tooling (live IDE vs take-home), practical vs pure DSA weighting, and leveling expectations.**

**DETAILED ANSWER**

Confirming format early prevents surprises around language support, test execution, and time allocation.

**See also:** [X5.1](#x5-1) · [BH4.3](behavioural_career_interview_prep.md#bh4-3)

#### X5Q.3 · ★★ · In a Booking-style availability round, what boundary bug is most commonly tested?

> **SHORT ANSWER**
>
> **Off-by-one errors on half-open stay dates (`[checkIn, checkOut)`), tie-breaking, and multi-night/room constraints.**

**DETAILED ANSWER**

Verify checkout-same-day-as-checkin turnover rules before writing your availability check.

**See also:** [X5.3](#x5-3) · [AL14.1](V13-algorithms-planned.md#al14-1)

#### X5Q.4 · ★★ · How do you use a company's public engineering blog effectively in an interview?

> **SHORT ANSWER**
>
> **Extract the underlying trade-offs and constraints, then ask how those patterns operate today rather than reciting blog trivia.**

**DETAILED ANSWER**

Connecting principles to current failure modes shows genuine engineering curiosity instead of surface research.

**See also:** [X5.1](#x5-1) · [BH4.2](behavioural_career_interview_prep.md#bh4-2)

#### X5Q.5 · ★★ · What is the best post-loop habit right after a surprisingly hard round?

> **SHORT ANSWER**
>
> **Capture exact questions and gaps within two hours, then run one targeted 30-minute drill before your next loop.**

**DETAILED ANSWER**

Fast debriefs turn anxiety into concrete evidence for subsequent rounds and recruiter calibration.

**See also:** [X5.5](#x5-5) · [X3.5](X3-mock-interview-kit.md#x3-5)