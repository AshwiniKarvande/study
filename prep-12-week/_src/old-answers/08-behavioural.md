# 9.1 Follow-up question from your stories table

From the stories table in section 9.1 of the plan: "License-download path: 61 SQL statements measured, 5.7% removed. Be ready for 'why only 5.7%?'".

## 1. Why only 5.7%?

> **A defensible answer, if it matches what happened:** I measured first and removed only what was provably redundant and safe. The other statements each served a different purpose (different data, security or audit checks), and going further needed a redesign (batching or caching) with more risk than the gain justified. **Deciding from data includes deciding where to stop.** Say what you measured, why you stopped, and what you would do next.

**How to build the answer** (use only what is true in your case)
1. **Baseline:** "I counted the SQL statements on that path under a representative request: 61."
2. **Hypothesis:** where the avoidable work was (repeated lookups, the same row loaded twice, queries inside a loop).
3. **Change:** exactly what you removed or merged, and why it kept behaviour and security identical.
4. **Measurement:** statements, latency and load before and after. Say how much latency changed too, since statement count is a proxy, not the goal.
5. **Why that is the end of it:** the other statements each served a different purpose, or removing them meant caching with invalidation, or restructuring a data model, which was a larger and riskier project.
6. **Next step on the table:** what you would try with more time and the measurement you would use to decide.

SAY: "I measured 61 statements on the download path. I removed the ones that were duplicates or loaded the same data twice, which was 5.7%. The rest each served a different purpose. Going further meant caching or reshaping queries, which added invalidation risk, and the latency profile did not justify that. If it becomes the bottleneck, batching the entitlement lookups is where I would start."

WATCH: Check that this matches what you actually did. If the real reason is different (time, risk, ownership), say that instead. Be ready to say how much faster the path became.

# 9.2 Behavioural questions

Every answer below is a draft built from the facts in your plan. Square brackets are things only you know. Fill them with true details and numbers, and delete any sentence you cannot support. Aim for 60 to 90 seconds spoken, say "I" for what you did, and state the result.

## 1. Tell me about yourself.

> **A 90-second line:** who you are (17+ years, backend Java and Spring, multi-tenant platforms), what you do now and a proof point, how you have led and handled production, why you are here (Netherlands, senior or staff backend), and your visa status.
> Structure: **present, past, future**, with two achievements that carry numbers.

**Draft**
- **Present:** backend engineer at Broadcom on a multi-tenant licensing and entitlement platform [confirm the wording]. Spring Boot services on Kubernetes with PostgreSQL, Oracle and Redis, where correctness, security and tenant isolation matter.
- **Proof points:** made a tenant migration and cutover transactional, re-runnable and gated; fixed a race in parallel entitlement processing by moving async updates to after commit; brought an AI assistant into the team with review rules.
- **Past:** scrum master and senior developer for a team of eight at Incedo, production escalations and log analysis at Symantec, and TomTom from 2011 to 2014.
- **Future and logistics:** a senior or staff backend role at a Dutch employer where [what you want, for example "I own systems end to end"], and I need highly skilled migrant sponsorship.

SAY: "I'm a backend engineer with more than 17 years in Java. Today I work on a multi-tenant licensing platform at Broadcom, where I made a tenant migration transactional and re-runnable and fixed a race condition in parallel processing. Before that I led a team of eight at Incedo and handled production escalations at Symantec. I'm now looking for a senior or staff backend role in the Netherlands, and I need visa sponsorship."

## 2. Why the Netherlands, and why now?

> **Lead with the work, then family, then the long term, then the timing.** **Work:** direct, collaborative engineering teams and a strong international tech scene. **Family:** you and your spouse, a PhD researcher in health care, can both build careers there, in a country with a strong life-sciences and health-tech sector. **Long term:** good, safe schooling and a balanced, child-friendly way of life for two young children.
> **Why now:** the children are at the start of their schooling, so it is the easiest time to move, settle and learn the language. Say that you plan to stay.

**Why your reasons work**
- They are honest, and family reasons are well understood in the Netherlands, where work-life balance is part of the culture.
- They answer the worry behind the question: will you settle, or leave in a year? A move built around a spouse's career and the children's schooling is a strong signal that you will stay.

**Order and wording**
1. Work first, in one sentence: the engineering culture and the tech scene. Make it specific, for example the engineering at Adyen or Booking.com, or why this company.
2. Family: you can **both** build careers there. Mention one concrete thing you have learned, such as the life-sciences and health-tech sector around Leiden, Utrecht and Eindhoven.
3. Long term: lead with schooling and quality of life now. Name specifics (safety, cycling and public transport, healthcare, green space) and treat strong universities as a bonus years away.
4. Why now: the children's ages. It is the easiest time to move and for them to settle and learn the language.
5. Commitment: you plan to stay long term.

Optional, only if it is true: a link to the country, such as your years at TomTom (2011 to 2014).

SAY: "I want to work where engineering teams are direct and collaborative, and the Netherlands has a strong international tech scene. It also works for the whole family. My spouse is a PhD researcher in health care, and the Dutch life-sciences and health-tech sector means we can both build careers there. Our two young children are at the start of their schooling, so now is the easiest time to move and for them to settle and learn the language. We plan to stay long term."

WATCH: Do not compare with India or call a place "clean". Do not give tax or the visa as reasons. Do not make the move sound dependent on your spouse finding a job: say "we can both build careers there". You do not need to give the children's ages unless you are asked.

**Be ready for follow-ups**
- "Will your spouse look for work there?" Yes, in the same field. Partners of highly skilled migrants can generally work without a separate work permit (verify on ind.nl before you say it).
- "Dutch or international school?" Give your real plan. If it is a Dutch school, say that the children will learn the language.
- "Will you learn Dutch?" Say yes only if you mean it, and name a first step.

## 3. Describe the most complex system you have worked on. What was your part?

> **Pick one system, say what it did and its scale, then your part in the first person.** Use the multi-tenant platform and the tenant migration: the constraint (tenants had to move without data loss and with little downtime), your design (each step transactional or re-runnable, a gate before cutover, a per-tenant lock), and the **result with numbers**.

**Structure (about 2 minutes)**
1. **Context:** what the system does, who uses it, scale [number of tenants, requests, data size].
2. **The hard part:** what made it complex (many tenants, data consistency, parallel processing, security).
3. **Your part:** what you designed and built, and what you decided. Say "I".
4. **A decision with a trade-off:** for example making migration steps re-runnable and gated rather than a single big-bang copy, and why.
5. **Result:** [tenants migrated, downtime, incidents], and what you would improve.

**Draft**
"It is a multi-tenant [licensing and entitlement] platform with [N] tenants. The hardest part was moving tenants safely. I designed the migration and cutover so that every step was either transactional or safely re-runnable, with a gate that verified the previous step before cutover and a per-tenant lock so only one operation ran at a time. [Result: N tenants migrated, X minutes of downtime, no data incidents.] If I did it again I would [improvement]."

WATCH: Fill in the numbers, or delete the sentence. Interviewers ask for scale.

## 4. Tell me about a production incident you handled.

> **Use the structure: detection, impact, mitigation, diagnosis, fix, prevention.** Candidate stories from your résumé: the race in parallel entitlement processing, the token-refresh retry on 401 with the cache-eviction fix, or an escalation from your Symantec years. Stay calm and factual, say what **you** did, and end with what changed so it cannot recur.

**Skeleton**
1. **Detection:** how you found out (alert, customer report, log pattern) and when.
2. **Impact:** who was affected and how badly.
3. **Mitigation first:** what you did to stop the damage before you understood the cause (rollback, flag, restart, manual fix).
4. **Diagnosis:** how you narrowed it down (logs, trace id, reproducing it), and the cause in one sentence.
5. **Fix:** what you changed.
6. **Prevention:** the test, alert, process or design change that makes a repeat unlikely.

**Draft (the entitlement race, adjust to what really happened)**
"[Detection and impact.] The symptom was intermittent wrong entitlement data for some tenants under parallel processing. [Mitigation.] I traced it with [logs and trace id] and found that asynchronous updates started before the transaction committed, so parallel workers acted on stale state. I moved the async work to after commit, so it only runs once the data is visible, and I added [a test that reproduces the race, plus an alert]. Since then [result]."

## 5. Tell me about a time you disagreed with a technical decision.

> **Show that you disagree openly, with reasons and data, and that you can commit after the decision.** Structure: the decision and your concern, how you made the case (evidence, a small experiment, a written comparison), the outcome (even if you lost), and what the relationship and result were afterwards. Dutch teams expect open disagreement, and they value that you accept the outcome.

**Principles**
- **Disagree with the idea, not the person.**
- Bring **evidence**: a measurement, a prototype, a risk list, or a short decision record.
- Show you **listened** to the other side and could state their reasoning fairly.
- **Disagree and commit.** If the decision went against you, say how you supported it and what you learned.
- Pick a technical, not personal, disagreement with a clear resolution.

**Frame**
1. "We were deciding [what], and the proposal was [X]."
2. "My concern was [Y], because [evidence]."
3. "I [wrote up the options with trade-offs, built a small test, or measured]."
4. "We decided [outcome]. I [supported it / adjusted]."
5. "Looking back, [what turned out true, and what you learned]."

WATCH: **Illustrative only, not your story.** An example of the shape: a colleague proposed introducing Kafka for a low-volume internal notification. I argued that a database-backed queue was enough for now, showed the expected volume and the operations cost, and we agreed to start with the queue and revisit at ten times the volume. Replace it with a real episode from your own work.

## 6. Tell me about a mistake and what you learned.

> **Choose a real mistake with a real consequence, own it plainly ("I made the call that..."), and spend most of the time on what you changed afterwards.** Avoid fake weaknesses ("I work too hard") and blaming others. The lasting change (a test, a checklist, an alert, a habit) is the point.

**Structure**
1. **What happened:** the mistake, in a sentence, and your role.
2. **Impact:** honest, brief.
3. **How you found and fixed it,** including how you told people.
4. **What you changed** so it cannot happen again: process, test, tooling.
5. **Evidence it stuck:** the next time it mattered.

WATCH: **Illustrative only, not your story.** An example of the shape: I released a change that passed its tests but broke a rarely used export because no test covered it. I rolled it back within the hour, told the support team what had happened, and added a regression test and a short pre-release checklist item for the export paths. Replace it with your own episode.

**Link with the plan:** the plan asks you to add this story yourself, since the résumé does not show one. Write it on Day 17.

## 7. How do you mentor a junior developer?

> **Set a goal together, give work slightly beyond their reach, review code as teaching (explain why), pair on the hard parts, let them fail safely, give regular specific feedback, and gradually hand over ownership.** At Incedo you were scrum master and senior developer for a team of eight, which is your evidence. Include how you teach them to review AI-written code.

**Approach**
1. **Start with their goals** and their current level. Agree what "good" looks like in three months.
2. **Stretch tasks** with a safety net: a small feature in an area you know well, with a clear definition of done.
3. **Code review as teaching:** explain the reasoning ("this query runs once per row, which becomes slow at scale"), point to principles, and praise good decisions.
4. **Pair** for the first hard problem, then step back and let them drive.
5. **Regular one-to-ones** with specific feedback, and ask what is blocking them.
6. **Visibility:** let them demo or present, and put their name on the work.
7. **Hand over ownership** step by step (a module, then an on-call rotation).
8. **AI:** teach them to use assistants without losing the fundamentals: read every line, write the test first, and explain the code in their own words.

SAY: "At Incedo, as senior developer on a team of eight, I [mentored X]. I started with [goal], gave them [stretch task], reviewed with explanations and not corrections, and within [time] they [result]."

## 8. How do you decide what not to build?

> **Start from the problem and the outcome, not the feature.** Weigh the value and evidence of demand against the full cost (build, run, maintain), the risk, and what else you could do with the time. Prefer the **smallest experiment**, configuration or an existing tool over new code, and write the decision down so it can be revisited.

**Questions I ask**
- What problem does this solve, for whom, and how do we know it matters (data, tickets, customers)?
- What is the smallest thing that would test the idea?
- Can we **buy, configure or reuse** something instead?
- What does it cost to run and maintain for years, and what does it make harder?
- Is the decision reversible? Reversible ones can be quick. Irreversible ones deserve more care.
- What is the cost of waiting? If it is low, wait for more information.

**Example from your work:** for entitlement updates you moved async work to after commit rather than building a full outbox immediately, and recorded the outbox as the next step if volume or reliability needs grow. You deferred the heavier solution on purpose and kept the option.

SAY: "I try to say no with a reason and an alternative. For example, I chose the simpler post-commit approach first, wrote down the conditions under which we would build the outbox, and we have not needed it so far [adjust to reality]."

## 9. How do you use AI in your work, and when has it been wrong?

> **How:** I use it daily in a loop (explore, plan, small steps, verify) and keep the gates: tests, static analysis, security scans and human review. **I never delegate** signing, PKI, tenant access or anything where an error is expensive. **Guardrails:** destructive commands are denied in settings, no secrets in prompts. **I measure** the effect rather than assume it. **Wrong:** give one specific case, how you caught it and what rule you added.

**How you use it (from your plan)**
- Where it pays off: exploring unfamiliar modules, finding root causes from logs, generating edge-case tests, migration and one-off scripts, refactoring under existing tests, drafting design documents, and reviewing a diff as a second reader.
- Where it fails: concurrency correctness, security-sensitive code, APIs newer than its training data, large changes without tests, and unwritten requirements.
- The loop: explore, plan, implement in small steps, verify, record.
- **Safety:** least privilege in settings, review every line, security checks in CI, and a written working agreement for the team.
- **Measure, do not assume:** one 2025 study (METR) found experienced developers 19% slower with AI tools while believing they were 20% faster. Saying that you track the effect is stronger than claiming a speed-up.

**When it was wrong:** use a specific case. It can be a real work episode, or one from your own project drills (say which), such as the unguided endpoint without an authorisation check, or a suggested API that does not exist in your Spring version. Say how you caught it (tests, review, scanner), and the rule you added.

SAY: "I use it every day, but I treat its output as a draft I own. For example, [specific case]. I caught it by [test or review step], and I added [rule or check] so that it is caught earlier next time."

## 10. What do you want from your next team?

> **Ownership and autonomy, strong engineering practice, good people to learn from, and a visible impact on the product.** Then show you have thought about it by asking real questions: on-call, team autonomy, and how decisions are made.

**What to say**
1. **Ownership:** real responsibility for systems end to end, including operating them, with room to make design decisions.
2. **Engineering standards:** code review, automated tests, a healthy delivery pipeline, blameless incident reviews.
3. **People:** colleagues who are better than you at some things, and an openness to AI in the workflow with sensible guardrails.
4. **Impact:** a product where the work matters to users and the business.
5. **Growth:** a path toward staff or architect scope if that is your aim.

**Questions to ask back**
- What does on-call look like, and how often?
- How autonomous are teams, and who decides technical direction?
- How are design decisions made and recorded?
- What was the last significant incident, and what changed afterwards?
- How do you use AI in engineering, and what are the rules?

# 10.4 Recruiter-screen questions

Recruiter screens are about 30 minutes. The goals are to confirm fit, visa feasibility and salary. Ask about sponsorship in the first call.

## 1. Visa

> **"I need highly skilled migrant sponsorship. Is the hiring entity a recognised sponsor with the IND?"** Ask this in the first call. Only a recognised sponsor can apply for you, and the employer must meet the salary criterion.

**Facts from your plan (check the IND site before quoting)**
- From 1 January 2027, a highly skilled migrant aged 30 or over needs at least **€6,168 gross a month** (about €74,016 a year before the 8% holiday allowance, or about €80,000 with it).
- The employer must be on the IND register of recognised sponsors, and only the sponsor can apply. The IND decides within 90 days, often faster for recognised sponsors.
- Ask which legal entity would employ you, since brands are often registered as "Example Netherlands B.V.".
- Ask who pays the IND fee, and whether they apply for the 27% tax scheme.

SAY: "I'm a non-EU candidate and would need highly skilled migrant sponsorship. Is the hiring entity a recognised sponsor, and have you hired through that route before?"

## 2. Salary

> **Give a range that starts above the visa floor, tied to level and the full package.** From your plan: "€85,000 to €95,000 including holiday allowance, depending on the level and the full package." Adjust per company with the pay sources. If possible, ask for the budget range first.

**Reasoning**
- The visa floor (about €74,016 a year before holiday allowance, around €80,000 with it) sits close to the median senior Java salary in Amsterdam (Glassdoor figures in your plan: median about €76,000, typical €65,000 to €97,000). Aim at the upper half of the market: staff-level titles, bank senior scales, product companies.
- Compare the **whole package**: base, holiday allowance (8%), bonus, equity, pension, relocation, and the 27% tax-free scheme.
- Roles budgeted under about €80,000 cannot hire you on this route, so ask early to avoid wasted time.

SAY: "I'm looking at €85,000 to €95,000 including holiday allowance, depending on level and the full package. What is the range for this role?"

## 3. Notice period

> **State your real notice period,** and add that a relocation hire usually takes two to three months end to end, so it rarely blocks an offer.

- Say it plainly: "[X weeks or months]".
- Explain flexibility only if it is true (buy-out, early release). Do not promise what your employer has not agreed.
- Timeline from your plan: applications sent now point to offers around February and a start date around April or May (an estimate).

SAY: "My notice period is [X]. With the visa process, a start around [month] is realistic."

## 4. Why the Netherlands, why now

> **Work, family and timing, in 20 to 30 seconds.** A strong tech scene and collaborative teams; you and your spouse can both build careers there; your young children are at the start of their schooling, so the timing is right; you plan to stay long term. The full version is in section 9.2, question 2.

- Keep it to one reason about the work, one about family and one about timing.
- Say the same thing to every recruiter and interviewer. They compare notes.
- Do not give tax or the visa as a reason.

SAY: "My spouse and I both want to grow our careers somewhere we can settle long term. The Netherlands suits us both, with its tech and health-tech sectors, and our young children are at the start of their schooling, so the timing is right."

## 5. Relocation

> **Say when you could move and who moves with you,** then ask about **relocation support** and whether the employer applies for the **27% tax scheme**.

**Facts from your plan (verify before quoting)**
- The 27% scheme (formerly the 30% ruling) is **tax-free 27% of salary from 1 January 2027, for at most five years**. You must have lived more than 150 km from the Dutch border for more than 16 of the 24 months before your first working day, and the employer files the request within four months of your first working day.
- Ask what relocation support includes (flights, temporary housing, shipping, visa fees, help with registration), and who pays the IND fee.
- Be ready to say who relocates with you (partner, children) since dependants affect timing and housing.

SAY: "I could relocate around [month], with [who]. Does the package include relocation support, and do you apply for the 27% tax scheme?"

## 6. Availability

> **Offer interview slots in Dutch morning hours, which are your afternoon.** Dutch office hours (09:00 to 17:00 CET) are 13:30 to 21:30 in India, so a 10:00 CET interview is 14:30 for you.

- Give two or three concrete windows and confirm the time zone in writing ("10:00 CET").
- Expect Dutch offices to be quiet between 25 December and 1 January, so most replies come from Monday 4 January.
- If an interview collides with study time, the interview wins.

SAY: "I'm in India, so mornings in the Netherlands work best, ideally between 09:00 and 13:00 CET. I can do [days] this week."
