# Master plan: 12 weeks, with an 8-week cut

**Mon 28 Dec 2026 to Sun 21 Mar 2027 · about 16 hours a week · every day linked to the questions to study**

<a id="contents"></a>

## Contents

- [The plan on one page](#the-plan-on-one-page)
- [How the ratings set your depth](#how-the-ratings-set-your-depth)
- [Weekly rhythm](#weekly-rhythm)
- [12-week overview](#12-week-overview)
- [8-week version](#8-week-version)
- [Week 1 day by day: Baseline and Java core](#week-1-day-by-day-baseline-and-java-core)
- [Week 2 day by day: Concurrency, JVM, modern Java](#week-2-day-by-day-concurrency-jvm-modern-java)
- [Checkpoints, mocks and coding simulations](#checkpoints-mocks-and-coding-simulations)
- [Mock interview prompt](#mock-interview-prompt)
- [Coding-round ramp and targets](#coding-round-ramp-and-targets)
- [Rules for the whole programme](#rules-for-the-whole-programme)
- [Job-search overlay](#job-search-overlay)
- [Where everything lives](#where-everything-lives)

<a id="the-plan-on-one-page"></a>

## The plan on one page

This plan tells you what to study each day, in what order and how deep. The material is in 14 volumes (V01 Java, V02 Spring, V03 Hibernate, V04 SQL, V05 REST and OpenAPI, V06 Security, V07 design and architecture, V08 distributed systems and platform, V09 system design, V10 AI and agents, V11 Python, V12 behavioural, V13 algorithms, V14 shell). Each volume has notes, questions with short and detailed answers, practice and links.

Weeks 1 and 2 are written day by day. The later weeks are shown at week level, and get day-by-day pages as their volumes are finished. Every day is built from the same blocks, so the pattern below repeats.

**Three ways to use the volumes.** Must have only: the ★★★ questions (fastest). Standard: ★★★ and ★★. Everything: all questions in order. The plan below assumes Standard, with the ★ items in the flex slots and the last week.

<a id="how-the-ratings-set-your-depth"></a>

## How the ratings set your depth

| Rating | Label | How deep to prepare |
|---|---|---|
| ★★★ | Must have | Asked in most senior interviews, or the base for everything else. Prepare in depth: understand the detailed answer, be able to code or draw it, and say the short answer aloud without notes. |
| ★★ | Should have | Asked often, or a likely follow-up. Know the short answer cold and the main trade-offs; skim the detailed answer. |
| ★ | Good to have | A differentiator or an occasional deep dive. Read once and remember the short answer; go deeper only if the job posting or your résumé points there. |

**In hours.** For a ★★★ topic read the notes, read every detailed answer of its ★★★ questions and say every short answer aloud. For ★★ questions say the short answer aloud and skim the detail. ★ questions: read the short answer once. A ★ topic gets one 30-minute pass in a flex slot.

<a id="weekly-rhythm"></a>

## Weekly rhythm

| Day | Time | What |
|---|---|---|
| Mon, Wed, Fri | 2 h | 45 min CODE (V13 algorithms) and 75 min topic study |
| Tue, Thu | 2 h | 75 min notes and detailed answers, 30 min short answers aloud, 15 min flashcards |
| Sat | 4 h | 2 h lab or practice, 45 min weekly quiz, 15 min error log, 60 min flex; every second Saturday a timed coding simulation replaces part of the lab |
| Sun | 2 h | 45 min spaced review, 30 min shell, 45 min mock interview or planning |

That is 16 hours. If you can only study 12 hours a week, keep CODE, the weekly quiz and the ★★★ questions, and stretch the programme to 16 weeks. If you have 8 weeks, use the 8-week version below at about 19 hours a week.

<a id="12-week-overview"></a>

## 12-week overview

| Week | Dates | Focus | Volumes and topics | Algorithms (3 sessions) | Shell (Sunday) | Checkpoint |
|---|---|---|---|---|---|---|
| 1 | 28 Dec to 3 Jan | Baseline and Java core | V01: JV1, JV2, JV6 | Timed baseline; AL1 complexity; AL2 arrays and hashing | SH1 quoting, variables, conditionals | Self-ratings logged; hours re-weighted |
| 2 | 4 Jan to 10 Jan | Concurrency, JVM, modern Java | V01: JV3, JV4, JV5 | AL3 two pointers and sliding window | SH1 loops, functions, exit codes, strict mode | JVQ quiz ≥ 80% · Mock A: Java · Coding sim 1 (live, 45 min) |
| 3 | 11 Jan to 17 Jan | Spring core and Boot; Java tooling; Python starts | V02: SP1, SP2 · V01: JV7 · V11: PY1, PY2, PY3 | AL4 stacks and queues; AL5 binary search | SH2 grep, sed, awk | - |
| 4 | 18 Jan to 24 Jan | Spring web, transactions, testing; JPA basics | V02: SP3, SP4, SP5 · V03: HB1, HB2 | AL6 linked lists and LRU | SH2 find, xargs, sort, uniq, jq | SPQ and JVQ re-quiz ≥ 80% · start applying · Coding sim 2 (60-min assessment) |
| 5 | 25 Jan to 31 Jan | JPA performance, locking; SQL core | V03: HB3, HB4, HB5 · V04: SQ1, SQ2 · V02: SP6, SP7 | AL7 trees, BST, trie | SH3 files, permissions, redirects | - |
| 6 | 1 Feb to 7 Feb | Indexes, plans, isolation, schema design | V04: SQ3, SQ4, SQ5, SQ6 · V03: HB6 · V02: SP8 | AL8 heaps; AL12 intervals and greedy | SH3 processes, signals, cron | Mock B: SQL and JPA · Coding sim 3 (live with follow-up) |
| 7 | 8 Feb to 14 Feb | REST, OpenAPI, Spring Security | V05: RE1 to RE6 · V06: SC2, SC3 | AL9 graphs: BFS and DFS | SH4 curl + jq, openssl certificate check | - |
| 8 | 15 Feb to 21 Feb | Security core; Python intermediate | V06: SC1, SC4 to SC7 · V11: PY4, PY5, PY6 · V04: SQ7, SQ8 | AL9 graphs: topological sort, union-find, Dijkstra | SH5 safe and portable scripting | Mock C: API and security · Coding sim 4 (90-min assessment with SQL) |
| 9 | 22 Feb to 28 Feb | Principles, patterns, architecture, testing | V07: SE1, SE2, SE3, SE6, SE10, SE11 | AL10 backtracking (plain editor from here) | SH4 kubectl, docker, JVM helper scripts | - |
| 10 | 1 Mar to 7 Mar | Distributed systems, Kafka, platform; first designs | V08: SE4, SE5, SE7, SE8, SE12 · V09: first 4 designs | AL11 dynamic programming I | SH6 Linux troubleshooting | Mock D: system design · Coding sim 5 (log-report task) |
| 11 | 8 Mar to 14 Mar | AI and agents; Python for AI | V10: AI1 to AI11 · V11: PY7 to PY11 | AL11 DP II; AL13 concurrency problems | SH4 remaining scripts; SH7, SH8 | Mock E: AI |
| 12 | 15 Mar to 21 Mar | Behavioural, remaining designs, full mock loop | V12: BH1 to BH6 · V09: remaining designs · X1, X3, X4, X5 | AL14 practical tasks; AL16 timed sets; AL17, AL18; redo list | Timed shell exercises | Mock F: full loop with a live coding round · Coding sim 6 (skeleton task and concurrency) |

<a id="8-week-version"></a>

## 8-week version

Drop nothing that is ★★★. Skim the ★ items in two flex slots, do the labs at half length, and run four 40-minute algorithm sessions a week. Simulations in weeks 3, 5, 7 and 8. About 150 hours, or 19 hours a week.

| Week | Focus | Contents |
|---|---|---|
| 1 | Java | V01 JV1 to JV5 (JV6, JV7, JV8 skimmed) · AL1 to AL3 · SH1 |
| 2 | Spring, Hibernate; Python starts | V02 SP1 to SP5 · V03 HB1 to HB4 · V11 PY1 to PY3 · AL4, AL5 · SH2 |
| 3 | SQL, REST and OpenAPI | V04 SQ1 to SQ6 · V05 RE1 to RE5 · AL6, AL7 · SH3 |
| 4 | Security; Python | V06 SC1 to SC6 · V11 PY4 to PY6 · AL8, AL12 · SH4 half |
| 5 | Software engineering | V07 SE1, SE2, SE3, SE6 · V08 SE4, SE5, SE7, SE8 · AL9 · SH5 |
| 6 | System design; AI starts | V09 first 6 designs · V10 AI1 to AI4 · AL10, AL11 · SH6 |
| 7 | AI and agents; behavioural | V10 AI5 to AI8 · V12 BH1 to BH4 · V11 PY7, PY8 · AL13 · X1 |
| 8 | Mocks and revision week | Full mock loop · weak-spot pass · revision pack · AL14, AL16 |

**10 weeks:** use the 12-week plan, make weeks 1 and 2 one week shorter each, and drop two flex slots.

<a id="week-1-day-by-day-baseline-and-java-core"></a>

## Week 1 day by day: Baseline and Java core

Mon 28 Dec to Sun 3 Jan. Volumes: V01: JV1, JV2, JV6. Algorithms: Timed baseline; AL1 complexity; AL2 arrays and hashing. Shell: SH1 quoting, variables, conditionals.

### Mon 28 Dec · 2 h

- [ ] **45 min · CODE.** Baseline, cold. In a plain editor with no autocomplete and no notes, solve [AL2.2](V13-algorithms.md#al2-2) and [AL3.5](V13-algorithms.md#al3-5) in 45 minutes in total. Write down your minutes, where you stalled and whether each passed in the coding log (02-tracker.md). Then read the solutions.
- [ ] **15 min · DIAG.** Diagnostic. In the tracker, rate every topic from 1 (never used) to 5 (could teach it). Mark the three weakest per volume: they get extra time from week 4.
- [ ] **60 min · STUDY.** Read the notes of [JV1 · Language core and OOP traps](V01-java.md#jv1). Cover the answers and say the short answer of each [JV1.1](V01-java.md#jv1-1), [JV1.3](V01-java.md#jv1-3), [JV1.4](V01-java.md#jv1-4), [JV1.7](V01-java.md#jv1-7), [JV1.9](V01-java.md#jv1-9), [JV1.11](V01-java.md#jv1-11) aloud. Mark the ones you could not answer.

### Tue 29 Dec · 2 h

- [ ] **75 min · STUDY.** Read the detailed answers of the questions you missed, then the detailed answers of [JV1.5](V01-java.md#jv1-5), [JV1.6](V01-java.md#jv1-6), [JV1.8](V01-java.md#jv1-8), [JV1.10](V01-java.md#jv1-10), [JV1.12](V01-java.md#jv1-12), [JV1.13](V01-java.md#jv1-13), [JV1.16](V01-java.md#jv1-16).
- [ ] **30 min · ALOUD.** Say the short answers of [JV1.1](V01-java.md#jv1-1), [JV1.3](V01-java.md#jv1-3), [JV1.4](V01-java.md#jv1-4), [JV1.7](V01-java.md#jv1-7), [JV1.9](V01-java.md#jv1-9), [JV1.11](V01-java.md#jv1-11) aloud again, in order, without looking.
- [ ] **15 min · CARDS.** Copy the short answer of every question you missed onto a flashcard (paper or Anki).

### Wed 30 Dec · 2 h

- [ ] **45 min · CODE.** Read the notes of [AL1 · Complexity and collection costs](V13-algorithms.md#al1), then answer [AL1.1](V13-algorithms.md#al1-1), [AL1.3](V13-algorithms.md#al1-3), [AL1.4](V13-algorithms.md#al1-4), [AL1.6](V13-algorithms.md#al1-6) aloud. Build the cost table of Java collections from memory on paper.
- [ ] **75 min · STUDY.** Read the notes of [JV2 · Collections and streams](V01-java.md#jv2). Say the short answers of [JV2.1](V01-java.md#jv2-1), [JV2.2](V01-java.md#jv2-2), [JV2.3](V01-java.md#jv2-3), [JV2.4](V01-java.md#jv2-4), [JV2.7](V01-java.md#jv2-7), [JV2.8](V01-java.md#jv2-8) aloud, then read their detailed answers.

### Thu 31 Dec · 2 h

- [ ] **75 min · STUDY.** Finish [JV2.1](V01-java.md#jv2-1), [JV2.2](V01-java.md#jv2-2), [JV2.3](V01-java.md#jv2-3), [JV2.4](V01-java.md#jv2-4), [JV2.7](V01-java.md#jv2-7), [JV2.8](V01-java.md#jv2-8), [JV2.10](V01-java.md#jv2-10), [JV2.11](V01-java.md#jv2-11), [JV2.12](V01-java.md#jv2-12) and read [JV2.5](V01-java.md#jv2-5), [JV2.6](V01-java.md#jv2-6), [JV2.9](V01-java.md#jv2-9), [JV2.13](V01-java.md#jv2-13), [JV2.14](V01-java.md#jv2-14).
- [ ] **30 min · ALOUD.** Say the short answers of all [JV2.1](V01-java.md#jv2-1), [JV2.2](V01-java.md#jv2-2), [JV2.3](V01-java.md#jv2-3), [JV2.4](V01-java.md#jv2-4), [JV2.7](V01-java.md#jv2-7), [JV2.8](V01-java.md#jv2-8), [JV2.10](V01-java.md#jv2-10), [JV2.11](V01-java.md#jv2-11), [JV2.12](V01-java.md#jv2-12) aloud, in order, without looking.
- [ ] **15 min · CARDS.** Flashcards for every miss, then review the JV1 cards.

### Fri 1 Jan · 2 h

- [ ] **45 min · CODE.** Re-solve [AL2.1](V13-algorithms.md#al2-1) and [AL2.2](V13-algorithms.md#al2-2) in Java without looking (target 10 and 20 minutes), then solve [AL2.3](V13-algorithms.md#al2-3) fresh. Write the Python version of one of them.
- [ ] **75 min · STUDY.** Read the notes of [JV6 · I/O, time, reflection and serialisation](V01-java.md#jv6), then [JV6.1](V01-java.md#jv6-1), [JV6.2](V01-java.md#jv6-2) and [JV6.3](V01-java.md#jv6-3), [JV6.4](V01-java.md#jv6-4), [JV6.5](V01-java.md#jv6-5), [JV6.6](V01-java.md#jv6-6) (BigDecimal for money and java.time come up often).

### Sat 2 Jan · 4 h

- [ ] **120 min · LAB.** Katas [JV8.1](V01-java.md#jv8-1) to [JV8.4](V01-java.md#jv8-4), then [JV8.5](V01-java.md#jv8-5) (LRU cache). For each: attempt it for the target time without looking, then compare with the solution, then try the follow-up.
- [ ] **45 min · QUIZ.** Weekly quiz. Against the clock, say the short answers of every 3-star question of JV1, JV2 and JV6. Score 2 for correct without notes, 1 for partly, 0 for missed. Target 80% of the maximum.
- [ ] **15 min · LOG.** Error log. For every miss write the cause: did not know, forgot, mixed up, or ran out of time.
- [ ] **60 min · FLEX.** Catch up, or read the 2-star and 1-star questions of JV1 and JV2 that you have not read yet.

### Sun 3 Jan · 2 h

- [ ] **45 min · REVIEW.** Spaced review: the 3-star short answers of JV1 and JV2 once more, then the cards you missed.
- [ ] **30 min · SHELL.** Read the notes of [SH1 · Bash fundamentals](V14-shell.md#sh1) and run the scripts of [SH1.2](V14-shell.md#sh1-2), [SH1.6](V14-shell.md#sh1-6), [SH1.7](V14-shell.md#sh1-7), [SH1.12](V14-shell.md#sh1-12) on your machine. Note: macOS ships bash 3.2, so some features need Linux (the text says which).
- [ ] **45 min · PLAN.** Plan week 2. Update the tracker: hours spent, self-ratings, the three things you would cut if you fell behind.

*Week 1 total: 16 h 00 min.*

<a id="week-2-day-by-day-concurrency-jvm-modern-java"></a>

## Week 2 day by day: Concurrency, JVM, modern Java

Mon 4 Jan to Sun 10 Jan. Volumes: V01: JV3, JV4, JV5. Algorithms: AL3 two pointers and sliding window. Shell: SH1 loops, functions, exit codes, strict mode.

### Mon 4 Jan · 2 h

- [ ] **45 min · CODE.** Read the notes of [AL3 · Two pointers and sliding window](V13-algorithms.md#al3) (two pointers vs window). Solve [AL3.1](V13-algorithms.md#al3-1), [AL3.2](V13-algorithms.md#al3-2), then [AL3.3](V13-algorithms.md#al3-3) (3Sum).
- [ ] **75 min · STUDY.** Read the notes of [JV3 · Concurrency](V01-java.md#jv3). Say the short answers of [JV3.2](V01-java.md#jv3-2), [JV3.3](V01-java.md#jv3-3), [JV3.6](V01-java.md#jv3-6), [JV3.7](V01-java.md#jv3-7) aloud.

### Tue 5 Jan · 2 h

- [ ] **75 min · STUDY.** Read the detailed answers of [JV3.2](V01-java.md#jv3-2), [JV3.3](V01-java.md#jv3-3), [JV3.6](V01-java.md#jv3-6), [JV3.7](V01-java.md#jv3-7), then [JV3.8](V01-java.md#jv3-8), [JV3.9](V01-java.md#jv3-9), [JV3.10](V01-java.md#jv3-10), [JV3.11](V01-java.md#jv3-11).
- [ ] **30 min · ALOUD.** Say the short answers of [JV3.2](V01-java.md#jv3-2), [JV3.3](V01-java.md#jv3-3), [JV3.6](V01-java.md#jv3-6), [JV3.7](V01-java.md#jv3-7), [JV3.8](V01-java.md#jv3-8), [JV3.9](V01-java.md#jv3-9), [JV3.10](V01-java.md#jv3-10), [JV3.11](V01-java.md#jv3-11) aloud without looking.
- [ ] **15 min · CARDS.** Flashcards for every miss.

### Wed 6 Jan · 2 h

- [ ] **45 min · CODE.** Solve [AL3.4](V13-algorithms.md#al3-4) and re-solve [AL3.5](V13-algorithms.md#al3-5) without looking; then attempt [AL3.7](V13-algorithms.md#al3-7) (minimum window, hard).
- [ ] **75 min · STUDY.** Finish [JV3.2](V01-java.md#jv3-2), [JV3.3](V01-java.md#jv3-3), [JV3.6](V01-java.md#jv3-6), [JV3.7](V01-java.md#jv3-7), [JV3.8](V01-java.md#jv3-8), [JV3.9](V01-java.md#jv3-9), [JV3.10](V01-java.md#jv3-10), [JV3.11](V01-java.md#jv3-11), [JV3.14](V01-java.md#jv3-14), [JV3.15](V01-java.md#jv3-15), [JV3.17](V01-java.md#jv3-17) and read [JV3.1](V01-java.md#jv3-1), [JV3.5](V01-java.md#jv3-5), [JV3.12](V01-java.md#jv3-12), [JV3.13](V01-java.md#jv3-13), [JV3.16](V01-java.md#jv3-16), [JV3.19](V01-java.md#jv3-19), [JV3.20](V01-java.md#jv3-20), [JV3.21](V01-java.md#jv3-21).

### Thu 7 Jan · 2 h

- [ ] **75 min · STUDY.** Read the notes of [JV4 · JVM and performance](V01-java.md#jv4), then [JV4.1](V01-java.md#jv4-1), [JV4.2](V01-java.md#jv4-2), [JV4.3](V01-java.md#jv4-3), [JV4.4](V01-java.md#jv4-4), [JV4.7](V01-java.md#jv4-7) (memory areas, GC, leak hunting, container limits).
- [ ] **30 min · ALOUD.** Say the short answers of [JV4.1](V01-java.md#jv4-1), [JV4.2](V01-java.md#jv4-2), [JV4.3](V01-java.md#jv4-3), [JV4.4](V01-java.md#jv4-4), [JV4.7](V01-java.md#jv4-7) aloud without looking.
- [ ] **15 min · CARDS.** Flashcards for every miss.

### Fri 8 Jan · 2 h

- [ ] **45 min · CODE.** Write the Python solutions of [AL3.3](V13-algorithms.md#al3-3) and [AL3.5](V13-algorithms.md#al3-5) from memory, then compare with the book.
- [ ] **75 min · STUDY.** Read the notes of [JV5 · Java 17 to 25](V01-java.md#jv5), then [JV5.1](V01-java.md#jv5-1), [JV5.2](V01-java.md#jv5-2), [JV5.3](V01-java.md#jv5-3), [JV5.4](V01-java.md#jv5-4), [JV5.6](V01-java.md#jv5-6) and [JV5.5](V01-java.md#jv5-5), [JV5.7](V01-java.md#jv5-7), [JV5.8](V01-java.md#jv5-8).

### Sat 9 Jan · 4 h

- [ ] **45 min · SIM.** Coding simulation 1 (live, 45 minutes). Pick two problems you have not solved yet from AL2 and AL3. Think aloud as if someone listened, write the code in a plain editor, test it, state the complexity. Score yourself 1 to 5 on correctness, complexity, code quality, testing and communication; log it.
- [ ] **75 min · LAB.** Katas [JV8.16](V01-java.md#jv8-16) to [JV8.19](V01-java.md#jv8-19) (counter, producer-consumer, parallel sum, CompletableFuture fan-out).
- [ ] **45 min · QUIZ.** Take the [JVQ · Self-check quiz](V01-java.md#jvq) cold, then mark it. Target 80%. Re-read the answers of every miss.
- [ ] **15 min · LOG.** Error log.
- [ ] **60 min · FLEX.** Read [JV4.5](V01-java.md#jv4-5), [JV4.6](V01-java.md#jv4-6), [JV4.8](V01-java.md#jv4-8), [JV4.9](V01-java.md#jv4-9), [JV4.10](V01-java.md#jv4-10), [JV4.11](V01-java.md#jv4-11), [JV4.12](V01-java.md#jv4-12) and [JV3.4](V01-java.md#jv3-4), [JV3.18](V01-java.md#jv3-18); or catch up.

### Sun 10 Jan · 2 h

- [ ] **45 min · MOCK.** Mock A: Java. Ask an AI assistant to interview you for 30 minutes on JV1 to JV5 using the prompt in the section "Mock interview prompt" below, then 15 minutes to read its notes on your weakest answers.
- [ ] **30 min · SHELL.** Finish [SH1.2](V14-shell.md#sh1-2), [SH1.6](V14-shell.md#sh1-6), [SH1.7](V14-shell.md#sh1-7), [SH1.12](V14-shell.md#sh1-12) and [SH1.1](V14-shell.md#sh1-1), [SH1.3](V14-shell.md#sh1-3), [SH1.4](V14-shell.md#sh1-4), [SH1.5](V14-shell.md#sh1-5), [SH1.8](V14-shell.md#sh1-8), [SH1.9](V14-shell.md#sh1-9), [SH1.10](V14-shell.md#sh1-10), [SH1.11](V14-shell.md#sh1-11), [SH1.13](V14-shell.md#sh1-13), [SH1.15](V14-shell.md#sh1-15): loops, functions, exit codes, strict mode, trap.
- [ ] **45 min · REVIEW.** Spaced review of JV1 to JV5 cards, then plan week 3 (Spring and Python).

*Week 2 total: 16 h 00 min.*

<a id="checkpoints-mocks-and-coding-simulations"></a>

## Checkpoints, mocks and coding simulations

- **Weekly quiz (Saturday).** Say the short answers of the ★★★ questions you studied that week against the clock. Score 2 for correct without notes, 1 for partly, 0 for a miss. Target 80% of the maximum. Below 60%: repeat the week before moving on.
- **Topic quiz.** Each volume ends in a self-check quiz of 20 questions. Take it cold at the end of the volume, then again a week later.
- **Coding simulations (every second Saturday, six in 12 weeks).** Plain editor, no autocomplete. Week 2: live round, 45 minutes. Week 4: 60-minute online assessment. Week 6: live round with a follow-up. Week 8: 90-minute assessment with a SQL query. Week 10: practical task (log report). Week 12: skeleton project plus a concurrency task. Score each 1 to 5 on correctness, complexity, code quality, testing and communication, and log it.
- **Mocks (Sundays).** A: Java (week 2). B: SQL and JPA (week 6). C: API and security (week 8). D: system design (week 10). E: AI (week 11). F: the full loop with a live coding round (week 12). Use the prompts below with an AI assistant, or a friend with the question list.

<a id="mock-interview-prompt"></a>

## Mock interview prompt

Paste this into an AI assistant, replace the topic, and answer aloud or in writing:

```text
You are a senior engineer interviewing me for a senior backend role at a Dutch company. The topic is: <TOPIC>.
Ask one question at a time. Start at medium difficulty and adapt to my answers. After each answer give a grade from 0 to 3
(0 wrong, 1 partly right, 2 good, 3 excellent), one line on what was missing, and then ask the next question.
Do not give hints unless I ask. After 10 questions, list my scores and my three weakest sub-topics.
```

For a coding simulation use this instead:

```text
Act as the interviewer in a 45-minute live coding round. Give me one medium problem, answer my clarifying questions, and let me think aloud.
Give a small hint only if I am stuck for three minutes. Ask for the complexity and for test cases. At the end score me from 1 to 5 on
correctness, complexity, code quality, testing and communication, and tell me the one thing to improve.
```

<a id="coding-round-ramp-and-targets"></a>

## Coding-round ramp and targets

These targets are mine, chosen to be demanding but realistic; they are not industry figures.

- Weeks 1 to 4: learn each pattern untimed. Easy problems in 15 minutes or less, medium in 40 minutes or less (hints allowed).
- Weeks 5 to 8: medium problems on a known pattern in 30 minutes or less, unaided. Re-solve every failure blind after 2, 7 and 21 days.
- Weeks 9 to 12: plain editor. Two mediums in 60 minutes; at least 70% pass on unseen mediums; communication score of 4 or more in the last two simulations.

<a id="rules-for-the-whole-programme"></a>

## Rules for the whole programme

- **Say it before you read it.** For every question, say the short answer aloud first. Mark the misses.
- **One error log.** Every miss gets a cause and a flashcard with the short answer.
- **Spaced review.** Say the ★★★ short answers again 1, 3, 7 and 21 days after you first learn them.
- **An interview replaces study.** If a recruiter call or interview lands in your study time, it replaces that day's topic block first. Protect CODE and the labs. Dutch office hours (09:00 to 17:00 CET) are 13:30 to 21:30 in India, so this will happen.
- **Never carry more than one day of backlog.** Drop it instead. Cut ★ items first, then the detailed answers of ★★ questions. Never cut ★★★ short answers or CODE sessions.
- **Use only your own work for stories**: no employer code, names or data.

<a id="job-search-overlay"></a>

## Job-search overlay

The job-search playbook, recruiter-screen answers and visa facts stay in the 4-week plan: [interview-prep-plan-netherlands.md](../interview-prep-plan-netherlands.md), section 10, and the earlier [interview answers](../interview-answers-netherlands.md). Suggested timing for this longer programme: start applying in week 4, take the first interviews as practice from week 6, and keep your top-choice employers for weeks 9 to 12. Loops at some employers take four to six weeks, so applying early keeps the end of the programme free for interviews.

<a id="where-everything-lives"></a>

## Where everything lives

- [00-start-here](00-start-here.md): the map, the master topic index and how to use the documents.
- [02-tracker.md](02-tracker.md): checklist, self-ratings, spaced-review calendar, coding log and error log.
- [03-keyword-index](03-keyword-index.md): every keyword with links to the questions.
- [05-revision-pack](05-revision-pack.md): the one-week pack (seven-day plan, cheat sheets, must-know short answers, gotchas) and [05-anki-must-know.tsv](05-anki-must-know.tsv) for flashcards.
- The volumes: [V01](V01-java.md), [V13](V13-algorithms.md), [V14](V14-shell.md).
