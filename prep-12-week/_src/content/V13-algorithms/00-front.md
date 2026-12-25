## About this volume
This volume prepares you for the coding round: the timed online assessment and the live round. It teaches the algorithm patterns through worked problems, and it gives you a round playbook and toolkit sheets so that the first five minutes of any problem are routine.

Written so far: AL1 (complexity and collection costs), AL2 (arrays, strings, hashing, prefix sums), AL3 (two pointers and sliding window) and AL15 (round playbook and toolkit). The remaining patterns (stacks, binary search, linked lists, trees, heaps, graphs, backtracking, dynamic programming, greedy and intervals, concurrency problems, practical tasks, timed simulations) follow in the next batch and use exactly the same format.

## Formats this prepares you for
These come from candidate reports that the four-week plan collected, so treat them as indicative, not as company policy.
- **Online assessment.** One employer is reported to give three questions in 90 minutes; another a timed assessment of about three hours with three SQL queries, a Java project skeleton to finish until its tests pass, and one algorithm or concurrency task.
- **Live round.** One medium problem with follow-up requirements, about 45 minutes, thinking aloud.
- **Practical task.** For example, turn JSON log lines into a report and then extend it, or build an insertion-ordered cache.
- **Review of your submission.** Two engineers question your complexity, data-structure choices and thread safety.

## How the practice loop works
1. **Baseline in week 1.** Two medium problems, 45 minutes, plain editor, no notes. Log the result; it is your starting point.
2. **Three sessions of 45 minutes a week.** Read the pattern notes, then solve the problems of that pattern: attempt for the target time without looking, then read the approach, then re-solve from memory the next day.
3. **A redo list.** Every failure goes on the list in the tracker and is re-solved blind 2, 7 and 21 days later.
4. **Simulations every second Saturday.** Six in twelve weeks, in a plain editor, scored 1 to 5 on correctness, complexity, code quality, testing and communication.

## Targets
These are my targets, chosen to be demanding but realistic. They are not industry figures.
- Weeks 1 to 4: easy in 15 minutes or less, medium in 40 minutes or less (hints allowed).
- Weeks 5 to 8: medium on a known pattern in 30 minutes or less, unaided.
- Weeks 9 to 12: two mediums in 60 minutes in a plain editor, a pass rate of at least 70% on unseen mediums, a communication score of 4 or more in the last two simulations.

## How to read a problem
Each problem starts with a line such as: *Pattern: sliding window · Medium · Target 25 min · Practise: LeetCode 3 · [4W-D3]*. The target is the time to aim for. "Practise" names the same problem on a public practice site, so you can submit your solution against hidden tests; the statements here are written in my own words. **[4W-Dn]** means the four-week plan already scheduled the problem on day n.

## Versions and testing
Every Java and Python solution in this volume was compiled and run: Java on JDK 25.0.3 with assertions enabled, Python on 3.15.2. Blocks marked *tested* passed that run when the document was built. Practice is still the only way to build speed, so use a judge site as well.
