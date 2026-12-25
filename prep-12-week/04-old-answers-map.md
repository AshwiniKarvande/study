# Where the earlier 117 answers went

**Map from the four-week plan answers to the volumes**

<a id="contents"></a>

## Contents

- [Status](#status)
- [8.1 Java](#8-1-java)
- [8.2 Spring and persistence](#8-2-spring-and-persistence)
- [8.3 Distributed systems and Kafka](#8-3-distributed-systems-and-kafka)
- [8.4 Kubernetes and cloud](#8-4-kubernetes-and-cloud)
- [8.5 System design prompts](#8-5-system-design-prompts)
- [8.6 AI and machine learning](#8-6-ai-and-machine-learning)
- [8.7 AI security](#8-7-ai-security)
- [9.1 Follow-up from the stories table](#9-1-follow-up-from-the-stories-table)
- [9.2 Behavioural questions](#9-2-behavioural-questions)
- [10.4 Recruiter-screen questions](#10-4-recruiter-screen-questions)

<a id="status"></a>

## Status

60 of 117 earlier answers are already in a volume (revised, rated and indexed). The others move when their volume is written; the volume that will hold them is shown. The original [interview answers](../interview-answers-netherlands.md) stay untouched.

<a id="8-1-java"></a>

## 8.1 Java

| Old | Question | Now |
|---|---|---|
| Q1 | What does the Java Memory Model guarantee for `volatile`, and what does it not? | [JV3.2](V01-java.md#jv3-2) |
| Q2 | When would you choose `synchronized`, `ReentrantLock` or `StampedLock`? | [JV3.6](V01-java.md#jv3-6) |
| Q3 | How does `ConcurrentHashMap` stay thread-safe, and what can go wrong inside `computeIfAbsent`? | [JV3.15](V01-java.md#jv3-15) |
| Q4 | How are virtual threads scheduled, what is pinning, and when should you not use them? | [JV3.17](V01-java.md#jv3-17) |
| Q5 | Which executor does `CompletableFuture` use by default, and why does that matter? | [JV3.12](V01-java.md#jv3-12) |
| Q6 | How do G1 and ZGC differ, and how do you diagnose long pauses? | [JV4.2](V01-java.md#jv4-2) |
| Q7 | How do you find a memory leak in production? | [JV4.3](V01-java.md#jv4-3) |
| Q8 | What problems do records, sealed types and pattern matching solve? Give an exhaustive `switch`. | [JV5.1](V01-java.md#jv5-1) |
| Q9 | What breaks when a `HashMap` key is mutable? | [JV2.4](V01-java.md#jv2-4) |
| Q10 | How does `HashMap` handle collisions? | [JV2.3](V01-java.md#jv2-3) |
| Q11 | What is safe publication, and how does immutability help? | [JV3.8](V01-java.md#jv3-8) |
| Q12 | When do parallel streams hurt? | [JV2.12](V01-java.md#jv2-12) |
| Q13 | How do `ClassNotFoundException` and `NoClassDefFoundError` differ? | [JVQ.17](V01-java.md#jvq-17) |
| Q14 | How do container memory and CPU limits affect the JVM? | [JV4.4](V01-java.md#jv4-4) |
| Q15 | What changed in your daily code between Java 8 and Java 21 or 25? | [JV5.3](V01-java.md#jv5-3) |

<a id="8-2-spring-and-persistence"></a>

## 8.2 Spring and persistence

| Old | Question | Now |
|---|---|---|
| Q1 | How does Spring Boot decide which beans to auto-configure? | planned: V02 and V03 |
| Q2 | Why does `@Transactional` not apply on a private method or a self-call? | planned: V02 and V03 |
| Q3 | Give one use each for `REQUIRED`, `REQUIRES_NEW` and `NESTED`. | planned: V02 and V03 |
| Q4 | Which exceptions roll a transaction back by default? | planned: V02 and V03 |
| Q5 | How do you run a side effect only after commit, and what if the side effect fails? | [JV6.1](V01-java.md#jv6-1) |
| Q6 | How do you detect and fix N+1 queries, and what does each fix cost? | [JV3.21](V01-java.md#jv3-21) |
| Q7 | When do you choose optimistic or pessimistic locking? | [JV3.6](V01-java.md#jv3-6) |
| Q8 | What do the first-level cache, dirty checking and flush modes do? | planned: V02 and V03 |
| Q9 | Why is open-session-in-view a problem? | [JVQ.9](V01-java.md#jvq-9) |
| Q10 | What goes wrong with mutable state in a singleton bean? | planned: V02 and V03 |
| Q11 | How does a resource server validate a JWT? | planned: V02 and V03 |
| Q12 | When do you use `@SpringBootTest`, a slice test, or Testcontainers? | [JV3.21](V01-java.md#jv3-21) |
| Q13 | How do you change a schema with no downtime using Liquibase? | [JV2.5](V01-java.md#jv2-5) |
| Q14 | What causes connection pool exhaustion, and what are the symptoms? | [JV3.18](V01-java.md#jv3-18) |
| Q15 | What in Spring Boot 4 affects a migration from 3.x? | planned: V02 and V03 |

<a id="8-3-distributed-systems-and-kafka"></a>

## 8.3 Distributed systems and Kafka

| Old | Question | Now |
|---|---|---|
| Q1 | How does Kafka guarantee ordering, and how do you choose a key? | [JV3.10](V01-java.md#jv3-10) |
| Q2 | What happens in a consumer rebalance, and how do you avoid processing twice? | [JV3.4](V01-java.md#jv3-4) |
| Q3 | What do Kafka transactions give you, and what do they not? | [JV7.5](V01-java.md#jv7-5) |
| Q4 | What is the dual-write problem, and how does an outbox solve it? Polling or change data capture? | [JV1.4](V01-java.md#jv1-4) |
| Q5 | Orchestration or choreography for a saga? How do you design compensation? | planned: V08 |
| Q6 | Design idempotency keys for a payment API. | planned: V08 |
| Q7 | Why is a Redis lock not enough for correctness, and what is a fencing token? | [AL1.4](V13-algorithms.md#al1-4) |
| Q8 | Explain CAP and PACELC with systems you have used. | planned: V08 |
| Q9 | How do retries cause outages, and how do backoff, jitter and circuit breakers help? | planned: V08 |
| Q10 | How do you invalidate a cache, and how do you prevent a stampede? | [JV3.9](V01-java.md#jv3-9) |
| Q11 | Which anomalies does each PostgreSQL isolation level allow? | planned: V08 |
| Q12 | How do you migrate a large tenant's data with no downtime? | [JV3.21](V01-java.md#jv3-21) |

<a id="8-4-kubernetes-and-cloud"></a>

## 8.4 Kubernetes and cloud

| Old | Question | Now |
|---|---|---|
| Q1 | What happens between `kubectl apply` and a running pod? | [JVQ.13](V01-java.md#jvq-13) |
| Q2 | How do liveness, readiness and startup probes differ, and how can a liveness probe cause an outage? | [JV3.11](V01-java.md#jv3-11) |
| Q3 | What do requests and limits do, and what do throttling and OOMKilled look like for a JVM? | planned: V08 |
| Q4 | How do you deploy with no downtime? | [SH1.12](V14-shell.md#sh1-12) |
| Q5 | How do Services, DNS and the Gateway API route a request to a pod? | planned: V08 |
| Q6 | How should secrets be managed, and how does a workload get an identity? | [AL1.10](V13-algorithms.md#al1-10) |
| Q7 | Which metrics should drive autoscaling for a JVM service? | planned: V08 |
| Q8 | How do you debug Pending, CrashLoopBackOff, ImagePullBackOff, and a Service that does not answer? | planned: V08 |
| Q9 | When do you use a StatefulSet, and why is running databases on Kubernetes debated? | [SH1.14](V14-shell.md#sh1-14) |
| Q10 | How do you run a scheduled job exactly once in a multi-pod deployment? | [JV4.3](V01-java.md#jv4-3) |
| Q11 | Map your current system to Azure or AWS managed services. | planned: V08 |
| Q12 | How do you isolate tenants at the cluster and at the data layer? | [AL15.5](V13-algorithms.md#al15-5) |
| Q13 | How is your current service deployed, and what would you change about it? | [JV2.13](V01-java.md#jv2-13) |

<a id="8-5-system-design-prompts"></a>

## 8.5 System design prompts

| Old | Question | Now |
|---|---|---|
| Q1 | A rate limiter for a public API (Day 11) | planned: V09 |
| Q2 | A payment service for a marketplace (Day 13) | planned: V09 |
| Q3 | A hotel reservation system (Day 16) | planned: V09 |
| Q4 | A notification service (Day 16) | planned: V09 |
| Q5 | An order and delivery-slot pipeline (Day 20) | planned: V09 |
| Q6 | An AI support assistant (Day 23) | planned: V09 |
| Q7 | A distributed job scheduler (Day 27) | planned: V09 |
| Q8 | Fraud detection for a pay-later booking using a third-party API | planned: V09 |
| Q9 | A licence and entitlement service for a multi-tenant product (your home ground; practise it without proprie... | planned: V09 |
| Q10 | A URL shortener, as a warm-up | planned: V09 |

<a id="8-6-ai-and-machine-learning"></a>

## 8.6 AI and machine learning

| Old | Question | Now |
|---|---|---|
| Q1 | What is a token, and why do context size and token price matter in a design? | [JV6.3](V01-java.md#jv6-3) |
| Q2 | Why do language models hallucinate, and what reduces it? | [JVQ.11](V01-java.md#jvq-11) |
| Q3 | What do temperature and top-p change? | [JV1.9](V01-java.md#jv1-9) |
| Q4 | What is an embedding, and how does vector search work? | [JV3.4](V01-java.md#jv3-4) |
| Q5 | What are the stages of retrieval-augmented generation, and how do you evaluate retrieval separately from th... | planned: V10 |
| Q6 | How does the tool-calling loop work, and what are its security risks? | [JV4.5](V01-java.md#jv4-5) |
| Q7 | What does the Model Context Protocol add over tools defined in one application? | planned: V10 |
| Q8 | What are direct and indirect prompt injection, and how do you limit them? | [JV4.9](V01-java.md#jv4-9) |
| Q9 | How do you test a feature whose output varies from run to run? | planned: V10 |
| Q10 | When do you prompt, retrieve or fine-tune? | planned: V10 |
| Q11 | Why do you need training, validation and test sets? | [JV3.21](V01-java.md#jv3-21) |
| Q12 | How do you detect overfitting, and what do you do about it? | [JV3.9](V01-java.md#jv3-9) |
| Q13 | Explain loss, gradient descent, learning rate, epoch and batch in two sentences each. | planned: V10 |
| Q14 | When does accuracy mislead, and what do precision, recall and F1 add? | planned: V10 |
| Q15 | What is a transformer, and what does attention do? | [JVQ.11](V01-java.md#jvq-11) |
| Q16 | How do full fine-tuning, LoRA and QLoRA differ? | [JV3.21](V01-java.md#jv3-21) |
| Q17 | What is quantisation, and what does it cost? | [JVQ.11](V01-java.md#jvq-11) |
| Q18 | Why did you pick your base model and dataset, and what did the numbers show? | planned: V10 |
| Q19 | How would you serve an open model at 50 requests a second, and what drives the cost? | [AL1.5](V13-algorithms.md#al1-5) |
| Q20 | What do GDPR and the EU AI Act mean for a feature that sees customer data? | [JV4.11](V01-java.md#jv4-11) |

<a id="8-7-ai-security"></a>

## 8.7 AI security

| Old | Question | Now |
|---|---|---|
| Q1 | How do you review a pull request that an AI wrote? What do you look at first? | planned: V10 |
| Q2 | Which defects are more common in AI-written code than in a colleague's code? | planned: V10 |
| Q3 | An assistant added a dependency you do not know. What do you do? | [JV7.1](V01-java.md#jv7-1) |
| Q4 | An assistant made a failing test pass. How do you check that it fixed the code and not the test? | planned: V10 |
| Q5 | What may go into an AI tool, and how do you enforce that in a team? | [JV3.4](V01-java.md#jv3-4) |
| Q6 | What can your coding agent do without asking you, and how did you decide that? | planned: V10 |
| Q7 | What is prompt injection, and why is a better system prompt not a fix? | [JV1.10](V01-java.md#jv1-10) |
| Q8 | What is the lethal trifecta, and how do you break it for a coding agent? | [JV3.4](V01-java.md#jv3-4) |
| Q9 | Who is accountable for a defect in AI-written code, and how does your process show that? | planned: V10 |
| Q10 | How do you stop a model from calling a tool on behalf of the wrong user? | planned: V10 |
| Q11 | How do you keep one tenant's data out of another tenant's answers in a retrieval feature? | planned: V10 |
| Q12 | What do you log from an LLM feature, and what must stay out of the logs? | [SH1.14](V14-shell.md#sh1-14) |
| Q13 | What does a threat model for an LLM feature contain that an ordinary one does not? | planned: V10 |
| Q14 | How would you introduce AI coding tools to a team of fifteen at a bank? | planned: V10 |
| Q15 | Tell me about a time AI-written code was wrong or unsafe. How did you catch it? | planned: V10 |

<a id="9-1-follow-up-from-the-stories-table"></a>

## 9.1 Follow-up from the stories table

| Old | Question | Now |
|---|---|---|
| Q1 | Why only 5.7%? | planned: V12 |

<a id="9-2-behavioural-questions"></a>

## 9.2 Behavioural questions

| Old | Question | Now |
|---|---|---|
| Q1 | Tell me about yourself. | planned: V12 |
| Q2 | Why the Netherlands, and why now? | [JVQ.1](V01-java.md#jvq-1) |
| Q3 | Describe the most complex system you have worked on. What was your part? | planned: V12 |
| Q4 | Tell me about a production incident you handled. | planned: V12 |
| Q5 | Tell me about a time you disagreed with a technical decision. | planned: V12 |
| Q6 | Tell me about a mistake and what you learned. | planned: V12 |
| Q7 | How do you mentor a junior developer? | [JVQ.8](V01-java.md#jvq-8) |
| Q8 | How do you decide what not to build? | [AL15.7](V13-algorithms.md#al15-7) |
| Q9 | How do you use AI in your work, and when has it been wrong? | [JV5.4](V01-java.md#jv5-4) |
| Q10 | What do you want from your next team? | [AL15.2](V13-algorithms.md#al15-2) |

<a id="10-4-recruiter-screen-questions"></a>

## 10.4 Recruiter-screen questions

| Old | Question | Now |
|---|---|---|
| Q1 | Visa | planned: V12 |
| Q2 | Salary | planned: V12 |
| Q3 | Notice period | planned: V12 |
| Q4 | Why the Netherlands, why now | planned: V12 |
| Q5 | Relocation | planned: V12 |
| Q6 | Availability | planned: V12 |
