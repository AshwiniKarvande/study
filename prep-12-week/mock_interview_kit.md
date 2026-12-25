# X3 · Mock-Interview Kit

| Topic | Title | Rating | Questions | Status |
|---|---|---|---|---|
| [**X3.1**](#x3-1) | Loop blueprints & pacing | ★★★ Must have | 1 | Ready |
| [**X3.2**](#x3-2) | Coding & LLD mock script | ★★★ Must have | 1 | Ready |
| [**X3.3**](#x3-3) | System design & deep-dive script | ★★★ Must have | 1 | Ready |
| [**X3.4**](#x3-4) | Behavioural & Bar-Raiser script | ★★ Should have | 1 | Ready |
| [**X3.5**](#x3-5) | Calibration rubrics & debrief | ★★ Should have | 1 | Ready |
| [**X3Q**](#x3q) | Self-check quiz | ★★ Should have | 5 | Ready |

## X3 · Mock-interview kit (★★★ Must have)

<a id="x3-1"></a>

#### X3.1 · ★★★ · How do you structure a realistic multi-round mock interview loop without letting it turn into a polite trivia chat?

> **SHORT ANSWER**
>
> **Run each mock with a hard clock, pre-assigned target level (`L5 Senior` or `L6 Staff`), one realistic constraint change mid-round, and a written scoring rubric completed *before* giving feedback.** A strong mock mirrors the actual hiring committee packet: correctness, trade-offs, operational realism, communication clarity, and signal density.

**DETAILED ANSWER**

Polite "how did you feel?" mocks rarely expose blind spots. Assign a strict **mock host / peer** (or solo self-recording protocol) with three rules:

1. **No hints until silence exceeds 60–90 seconds** (or the candidate asks a sharp clarifying question).
2. **At least one live pivot** (e.g., 10x traffic spike, backward-compatible DB migration, or a dead downstream dependency).
3. **Score before you debrief** so hindsight bias does not inflate the grade.

**Standard 4-round loop menu**

| Round | Duration | Primary Signal Tested |
|---|---|---|
| Coding / DSA | 45–60 min | Complexity instincts, edge cases, bug-free code, calm recovery |
| Practical / LLD | 60 min | Domain boundaries, thread safety, extensibility, tests |
| System Design / Résumé | 45–60 min | Scope control, storage/consistency trade-offs, failure modes |
| Behavioural / Bar Raiser | 45 min | `"I"` ownership, conflict resolution, systemic guardrails |

**Watch out.** Mixing coding, system design, and behavioural prompts into a single 30-minute sprint produces shallow signal across all three. Keep each mock faithful to one round archetype.

**See also:** [X3.2](#x3-2) · [X3.3](#x3-3) · [X3.4](#x3-4)

<a id="x3-2"></a>

#### X3.2 · ★★★ · What is the run-of-show script and pushback ladder for a 45–60 minute Coding / LLD mock?

> **SHORT ANSWER**
>
> **Timebox coding mocks into 5 minutes of scoping, 30–35 minutes of implementation + dry run, 10 minutes of live constraint pivots, and 10 minutes of debrief.** Force the candidate to state input bounds, overflow risks, and time/space complexity *before* writing the core loop.

**DETAILED ANSWER**

**Host run-of-show**

* **00–05m (Clarify):** Confirm nulls, duplicates, tie-breakers, mutability, and target Java 25 / Python idioms.
* **05–10m (Approach):** State brute-force vs optimal structure; justify data-structure choice.
* **10–35m (Build):** Write modular code; narrate invariants rather than reading syntax aloud.
* **35–45m (Dry run):** Trace one normal case, one boundary/empty case, and one duplicate/overflow case.
* **45–55m (Pivot):** Inject one escalation:
  * *DSA pivot:* "Now support streaming updates or `O(1)` extra memory."
  * *LLD pivot:* "Two threads hit the same key concurrently—where is the race, and how do you test it deterministically?"

**Watch out.** Do not reward "fast typing with hand-waved edge cases." A slightly slower candidate who catches off-by-one and concurrency bugs early usually beats a speed-coder with three broken assumptions.

**See also:** [X3.1](#x3-1) · [X3.5](#x3-5) · [AL16.2](V13-algorithms-planned.md#al16-2)

<a id="x3-3"></a>

#### X3.3 · ★★★ · What is the run-of-show script and pushback ladder for a System Design or Résumé Deep-Dive mock?

> **SHORT ANSWER**
>
> **Require a crisp 5-minute scope & estimation box, a 10-minute baseline `v1` diagram, and 25–30 minutes of targeted failure-mode interrogation—then force a concrete operational or FinOps wrap-up.** The host should challenge *every* unstated assumption (`"Why Kafka here?"`, `"What happens on partial write?"`, `"How do you roll back?"`).

**DETAILED ANSWER**

**Host run-of-show**

* **00–05m:** Functional flows, `p99` target, read/write skew, consistency vs availability stance.
* **05–15m:** API contracts, core entities/keys, end-to-end `v1` data flow.
* **15–40m (Pick 2–3 deep dives):**
  * Hot partitions / celebrity skew / cache stampedes.
  * Idempotency, outbox/dedup, or optimistic vs pessimistic locking.
  * Schema migrations, multi-region failover, or ACL pre-filtering (if AI/RAG).
* **40–50m:** Observability (`RED`/`USE`, trace propagation), DR (`RPO`/`RTO`), cost levers.

**Host pushback bank**

1. *"Your read timeout just fired on a payment `POST`—what is the exact state in both databases?"*
2. *"A migration added a required column and broke old pods during rolling deploy—how do you prevent that?"*
3. *"Which bullet on your CV was actually your hardest failure, and what automated check exists now?"*

**Watch out.** Let the candidate draw first before dropping architecture jargon. Over-steering early turns a design mock into a guided tour.

**See also:** [X3.1](#x3-1) · [X1.2](#x1-2) · [SE9.1](system_design_workbook_prep.md#se9-1)

<a id="x3-4"></a>

#### X3.4 · ★★ · What is the run-of-show script for a Behavioural / Bar-Raiser mock, including leveling probes?

> **SHORT ANSWER**
>
> **Ask 4–5 open prompts drawn from the candidate's 8-story matrix, enforce a 2.5-minute initial cap, and drill *three layers deep* into `"I"` actions, rejected options, and systemic follow-through.** End with a leveling check: would you trust this person with multi-squad ambiguity or only a well-scoped service?

**DETAILED ANSWER**

**Host probe sequence**

* **Layer 1 (Headline + `STAR+L`):** Capture scope, tension, and metric.
* **Layer 2 (Counterfactual):** *"What alternative did you reject, and what did the other stakeholder push back on?"*
* **Layer 3 (Accountability):** *"Where did your plan break, and what changed after the postmortem so it couldn't repeat?"*

**Sample prompt set**

* Unpopular technical pushback with a senior peer or PM.
* A real production incident or missed estimate you owned.
* Migrating teams off a legacy dependency without authority.
* A time you changed your mind after data contradicted your design.

**Watch out.** Watch for **team-credit fog** (`"we"` on every decision) and **story reuse without adaptation** (forcing a solo bug-fix into a Staff alignment question).

**See also:** [X3.1](#x3-1) · [BH1.2](behavioural_career_interview_prep.md#bh1-2) · [BH3.1](behavioural_career_interview_prep.md#bh3-1)

<a id="x3-5"></a>

#### X3.5 · ★★ · How do you score a mock packet and turn debrief notes into a 7-day fix plan?

> **SHORT ANSWER**
>
> **Grade each round on a 1–4 anchored scale (`1 = Strong No`, `2 = Lean No / Down-level`, `3 = Hire / Target Level`, `4 = Strong Hire`) across four dimensions, then pick at most **two** high-leverage drills for the next week.** Avoid 15-item checklists that diffuse focus right before an onsite.

**DETAILED ANSWER**

```markdown
| Dimension | Score (1-4) | Evidence / Quote | Gap vs Target Level |
|---|---|---|---|
| Problem Framing & Scope | | | |
| Technical Depth & Trade-offs | | | |
| Correctness, Edge Cases & Ops | | | |
| Structure, Pace & Clarity | | | |
```

**Debrief-to-drill mapping**

* **Rambled setup / `"we"` ambiguity** $\rightarrow$ Record five 2-minute `Headline + STAR+L` drills with stopwatch limits.
* **Missed overflow / off-by-one / lock bugs** $\rightarrow$ Drill dry-runs on boundary inputs before touching optimization.
* **Happy-path-only system designs** $\rightarrow$ Practice 10-minute failure-mode & migration drills on existing `V09` cases.

**Watch out.** Separate **level signal** (`L4` vs `L5` vs `L6`) from **hire/no-hire**—a candidate can be a strong `L5` hire while still missing `L6` multi-team scope.

**See also:** [X3.2](#x3-2) · [X3.3](#x3-3) · [BH6.2](behavioural_career_interview_prep.md#bh6-2)

## X3Q · Self-check quiz (★★ Should have)

<a id="x3q-1"></a>

#### X3Q.1 · ★★★ · A mock candidate solves a graph problem in 18 minutes, then goes silent for 10 minutes during the pivot. How should the host score it?

> **SHORT ANSWER**
>
> **Strong baseline execution, but incomplete adaptability signal—score the core pass honestly, note whether the silence came from missing fundamentals or unclear scoping, and re-test one pivot in the next mock.**

**DETAILED ANSWER**

Pivots reveal whether the candidate treats code as an invariant-driven model or a brittle one-shot script.

**See also:** [X3.2](#x3-2)

<a id="x3q-2"></a>

#### X3Q.2 · ★★★ · Should a mock interviewer interrupt a 3-minute rambling `STAR` answer?

> **SHORT ANSWER**
>
> **Yes—politely timebox and redirect to the decision (`"Pause there—walk me through the specific trade-off you chose and why."`).**

**DETAILED ANSWER**

Letting a candidate monologue for 6 minutes wastes the round and hides whether they can synthesize under pressure.

**See also:** [X3.4](#x3-4)

<a id="x3q-3"></a>

#### X3Q.3 · ★★ · What is the biggest mistake in a solo (self-recorded) mock interview?

> **SHORT ANSWER**
>
> **Skipping the hard pivot and grading yourself generously while watching the playback.**

**DETAILED ANSWER**

Use a written rubric, test edge cases adversarially, and time every section strictly.

**See also:** [X3.1](#x3-1) · [X3.5](#x3-5)

<a id="x3q-4"></a>

#### X3Q.4 · ★★ · In a System Design mock, a candidate jumps straight into Kubernetes, Kafka, and Redis at Minute 2. What is the fastest host correction?

> **SHORT ANSWER**
>
> **Reset to requirements: ask for the top 3 user flows, throughput/latency targets, and consistency stakes before allowing any boxes on the board.**

**DETAILED ANSWER**

Component choices only earn credit once tied to workload constraints and failure modes.

**See also:** [X3.3](#x3-3)

<a id="x3q-5"></a>

#### X3Q.5 · ★★ · How many weaknesses should a post-mock debrief target for the next 7 days?

> **SHORT ANSWER**
>
> **At most two concrete habits—paired with one timed re-test.**

**DETAILED ANSWER**

Over-correcting everything at once creates unnatural phrasing and stalls momentum before real loops.

**See also:** [X3.5](#x3-5)