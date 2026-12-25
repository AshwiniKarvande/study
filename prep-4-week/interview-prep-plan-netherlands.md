# Interview prep plan: senior and staff backend roles in the Netherlands

Prepared Friday 18 December 2026. Runs Saturday 19 December 2026 to Friday 15 January 2027: 28 days, 104 hours.

Updated the same day with what you added afterwards. The résumés now name Kubernetes and your cloud experience (mostly private cloud, a little Google Cloud, AWS at Incedo). Kubernetes and Kafka are treated as a refresh. AI security, including how to review AI-written code, is now its own track (section 7.5). The total is still 104 hours.

Tick the boxes as you go. All times are in minutes. Every resource is free unless marked.

## Contents

1. The plan on one page
2. What the Dutch market asks for
3. Before Day 1 (tonight)
4. How each day works
5. Day-by-day schedule
6. The project you build: `orderflow`
7. The AI track in detail
8. Question banks
9. Behavioural interviews
10. Job search playbook
11. After week 4
12. Sources and link notes

---

## 1. The plan on one page

**Goal.** Be ready for recruiter screens from Monday 4 January and technical rounds from about Monday 11 January, for senior or staff backend roles (architect as the fallback) at Dutch employers that can sponsor your visa. Alongside that, build working AI skills: use AI well and safely, review what it writes, build AI features in Java, and train a small model yourself.

**What I assumed** (you answered "defaults"):

- First choice is senior or staff backend engineer; architect is second.
- Nothing is booked yet, and you start applying this week.
- You stay a backend engineer who is strong with AI. This is not a move to ML engineer roles.
- You have worked with Kubernetes and distributed cloud platforms, and you used Kafka a little in the past (your correction on 18 December). Your cloud experience is mostly private cloud, with a little Google Cloud at Broadcom and AWS at Incedo. Algorithms are rusty.
- You study seven days a week, four hours a day, with a two-hour day each Friday.
- Free resources only, with model training on free Colab or Kaggle GPUs.
- You hold an Indian passport, need sponsorship, interview in English, and prefer Amsterdam but accept anywhere in the Netherlands.

**Timing.** Monday 4 January is 16 study days away, so the four weeks overlap with interviewing by design. Weeks 1 and 2 cover what a first technical round tests. Weeks 3 and 4 add cloud, mock interviews and model training while screens are running.

**Where the 104 hours go**

| Track | Tag | Hours | Share |
|---|---|---|---|
| Coding and algorithms | CODE | 18 h 30 | 17.8% |
| Java and Spring | JAVA | 9 h 45 | 9.4% |
| Distributed systems, Kafka, data | DIST | 5 h 45 | 5.5% |
| System design and low-level design | DESIGN | 9 h 15 | 8.9% |
| Docker, Kubernetes, cloud, observability | PLAT | 10 h 45 | 10.3% |
| AI: using it well | AI-USE | 3 h 35 | 3.4% |
| AI: security and reviewing AI-written code | AI-SEC | 3 h 45 | 3.6% |
| AI: building features in Java | AI-BUILD | 10 h 30 | 10.1% |
| AI: training models from zero | AI-TRAIN | 13 h 45 | 13.2% |
| Job search, behavioural, review | JOB | 18 h 25 | 17.7% |
| **Total** | | **104 h** | **100%** |

The four AI tracks total 31 h 35, about 30% of the plan. The AI security track was added on 18 December: 2 h 45 of it was re-cut from AI-USE blocks and one hour came from AI-TRAIN. Security work also sits inside the AI-BUILD labs on Days 9, 10 and 11. Shares are rounded.

**The four weeks**

| Week | Dates | Focus | AI focus | Ends with |
|---|---|---|---|---|
| 1 | Sat 19 – Fri 25 Dec | Java, concurrency, JVM, Spring, security, testing | Using AI well and safely; first review of AI-written code; first LLM calls from Java | 15 applications sent; a tested Spring Boot service |
| 2 | Sat 26 Dec – Fri 1 Jan | Kafka, consistency patterns, Kubernetes, data, first designs | Retrieval, tools, MCP, evaluation, attack tests | 30 applications sent; services on Kubernetes; a demo-ready assistant |
| 3 | Sat 2 – Fri 8 Jan | Cloud, observability, three more designs, behavioural | Machine learning from zero, up to a fine-tuned classifier | Recruiter screens under way; five designs done |
| 4 | Sat 9 – Fri 15 Jan | Mock interviews, timed assessments, troubleshooting | Fine-tune a small LLM, serve it, compare options; review drill and threat model | Four mocks done; a model you trained inside your project |

**Three facts that shape everything**

1. **The visa sets a salary floor.** From 1 January 2027 a highly skilled migrant aged 30 or over must earn at least €6,168 gross a month. That is €74,016 a year before the 8% holiday allowance, or about €80,000 with it. Only an employer on the IND register of recognised sponsors can apply. Roles budgeted below that cannot hire you.
2. **A timed coding assessment is the first gate** at Booking.com and Adyen. This is why coding gets the most hours of any single track.
3. **Kafka, Kubernetes and a cloud platform appear in most of the postings sampled.** Your résumés now name Kubernetes, private cloud and Google Cloud from Broadcom, and AWS from Incedo. They do not yet name Kafka, which you have used a little. Azure, the cloud these postings name most, is the one you have not used. Weeks 2 and 3 refresh Kubernetes and Kafka with labs and map the clouds you know to Azure.

---

## 2. What the Dutch market asks for

### 2.1 State of the market (December 2026)

- **Cooling, not collapsing.** Statistics Netherlands (CBS) counted 375,000 open vacancies at the end of September 2026. The information and communication sector had 48 vacancies per 1,000 jobs, down from 91 in early 2022.
- **Developers are still short.** The public employment service (UWV) rated ICT occupations tight or very tight in 34 of 35 labour-market regions in the first quarter of 2026. Three in four employers that struggle to fill ICT roles blame missing professional knowledge, so fit matters more than volume.
- **The mix is moving toward AI.** In tre plus's November 2026 monitor of 964 developer roles at 333 mostly small and mid-sized Dutch companies, AI roles were 12.2% and the only category that grew (+10.4% against October at the same companies). Back end was 11.0% (−8.3%) and full stack 7.6% (−20.0%). "Senior" appeared in 19.2% of titles and "junior" in 2.2%. About 64% of roles were in the Randstad.
- **Expectations are shifting.** A Dutch market analysis from October 2026 expects employers to look for people who can design systems, judge AI-written code and explain why something is secure, and expects less demand for people who only turn tickets into code.

The tre plus figures and the analysis come from staffing and recruitment firms, so treat them as indicative. CBS and UWV are the official sources, quoted here through secondary reports.

**What this means for you.** A senior backend profile with real AI skills is the combination the market is moving toward. Because employers hire on fit, the technologies named in a posting need to be visible on your résumé and in your answers.

### 2.2 What postings ask for

These came from job aggregators on 18 December 2026. I could not confirm posting dates, and at least two (the ING role and one agency listing) are no longer online. Read the table as a picture of what these employers ask for, and check current openings on each careers site.

| Employer and role | What the posting asks for |
|---|---|
| ABN AMRO, senior Java developer, Amsterdam | 10+ years of Java; Java 8/17, Spring Boot, JPA, MapStruct, REST and SOAP; Docker, AKS and other Azure services; Kafka as a plus |
| ING, senior Java dev engineer, Amsterdam (no longer online) | Java, Spring Boot, monitoring with Grafana and ELK; Kafka, Kubernetes or OpenShift, and Azure DevOps as pluses |
| Rabobank, software engineer Java 21+, Utrecht | Java 21+, Spring Boot, REST, Kafka, SQL or NoSQL; a second Rabobank squad asks for 2–4 years of Kubernetes and Linux |
| Kadaster, senior backend engineer, Apeldoorn | Java and Spring Boot APIs, OpenAPI, jOOQ, Kubernetes on Azure |
| Agency listings for senior backend, Amsterdam | Kotlin or Java, Spring Boot or Quarkus, Kafka, Kubernetes, a cloud platform, event-driven microservices; 6–8+ years; €75,000–€100,000 |

Patterns in this sample:

- Java and Spring Boot are the constant. Your stack (JPA, MapStruct, REST, SOAP, OpenAPI) matches the bank postings closely.
- Kafka and Kubernetes are either required or a plus in most of them.
- Azure is the cloud named most often, mainly by banks and government.
- Kotlin sits beside Java in several Amsterdam listings.
- Some roles require Dutch, and some state that they do not sponsor visas. One analysis found that fewer than 2% of ads mention sponsorship at all, so ask early.

### 2.3 Visa and pay

| Item | Fact |
|---|---|
| Salary criterion 2027, age 30 or over | €6,168 gross a month without holiday pay (IND, updated 16 December 2026). That is €74,016 a year, or about €80,000 with the 8% holiday allowance. |
| Other conditions | An employment contract with a recognised sponsor, and a salary in line with the market rate. |
| Who applies | Only the recognised sponsor. You cannot apply yourself. |
| Decision time | The IND must decide within 90 days. Secondary sources commonly quote about two weeks for recognised sponsors. |
| Fee | €423 in 2026, rising 3.6% in 2027. Ask who pays it. |
| Expat tax scheme (formerly the 30% ruling) | 27% of salary tax-free from 1 January 2027, for at most five years. You must have lived more than 150 km from the Dutch border for more than 16 of the 24 months before your first working day. The employer files the request within four months of your first working day. |
| Salary norm for the tax scheme | €50,436 from 2027 on the government's business portal. Tax advisers quote an indexed figure of €53,887. A salary that clears the visa criterion clears either figure in most cases; ask the employer's payroll to confirm. |
| Market pay, senior Java, Amsterdam | Glassdoor: median about €76,000, typical range €65,000–€97,000. A related Glassdoor page for Java software engineers shows about €85,500, range €75,500–€112,250. Agency listings quote €75,000–€100,000. |

**The consequence.** Your visa floor sits at about the median senior Java salary. Aim at the upper half of the market: staff-level titles, the senior scales at banks, and product companies.

### 2.4 How the interviews run

These descriptions come from prep sites and candidate posts, not from the companies. Treat them as indicative.

**Booking.com.** Four to five rounds over four to six weeks:

- A HackerRank assessment: three questions in 90 minutes.
- A recruiter screen of about 30 minutes.
- Live coding at medium difficulty. Reported tasks are practical, such as turning JSON logs of payments and bookings into a report with follow-up requirements, or building an insertion-based cache.
- A system design round of 45–60 minutes for senior candidates. Reported prompts: a reservation system (how do you prevent a double booking?), a notification service, and fraud detection for a pay-later feature that uses a third-party API.
- A behavioural round with the hiring manager.

**Adyen.** Five to six rounds over four to six weeks:

- A recruiter screen.
- A timed HackerRank assessment. The Amsterdam version reportedly runs about three hours: around three SQL queries, a skeleton Java project to finish until its tests pass, and one algorithm or concurrency task.
- A one-hour review of your submission with two engineers. They push on complexity, data-structure choices, thread safety and Java fundamentals. A thread-safe LRU cache is a common question.
- A system design round.
- One or two leadership rounds scored against the "Adyen Formula".

Reported rejection reasons at Adyen include shallow concurrency answers and an unclear personal contribution.

**Banks and mid-sized employers.** The usual pattern, which varies by team, is a recruiter call, one or two technical conversations about Java, Spring and your past systems (sometimes with a take-home or pair-programming exercise), a design or architecture discussion, and a manager or culture round.

### 2.5 Your profile against these requirements

| Requirement | Your evidence today | Gap | Where the plan covers it |
|---|---|---|---|
| Java 17 or 21+, Spring Boot | 17+ years; your service at Broadcom builds on Spring Boot 4.2 and a JDK 25 image | Versions not stated on the résumé; newer language features | Days 2–6, 23, 24 |
| Concurrency depth | Race-condition and post-commit fixes | Fluency under questioning | Days 3, 20, 24 |
| Kafka, event-driven design | A little Kafka in the past; post-commit async; outbox named as a future option | Not on the résumé; depth on ordering, rebalancing and delivery guarantees | Days 8, 10, 13, 25 |
| Kubernetes | Your service is deployed with Helm as multiple replicas with probes and resource limits (now on the résumé) | Writing manifests and charts yourself; explaining and debugging under questioning | Days 9, 13, 26 |
| Cloud platform | Mostly private cloud and a little Google Cloud at Broadcom; AWS at Incedo (now on the résumé) | Azure, which the bank postings name most; current AWS service names | Day 15 |
| Observability | Micrometer, Prometheus, Splunk, trace ID | Grafana, OpenTelemetry | Day 18 |
| SQL and NoSQL | PostgreSQL, Oracle, Redis | Query plans under questioning; choosing NoSQL | Day 12 |
| CI/CD | Jenkins, TeamCity, quality gates | GitHub Actions, GitOps vocabulary | Day 18 |
| Timed coding | None recent | Speed | Every day |
| System design interview | Real design work and documents | The interview format | Days 11, 13, 16, 20, 23, 27 |
| AI skills | Daily Claude Code use with guardrails | Building LLM features; training basics | AI blocks every day |
| AI security | Guardrails named on the résumé: human review, tests, static analysis, security scans | Rules you can state; a method for reviewing AI-written code; threats to LLM features | Days 4, 7, 9–11, 24, 26 |
| Kotlin | None | Appears beside Java in some listings | Section 11 |

---

## 3. Before Day 1 (tonight, about 30 minutes)

- [ ] **Fix the résumés.**
  - Versions 02 and 05 still contain `[tenants migrated / downtime / incidents]`. Fill in real numbers or delete the sentence.
  - Lead with 02 for staff roles and 01 for senior roles. Keep 03 for architect roles.
  - State the Java and Spring Boot versions you use at work. Postings ask for Java 17 or 21+. Your service's build file shows Spring Boot 4.2 and its container image is JDK 25.
  - Kubernetes is now in all five versions (added 18 December from your service's Helm chart and deployment files). Read each new line and delete anything that is not your own work, because interviewers will ask about every word of it.
  - Cloud is now in the skills section of all five versions: private cloud and some Google Cloud at Broadcom, AWS at Incedo. Add one line under each role saying what you used each for.
  - Add Kafka under the role where you used it, with one line on what you did. Week 2 then adds deeper Kafka as project experience, labelled as such.
  - Add one line under the header: "Relocating to the Netherlands; requires highly skilled migrant sponsorship."
  - Keep each version to two pages and export it as PDF.
- [ ] **Set LinkedIn** to open to work for recruiters only, with the Netherlands as a location preference.
- [ ] **Use a personal machine, network and accounts** for everything in this plan. The labs install Docker, Ollama and Kubernetes tools, and the project goes on your own GitHub. The network this plan was written on also blocks huggingface.co, which the training labs need.

---

## 4. How each day works

A full day has four blocks that add up to 240 minutes. Fridays are 120 minutes.

| Block | What it is |
|---|---|
| CODE | Timed problem solving in plain Java, thinking aloud, with no AI help |
| Core block (JAVA, DIST, DESIGN or PLAT) | One topic: revise it, then build or design something |
| AI block (AI-USE, AI-SEC, AI-BUILD or AI-TRAIN) | Using AI, using it safely and reviewing what it writes, building with it, or training models |
| JOB | The close-out: 15 minutes of flashcards and a log entry, 15 minutes of applications and recruiter replies |

Rules:

- **Do CODE first**, while you are fresh. Stop at the time limit, read a solution, and put the problem on a redo list.
- **Every core block ends with something you made**: code, a diagram, or a page of notes. Reading alone does not count.
- **Make one flashcard for each thing you got wrong.** Review the deck in the close-out.
- **An interview replaces study.** When a call lands in your study time, it replaces that day's CODE block first, then the AI block. Dutch office hours (09:00–17:00 CET) are 13:30–21:30 in India, so this will happen often.
- **If you fall behind**, protect CODE, DESIGN and the labs. Cut videos first, then AI-TRAIN, which can move past week 4 with the least harm. Never carry more than one day of backlog; drop it.
- **Paste current documentation when you ask AI for help.** The labs use versions current in December 2026 (Java 25, Spring Boot 4.2, Spring AI 2.1), and assistants often describe older APIs.
- **Review what AI writes for the labs.** From Day 7, give every AI-written lab change the first three review steps in section 7.5 (scope, tests, run it yourself) before you commit it.

---

## 5. Day-by-day schedule

### Week 1 · 19–25 December · Sharpen the core, start applying

#### Day 1 · Sat 19 Dec · Set up, baseline, first applications

- [ ] **JOB, 100 min.** Finish the résumé fixes from section 3. Shortlist 20 employers (section 10.2) and check each against the [IND register of recognised sponsors](https://ind.nl/en/public-register-recognised-sponsors). Send your first 5 applications and start the tracker (section 10.5).
- [ ] **PLAT, 60 min.** Install JDK 25, an IDE, Docker, [kind](https://kind.sigs.k8s.io/docs/user/quick-start/), kubectl, Helm, Python 3.12 or later, [Ollama](https://ollama.com/library), and the three scanners used from Day 7 ([Semgrep](https://semgrep.dev/docs/getting-started/quickstart), [Trivy](https://github.com/aquasecurity/trivy) and [gitleaks](https://github.com/gitleaks/gitleaks)). Create a GitHub repository named `orderflow`. Prove the tools work: run `kind create cluster`, then delete it.
- [ ] **CODE, 45 min.** Baseline, timed, no help: LC 1 Two Sum and LC 49 Group Anagrams in Java. Record your time and where you stalled.
- [ ] **AI-USE, 35 min.** Pull one chat model that fits your RAM (3–4 billion parameters, tagged "tools" in the Ollama library) and one embedding model. Read section 7.1 and write your three rules for using AI during this plan.

*Done when: the tools run, 5 applications are out, and your baseline is written down.*

#### Day 2 · Sun 20 Dec · Modern Java and the first service

- [ ] **CODE, 45 min.** Arrays and hashing: LC 238 Product of Array Except Self, LC 128 Longest Consecutive Sequence.
- [ ] **JAVA, 105 min.** Java 17 to 25 in practice. Write one file that uses records, sealed interfaces, pattern matching for `switch`, record patterns, text blocks, sequenced collections, stream gatherers, virtual threads and scoped values. Then generate `order-service` at [start.spring.io](https://start.spring.io/) (Spring Boot 4.2, Java 25, Web, Data JPA, PostgreSQL, Liquibase, Actuator) with `POST /orders` and `GET /orders/{id}` on PostgreSQL in Docker Compose. Know that 25 is the current long-term-support release and what 27 changed (G1 as the default collector everywhere, compact object headers by default, post-quantum key exchange in TLS 1.3). Resources: [dev.java](https://dev.java/learn/), the [JDK 21](https://openjdk.org/projects/jdk/21/) and [JDK 25](https://openjdk.org/projects/jdk/25/) feature lists, [Java Almanac](https://javaalmanac.io/).
- [ ] **AI-USE, 75 min.** How language models work: watch Karpathy's one-hour [Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g). Then define these in your own words: token, context window, temperature, hallucination, system prompt, tool call, embedding, fine-tuning.
- [ ] **JOB, 15 min.** Send 3 applications and log the day.

*Done when: `order-service` stores and returns an order.*

#### Day 3 · Mon 21 Dec · Concurrency

- [ ] **CODE, 45 min.** Sliding window and two pointers: LC 3 Longest Substring Without Repeating Characters, LC 15 3Sum.
- [ ] **JAVA, 90 min.** Concurrency is the topic Adyen reportedly probes hardest. Revise the Java Memory Model, `volatile`, `synchronized` versus `ReentrantLock`, `ReadWriteLock`, atomics, `ConcurrentHashMap`, executors, `CompletableFuture`, [virtual threads](https://docs.oracle.com/en/java/javase/25/core/virtual-threads.html) and pinning (JDK 24 removed pinning inside `synchronized`), and structured concurrency (still a preview in 27). Then code from an empty file: a thread-safe LRU cache and a bounded blocking queue, each with a test that hits it from many threads. Reference: Jenkov's [Java concurrency tutorial](https://jenkov.com/tutorials/java-concurrency/index.html) (link not checked, see section 12).
- [ ] **AI-USE, 75 min.** Prompting and context. Read Anthropic's [prompt engineering overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) and [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents). Write five reusable prompts for your own work (explore a module, find a root cause from logs, generate edge-case tests, critique a design, review a diff) and try each on `orderflow`.
- [ ] **JOB, 30 min.** Start the flashcard deck. Send applications.

*Done when: both data structures pass their concurrent tests.*

#### Day 4 · Tue 22 Dec · JVM and performance; working safely with AI

- [ ] **CODE, 45 min.** Stack and binary search: LC 739 Daily Temperatures, LC 33 Search in Rotated Sorted Array.
- [ ] **JAVA, 90 min.** The JVM in production: heap and metaspace, G1 versus generational ZGC ([GC tuning guide](https://docs.oracle.com/en/java/javase/25/gctuning/)), JIT warm-up, class loading, memory and CPU limits in containers (`-XX:MaxRAMPercentage`), Java Flight Recorder, heap dumps and thread dumps. Lab: put load on `order-service` with a small script, record a flight recording, take a thread dump, and find the hottest method. Then prepare your SQL-reduction story (61 statements, 5.7% fewer) as a performance answer: baseline, hypothesis, change, measurement.
- [ ] **AI-USE, 30 min.** Agentic coding. You use Claude Code every day, so skip the introductory course (section 7.4 lists it if you want it later). Read [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) and note three habits you do not have yet. Then start a one-page working agreement: what you delegate, what you never delegate (signing, PKI, tenant access), and how you verify.
- [ ] **AI-SEC, 45 min.** The rules for working safely with a coding agent. Read parts 1 and 2 of section 7.5, Simon Willison's [The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) and the [security page](https://code.claude.com/docs/en/security) of the tool you use (20 min). Set up `orderflow` to match (10 min): the agent asks before it writes outside the repository or uses the network, destructive commands are denied in its settings, no credentials sit in its environment, [gitleaks](https://github.com/gitleaks/gitleaks) runs as a pre-commit hook, and the security rules from section 7.5 are in its instruction file. Finish the working agreement (15 min) with your security rules and a paragraph on how you would roll this out in a team.
- [ ] **JOB, 30 min.** Flashcards. Applications.

*Done when: the working agreement exists, including its security rules. It is your answer to "how do you use AI?".*

#### Day 5 · Wed 23 Dec · Spring internals, transactions, JPA

- [ ] **CODE, 45 min.** Linked lists and intervals: LC 206 Reverse Linked List, LC 21 Merge Two Sorted Lists, LC 56 Merge Intervals.
- [ ] **JAVA, 90 min.** Spring: auto-configuration and conditions, bean lifecycle, AOP proxies and the self-invocation trap, [`@Transactional`](https://docs.spring.io/spring-framework/reference/data-access/transaction.html) propagation, isolation and rollback rules, and `@TransactionalEventListener` after commit (your post-commit fix). JPA: N+1 queries, fetch joins and entity graphs, batching, dirty checking, optimistic locking with `@Version`, and why open-session-in-view hurts ([Vlad Mihalcea's tutorials](https://vladmihalcea.com/tutorials/hibernate/)). Know what Spring Boot 4 changed: Jakarta EE 11, Jackson 3, modular starters, declarative HTTP clients, API versioning, JSpecify null-safety ([migration guide](https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide)). Lab: reproduce an N+1 in `order-service`, fix it two ways, and show the statement count each time.
- [ ] **AI-BUILD, 75 min.** Your first LLM feature. Add an `assistant-service` with Spring AI and the Ollama starter. Call the model through `ChatClient`, add a system prompt, stream a reply, and map a reply onto a Java record. Work from the [Spring AI reference](https://docs.spring.io/spring-ai/reference/) for the version you installed.
- [ ] **JOB, 30 min.** Flashcards. Applications.

*Done when: `assistant-service` returns a typed Java object from a model reply.*

#### Day 6 · Thu 24 Dec · Security, API design, testing

- [ ] **CODE, 45 min.** Trees: LC 102 Binary Tree Level Order Traversal, LC 98 Validate Binary Search Tree, LC 235 Lowest Common Ancestor of a BST.
- [ ] **JAVA, 90 min.** Security: the Spring Security filter chain, OAuth 2.0 and OpenID Connect flows, a [resource server that validates JWTs](https://docs.spring.io/spring-security/reference/servlet/oauth2/resource-server/jwt.html) (connect this to your JWS and PKI work), method security, CORS and CSRF. API design: idempotency keys, pagination, versioning, problem details (RFC 9457). Testing: JUnit 5 (you use TestNG), `@MockitoBean`, slice tests, [Testcontainers](https://testcontainers.com/guides/), WireMock. Lab: protect `POST /orders` with a JWT signed by a key pair you generate, and add one Testcontainers test against real PostgreSQL.
- [ ] **AI-BUILD, 75 min.** Embeddings and retrieval. Run [pgvector](https://github.com/pgvector/pgvector) in Docker. Write 15–20 short policy documents for a shop (returns, delivery, payments). Ingest them with Spring AI's document reader, splitter and vector store, and expose `GET /search?q=` returning the top four chunks with scores. Try three chunk sizes and note what changes.
- [ ] **JOB, 30 min.** Flashcards. Applications.

*Done when: a search for "how do I return an item" brings back the returns policy.*

#### Day 7 · Fri 25 Dec · Light day

- [ ] **JOB, 45 min.** Weekly review. Outline from memory every problem you failed. Then set up your AI interviewer with the prompt in section 7.1 and have it question you for 25 minutes on sections 8.1 and 8.2, starting with concurrency. Keep its grades.
- [ ] **JOB, 30 min.** Bring the total to 15 applications.
- [ ] **AI-SEC, 45 min.** Your first review of AI-written code, following part 3 of section 7.5. On a branch of `orderflow`, ask your assistant for "an endpoint that lists a customer's orders, with filtering and sorting chosen by the caller", and give it no security guidance (5 min). Review the diff by hand in the order section 7.5 gives, and write down every finding (20 min). Run Semgrep and gitleaks on the branch (10 min). Then give the same diff to a fresh AI session with the security-review prompt (10 min). Record who found what in three columns: you, the scanners, the AI reviewer.

**Milestone 1**

- [ ] 15 applications sent
- [ ] 12 or more problems attempted, with a redo list
- [ ] `order-service` has a JWT-protected endpoint and a Testcontainers test
- [ ] You can explain transactions, N+1 and virtual threads without notes
- [ ] Your AI working agreement is written, with its security rules
- [ ] One AI-written change reviewed, with the findings recorded

### Week 2 · 26 December – 1 January · Kafka, Kubernetes, first designs

#### Day 8 · Sat 26 Dec · Kafka

- [ ] **CODE, 45 min.** Heaps: LC 215 Kth Largest Element in an Array, LC 347 Top K Frequent Elements, LC 621 Task Scheduler.
- [ ] **DIST, 120 min.** Kafka, rebuilt from the basics. You have used it a little, so move quickly through what you know and slow down on what you were never asked to explain. Watch the concept videos in Confluent's [Apache Kafka 101](https://developer.confluent.io/courses/apache-kafka/events/) and skip the Confluent Cloud exercises: topics, partitions, offsets, consumer groups, replication, ordering per partition and key choice, at-least-once delivery, the idempotent producer, transactions, and KRaft (there is no ZooKeeper since Kafka 4). Lab: run Kafka in Docker Compose, publish `OrderPlaced` from `order-service` with [Spring for Apache Kafka](https://docs.spring.io/spring-kafka/reference/), consume it in a new `payment-service`, add retries and a dead-letter topic, then start a second consumer and watch the rebalance.
- [ ] **AI-BUILD, 60 min.** Retrieval-augmented generation end to end: retrieve, build the prompt from the chunks, answer with citations, and refuse when nothing relevant comes back. Write 10 test questions with expected answers and record how many are right.
- [ ] **JOB, 15 min.** Applications and log.

*Done when: an order placed over REST shows up as a payment record through Kafka.*

#### Day 9 · Sun 27 Dec · Docker and Kubernetes, lab 1

- [ ] **CODE, 45 min.** Graphs: LC 200 Number of Islands, LC 207 Course Schedule.
- [ ] **PLAT, 135 min.** Containers: [image best practices](https://docs.docker.com/build/building/best-practices/), [Spring Boot container images](https://docs.spring.io/spring-boot/reference/packaging/container-images/index.html), layered jars, a non-root user. Kubernetes on kind ([basics tutorial](https://kubernetes.io/docs/tutorials/kubernetes-basics/)): Deployment, Service, ConfigMap, Secret, liveness, readiness and startup probes mapped to Actuator health groups, requests and limits, rolling update and rollback. Read about the HorizontalPodAutoscaler without installing it. Deploy `order-service` and PostgreSQL. Then break things on purpose and fix them with the [debugging guide](https://kubernetes.io/docs/tasks/debug/debug-application/): a wrong image tag, a failing readiness probe, a memory limit that is too low, a wrong Service selector. Finish with a one-page description of how your service at work is deployed (workload type, replicas, probes, resources, configuration, secrets, ingress, logs), with no internal names. It is your answer to "how does your service run in production?". If a concept is unclear, use the matching chapter of [this four-hour course](https://www.youtube.com/watch?v=X48VuDVv0do).
- [ ] **AI-BUILD, 45 min.** Tool calling. Give the assistant a tool `getOrderStatus(orderId)` that calls `order-service`. Read the request, the tool call and the final answer in the logs. Write down two ways this goes wrong (wrong arguments, a prompt that tricks the model into calling a tool) and how you would limit the damage (section 7.5, part 4).
- [ ] **JOB, 15 min.** Applications and log.

*Done when: you have caused and fixed four pod failures using `describe`, `logs` and `get events`.*

#### Day 10 · Mon 28 Dec · Consistency patterns

- [ ] **CODE, 45 min.** Backtracking: LC 78 Subsets, LC 39 Combination Sum.
- [ ] **DIST, 90 min.** Patterns you will be asked to defend: [transactional outbox](https://microservices.io/patterns/data/transactional-outbox.html), [saga](https://microservices.io/patterns/data/saga.html) (orchestration versus choreography), idempotent consumer, CQRS, why "exactly once" means effectively once, distributed locks and fencing tokens (read [Kleppmann on Redis locks](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html) and compare it with your per-tenant lock), timeouts, retries with backoff and jitter, circuit breaker and bulkhead ([Resilience4j](https://resilience4j.readme.io/docs/getting-started)). Lab: replace the direct Kafka publish in `order-service` with an outbox table and a relay, and make `payment-service` idempotent with a processed-message table.
- [ ] **AI-BUILD, 75 min.** Model Context Protocol. Read the [MCP introduction](https://modelcontextprotocol.io/docs/getting-started/intro), then expose `getOrderStatus` and `searchPolicies` as an MCP server with Spring AI. Test it with MCP Inspector or any MCP-capable client. Read the protocol's [security best practices](https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices) and note the rules that apply to your server: accept only tokens issued for it, never pass a caller's token on to another service, and check the caller's rights inside each tool. Write three sentences on when MCP is better than a tool defined inside one application.
- [ ] **JOB, 30 min.** Flashcards. Applications.

*Done when: killing the relay mid-run loses no events and creates no duplicate payments. Your résumé names the outbox as a future option; now you have built one.*

#### Day 11 · Tue 29 Dec · System design method

- [ ] **CODE, 45 min.** Dynamic programming 1: LC 70 Climbing Stairs, LC 198 House Robber, LC 322 Coin Change.
- [ ] **DESIGN, 90 min.** Learn one delivery framework and keep to it: Hello Interview's [System Design in a Hurry](https://www.hellointerview.com/learn/system-design/in-a-hurry/introduction) (requirements, entities, API, high-level design, deep dives). Revise the building blocks in the [System Design Primer](https://github.com/donnemartin/system-design-primer): load balancing, caching, partitioning and consistent hashing, replication and consistency, queues versus streams, rate limiting, ID generation. Then design 1, timed at 35 minutes on paper: a rate limiter for a public API. Compare with a reference and list what you missed.
- [ ] **AI-BUILD, 75 min.** Evaluation and safety. Grow the test set to 20 questions. Measure retrieval hit rate (is the right chunk in the top four?) and answer correctness (your own grading, plus a model acting as judge), and log latency and token counts. Read [Your AI product needs evals](https://hamel.dev/blog/posts/evals/). Add two attacks from the [OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/top-10-for-llm-applications-2026/): a document that says "ignore previous instructions" (prompt injection), and a user asking for another customer's order (excessive agency). Make both fail safely. Fix the second one in the tool and in `order-service`, which check the caller's identity, and not in the prompt. Keep both attacks in the test set so that they run every time.
- [ ] **JOB, 30 min.** Flashcards. Applications.

*Done when: you have numbers for the assistant, not impressions.*

#### Day 12 · Wed 30 Dec · The data layer

- [ ] **CODE, 45 min.** SQL, because Adyen's assessment reportedly includes it: LC 185 Department Top Three Salaries, LC 178 Rank Scores, LC 180 Consecutive Numbers, using window functions. More practice: [Top SQL 50](https://leetcode.com/studyplan/top-sql-50/).
- [ ] **DIST, 90 min.** PostgreSQL in depth: B-tree, composite, partial and covering indexes ([Use the Index, Luke](https://use-the-index-luke.com/)), reading [`EXPLAIN`](https://www.postgresql.org/docs/current/using-explain.html) output, MVCC, [isolation levels](https://www.postgresql.org/docs/current/transaction-iso.html) and the anomalies each allows, row locks and deadlocks, `SELECT … FOR UPDATE SKIP LOCKED` for the outbox relay, connection pool sizing. Redis: cache-aside, stampede protection, the limits of locks. Choosing storage: document, key-value, wide-column and search engines, and when PostgreSQL is still the right answer. Lab: add an index that turns a sequential scan into an index scan and keep both plans.
- [ ] **AI-BUILD, 75 min.** From single calls to workflows. Read [Building effective agents](https://www.anthropic.com/research/building-effective-agents). Add routing to `assistant-service`: classify each message as a policy question (retrieval), an order question (tool) or out of scope (refuse), then run the right path. Add conversation memory for a session (the Session API in Spring AI 2.1, `ChatMemory` in older versions). Note the cost levers: a smaller model for classification, caching, shorter context.
- [ ] **JOB, 30 min.** Flashcards. Applications.

*Done when: the assistant handles all three kinds of message correctly.*

#### Day 13 · Thu 31 Dec · Payments design; Kubernetes lab 2

- [ ] **CODE, 45 min.** Intervals and greedy: LC 57 Insert Interval, LC 435 Non-overlapping Intervals, LC 55 Jump Game.
- [ ] **DESIGN, 60 min.** Design 2, timed at 40 minutes: a payment service for a marketplace (authorise, capture, refund). Cover idempotency keys, a state machine, a double-entry ledger, timeouts and retries toward the payment provider, and reconciliation. Afterwards read Stripe's article on [idempotency](https://stripe.com/blog/idempotency). This is home ground for Adyen, Mollie and the banks, and your signing and PKI background fits it.
- [ ] **PLAT, 90 min.** Kubernetes lab 2. Package the services as a [Helm chart](https://helm.sh/docs/chart_template_guide/getting_started/) with values per environment. Write it from an empty directory, not from your employer's chart, so that you can explain every template. Add HTTP routing with the Gateway API (the community ingress-nginx controller was retired in 2026), a PodDisruptionBudget, a CronJob (compare it with Quartz in a multi-pod deployment), and JVM-friendly resource settings. Deploy Kafka and all services to kind.
- [ ] **AI-BUILD, 30 min.** Deploy `assistant-service` and pgvector to kind and leave Ollama on the host. Write down why the model server is the hard part to run in a cluster (memory, GPU, cold start).
- [ ] **JOB, 15 min.** Applications and log.

*Done when: one `helm install` brings up the whole system.*

#### Day 14 · Fri 1 Jan · Light day

- [ ] **JOB, 45 min.** Weekly review. Answer 15 questions from sections 8.3 and 8.4 aloud. Redraw designs 1 and 2 from memory in 10 minutes each.
- [ ] **JOB, 30 min.** Bring the total to 30 applications. Prepare your recruiter-screen answers (section 10.4).
- [ ] **AI-BUILD, 45 min.** Make the assistant demo-ready: a README with an architecture sketch, how to run it, your evaluation numbers, and a five-minute talk track.

**Milestone 2**

- [ ] 30 applications sent
- [ ] Orders flow through an outbox and Kafka to an idempotent consumer
- [ ] All services run on kind from a Helm chart
- [ ] The assistant does retrieval, tool calls and routing, with measured results
- [ ] Both attacks on the assistant fail safely and stay in the test set
- [ ] Two designs completed under time
- [ ] `orderflow` (Kafka, the outbox, your own Helm chart) and the AI assistant added to your résumé as project experience

### Week 3 · 2–8 January · Cloud, design depth, behavioural; machine learning from zero

#### Day 15 · Sat 2 Jan · Public cloud

- [ ] **CODE, 45 min.** Tries: LC 208 Implement Trie, LC 211 Design Add and Search Words Data Structure.
- [ ] **PLAT, 120 min.** Learn Azure by mapping it to the clouds you know. You used AWS at Incedo and use a little Google Cloud now, and Azure is the cloud named most often in the Dutch bank and enterprise postings sampled. Skim any module that repeats what you know. Work through the compute, networking, identity and storage modules of Microsoft's [Azure fundamentals course](https://learn.microsoft.com/en-us/training/courses/az-900t00), then [What is AKS](https://learn.microsoft.com/en-us/azure/aks/what-is-aks). Use [Azure for AWS professionals](https://learn.microsoft.com/en-us/azure/architecture/aws-professional/) and [Azure for Google Cloud professionals](https://learn.microsoft.com/en-us/azure/architecture/gcp-professional/) as bridges, and AWS's free [Cloud Practitioner training](https://aws.amazon.com/training/learn-about/cloud-practitioner/) for AWS names that changed since you used it. Fill in a one-page table. Add a first column, "what I run on today", and fill it in from your own service before the others:

  | Need | Azure | AWS | Google Cloud |
  |---|---|---|---|
  | Identity for people and workloads | Entra ID, managed identity | IAM, roles for service accounts | Cloud IAM, Workload Identity Federation |
  | Private network | VNet, network security group, private endpoint | VPC, security group, PrivateLink | VPC, firewall rules, Private Service Connect |
  | Managed Kubernetes | AKS | EKS | GKE |
  | Containers and functions without a cluster | Container Apps, Functions | ECS on Fargate, Lambda | Cloud Run, Cloud Run functions |
  | Managed PostgreSQL | Azure Database for PostgreSQL | RDS, Aurora | Cloud SQL, AlloyDB |
  | Object storage | Blob Storage | S3 | Cloud Storage |
  | Queues and streams | Service Bus, Event Hubs | SQS, SNS, Kinesis, MSK | Pub/Sub, Managed Service for Apache Kafka |
  | Secrets and keys | Key Vault | Secrets Manager, KMS | Secret Manager, Cloud KMS |
  | Monitoring | Azure Monitor | CloudWatch | Cloud Monitoring, Cloud Logging |

  Finish with a diagram of `orderflow` on AKS with managed PostgreSQL, Key Vault and Event Hubs (which speaks the Kafka protocol). Prepare a 60-second answer on the cloud platforms you have worked on: what ran where, what you owned, and how it maps to Azure.
- [ ] **AI-TRAIN, 60 min.** Training from zero, step 1: what training is. Do the linear regression, logistic regression and classification modules of Google's [Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course), including the exercises. You are learning six words: loss, gradient descent, learning rate, epoch, precision, recall.
- [ ] **JOB, 15 min.** Applications and log.

*Done when: you can say where each part of `orderflow` would run on Azure and on AWS.*

#### Day 16 · Sun 3 Jan · Reservation and notification designs

- [ ] **CODE, 45 min.** Graphs 2: LC 743 Network Delay Time (Dijkstra), LC 684 Redundant Connection (union-find).
- [ ] **DESIGN, 105 min.** Two prompts reported from Booking.com. Design 3 (45 minutes, then 15 of review): a hotel reservation system. The core is never selling the same room twice: inventory per room type per night, holds that expire, optimistic locking or conditional updates, unique constraints, and a search path kept separate from the booking path. Design 4 (35 minutes, then 10 of review): a notification service with fan-out through a queue, workers per channel, retries and dead letters, rate limits, user preferences and deduplication.
- [ ] **AI-TRAIN, 75 min.** Step 2: train a classical model yourself. Do lessons 1–6 of Kaggle's [Intro to Machine Learning](https://www.kaggle.com/learn/intro-to-machine-learning) in the hosted notebooks: split the data, fit a decision tree, measure the error, see underfitting and overfitting, then try a random forest. Write down the loop: data, split, fit, validate, tune, test.
- [ ] **JOB, 15 min.** Applications and log.

*Done when: you can explain in two minutes how your reservation design prevents a double booking.*

#### Day 17 · Mon 4 Jan · Behavioural; recruiter screens start

- [ ] **CODE, 45 min.** Dynamic programming 2: LC 1143 Longest Common Subsequence, LC 62 Unique Paths.
- [ ] **JOB, 90 min.** Write the eight stories in section 9.1 in situation, task, action, result form, two minutes each when spoken. Write and rehearse your 90-second introduction, "why the Netherlands", "why now", and your answers on salary, notice period and visa (section 10.4). Read section 9.3.
- [ ] **AI-TRAIN, 75 min.** Step 3: neural networks. Watch chapters 1–4 of 3Blue1Brown's [neural network series](https://www.3blue1brown.com/topics/neural-networks) (about an hour) for neurons, layers, weights and backpropagation. Then read the tensors and autograd pages of PyTorch's [Learn the Basics](https://docs.pytorch.org/tutorials/beginner/basics/intro.html).
- [ ] **JOB, 30 min.** Flashcards. Recruiter replies.

*Done when: you have recorded your introduction and it runs under 90 seconds.*

#### Day 18 · Tue 5 Jan · Observability and delivery

- [ ] **CODE, 45 min.** Data-structure design: LC 146 LRU Cache, LC 981 Time Based Key-Value Store, then LC 380 Insert Delete GetRandom O(1) if time allows.
- [ ] **PLAT, 90 min.** Observability: rate, errors and duration for services; structured logs with correlation IDs; traces with [OpenTelemetry](https://opentelemetry.io/docs/languages/java/); service level objectives and error budgets ([Google SRE book](https://sre.google/sre-book/service-level-objectives/)). Lab: run Grafana's [otel-lgtm container](https://github.com/grafana/docker-otel-lgtm), add Spring Boot's OpenTelemetry starter, follow one order across `order-service`, Kafka and `payment-service` in a single trace, and build one dashboard with request rate, error rate and p95 latency. Delivery: a [GitHub Actions](https://docs.github.com/en/actions) workflow that builds, tests and publishes an image; rolling, blue-green and canary releases; GitOps with [Argo CD](https://argo-cd.readthedocs.io/en/stable/getting_started/) as a concept; feature flags, using your database-backed flags as the example.
- [ ] **AI-TRAIN, 75 min.** Step 4: train a neural network. Finish PyTorch's Learn the Basics in [Colab](https://colab.research.google.com/) on a free T4 GPU. Train the FashionMNIST classifier, plot training and validation loss, and overtrain it on purpose to see overfitting.
- [ ] **JOB, 30 min.** Flashcards. Recruiter replies.

*Done when: one trace shows an order crossing both services and Kafka.*

#### Day 19 · Wed 6 Jan · Practical coding and low-level design

- [ ] **CODE, 45 min.** A Booking-style task: read a file of JSON log lines for payments and bookings and print a report (totals per currency, top three properties by revenue, failed payments per hour). Then add a follow-up requirement of your own and refactor.
- [ ] **DESIGN, 90 min.** Low-level design. Design and code a token-bucket rate limiter library in 60 minutes: interfaces, thread safety, an injected clock, tests. Then defend it for 30 minutes as in Adyen's reported review round, aloud or with the AI interviewer: complexity, data-structure choices, thread safety, and what you would change.
- [ ] **AI-TRAIN, 75 min.** Step 5: transformers. Watch chapters 5–7 of the 3Blue1Brown series (about 75 minutes): tokens and embeddings, attention, how a network stores facts. Add to your notes: parameter, embedding, attention head, context length, logits, softmax.
- [ ] **JOB, 30 min.** Flashcards. Recruiter replies.

*Done when: you can defend every line of the rate limiter.*

#### Day 20 · Thu 7 Jan · Order pipeline design; first fine-tune

- [ ] **CODE, 45 min.** Concurrency coding: an in-memory key-value store with expiry, safe under concurrent access, tested with virtual threads. Explain your choice of locks.
- [ ] **DESIGN, 75 min.** Design 5 (45 minutes, then 15 of review): the order and delivery-slot pipeline of a grocery service. Cover slot capacity, stock reservation, payment, a saga with compensation, Kafka topics and keys, the outbox, and what happens when payment succeeds after the reservation expired. Then write two short [architecture decision records](https://adr.github.io/) for `orderflow`: "outbox instead of a dual write" and "model server outside the cluster".
- [ ] **AI-TRAIN, 90 min.** Step 6: fine-tune a small encoder. Follow [chapter 3 of the Hugging Face LLM course](https://huggingface.co/learn/llm-course/chapter3/1) in Colab, but use the [Bitext customer-support dataset](https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset) (about 26,900 messages, 27 intents): fine-tune DistilBERT to predict the intent of a message. Hold out a test set and report accuracy and macro F1. Compare with two baselines: always guessing the most frequent intent, and TF-IDF with logistic regression in [scikit-learn](https://scikit-learn.org/stable/getting_started.html). Keep the notebook. (The Hugging Face links are not checked, see section 12.)
- [ ] **JOB, 30 min.** Flashcards. Recruiter replies.

*Done when: you have three numbers side by side for the same test set.*

#### Day 21 · Fri 8 Jan · Light day

- [ ] **JOB, 45 min.** Weekly review. List the key decisions of designs 1–5 from memory. Redo two failed coding problems.
- [ ] **JOB, 30 min.** Follow-ups and scheduling. Write a dossier (section 10.6) for the next interview on your calendar.
- [ ] **AI-TRAIN, 45 min.** Answer questions 11–20 of section 8.6 in writing. Finish any notebook left open.

**Milestone 3**

- [ ] Recruiter screens booked or done
- [ ] Five designs completed, each redrawable in 10 minutes
- [ ] Cloud mapping table and AKS diagram written
- [ ] Eight behavioural stories written and timed
- [ ] Three models trained: a random forest, a small neural network, a fine-tuned DistilBERT

### Week 4 · 9–15 January · Mocks and a model of your own

#### Day 22 · Sat 9 Jan · Fine-tune a small language model

- [ ] **CODE, 45 min.** A timed mixed set: two medium problems picked at random from patterns you have covered on the [NeetCode roadmap](https://neetcode.io/roadmap).
- [ ] **AI-TRAIN, 180 min.** Step 7: LoRA fine-tuning. The task is to turn a customer message into a JSON record with `category` and `intent`. It is a classification task written as generation, chosen because you can measure it and compare it with Day 20.
  1. Read (25 min): the chat templates and LoRA sections of [chapter 11 of the Hugging Face LLM course](https://huggingface.co/learn/llm-course/chapter11/1), and the [Unsloth documentation](https://unsloth.ai/docs) for the notebook you choose.
  2. Data (35 min): build 400–600 examples from the Bitext dataset in the base model's chat format, split 80/10/10.
  3. Baseline (20 min): run the untuned model with a few-shot prompt on the test split. Record the share of valid JSON and the accuracy of each field.
  4. Train (50 min): open an [Unsloth notebook](https://github.com/unslothai/notebooks) for a model of 1–4 billion parameters (for example Gemma 3 1B, Llama 3.2 3B or Qwen3.5 2B) on Colab or Kaggle. Load it in 4-bit, train LoRA adapters for one to three epochs, and watch training and validation loss. While it runs, start Karpathy's [Let's build GPT](https://www.youtube.com/watch?v=kCc8FmEb1nY).
  5. Evaluate (30 min): same test split, same measures. Read 20 failures by hand.
  6. Export (20 min): save the adapter, export a GGUF file, and write five lines on what moved the numbers.
- [ ] **JOB, 15 min.** Recruiter replies and log.

*Done when: you have before and after numbers for a model you trained.*

#### Day 23 · Sun 10 Jan · Integrate, compare, first mock

- [ ] **CODE, 45 min.** Prefix sums and hashing: LC 560 Subarray Sum Equals K, then LC 300 Longest Increasing Subsequence or LC 139 Word Break.
- [ ] **AI-BUILD, 75 min.** Step 8: serve it and use it. Load the GGUF file into Ollama with a Modelfile, call it from `assistant-service` as the routing step, and rerun your 20-question evaluation. Fill in a comparison for the triage task: few-shot prompt, fine-tuned language model, DistilBERT. Compare quality, latency, memory and effort. Write half a page on when you would prompt, retrieve, fine-tune, or use a small classifier.
- [ ] **DESIGN, 60 min.** Mock 1, system design, 45 minutes timed and 15 of debrief, with a peer or the AI interviewer: "Design an AI support assistant for an online shop with 10,000 conversations a day, with answers grounded in policy documents and order data." Cover retrieval, a model gateway, caching, fallbacks, cost, evaluation, safety and data privacy.
- [ ] **JAVA, 45 min.** Rapid fire: 20 questions from sections 8.1 and 8.2, two minutes each, aloud.
- [ ] **JOB, 15 min.** Recruiter replies and log.

*Done when: the comparison table is filled in with your own measurements.*

#### Day 24 · Mon 11 Jan · Assessment simulation; AI code review drill; technical rounds start

- [ ] **CODE, 60 min.** Simulate an online assessment: two medium problems and one SQL query in 60 minutes, in a plain editor without autocomplete.
- [ ] **JAVA, 75 min.** Concurrency under time. Write the thread-safe LRU cache from an empty file in 25 minutes. Explain `ConcurrentHashMap`, `ReadWriteLock`, atomics and visibility aloud. Then go through ten Spring and JPA pitfalls from section 8.2.
- [ ] **AI-SEC, 60 min.** Review drill, run like a pull-request review interview. Ask your assistant for a feature that crosses a trust boundary, for example "let a merchant register a webhook URL that `order-service` calls when an order changes", again with no security guidance. Review the diff aloud for 25 minutes and rank your findings by severity. Compare them with Semgrep, Trivy on the built image, gitleaks and a fresh AI reviewer (10 min). Fix the most serious finding and add the three scanners to the GitHub Actions workflow from Day 18 (20 min). Add what you missed to your own checklist (5 min).
- [ ] **JOB, 45 min.** Dossiers for your next three interviews (section 10.6). Flashcards.

*Done when: the cache is finished and tested inside 25 minutes, and the scanners run on every push.*

#### Day 25 · Tue 12 Jan · Running models in production

- [ ] **CODE, 45 min.** Redo list: three problems you failed earlier, without notes.
- [ ] **PLAT, 60 min.** Serving models: a managed API versus hosting your own (Ollama for development, [vLLM](https://docs.vllm.ai/) for throughput), GPU node pools on Kubernetes, scaling on queue length, cold starts, quantisation. Gateway concerns: rate limits, retries, fallbacks, prompt caching, token budgets, tracing. Sketch how `assistant-service` would run in production inside the EU.
- [ ] **AI-TRAIN, 60 min.** Let's build GPT, first hour: from a bigram model to self-attention. Watch for the training loop: batch, forward pass, loss, backward pass, optimiser step. If you started the video on Day 22, carry on from where you stopped.
- [ ] **DIST, 45 min.** Kafka and consistency revision: answer the 12 questions in section 8.3 aloud.
- [ ] **JOB, 30 min.** Flashcards. Recruiter replies.

*Done when: you have a production sketch for `assistant-service` and can write the five steps of the training loop from memory.*

#### Day 26 · Wed 13 Jan · Troubleshooting; securing AI features; AI in a European company

- [ ] **CODE, 45 min.** An Adyen-style skeleton task: in `orderflow`, write failing tests for a refund endpoint first, then make them pass inside the time.
- [ ] **PLAT, 90 min.** Kubernetes troubleshooting in the free [Killercoda playground](https://killercoda.com/playgrounds/scenario/kubernetes): probes, resources, services, stuck rollouts, with the [kubectl quick reference](https://kubernetes.io/docs/reference/kubectl/quick-reference/) open. Revise your cloud mapping table. Then write two incident walk-throughs from your own experience: detection, diagnosis, fix, prevention.
- [ ] **AI-SEC, 75 min.** Securing an AI feature, and AI in a European company. Write a one-page threat model for `assistant-service` from the table in part 4 of section 7.5: what it protects, where untrusted text enters (user messages, ingested documents, tool results), what a hijacked model could do, and the control for each (25 min). Learn the rules in outline (25 min): GDPR for LLM features (personal data in prompts and logs, where data is processed, vendor terms), and the [EU AI Act](https://artificialintelligenceact.eu/) with its risk tiers, the AI literacy duty on employers, transparency duties that apply since August 2026, and high-risk duties now postponed to December 2027 (check the dates before quoting them). Then rehearse three answers (25 min): "How do you use AI in your work?" in two minutes from your Day 4 agreement, "How do you review code that an AI wrote?", and "Tell me about a time AI was wrong." Section 8.7 has more questions.
- [ ] **JOB, 30 min.** Flashcards. Recruiter replies.

*Done when: the threat model is written and all three answers are recorded.*

#### Day 27 · Thu 14 Jan · Mock day

- [ ] **CODE, 60 min.** Mock 2, coding: one medium problem with a follow-up, 45 minutes thinking aloud, with a peer on [Pramp](https://www.pramp.com/) or the AI interviewer, then 15 minutes of debrief.
- [ ] **DESIGN, 75 min.** Mock 3, system design: a distributed job scheduler, 45 minutes timed, then 30 minutes to debrief and redraw. Your Quartz and Redis-lock experience is the deep dive.
- [ ] **JOB, 60 min.** Mock 4, behavioural: six questions from section 9.2 on video. Watch it once and fix the two weakest answers.
- [ ] **AI-TRAIN, 45 min.** Write your model-training story with numbers: dataset size, base model, LoRA settings, before and after results, cost, and what you would do next. Turn it into one résumé bullet and one 90-second answer.

*Done when: you have feedback from all three mocks written down.*

#### Day 28 · Fri 15 Jan · Light day

- [ ] **JOB, 45 min.** Retrospective. Score each track from 1 to 5 against section 8 and list your three weakest topics. Choose your next path from section 11 and schedule its first two weeks.
- [ ] **JOB, 30 min.** Update the résumé and LinkedIn with `orderflow` and the AI work (wording in section 10.1). Follow up on every open application.
- [ ] **AI-TRAIN, 45 min.** Let's build GPT, the next half hour: multi-head attention, residual connections and layer normalisation. Then write one page on how a language model is trained, from raw text to a served model, and where fine-tuning fits. The rest of the video is listed in section 11.

**Milestone 4**

- [ ] Four mock interviews done, with written feedback
- [ ] A fine-tuned model runs inside `orderflow`, with a measured comparison
- [ ] Two AI-written changes reviewed with findings recorded, scanners running in CI, and a threat model for the assistant
- [ ] 40 or more problems attempted and the redo list cleared
- [ ] Technical interviews in progress
- [ ] Résumé updated with the project and the AI work

---

## 6. The project you build: `orderflow`

One small system carries every lab, so each hour adds to something you can show.

```
client ──> order-service ──(outbox)──> Kafka ──> payment-service
              │ PostgreSQL                          │ PostgreSQL
              │
assistant-service ──(tools, MCP)──> order-service
   │ Spring AI
   ├── pgvector: policy documents
   └── Ollama: base model + your fine-tuned triage model

Everything runs on kind from one Helm chart.
Traces, metrics and logs go to Grafana.
```

| Slice | Day | Shows an interviewer |
|---|---|---|
| REST service on PostgreSQL with Liquibase | 2 | Current Java and Spring Boot |
| N+1 reproduced and fixed, with counts | 5 | JPA depth |
| JWT-protected endpoint, Testcontainers test | 6 | Security and testing |
| Kafka events, retries, dead-letter topic | 8 | Event-driven design |
| Outbox and idempotent consumer | 10 | Consistency under failure |
| Kubernetes manifests, then a Helm chart | 9, 13 | Platform skills |
| Tracing, dashboard, CI workflow | 18 | Operability |
| Assistant: retrieval, tools, MCP, routing, evaluation | 5–14 | AI feature engineering |
| Security: reviewed AI-written changes, scanners in CI, attack tests, threat model | 7, 11, 24, 26 | Judgement about AI-written code and AI features |
| Fine-tuned triage model and comparison | 22–23 | Model training and judgement |

Rules for the project:

- Build thin slices and stop at the time limit. A working rough slice is worth more than a polished half.
- Keep a "what I would do next" list in the README. Interviewers ask.
- Write a trade-off table like the one on your architect résumé. It is your strongest format.
- Keep it free of anything from your employer: no code, names, schemas or data.

---

## 7. The AI track in detail

### 7.1 Using AI effectively

You already use Claude Code every day. The gain now comes from being deliberate about it and being able to explain it.

**How to think about it.** A model predicts text from what is in its context. It knows your codebase only through what you show it, and it states wrong things as confidently as right ones. So you have two levers: what you give it, and how you check it.

**A working loop**

1. Explore: have it read and explain the relevant code before it changes anything.
2. Plan: ask for a plan and alternatives. Correct the plan, not the code.
3. Implement in small steps, one reviewable diff at a time.
4. Verify with tests, static analysis and your own reading of every line.
5. Record: commit, and write down the decision if there was one.

**Where it pays off for a backend engineer**

- Exploring an unfamiliar module
- Finding a root cause from logs and stack traces
- Generating edge-case tests
- Writing migration and one-off scripts
- Refactoring under existing tests
- Drafting design documents and decision records
- Reviewing a diff as a second reader
- Learning a new technology by being quizzed on it

**Where it fails**

- Concurrency correctness
- Security-sensitive code
- APIs newer than its training data
- Large changes with no tests
- Requirements nobody wrote down

Keep the gates your résumé already describes: tests, static analysis, security scans and human review. Section 7.5 turns these gates into rules and a review method.

**Measure, do not assume.** One study (METR, 2025) found experienced developers were 19% slower with AI tools while believing they were 20% faster. Saying that you measure the effect is a stronger interview answer than claiming a speed-up.

**Privacy.** Never paste employer code, customer data or secrets into personal AI tools. European interviewers will ask where the data goes.

**Three prompts to keep**

Interviewer (Days 7, 19, 23, 27):

```
Act as a senior engineer at a Dutch product company interviewing me for a staff backend role.
Topic: <Java concurrency | system design: ... | behavioural>.
Ask one question at a time and wait for my answer. Push back on vague answers.
Give no hints unless I ask. After 20 minutes, stop and grade me from 1 to 5 on
correctness, depth, communication and trade-offs, and name the two things to fix first.
```

Tutor (any new topic):

```
Teach me <topic> as an experienced Java engineer who has not used it.
Explain it in 10 lines, relate it to something I know, then quiz me with five questions,
one at a time. Do not show an answer until I have given mine.
```

Reviewer (after a CODE block, never during):

```
Here is my solution to <problem>. State its time and space complexity, list inputs that
break it, and show a cleaner version only after you have listed what is wrong with mine.
```

### 7.2 Building AI features in Java

By the end of week 2 you should be able to explain each of these and point to where you built it.

| Concept | What to be able to say | Built on |
|---|---|---|
| Model call | Prompt, system prompt, temperature, streaming, token cost | Day 5 |
| Structured output | Why you map replies to a schema and validate them | Day 5 |
| Embeddings and vector search | How similar text is found; how chunk size changes results | Day 6 |
| Retrieval-augmented generation | Retrieve, augment, answer with citations, refuse when nothing fits | Day 8 |
| Tool calling | The request, tool call, result loop, and who authorises the call | Day 9 |
| Model Context Protocol | A standard way to expose tools and data to any AI client | Day 10 |
| Evaluation | A fixed question set, retrieval hit rate, graded answers, latency, tokens | Day 11 |
| Safety | Prompt injection, data leakage, limits on tools | Day 11 |
| Workflows and agents | Routing and chaining first; autonomous agents only when needed | Day 12 |
| Running it | Model server placement, caching, fallbacks, cost | Days 13, 25 |

Spring AI is the natural choice for a Spring team. [LangChain4j](https://docs.langchain4j.dev/) is the main alternative; know that it exists and that Quarkus teams tend to use it. More examples: [spring-ai-examples](https://github.com/spring-projects/spring-ai-examples).

### 7.3 Training models from zero

| Step | Day | You learn | You produce |
|---|---|---|---|
| 1. What training is | 15 | Loss, gradient descent, learning rate, epochs, metrics | Notes |
| 2. A classical model | 16 | Splitting data, validating, overfitting, baselines | A random forest notebook |
| 3. Neural networks | 17 | Neurons, layers, backpropagation, tensors | Notes |
| 4. Train a network | 18 | The PyTorch training loop on a GPU | A classifier with loss curves |
| 5. Transformers | 19 | Tokens, embeddings, attention | Notes |
| 6. Fine-tune an encoder | 20 | Hugging Face datasets and training, F1 | A DistilBERT intent classifier |
| 7. Fine-tune a language model | 22 | Chat templates, LoRA, 4-bit loading, evaluation | A LoRA adapter and a GGUF file |
| 8. Serve and compare | 23 | Ollama, routing, the cost of each option | A comparison table |
| 9. How a language model is trained | 25, 28 | The training loop in code | A one-page explanation |

**What this makes you.** Someone who has trained and evaluated small models and can reason about when training is worth it. It does not make you an ML engineer, and you should describe it that way in interviews.

**Choosing an approach.** This is the question you are most likely to be asked.

| Approach | Use it when | Main cost |
|---|---|---|
| A better prompt with examples | The model can already do the task | Minutes |
| Retrieval | Answers depend on your documents or on fresh data | Building and evaluating the retrieval |
| Tool calling | Answers depend on live systems, or the model must act | Authorisation and safety design |
| A small trained classifier | Labels are fixed, volume is high, latency matters | A labelled dataset; cheap to run |
| Fine-tuning a language model | You need a consistent format or behaviour that prompts cannot hold, or a small model to replace a large one | Preparing data and evaluating |
| Training from scratch | Almost never, for an application team | Data and compute far beyond the others |

### 7.4 Free tools and compute

- **Local models:** Ollama on your own machine. This is the dependable free option for every Spring AI lab.
- **GPUs for training:** Kaggle gives about 30 GPU hours a week on two T4 cards after phone verification (your quota is on your account page). Colab's free tier offers a T4 when one is available and publishes no quota. Sessions on both last up to 12 hours.
- **Hosted model APIs:** free tiers exist but the limits are small and change often. Do not build the plan on them.
- **Coding assistant on a personal machine:** GitHub Copilot Free allows 2,000 completions a month with limited chat.
- **Courses:** the [Claude Academy](https://academy.claude.com/) courses are free. "Building with the Claude API" (about nine hours) and "Introduction to Model Context Protocol" (about one hour) are good follow-ups to Days 5–12. "Claude Code in Action" (about an hour) is the introduction to agentic coding that Day 4 skips.
- **Security scanners:** Semgrep, Trivy and gitleaks are free and open source. Section 7.5 says what each is for.

### 7.5 Security when you use and build with AI

Your résumé says you use AI with guardrails, so expect to be asked what they are. Banks and payment companies ask this most. This section gives you rules you can state (part 2), a review method you can demonstrate (part 3) and controls for the assistant you build (part 4). You practise them on Days 4, 7, 24 and 26, and inside the labs on Days 9 to 11.

**Part 1. What the evidence says**

- **Models write insecure code when nobody asks for security.** [Veracode's October 2026 benchmark](https://www.veracode.com/blog/fall-2026-genai-code-security/) of 18 models found that 62% of generated code passed its security checks, up from 56% in July. [Java was the weakest language](https://www.veracode.com/blog/ai-code-security-java-problem/) at 31%. The models mostly avoided SQL injection (about 84% passed) and weak cryptography (87%). They mostly failed on cross-site scripting (18% passed) and log injection (13%). The prompts gave no security guidance, so these figures describe a model's defaults and not what a careful team ships.
- **Models invent dependencies.** A [study presented at USENIX Security 2025](https://arxiv.org/abs/2406.10279) generated 576,000 code samples with 16 models. At least 5.2% of the packages named by commercial models, and 21.7% of those named by open-source models, did not exist. An attacker can register such a name and wait for someone to install it. The study covered Python and JavaScript. Check Maven coordinates the same way.
- **Agents obey instructions hidden in what they read.** Researchers showed in 2026 that the title of a pull request could carry a shell command to AI review agents running in GitHub workflows, and that the agents could then be made to reveal their API keys and repository tokens ([Cloud Security Alliance research note](https://labs.cloudsecurityalliance.org/research/csa-research-note-claude-code-github-action-prompt-injection/)). The agents had shell access and secrets that a reviewer does not need.
- **Regulators count careless use as a data breach.** The [Dutch data protection authority](https://www.autoriteitpersoonsgegevens.nl/en/current/caution-use-of-ai-chatbot-may-lead-to-data-breaches) said in August 2024 that an employee who enters personal data into an AI chatbot against the employer's rules has caused a data breach, which in many cases must be reported.

**Part 2. Rules to follow when you code with AI**

| Rule | Why | In practice |
|---|---|---|
| Use only the tools and accounts your employer approved | Data retention, training use and processing location differ per tool and per plan | Company account for work, personal account for `orderflow`, and nothing crosses between them |
| Keep secrets, customer data and personal data out | Whatever is in a prompt, an open file or the agent's shell environment can leave the machine | Placeholders in prompts; no production credentials where the agent runs; a secret scanner before every commit |
| Give the agent the least access that does the job | A mistaken or hijacked agent can do only what it is allowed to do | It asks before it writes outside the repository or uses the network; destructive commands are denied in its settings; unattended runs happen in a sandbox or container |
| Treat everything the agent reads as untrusted | Web pages, issues, pull-request text, dependency documentation and tool results can all carry instructions | Do not give one unattended session all three of private data, untrusted content and a way to send data out. Remove one, or approve each action yourself |
| Check every dependency it adds | The package may not exist, or may be a look-alike | Find it in the registry yourself; check the publisher, the release history and the licence; pin the version |
| Treat extensions as code | MCP servers, plugins, skills and rules files run with the agent's access | Read them before you install them; prefer your own or a publisher you trust; pin versions |
| Enforce in settings what must never happen | An instruction file guides the model and does not stop it | Deny rules, approvals and the sandbox for hard limits; the instruction file for how you want code written |
| You own what you merge | "The AI wrote it" is not an answer in an incident review | Small diffs; you can explain every line; the same tests, scans and human review as any other change |
| Keep high-risk code human-led | An error in cryptography, authentication, authorisation, tenant isolation or money is the most expensive kind | You design it and a second person reviews it; the assistant drafts at most |
| Keep a record | A team needs to know where AI-written code is and how it performs | Mark AI-assisted changes the way your team agrees; keep your review findings |

The fourth rule has two well-known names. Simon Willison's [lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) is private data, untrusted content and the ability to communicate externally, all in one agent. Meta's [Agents Rule of Two](https://ai.meta.com/blog/practical-ai-agent-security/) widens the third to any change of state: an agent should have at most two of the three in a session, and needs human supervision when it has all three.

You already work this way: your Claude Code settings at work block destructive cluster commands unless you ask for them. That is the third rule, and it makes a good interview example without internal names.

A starting point for the instruction file in `orderflow` (`CLAUDE.md`, `AGENTS.md` or `.github/copilot-instructions.md`, depending on the tool). The [OpenSSF guide](https://best.openssf.org/Security-Focused-Guide-for-AI-Code-Assistant-Instructions.html) has a longer set to pick from:

```
Security rules
- Ask before adding a dependency, and say why an existing one is not enough.
- Never delete, skip or weaken a test or a security check to make a build pass. Stop and tell me.
- Every new endpoint needs an authorisation check and a test proving that another user is refused.
- Pass input to queries as parameters. Never build SQL, JPQL, shell commands or file paths from input.
- Never log secrets, tokens or personal data. Remove line breaks from user input before logging it.
- No secrets in code, tests, fixtures or examples.
```

**Part 3. How to review AI-written code**

AI-written code looks finished whether or not it is correct, and nothing in it shows where the model was guessing. Review it in this order:

1. **Check the scope.** The diff should do what you asked and nothing more. Look for unrelated refactoring, changed configuration, new dependencies and deleted code.
2. **Read the tests before the code.** They should fail if the code is wrong. Look for tests that were deleted, skipped or loosened, assertions that only repeat the implementation, and the missing negative case, such as a request from the wrong user.
3. **Run it yourself.** Build it, run the tests and run the scanners. The assistant's summary of what it did is a claim, and it can be wrong.
4. **Read every line for correctness**, using the first table below.
5. **Do a security pass** with the second table. For each input, ask where it comes from and where it ends up.
6. **List what is new to the system:** endpoints, permissions, outbound calls, configuration and dependencies.
7. **Ask a fresh AI session for a second review**, using the prompt below. It must not be the session that wrote the code. Verify each finding, because a reviewing model invents problems as well as missing them.
8. **Decide and record.** Fix it, send it back with a precise instruction, or discard it and restate the task. Write down what you found.

Common faults in AI-written Java and Spring code:

| Area | Look for |
|---|---|
| APIs | Methods or options that do not exist in your version; patterns from older Spring Boot releases |
| Edge cases | Null and empty input, time zones, large inputs, queries with no paging |
| Concurrency | Shared mutable state in singleton beans, check-then-act without a lock, work started before the transaction commits |
| Transactions | `@Transactional` on a private or self-called method; wrong rollback rules |
| Errors | Swallowed exceptions, catch-all handlers, fallback values that hide a failure |
| Shortcuts | A security check removed or a test loosened to make the build pass; placeholder code presented as finished; special cases that only satisfy the tests |
| Fit | Helpers that duplicate existing ones; ignored conventions; a new dependency for something small |

Security checklist for the same diff:

| Area | Check |
|---|---|
| Input and injection | Queries use parameters, including dynamic sorting and filtering; no input reaches a shell command, a file path, an expression or a redirect without validation |
| Logging | No secrets, tokens or personal data in logs; user input cannot forge log lines. This is the check models fail most often |
| Authentication and authorisation | Every new endpoint requires a login and checks the caller's rights to the specific object, not only the caller's role; tenant checks are present |
| Secrets and cryptography | Nothing hard-coded; `SecureRandom` for tokens; authenticated encryption with a fresh IV; no home-made cryptography; certificate checks left on |
| Tokens | Signature, issuer, audience and expiry are all validated |
| Data exposure | Responses use DTOs, not entities; error messages reveal no internals; a request body cannot set fields the caller should not control |
| Outbound calls and files | URLs supplied by users cannot reach internal addresses; timeouts are set; uploads and downloads cannot escape their directory |
| Dependencies | Each new one exists, is the intended one, is maintained and is pinned; the scan is clean |
| Configuration and deployment | No debug or management endpoints exposed; CORS and CSRF settings were not loosened; containers do not run as root; CI workflows gained no extra permissions |

Your own work has an example for this table: moving field encryption to AES-GCM and removing a fixed IV. Use it when you are asked what a reviewer should catch.

**Free tools.** [Semgrep](https://semgrep.dev/docs/getting-started/quickstart) for static analysis, [Trivy](https://github.com/aquasecurity/trivy) on the built image for vulnerable dependencies, and [gitleaks](https://github.com/gitleaks/gitleaks) for secrets. Run each locally and in CI. GitHub also runs secret scanning for free on public repositories. Scanners rarely catch flaws in authorisation logic, tenant isolation or business rules, so that part of the review stays with you.

**The second reviewer.** Give this prompt to a fresh session:

```
Review this diff for security. You did not write it.
For each finding give the file and line, the weakness, how it could be exploited, and the fix.
Check: injection and input validation, authorisation on every new endpoint and on each object
it returns, secrets and cryptography, sensitive data in logs and error messages, outbound calls
and file paths built from input, new dependencies, and changes to security configuration.
List what you could not verify from the diff alone. Leave out style comments.
```

The prompt names specific checks on purpose. The OpenSSF guide reports that persona prompts such as "act as a security expert" can perform poorly. Claude Code has a built-in equivalent, `/security-review`, which runs a security pass over the changes on your current branch. If an AI reviewer runs in CI, give it read-only access and no secrets beyond what it needs, because pull-request text is untrusted input.

**Part 4. Securing the AI features you build**

The [OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/top-10-for-llm-applications-2026/) is the list interviewers are most likely to know. This table maps it to `orderflow`:

| Risk | Control | Where |
|---|---|---|
| LLM01 Prompt Injection | Treat user messages, retrieved documents and tool results as data. Assume some injections succeed, and limit what the model can do next. Keep attack cases in the test set | Day 11 |
| LLM02 Sensitive Information Disclosure | Filter retrieval by tenant and user in the query, not in the prompt. Keep personal data out of prompts and logs, or redact it | Days 6, 11, 26 |
| LLM03 Excessive Agency | Few, narrow tools. The service that owns the data authorises each call with the caller's identity. A person approves irreversible actions | Days 9, 11 |
| LLM04 Supply Chain | Pin model versions and take models from named publishers. Prefer safetensors files to pickle-based ones, which can run code when loaded. Review MCP servers before you connect them | Days 10, 22 |
| LLM05 Data and Model Poisoning | Control who can add documents to the index or examples to training data, and record where each came from | Days 6, 22 |
| LLM06 Unbounded Consumption | Limits on tokens and requests per user, timeouts, and a spending cap | Days 12, 25 |
| LLM07 Misinformation | Answers cite the retrieved text, the assistant declines when retrieval finds nothing, and the evaluation set measures correctness | Days 8, 11 |
| LLM08 Hidden Context Exposure | No secrets and no authorisation logic in the system prompt. Assume users can read it | Day 5 |
| LLM09 Vector and Embedding Weaknesses | Access control on the vector store per tenant, and checks on what is ingested | Day 6 |
| LLM10 Improper Output Handling | Validate model output against a schema, encode it before display, and never run it as code, SQL or a shell command | Day 5 |

For the MCP server from Day 10, the protocol's [security best practices](https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices) add two requirements. Over HTTP the server is an OAuth 2.1 resource server: it accepts only tokens issued for it and answers 401 to anything else. It also never forwards a caller's token to another service. Apply the excessive-agency control here too, so that each tool checks the caller's rights itself. Spring AI documents an [MCP security module](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-security.html) for this. It is a community project, so check its status before you rely on it.

For systems where the model plans and acts over many steps, OWASP also publishes a [Top 10 for Agentic Applications](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/). Its first three entries are agent goal hijack, tool misuse, and identity and privilege abuse.

**Part 5. Names to know**

- **OWASP cheat sheets** on [prompt injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html), [AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) and [secure code review](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Code_Review_Cheat_Sheet.html): short and practical.
- **[MITRE ATLAS](https://atlas.mitre.org/)**: a catalogue of attack techniques against AI systems, used by security teams.
- **[NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)** and **[NIST SP 800-218A](https://csrc.nist.gov/pubs/sp/800/218/a/final)** on secure development practices for generative AI: frameworks that large companies map their controls to.
- **EU AI Act, Article 4**: organisations that provide or use AI systems must take measures to support the AI literacy of their staff. It has applied since February 2025 ([Commission questions and answers](https://digital-strategy.ec.europa.eu/en/faqs/ai-literacy-questions-answers)).
- **GDPR**: personal data in prompts, logs and training data is still personal data.
- **[DORA](https://www.eiopa.europa.eu/digital-operational-resilience-act-dora_en)**: the EU rules that make banks and insurers manage ICT risk, including the risk from suppliers. At a bank, expect questions about which AI tools you may use and why.

---

## 8. Question banks

Answer aloud, two minutes each. Use the AI reviewer to check an answer only after you have given it.

### 8.1 Java

1. What does the Java Memory Model guarantee for `volatile`, and what does it not?
2. When would you choose `synchronized`, `ReentrantLock` or `StampedLock`?
3. How does `ConcurrentHashMap` stay thread-safe, and what can go wrong inside `computeIfAbsent`?
4. How are virtual threads scheduled, what is pinning, and when should you not use them?
5. Which executor does `CompletableFuture` use by default, and why does that matter?
6. How do G1 and ZGC differ, and how do you diagnose long pauses?
7. How do you find a memory leak in production?
8. What problems do records, sealed types and pattern matching solve? Give an exhaustive `switch`.
9. What breaks when a `HashMap` key is mutable?
10. How does `HashMap` handle collisions?
11. What is safe publication, and how does immutability help?
12. When do parallel streams hurt?
13. How do `ClassNotFoundException` and `NoClassDefFoundError` differ?
14. How do container memory and CPU limits affect the JVM?
15. What changed in your daily code between Java 8 and Java 21 or 25?

### 8.2 Spring and persistence

1. How does Spring Boot decide which beans to auto-configure?
2. Why does `@Transactional` not apply on a private method or a self-call?
3. Give one use each for `REQUIRED`, `REQUIRES_NEW` and `NESTED`.
4. Which exceptions roll a transaction back by default?
5. How do you run a side effect only after commit, and what if the side effect fails?
6. How do you detect and fix N+1 queries, and what does each fix cost?
7. When do you choose optimistic or pessimistic locking?
8. What do the first-level cache, dirty checking and flush modes do?
9. Why is open-session-in-view a problem?
10. What goes wrong with mutable state in a singleton bean?
11. How does a resource server validate a JWT?
12. When do you use `@SpringBootTest`, a slice test, or Testcontainers?
13. How do you change a schema with no downtime using Liquibase?
14. What causes connection pool exhaustion, and what are the symptoms?
15. What in Spring Boot 4 affects a migration from 3.x?

### 8.3 Distributed systems and Kafka

1. How does Kafka guarantee ordering, and how do you choose a key?
2. What happens in a consumer rebalance, and how do you avoid processing twice?
3. What do Kafka transactions give you, and what do they not?
4. What is the dual-write problem, and how does an outbox solve it? Polling or change data capture?
5. Orchestration or choreography for a saga? How do you design compensation?
6. Design idempotency keys for a payment API.
7. Why is a Redis lock not enough for correctness, and what is a fencing token?
8. Explain CAP and PACELC with systems you have used.
9. How do retries cause outages, and how do backoff, jitter and circuit breakers help?
10. How do you invalidate a cache, and how do you prevent a stampede?
11. Which anomalies does each PostgreSQL isolation level allow?
12. How do you migrate a large tenant's data with no downtime?

### 8.4 Kubernetes and cloud

1. What happens between `kubectl apply` and a running pod?
2. How do liveness, readiness and startup probes differ, and how can a liveness probe cause an outage?
3. What do requests and limits do, and what do throttling and OOMKilled look like for a JVM?
4. How do you deploy with no downtime?
5. How do Services, DNS and the Gateway API route a request to a pod?
6. How should secrets be managed, and how does a workload get an identity?
7. Which metrics should drive autoscaling for a JVM service?
8. How do you debug Pending, CrashLoopBackOff, ImagePullBackOff, and a Service that does not answer?
9. When do you use a StatefulSet, and why is running databases on Kubernetes debated?
10. How do you run a scheduled job exactly once in a multi-pod deployment?
11. Map your current system to Azure or AWS managed services.
12. How do you isolate tenants at the cluster and at the data layer?
13. How is your current service deployed, and what would you change about it?

### 8.5 System design prompts

1. A rate limiter for a public API (Day 11)
2. A payment service for a marketplace (Day 13)
3. A hotel reservation system (Day 16)
4. A notification service (Day 16)
5. An order and delivery-slot pipeline (Day 20)
6. An AI support assistant (Day 23)
7. A distributed job scheduler (Day 27)
8. Fraud detection for a pay-later booking using a third-party API
9. A licence and entitlement service for a multi-tenant product (your home ground; practise it without proprietary details)
10. A URL shortener, as a warm-up

For every design, check that you covered: requirements and what is out of scope, the API, the data model, the main flow, the one or two hard parts in depth, failure handling, and the trade-offs you chose.

### 8.6 AI and machine learning

1. What is a token, and why do context size and token price matter in a design?
2. Why do language models hallucinate, and what reduces it?
3. What do temperature and top-p change?
4. What is an embedding, and how does vector search work?
5. What are the stages of retrieval-augmented generation, and how do you evaluate retrieval separately from the answer?
6. How does the tool-calling loop work, and what are its security risks?
7. What does the Model Context Protocol add over tools defined in one application?
8. What are direct and indirect prompt injection, and how do you limit them?
9. How do you test a feature whose output varies from run to run?
10. When do you prompt, retrieve or fine-tune?
11. Why do you need training, validation and test sets?
12. How do you detect overfitting, and what do you do about it?
13. Explain loss, gradient descent, learning rate, epoch and batch in two sentences each.
14. When does accuracy mislead, and what do precision, recall and F1 add?
15. What is a transformer, and what does attention do?
16. How do full fine-tuning, LoRA and QLoRA differ?
17. What is quantisation, and what does it cost?
18. Why did you pick your base model and dataset, and what did the numbers show?
19. How would you serve an open model at 50 requests a second, and what drives the cost?
20. What do GDPR and the EU AI Act mean for a feature that sees customer data?

### 8.7 AI security and reviewing AI-written code

Section 7.5 has the material. Days 24 and 26 rehearse these.

1. How do you review a pull request that an AI wrote? What do you look at first?
2. Which defects are more common in AI-written code than in a colleague's code?
3. An assistant added a dependency you do not know. What do you do?
4. An assistant made a failing test pass. How do you check that it fixed the code and not the test?
5. What may go into an AI tool, and how do you enforce that in a team?
6. What can your coding agent do without asking you, and how did you decide that?
7. What is prompt injection, and why is a better system prompt not a fix?
8. What is the lethal trifecta, and how do you break it for a coding agent?
9. Who is accountable for a defect in AI-written code, and how does your process show that?
10. How do you stop a model from calling a tool on behalf of the wrong user?
11. How do you keep one tenant's data out of another tenant's answers in a retrieval feature?
12. What do you log from an LLM feature, and what must stay out of the logs?
13. What does a threat model for an LLM feature contain that an ordinary one does not?
14. How would you introduce AI coding tools to a team of fifteen at a bank?
15. Tell me about a time AI-written code was wrong or unsafe. How did you catch it?

---

## 9. Behavioural interviews

### 9.1 Your stories

Write each one as situation, task, action, result. Say "I" for what you did.

| Story | From your résumé | Use it for |
|---|---|---|
| Tenant migration and cutover made transactional, re-runnable and gated | Broadcom | A complex project; managing risk; ambiguity |
| Race in parallel entitlement processing; async updates moved to after commit | Broadcom | Your hardest bug; technical depth |
| License-download path: 61 SQL statements measured, 5.7% removed | Broadcom | Performance; deciding from data. Be ready for "why only 5.7%?" |
| Token-refresh retry on 401 and the cache-eviction fix | Broadcom | Reliability; working across teams |
| Flaky integration tests stabilised | Broadcom | Quality; raising team productivity |
| Scrum master and senior developer for a team of eight; mentoring | Incedo | Leading without authority; conflict; coaching |
| Production escalations and log analysis | Symantec | Customer focus; working under pressure |
| Bringing an AI assistant into the team with review rules | Broadcom | Driving change; your AI answer; how you keep AI-written code safe |

Add two more that the résumé does not show: a mistake you made and what you changed afterwards, and a disagreement with a colleague or manager.

### 9.2 Questions to rehearse

1. Tell me about yourself.
2. Why the Netherlands, and why now?
3. Describe the most complex system you have worked on. What was your part?
4. Tell me about a production incident you handled.
5. Tell me about a time you disagreed with a technical decision.
6. Tell me about a mistake and what you learned.
7. How do you mentor a junior developer?
8. How do you decide what not to build?
9. How do you use AI in your work, and when has it been wrong?
10. What do you want from your next team?

More practice: the [Tech Interview Handbook's behavioural guide](https://www.techinterviewhandbook.org/behavioral-interview/).

### 9.3 Interview style in the Netherlands

This is general guidance, not research on a specific employer.

- **Be direct and specific.** Plain answers land better than polished ones. Say what you did and what it achieved.
- **Say "I" for your own contribution.** An unclear personal contribution is a reported rejection reason at Adyen.
- **Disagree openly, with reasons.** Teams are flat and interviewers expect you to challenge an idea.
- **Avoid superlatives.** Understatement with evidence is trusted more.
- **Ask real questions** about on-call, team autonomy and how decisions are made.
- **Be on time.** A 10:00 CET interview is 14:30 in India.

---

## 10. Job search playbook

### 10.1 Résumé and LinkedIn

Do the fixes in section 3 tonight. From the end of week 2, add a Projects section in your own words:

- `orderflow` (personal project): Spring Boot 4 services on Kubernetes with Kafka and the outbox pattern, traced with OpenTelemetry.
- An AI assistant built with Spring AI: retrieval over pgvector, tool calling, an MCP server and a 20-question evaluation set.
- After Day 26, security for both: static-analysis, dependency and secret scans in CI, attack cases in the assistant's evaluation set, and a written threat model.
- After week 4: a small open model fine-tuned with LoRA for message triage, compared with a prompt-only baseline and a DistilBERT classifier. Include your numbers.

### 10.2 Who to apply to

Check every employer on the IND register before you spend time on an application. Search by legal entity name, because brands are often registered as "Example Netherlands B.V.".

- **Product and platform companies.** Booking.com, Adyen, Databricks, Picnic and Optiver were named as recognised sponsors in December 2026 listings. Others worth checking are Mollie, bol, Just Eat Takeaway, Uber, Miro, Backbase, Elastic, JetBrains and ASML.
- **Banks and insurers.** ING, ABN AMRO, Rabobank and NN Group. Their Java, Spring and Azure stacks are close to yours, and your PKI and security background is an asset.
- **TomTom.** You worked there from 2011 to 2014 and its headquarters are in Amsterdam. Message former colleagues who are now in the Netherlands and ask for a referral.
- **Lower priority.** Staffing agencies and contract roles, because many require existing work rights; roles that require Dutch; roles budgeted under €80,000.

### 10.3 Where to look

- Company careers pages for the names above. This is the most reliable source.
- LinkedIn Jobs, filtered to the Netherlands, with "visa sponsorship" or "relocation" in the search.
- [Relocate.me](https://relocate.me/) for roles with relocation support.
- Boards that list roles at recognised sponsors, found in the December 2026 search: RemJobs, NoDutchNeeded and Landed. I have not vetted them, so use them as leads and confirm on the employer's site.
- Pay research: [Levels.fyi](https://www.levels.fyi/) and Gergely Orosz's article on [software salaries in the Netherlands](https://blog.pragmaticengineer.com/software-engineering-salaries-in-the-netherlands-and-europe/), which explains why pay differs so much between local companies and international ones.

### 10.4 Recruiter-screen answers

| Question | Your answer should contain |
|---|---|
| Visa | "I need highly skilled migrant sponsorship. Is the hiring entity a recognised sponsor with the IND?" Ask this in the first call. |
| Salary | A range that starts above the visa floor. For example: "€85,000 to €95,000 including holiday allowance, depending on the level and the full package." Adjust it per company from the pay sources above. |
| Notice period | Your real notice period. A relocation hire usually takes two to three months end to end, so it rarely blocks an offer. |
| Why the Netherlands, why now | A specific, honest reason. Your TomTom years are a natural link. |
| Relocation | When you could move and who moves with you. Ask about relocation support and whether the employer applies for the 27% tax scheme. |
| Availability | Interview slots in Dutch morning hours, which are your afternoon. |

### 10.5 Tracker

Keep one spreadsheet with these columns: company, role, link, date applied, legal entity checked on the IND register, salary band, contact, stage, next action, next action date.

Targets:

- 15 applications by 25 December and 30 by 1 January
- 5 referral requests by 1 January
- 5–10 new applications a week from then on
- Every application older than 10 days followed up once

Dutch offices are thin between 25 December and 1 January, so expect most replies from Monday 4 January.

### 10.6 Dossier for each interview

One page per company:

- What the product does and who pays for it
- Two posts from its engineering blog, with one thing you would ask about each
- The stack named in the posting, matched to your evidence
- The interview format, from the recruiter and from candidate reports
- Three reasons you fit
- Five questions to ask

### 10.7 What to expect on timing

- Loops at Booking.com and Adyen reportedly take four to six weeks.
- The IND must decide within 90 days and is often faster for recognised sponsors.
- With your notice period on top, applications sent now point to offers in February and a start date in April or May. That is my estimate, not a quoted figure.

---

## 11. After week 4

Pick one path and give it four more weeks at a lighter pace.

**Deeper on training**

- [fast.ai Practical Deep Learning](https://course.fast.ai/): the best free hands-on course.
- Karpathy's [Neural Networks: Zero to Hero](https://karpathy.ai/zero-to-hero.html): build everything yourself, starting with [micrograd](https://www.youtube.com/watch?v=VMj-3S1tku0).
- [LLMs from scratch](https://github.com/rasbt/LLMs-from-scratch): code for building a GPT-style model step by step.
- The rest of the [Hugging Face LLM course](https://huggingface.co/learn/llm-course/chapter1/1) (link not checked).
- The last part of Karpathy's [Let's build GPT](https://www.youtube.com/watch?v=kCc8FmEb1nY), if any is left after Day 28.

**Deeper on AI engineering**

- [LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp): retrieval, evaluation and monitoring as a free course.
- [MLOps Zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp): tracking experiments, deployment, monitoring.
- Karpathy's [Deep Dive into LLMs](https://www.youtube.com/watch?v=7xTGNNLPyMI): three and a half hours on how these systems work.
- OWASP's [Top 10 for Agentic Applications](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) and [AI agent security cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), if you move toward agent systems.

**Deeper on backend**

- Martin Kleppmann's [distributed systems lectures](https://www.youtube.com/playlist?list=PLeKd45zvjcDFUEv_ohr_HdUFe97RItdiB).
- [Kotlin Koans](https://kotlinlang.org/docs/koans.html): two evenings to read and write Kotlin, which several Amsterdam listings pair with Java.
- [Spring Academy](https://spring.academy/courses) courses for areas you want to refresh.
- Keep coding three times a week from the [NeetCode roadmap](https://neetcode.io/roadmap) or [Grind 75](https://www.techinterviewhandbook.org/grind75/), and one design a week from the [Tech Interview Handbook](https://www.techinterviewhandbook.org/system-design/).

Certifications such as CKAD or the Azure developer exams cost money. Take one only if an employer you want asks for it.

---

## 12. Sources and link notes

**Link check, 18 December 2026.** Every resource link in sections 5–11 returned a page, with two exceptions that could not be reached from the network this plan was written on: huggingface.co, which that network blocks, and jenkov.com, which did not respond. Those links are marked "not checked" where they appear. The Hugging Face course chapters and the Bitext dataset were confirmed through search results instead. The AI security links added later that day were checked too. Meta's blog and Levels.fyi refused the automated check on the last run, so open them in a browser.

The source links below came from search results. Some of them (Glassdoor and several job boards) refuse automated checks, so open them in a browser. Three that had already expired are listed without a link.

**Market**

- tre plus, [Developer vacancies Netherlands, November 2026](https://treplus.dev/en/insights/developer-vacancies-netherlands-november-2026)
- Van de Blaak, [More or fewer programmers needed in 2027?](https://www.vandeblaak.com/blog/programmeurs-nodig-2027/?lang=en)
- IPMERC, [36,000 more people in IT, and the market still cools](https://ipmerc.com/research/papers/cooling-without-loosening)
- Pearson & Partners, "The real developer market" (page no longer online)

**Postings**

- [ABN AMRO senior Java developer](https://www.banken.nl/vacatures/41189/abn-amro/senior-java-developer)
- ING senior Java dev engineer, a LinkedIn posting that has since been removed
- [Rabobank software engineer, Java 21+](https://www.dreamworkhq.com/job/eab2d293-dde8-45de-aeee-335a4dd2a6bb) and [Rabobank squad Gerbera](https://www.banken.nl/vacatures/45368/rabobank/java-developer-squad-gerbera)
- Kadaster and agency listings, through freehire.me and CodeGuild (the CodeGuild listing has since been removed)

**Visa, tax and pay**

- IND, [Fees and required amounts for 2027 known](https://ind.nl/en/news/fees-and-required-amounts-for-2027-known)
- IND, [Highly skilled migrant](https://ind.nl/en/residence-permits/work/highly-skilled-migrant)
- Business.gov.nl, [30% ruling: compensation down to 27%](https://business.gov.nl/amendments/30-percent-ruling-compensation-down-to-27-percent/) and [The expat scheme](https://business.gov.nl/staff/employing-staff/the-expat-scheme-30-percent-ruling-in-the-netherlands/)
- Cardon & Company, [30% ruling changes in 2027](https://www.cardon.nl/blog/30-ruling-new-rules) (the indexed salary norm)
- Sponsorship listings: [Next Level Jobs](https://nextleveljobs.eu/blog/visa-sponsorship/nl), [RemJobs](https://www.remjobs.works/jobs/visa-sponsorship/the-netherlands/software-engineering), [Landed](https://www.landed.jobs/articles/companies-that-sponsor-visas-netherlands-2026), [NoDutchNeeded](https://nodutchneeded.com/visa-sponsor-jobs)
- Glassdoor, [senior Java developer salaries in Amsterdam](https://www.glassdoor.com/Salaries/amsterdam-netherlands-senior-java-developer-salary-SRCH_IL.0,21_IM1112_KO22,43.htm)

**Interview processes**

- Design Gurus, [Booking.com interview process, round by round](https://www.designgurus.io/answers/detail/what-is-the-booking-com-interview-process-like-round-by-round)
- Taro, [Booking.com senior software engineer, Amsterdam](https://www.jointaro.com/interviews/companies/bookingcom/experiences/senior-software-engineer-amsterdam-may-29-2025-no-offer-neutral-4678e62e/)
- Interview Legend, [Adyen interview guide](https://interviewlegend.com/guides/adyen)
- Final Round AI, [Adyen interview process](https://www.finalroundai.com/blog/adyen-interview-process)

**Versions and rules**

- Spring, [Spring AI 2.1.0 GA](https://spring.io/blog/2026/11/20/spring-ai-2-1-0-GA-available-now/)
- endoflife.date, [Spring Boot](https://endoflife.date/spring-boot)
- OpenJDK, [JDK 27 general availability](https://mail.openjdk.org/archives/list/announce@openjdk.org/thread/ORGGLMN75HFEWP7YL3ZLGHLYHVIBJDYT/)
- [Digital Omnibus on AI, Regulation (EU) 2026/1744](https://www.regulation-ai.eu/en/omnibus/) (a secondary summary of the EU AI Act deadlines)

**AI security**

- Veracode, [GenAI Code Security, Fall 2026](https://www.veracode.com/blog/fall-2026-genai-code-security/) and [AI Code Security Has a Java Problem](https://www.veracode.com/blog/ai-code-security-java-problem/). Veracode sells security tools, and the benchmark covers four weakness types.
- Spracklen and others, [We Have a Package for You!](https://arxiv.org/abs/2406.10279), USENIX Security 2025
- Cloud Security Alliance, [research note on prompt injection against AI agents in GitHub workflows](https://labs.cloudsecurityalliance.org/research/csa-research-note-claude-code-github-action-prompt-injection/). Reports of this research give different publication dates in 2026.
- Autoriteit Persoonsgegevens, [Caution: use of AI chatbot may lead to data breaches](https://www.autoriteitpersoonsgegevens.nl/en/current/caution-use-of-ai-chatbot-may-lead-to-data-breaches), 6 August 2024
- OWASP, [Top 10 for LLM Applications 2026](https://genai.owasp.org/top-10-for-llm-applications-2026/) (published August 2026; OWASP's older page still shows the 2025 list) and [Top 10 for Agentic Applications](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) (December 2025)
- OpenSSF, [Security-Focused Guide for AI Code Assistant Instructions](https://best.openssf.org/Security-Focused-Guide-for-AI-Code-Assistant-Instructions.html), August 2025
- Model Context Protocol, [Security best practices](https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices) and [Authorization](https://modelcontextprotocol.io/specification/latest/basic/authorization)
- Anthropic, Claude Code [security](https://code.claude.com/docs/en/security) and [sandboxing](https://code.claude.com/docs/en/sandboxing) documentation
- Simon Willison, [The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/), June 2025, and Meta, [Agents Rule of Two](https://ai.meta.com/blog/practical-ai-agent-security/), October 2025
- European Commission, [AI literacy: questions and answers](https://digital-strategy.ec.europa.eu/en/faqs/ai-literacy-questions-answers), updated 26 November 2026
