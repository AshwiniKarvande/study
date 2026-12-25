"""Schedule data for the master plan (12 weeks, 8-week cut, day-level blocks for the weeks written so far).

Text may contain tokens that docs_gen.py expands from the real content:
    {T:JV3}        link to a topic            {L:AL2.2}      link to one question
    {Q:JV3:3}      links to the 3-star questions of a topic; {Q:JV3:23} = 3 and 2 stars; {Q:JV3:all}; {Q:JV3:3[0:5]} slices
    {N:JV3:3}      how many 3-star questions
"""
import datetime

START = datetime.date(2026, 12, 28)      # Monday of week 1

# week-level table: (focus, volumes and topics, algorithms, shell, checkpoint)
WEEKS = [
    ('Baseline and Java core', 'V01: JV1, JV2, JV6', 'Timed baseline; AL1 complexity; AL2 arrays and hashing', 'SH1 quoting, variables, conditionals',
     'Self-ratings logged; hours re-weighted'),
    ('Concurrency, JVM, modern Java', 'V01: JV3, JV4, JV5', 'AL3 two pointers and sliding window', 'SH1 loops, functions, exit codes, strict mode',
     'JVQ quiz ≥ 80% · Mock A: Java · Coding sim 1 (live, 45 min)'),
    ('Spring core and Boot; Java tooling; Python starts', 'V02: SP1, SP2 · V01: JV7 · V11: PY1, PY2, PY3', 'AL4 stacks and queues; AL5 binary search',
     'SH2 grep, sed, awk', ''),
    ('Spring web, transactions, testing; JPA basics', 'V02: SP3, SP4, SP5 · V03: HB1, HB2', 'AL6 linked lists and LRU', 'SH2 find, xargs, sort, uniq, jq',
     'SPQ and JVQ re-quiz ≥ 80% · start applying · Coding sim 2 (60-min assessment)'),
    ('JPA performance, locking; SQL core', 'V03: HB3, HB4, HB5 · V04: SQ1, SQ2 · V02: SP6, SP7', 'AL7 trees, BST, trie', 'SH3 files, permissions, redirects', ''),
    ('Indexes, plans, isolation, schema design', 'V04: SQ3, SQ4, SQ5, SQ6 · V03: HB6 · V02: SP8', 'AL8 heaps; AL12 intervals and greedy', 'SH3 processes, signals, cron',
     'Mock B: SQL and JPA · Coding sim 3 (live with follow-up)'),
    ('REST, OpenAPI, Spring Security', 'V05: RE1 to RE6 · V06: SC2, SC3', 'AL9 graphs: BFS and DFS', 'SH4 curl + jq, openssl certificate check', ''),
    ('Security core; Python intermediate', 'V06: SC1, SC4 to SC7 · V11: PY4, PY5, PY6 · V04: SQ7, SQ8', 'AL9 graphs: topological sort, union-find, Dijkstra',
     'SH5 safe and portable scripting', 'Mock C: API and security · Coding sim 4 (90-min assessment with SQL)'),
    ('Principles, patterns, architecture, testing', 'V07: SE1, SE2, SE3, SE6, SE10, SE11', 'AL10 backtracking (plain editor from here)',
     'SH4 kubectl, docker, JVM helper scripts', ''),
    ('Distributed systems, Kafka, platform; first designs', 'V08: SE4, SE5, SE7, SE8, SE12 · V09: first 4 designs', 'AL11 dynamic programming I',
     'SH6 Linux troubleshooting', 'Mock D: system design · Coding sim 5 (log-report task)'),
    ('AI and agents; Python for AI', 'V10: AI1 to AI11 · V11: PY7 to PY11', 'AL11 DP II; AL13 concurrency problems', 'SH4 remaining scripts; SH7, SH8',
     'Mock E: AI'),
    ('Behavioural, remaining designs, full mock loop', 'V12: BH1 to BH6 · V09: remaining designs · X1, X3, X4, X5', 'AL14 practical tasks; AL16 timed sets; AL17, AL18; redo list',
     'Timed shell exercises', 'Mock F: full loop with a live coding round · Coding sim 6 (skeleton task and concurrency)'),
]

# 8-week cut: (focus, what is in it)
WEEKS8 = [
    ('Java', 'V01 JV1 to JV5 (JV6, JV7, JV8 skimmed) · AL1 to AL3 · SH1'),
    ('Spring, Hibernate; Python starts', 'V02 SP1 to SP5 · V03 HB1 to HB4 · V11 PY1 to PY3 · AL4, AL5 · SH2'),
    ('SQL, REST and OpenAPI', 'V04 SQ1 to SQ6 · V05 RE1 to RE5 · AL6, AL7 · SH3'),
    ('Security; Python', 'V06 SC1 to SC6 · V11 PY4 to PY6 · AL8, AL12 · SH4 half'),
    ('Software engineering', 'V07 SE1, SE2, SE3, SE6 · V08 SE4, SE5, SE7, SE8 · AL9 · SH5'),
    ('System design; AI starts', 'V09 first 6 designs · V10 AI1 to AI4 · AL10, AL11 · SH6'),
    ('AI and agents; behavioural', 'V10 AI5 to AI8 · V12 BH1 to BH4 · V11 PY7, PY8 · AL13 · X1'),
    ('Mocks and revision week', 'Full mock loop · weak-spot pass · revision pack · AL14, AL16'),
]

# day-level blocks: week -> list of (weekday, [(minutes, tag, text)])
DAYS = {
    1: [
        ('Mon', [
            (45, 'CODE', 'Baseline, cold. In a plain editor with no autocomplete and no notes, solve {L:AL2.2} and {L:AL3.5} in 45 minutes in total. '
                         'Write down your minutes, where you stalled and whether each passed in the coding log (02-tracker.md). Then read the solutions.'),
            (15, 'DIAG', 'Diagnostic. In the tracker, rate every topic from 1 (never used) to 5 (could teach it). Mark the three weakest per volume: they get extra time from week 4.'),
            (60, 'STUDY', 'Read the notes of {T:JV1}. Cover the answers and say the short answer of each {Q:JV1:3} aloud. Mark the ones you could not answer.'),
        ]),
        ('Tue', [
            (75, 'STUDY', 'Read the detailed answers of the questions you missed, then the detailed answers of {Q:JV1:2}.'),
            (30, 'ALOUD', 'Say the short answers of {Q:JV1:3} aloud again, in order, without looking.'),
            (15, 'CARDS', 'Copy the short answer of every question you missed onto a flashcard (paper or Anki).'),
        ]),
        ('Wed', [
            (45, 'CODE', 'Read the notes of {T:AL1}, then answer {Q:AL1:3} aloud. Build the cost table of Java collections from memory on paper.'),
            (75, 'STUDY', 'Read the notes of {T:JV2}. Say the short answers of {Q:JV2:3[0:6]} aloud, then read their detailed answers.'),
        ]),
        ('Thu', [
            (75, 'STUDY', 'Finish {Q:JV2:3} and read {Q:JV2:2}.'),
            (30, 'ALOUD', 'Say the short answers of all {Q:JV2:3} aloud, in order, without looking.'),
            (15, 'CARDS', 'Flashcards for every miss, then review the JV1 cards.'),
        ]),
        ('Fri', [
            (45, 'CODE', 'Re-solve {L:AL2.1} and {L:AL2.2} in Java without looking (target 10 and 20 minutes), then solve {L:AL2.3} fresh. Write the Python version of one of them.'),
            (75, 'STUDY', 'Read the notes of {T:JV6}, then {Q:JV6:3} and {Q:JV6:2} (BigDecimal for money and java.time come up often).'),
        ]),
        ('Sat', [
            (120, 'LAB', 'Katas {L:JV8.1} to {L:JV8.4}, then {L:JV8.5} (LRU cache). For each: attempt it for the target time without looking, then compare with the solution, then try the follow-up.'),
            (45, 'QUIZ', 'Weekly quiz. Against the clock, say the short answers of every 3-star question of JV1, JV2 and JV6. Score 2 for correct without notes, 1 for partly, 0 for missed. Target 80% of the maximum.'),
            (15, 'LOG', 'Error log. For every miss write the cause: did not know, forgot, mixed up, or ran out of time.'),
            (60, 'FLEX', 'Catch up, or read the 2-star and 1-star questions of JV1 and JV2 that you have not read yet.'),
        ]),
        ('Sun', [
            (45, 'REVIEW', 'Spaced review: the 3-star short answers of JV1 and JV2 once more, then the cards you missed.'),
            (30, 'SHELL', 'Read the notes of {T:SH1} and run the scripts of {Q:SH1:3} on your machine. Note: macOS ships bash 3.2, so some features need Linux (the text says which).'),
            (45, 'PLAN', 'Plan week 2. Update the tracker: hours spent, self-ratings, the three things you would cut if you fell behind.'),
        ]),
    ],
    2: [
        ('Mon', [
            (45, 'CODE', 'Read the notes of {T:AL3} (two pointers vs window). Solve {L:AL3.1}, {L:AL3.2}, then {L:AL3.3} (3Sum).'),
            (75, 'STUDY', 'Read the notes of {T:JV3}. Say the short answers of {Q:JV3:3[0:4]} aloud.'),
        ]),
        ('Tue', [
            (75, 'STUDY', 'Read the detailed answers of {Q:JV3:3[0:4]}, then {Q:JV3:3[4:8]}.'),
            (30, 'ALOUD', 'Say the short answers of {Q:JV3:3[0:8]} aloud without looking.'),
            (15, 'CARDS', 'Flashcards for every miss.'),
        ]),
        ('Wed', [
            (45, 'CODE', 'Solve {L:AL3.4} and re-solve {L:AL3.5} without looking; then attempt {L:AL3.7} (minimum window, hard).'),
            (75, 'STUDY', 'Finish {Q:JV3:3} and read {Q:JV3:2}.'),
        ]),
        ('Thu', [
            (75, 'STUDY', 'Read the notes of {T:JV4}, then {Q:JV4:3} (memory areas, GC, leak hunting, container limits).'),
            (30, 'ALOUD', 'Say the short answers of {Q:JV4:3} aloud without looking.'),
            (15, 'CARDS', 'Flashcards for every miss.'),
        ]),
        ('Fri', [
            (45, 'CODE', 'Write the Python solutions of {L:AL3.3} and {L:AL3.5} from memory, then compare with the book.'),
            (75, 'STUDY', 'Read the notes of {T:JV5}, then {Q:JV5:3} and {Q:JV5:2}.'),
        ]),
        ('Sat', [
            (45, 'SIM', 'Coding simulation 1 (live, 45 minutes). Pick two problems you have not solved yet from AL2 and AL3. Think aloud as if someone listened, write the code in a plain editor, test it, state the complexity. Score yourself 1 to 5 on correctness, complexity, code quality, testing and communication; log it.'),
            (75, 'LAB', 'Katas {L:JV8.16} to {L:JV8.19} (counter, producer-consumer, parallel sum, CompletableFuture fan-out).'),
            (45, 'QUIZ', 'Take the {T:JVQ} cold, then mark it. Target 80%. Re-read the answers of every miss.'),
            (15, 'LOG', 'Error log.'),
            (60, 'FLEX', 'Read {Q:JV4:2} and {Q:JV3:1}; or catch up.'),
        ]),
        ('Sun', [
            (45, 'MOCK', 'Mock A: Java. Ask an AI assistant to interview you for 30 minutes on JV1 to JV5 using the prompt in the section "Mock interview prompt" below, then 15 minutes to read its notes on your weakest answers.'),
            (30, 'SHELL', 'Finish {Q:SH1:3} and {Q:SH1:2}: loops, functions, exit codes, strict mode, trap.'),
            (45, 'REVIEW', 'Spaced review of JV1 to JV5 cards, then plan week 3 (Spring and Python).'),
        ]),
    ],
}
