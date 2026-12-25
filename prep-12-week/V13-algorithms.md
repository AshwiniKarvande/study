# V13 · Algorithms and coding-round preparation

**Patterns, worked problems, timed simulations and a round playbook**

Interview preparation programme · V13 · prepared 23 December 2026 · 4 topics · 38 questions

## How to use this volume

Every topic has four parts. **Notes** give the mental model and the facts a question assumes, and end in a cheat sheet. **Questions** each have a short answer to say aloud and a detailed answer with the reasoning. **Practice** has hands-on exercises. **Further reading** lists external sources.

Every topic and every question carries a rating that tells you how deep to prepare:

| Rating | Label | How deep to prepare |
|---|---|---|
| ★★★ | Must have | Asked in most senior interviews, or the base for everything else. Prepare in depth: understand the detailed answer, be able to code or draw it, and say the short answer aloud without notes. |
| ★★ | Should have | Asked often, or a likely follow-up. Know the short answer cold and the main trade-offs; skim the detailed answer. |
| ★ | Good to have | A differentiator or an occasional deep dive. Read once and remember the short answer; go deeper only if the job posting or your résumé points there. |

**Study paths.** Must have only: read the ★★★ questions (listed below). Standard: ★★★ and ★★. Everything: all questions in order. When time is short, drop the ★ items first.

**Short and detailed answers.** The short answer is the version to say first. It stands alone and is what you revise from. In the Word file it is a serif font in an amber box; in the Markdown file it is the only block quote labelled SHORT ANSWER. The detailed answer follows with the reasoning, trade-offs and examples. Callouts mark a worked **Example**, a **Watch out** (a trap or common mistake) and **Sample wording** (words to say aloud).

**Code.** Blocks marked *tested* were compiled and run before this document was built, so they work as printed. Fragments are not marked.

**Links.** External links were opened when the document was written. A site that blocks automated checks is marked in the build report; if one fails later, search for the page title.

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

<a id="contents"></a>

## Contents

| Topic | Title | Rating | Questions |
|---|---|---|---|
| [AL1](#al1) | Complexity and collection costs | ★★★ Must have | 10 |
| [AL2](#al2) | Arrays, strings, hashing and prefix sums | ★★★ Must have | 10 |
| [AL3](#al3) | Two pointers and sliding window | ★★★ Must have | 10 |
| [AL15](#al15) | Round playbook and toolkit | ★★★ Must have | 8 |

**Still to come in this volume:** AL4 Stacks, queues and monotonic stack, AL5 Binary search, including search on the answer, AL6 Linked lists and LRU, AL7 Trees, BST and trie, AL8 Heaps and top-K, AL9 Graphs, AL10 Recursion and backtracking, AL11 Dynamic programming, AL12 Greedy and intervals, AL13 Concurrency problems, AL14 Practical tasks (Booking and Adyen style), AL16 Timed simulations, AL17 Bit tricks and math, AL18 Advanced structures.

## Questions by rating

#### ★★★ Must have: 18 questions

- [AL1.1](#al1-1) What do Big-O, Big-Theta and Big-Omega mean, and how do worst-case, average-case and amortised cost differ?
- [AL1.3](#al1-3) ArrayList or LinkedList: what do they cost, and where does ArrayDeque fit?
- [AL1.4](#al1-4) Why is a HashMap lookup O(1) on average, and when is it not?
- [AL1.6](#al1-6) Which sorting algorithms should you know, what do Java and Python actually use, and does stability matter?
- [AL2.1](#al2-1) Two Sum: find the positions of two numbers in an array that add up to a given target
- [AL2.2](#al2-2) Group anagrams: split a list of words into groups of words that use exactly the same letters
- [AL2.3](#al2-3) Product of array except self: for each position, compute the product of all the other elements, without divis…
- [AL2.4](#al2-4) Longest consecutive sequence: find the length of the longest run of consecutive integers in an unsorted array
- [AL2.5](#al2-5) Subarray sum equals K: count the contiguous subarrays of an integer array whose sum is exactly K
- [AL2.6](#al2-6) Maximum subarray: find the largest sum of any non-empty contiguous part of an integer array (Kadane's algorit…
- [AL3.3](#al3-3) 3Sum: list every distinct triplet of values in an array that adds up to zero
- [AL3.4](#al3-4) Container With Most Water: choose two vertical lines that hold the most water between them
- [AL3.5](#al3-5) Longest substring without repeating characters: find the length of the longest stretch of a string in which n…
- [AL3.7](#al3-7) Minimum Window Substring: find the shortest part of one string that contains every character of another strin…
- [AL15.1](#al15-1) How do you approach a problem you have never seen?
- [AL15.2](#al15-2) What do you do when you are stuck?
- [AL15.3](#al15-3) How do you test your solution before saying you are done?
- [AL15.6](#al15-6) How do you spend the time in a 45-minute live round and in a 90-minute online assessment?

#### ★★ Should have: 16 questions

- [AL1.2](#al1-2) How do you choose the target complexity from the input size and the time limit?
- [AL1.5](#al1-5) When do you use TreeMap, TreeSet or PriorityQueue instead of HashMap or a sorted list, and what do they cost?
- [AL1.7](#al1-7) Which innocent-looking operations turn a loop quadratic in Java and Python?
- [AL1.8](#al1-8) How do you analyse space complexity, and why does recursion depth matter?
- [AL2.7](#al2-7) Move zeroes: move all zeros of an array to the end, in place, keeping the order of the other elements
- [AL2.8](#al2-8) Rotate array: rotate an array to the right by k positions in place
- [AL2.9](#al2-9) Sort colours (Dutch national flag): sort an array that holds only 0, 1 and 2, in place and in one pass
- [AL3.1](#al3-1) Valid Palindrome: decide whether a string reads the same in both directions when only letters and digits coun…
- [AL3.2](#al3-2) Two Sum on a sorted array: find the two positions whose values add up to a target, using constant extra space
- [AL3.6](#al3-6) Longest substring with at most K distinct characters: find the longest stretch of a string that contains no m…
- [AL3.8](#al3-8) Sliding Window Maximum: report the maximum of every block of k consecutive numbers as the block moves along t…
- [AL3.9](#al3-9) Trapping Rain Water: given the heights of bars standing side by side, compute how much rain water they hold
- [AL15.4](#al15-4) Should you code in Java or Python in the round?
- [AL15.5](#al15-5) How do you handle a hint from the interviewer?
- [AL15.7](#al15-7) How do you communicate while coding?
- [AL15.8](#al15-8) What are the typical mistakes that fail strong candidates?

#### ★ Good to have: 4 questions

- [AL1.9](#al1-9) Why is appending to an ArrayList (or a Python list) amortised O(1) when it sometimes copies everything?
- [AL1.10](#al1-10) Why can no comparison sort beat O(n log n), and how does counting sort get around it?
- [AL2.10](#al2-10) Spiral matrix: list the elements of an m by n matrix in clockwise spiral order, starting at the top-left corn…
- [AL3.10](#al3-10) Merge Sorted Array: merge a second sorted array into the first one in place, where the first one has spare ro…

---

<a id="al1"></a>

## AL1 · Complexity and collection costs

[↑ Contents](#contents)

**★★★ Must have.** **How deep to prepare.** Asked in every coding round, as "what is the complexity?" and as collection-cost questions. Learn the cost tables and the reason behind each number until you can say them without notes.

<a id="al1-notes"></a>

### Notes

Complexity describes how the cost of an algorithm grows when the input grows. It is not a stopwatch reading. In a coding round you use it in three ways: to choose an approach from the input size, to state the cost of your own solution, and to know what each library call really costs.

#### Notation and cases

- **O(g)** is an upper bound, **Ω(g)** (Omega) is a lower bound, and **Θ(g)** (Theta) is a tight bound: both at once. In an interview, "O(n)" usually means the tight bound for the case you name.
- Always name the case: **worst** (the most expensive input), **average** (over a stated input distribution), or **amortised** (cost per operation over a whole sequence of operations, guaranteed, no luck involved).
- Drop constants and smaller terms, but name every variable: O(n + m), O(rows × cols), O(V + E).
- Space means extra memory. The recursion stack counts: a recursion of depth d costs O(d).

#### Target complexity from the input size

Plan for about 10^8 simple operations per second in Java and about 10^7 in Python. These are planning numbers, not promises.

| Input size n | Target | Typical technique |
|---|---|---|
| up to 10 | O(n!) | permutations, brute force |
| up to 20 | O(2^n) | subsets, bitmask, backtracking |
| up to 500 | O(n^3) | triple loop, small DP |
| up to 5,000 | O(n^2) | double loop, 2D DP table |
| up to 10^5 or 10^6 | O(n log n) or O(n) | sort, heap, binary search, hash map, two pointers |
| 10^9 or more | O(log n) or O(1) | binary search on the answer, maths |

#### Java collection costs

| Structure | Lookup | Insert | Delete | Note |
|---|---|---|---|---|
| ArrayList | get(i) O(1), contains O(n) | end O(1) amortised, middle O(n) | middle O(n), removeFirst O(n) | low constant factor |
| LinkedList | get(i) O(n) | ends O(1), by index O(n) | ends O(1), by value O(n) | one object per node |
| ArrayDeque | peek O(1), contains O(n) | both ends O(1) amortised | both ends O(1) amortised | best stack and queue, no nulls |
| HashMap, HashSet | O(1) average | O(1) amortised | O(1) average | worst case: see hash tables |
| TreeMap, TreeSet | O(log n) | O(log n) | O(log n) | sorted, floor and ceiling O(log n) |
| PriorityQueue | peek O(1), contains O(n) | offer O(log n) | poll O(log n), remove(Object) O(n) | min-heap, iteration not sorted |

#### Python costs (CPython)

| Type | O(1) | Slower | Note |
|---|---|---|---|
| list | l[i], append (amortised), pop() | insert(i), pop(i), del: O(n - i); `x in l`: O(n) | sort O(n log n) |
| dict, set | get, set, delete, `in` (average) | worst case O(n); copy and iteration O(n) | intersection O(min of sizes) |
| deque | append, appendleft, pop, popleft | d[i] in the middle O(n) | `maxlen` drops items from the far end |
| heapq | h[0] | heappush, heappop O(log n); heapify O(n) | min-heap (max-heap functions since 3.14) |
| str | s[i], len(s) | `s + t` copies both; `s += t` in a loop is O(n^2) | `''.join(parts)` is linear |

#### Sorting

| Algorithm | Average | Worst | Extra space | Stable |
|---|---|---|---|---|
| Insertion | O(n^2) | O(n^2) | O(1) | yes |
| Merge | O(n log n) | O(n log n) | O(n) | yes |
| Quick | O(n log n) | O(n^2) | O(log n) stack | no |
| Heap | O(n log n) | O(n log n) | O(1) | no |
| Counting | O(n + k) | O(n + k) | O(n + k) | yes |

Java sorts primitive arrays with dual-pivot quicksort (not stable, which is harmless because equal primitives look the same) and objects with TimSort (stable). Python's `list.sort` and `sorted` use TimSort and are always stable. TimSort needs only about n comparisons on input that is already sorted.

#### Hash tables

A hash table turns a key into a bucket number. If the hash spreads the keys evenly and the table grows before buckets fill up (Java doubles the table at load factor 0.75), each bucket holds only a few entries, so lookups are O(1) on average. The cost rises when many keys share a bucket. Since Java 8, a crowded bucket (more than 8 entries, in a table of at least 64 buckets) becomes a red-black tree, so Comparable keys cost O(log n). CPython uses open addressing and salts string hashes with a random value for each process.

**Example.** A loop checks `contains(x)` on an `ArrayList` for n = 100,000 values. That is up to 100,000 × 100,000 = 10^10 comparisons. A `HashSet` makes each check O(1) on average, so the loop becomes O(n).

```java
// O(n^2): contains scans the whole list on every call
List<Integer> seenList = new ArrayList<>();
for (int x : data) {
    if (seenList.contains(x)) return true;
    seenList.add(x);
}
// O(n): add on a hash set is O(1) on average and returns false for a duplicate
Set<Integer> seenSet = new HashSet<>();
for (int x : data) {
    if (!seenSet.add(x)) return true;
}
```

**Watch out.** The usual accidental O(n^2) comes from a cheap-looking call inside a loop: `String +=`, `list.contains`, `list.remove(0)`, `LinkedList.get(i)`, or slicing in a recursive call. Also remember that "O(1)" for a hash lookup assumes that hashing and comparing a key is O(1); a long string key costs O(length).

**Cheat sheet**

- n up to 10^5 needs O(n log n) or better; n up to 5,000 allows O(n^2); n up to 20 allows O(2^n).
- O is an upper bound, Θ is a tight bound, Ω is a lower bound; always name the case (worst, average, amortised).
- ArrayList: get O(1), add at the end amortised O(1), insert or remove in the middle O(n).
- LinkedList get(i) is O(n); use ArrayDeque for stacks and queues, never ArrayList.remove(0).
- HashMap is O(1) on average; crowded buckets become trees, so Comparable keys give O(log n) in the worst case.
- TreeMap and TreeSet are O(log n) for everything, plus floor, ceiling and range queries.
- PriorityQueue: offer and poll O(log n), peek O(1), remove(Object) O(n), build from a collection O(n); iteration is not sorted.
- Java sorts primitives with dual-pivot quicksort and objects with TimSort (stable); Python's sort is TimSort and always stable.
- A comparison sort needs Ω(n log n) comparisons; counting sort is O(n + k) for keys in 0..k-1.
- `s += t` in a loop is O(n^2); use StringBuilder or `''.join`.
- Python: `x in list` is O(n), `x in set` is O(1) on average; `list.pop(0)` is O(n), `deque.popleft()` is O(1).
- Append is amortised O(1) because capacity grows by a constant factor; a fixed increment would give O(n^2).
- Recursion depth d costs O(d) stack: Python allows 1,000 frames by default, Java a few tens of thousands.

<a id="al1-questions"></a>

### Questions

- [AL1.1](#al1-1) ★★★ What do Big-O, Big-Theta and Big-Omega mean, and how do worst-case, average-case and amortised cost differ?
- [AL1.2](#al1-2) ★★ How do you choose the target complexity from the input size and the time limit?
- [AL1.3](#al1-3) ★★★ ArrayList or LinkedList: what do they cost, and where does ArrayDeque fit?
- [AL1.4](#al1-4) ★★★ Why is a HashMap lookup O(1) on average, and when is it not?
- [AL1.5](#al1-5) ★★ When do you use TreeMap, TreeSet or PriorityQueue instead of HashMap or a sorted list, and what do they cost?
- [AL1.6](#al1-6) ★★★ Which sorting algorithms should you know, what do Java and Python actually use, and does stability matter?
- [AL1.7](#al1-7) ★★ Which innocent-looking operations turn a loop quadratic in Java and Python?
- [AL1.8](#al1-8) ★★ How do you analyse space complexity, and why does recursion depth matter?
- [AL1.9](#al1-9) ★ Why is appending to an ArrayList (or a Python list) amortised O(1) when it sometimes copies everything?
- [AL1.10](#al1-10) ★ Why can no comparison sort beat O(n log n), and how does counting sort get around it?

---

<a id="al1-1"></a>

#### AL1.1 · ★★★ · What do Big-O, Big-Theta and Big-Omega mean, and how do worst-case, average-case and amortised cost differ?

> **SHORT ANSWER**
>
> **Big-O is an upper bound, Big-Omega is a lower bound, and Big-Theta is a tight bound that is both.** In an interview "O(n)" usually means the tight bound for a case you name.
>
> The cases are a separate idea. Worst case is the most expensive input, average case assumes a distribution of inputs, and amortised cost is the guaranteed average per operation over a whole sequence of operations.

**DETAILED ANSWER**

Formally, f(n) is O(g(n)) if there are constants c and n0 such that f(n) is at most c × g(n) for every n above n0. Ω reverses the inequality, and Θ means both hold. These symbols describe how a function grows. They do not say which input produces that function; the word *case* says that. So you can say "insertion sort is Θ(n^2) in the worst case and Θ(n) in the best case", or "quicksort is Θ(n log n) on average and O(n^2) in the worst case". The common slip is "Big-O means worst case". It does not. It is a bound, and you can attach it to any case.

Average and amortised are the pair that senior interviewers like to test. An average-case cost depends on an assumption about the inputs or the hash function: HashMap lookups are O(1) on average if the hash codes spread the keys well. An amortised cost makes no assumption. It is a worst-case guarantee on the total cost of any sequence of operations, shared out per operation. `ArrayList.add` is the standard example: most adds cost O(1), an add into a full array copies every element, and still n adds cost O(n) in total. One add can be slow, so amortised O(1) is not a promise about the latency of a single request.

To derive a complexity, add the costs of blocks that run one after another, multiply the costs of nested loops, and count a loop that halves its range as log n. For recursion, count the nodes of the call tree and multiply by the work per node: two calls on n - 1 give about 2^n nodes, and two calls on n/2 plus linear work give n log n. With two inputs, keep two variables.

**Example.** Counting steps shows the growth rate directly. When n doubles, a single loop does twice the work, a double loop four times the work, and a halving loop one extra step.

```python
def steps_single(n):
    steps = 0
    for _ in range(n):
        steps += 1
    return steps

def steps_nested(n):
    steps = 0
    for _ in range(n):
        for _ in range(n):
            steps += 1
    return steps

def steps_triangle(n):
    steps = 0
    for i in range(n):
        for _ in range(i, n):          # the inner loop shrinks, still about n*n/2 steps
            steps += 1
    return steps

def steps_halving(n):
    steps = 0
    while n > 1:
        n //= 2
        steps += 1
    return steps

assert steps_single(2000) == 2 * steps_single(1000)             # O(n): doubles
assert steps_nested(200) == 4 * steps_nested(100)               # O(n^2): quadruples
assert steps_triangle(100) == 100 * 101 // 2                    # n(n+1)/2 is still Theta(n^2)
assert steps_halving(1024) == 10 and steps_halving(2048) == 11  # O(log n): one more step
print("ok")
```
*tested: compiled and run*

**Watch out.** Do not write O(2n) or O(n + 5); write O(n). Do not claim O(1) for a hash lookup without saying "on average". Small inputs follow other rules: the JDK sorts ranges of under about 44 elements with insertion sort, which is O(n^2), because the constants win there.

**Sample wording.** "This is O(n log n) time in the worst case because of the sort, and O(n) extra space for the hash map. The append is amortised O(1)."

**Follow-ups to expect**

- What is the difference between O(n) and Θ(n)? O(n) only promises "no worse than linear". Θ(n) says the cost really is linear, with matching upper and lower bounds.
- Is amortised the same as average? No. Average needs an assumption about the input. Amortised is a guarantee over any sequence of operations.
- Is an O(n^2) algorithm always slower than an O(n log n) one? Only for large enough n. Constants, memory access and input shape can reverse the order for small n.

**See also:** [AL1.2](#al1-2) · [AL1.9](#al1-9)

**Read more:** [Competitive Programmer's Handbook, chapter 2: time complexity](https://cses.fi/book/book.pdf) · [Python: time complexity of built-in types](https://docs.python.org/3/builtins/time-complexity.html)

---

<a id="al1-2"></a>

#### AL1.2 · ★★ · How do you choose the target complexity from the input size and the time limit?

> **SHORT ANSWER**
>
> **Work backwards from n.** Plan for about 10^8 simple operations per second in Java and about 10^7 in Python. So n up to 10^5 needs O(n log n) or better, n up to 5,000 allows O(n^2), n up to 500 allows O(n^3), n up to 20 allows O(2^n), n up to 10 allows O(n!), and n beyond 10^8 needs O(log n) or O(1).

**DETAILED ANSWER**

The rule works because the constraints are a hint about the intended solution. Compute the number of steps for the idea you have, and compare it with the budget of about 10^8. For n = 10^5, a double loop does 10^10 steps, which is about 100 seconds at 10^8 per second, so it fails. A sort followed by a linear scan does about 1.7 × 10^6 steps, so it passes easily.

| n | n log2 n | n^2 | Verdict |
|---|---|---|---|
| 1,000 | 10^4 | 10^6 | anything works |
| 10,000 | 1.3 × 10^5 | 10^8 | quadratic is borderline |
| 100,000 | 1.7 × 10^6 | 10^10 | quadratic is too slow |
| 1,000,000 | 2 × 10^7 | 10^12 | only O(n) or O(n log n) |

Use the table in both directions. If n is at most 20, expect subsets, bitmasks or backtracking. If n is up to 10^5 with many queries, expect sorting, a heap, binary search, prefix sums or hashing. If a value goes up to 10^9, you cannot allocate an array of that size, so look for binary search on the answer or a hash map. The same logic works for memory: an n × n table of ints with n = 5,000 has 25 million cells, which is 100 MB in Java, so use a rolling row. A `List<Integer>` with 10^6 elements uses several times the memory of an `int[]`, because every element is an object.

In a live round nobody gives you a time limit, so ask: "How large can n be?" Then say the target aloud: "With n up to 10^5 I need better than quadratic." That one sentence shows that you reason from constraints.

**Example.** Two Sum with n = 10^5. Two nested loops are 10^10 steps and fail. One pass with a hash map from value to index is about 10^5 steps and passes.

**Watch out.** The estimate is rough. Constants matter: an O(n log n) solution that allocates objects in the inner loop can be slower than an O(n^2) solution with a tiny inner loop for small n. In Python, prefer built-ins (`sorted`, `sum`, `Counter`) that run in C, because a pure Python loop of 10^7 steps already takes seconds. Also check the output size: printing all subsets of 20 items is 2^20 lines.

**See also:** [AL1.1](#al1-1)

**Read more:** [Competitive Programmer's Handbook, section 2.3: estimating efficiency](https://cses.fi/book/book.pdf)

---

<a id="al1-3"></a>

#### AL1.3 · ★★★ · ArrayList or LinkedList: what do they cost, and where does ArrayDeque fit?

> **SHORT ANSWER**
>
> **Use ArrayList by default, ArrayDeque for stacks and queues, and almost never LinkedList.** ArrayList has O(1) indexed access and amortised O(1) append, and one contiguous array is kind to the CPU cache. LinkedList is O(1) for insert and remove only after you hold the node; finding the position costs O(n). ArrayDeque gives O(1) at both ends.

**DETAILED ANSWER**

| Operation | ArrayList | LinkedList | ArrayDeque |
|---|---|---|---|
| get(i) | O(1) | O(n) | no index |
| add at the end | O(1) amortised | O(1) | O(1) amortised |
| add at the front | O(n) | O(1) | O(1) amortised |
| insert in the middle | O(n) | O(n) to find, then O(1) | not supported |
| remove first | O(n) | O(1) | O(1) amortised |
| contains | O(n) | O(n) | O(n) |

Why does LinkedList lose even where its big-O looks better? First, `add(i, x)` must walk to position i before it can link the node, so the whole call is O(n). Only a `ListIterator` that is already at the position can insert or remove in O(1). Second, every element sits in its own `Node` object with three references (item, next, previous), which costs roughly 24 bytes per element on a typical 64-bit JVM, against 4 bytes per slot in an array with compressed references. The nodes are scattered over the heap, so a traversal keeps missing the CPU cache. The ArrayList Javadoc says it plainly: the constant factor of ArrayList is low compared with LinkedList.

ArrayDeque is a resizable circular array with a head and a tail index. The Javadoc says it is likely to be faster than `Stack` when used as a stack and faster than `LinkedList` when used as a queue. It forbids null elements. `Stack` and `Vector` are old synchronised classes; do not use them in new code. Since Java 21, `List` and `Deque` share `getFirst()`, `getLast()`, `removeLast()` and `reversed()`, but `ArrayList.removeFirst()` still shifts every element, so it is O(n).

A queue made with `ArrayList.remove(0)` is the classic trap. A BFS over 10^5 nodes then shifts up to 5 × 10^9 elements in total. Use `ArrayDeque` with `offer` and `poll`.

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Deque<Integer> stack = new ArrayDeque<>();            // stack: push, pop, peek
        stack.push(1);
        stack.push(2);
        stack.push(3);
        assert stack.peek() == 3 && stack.pop() == 3 && stack.pop() == 2;   // LIFO

        Deque<Integer> queue = new ArrayDeque<>();            // queue: offer, poll, peek
        queue.offer(1);
        queue.offer(2);
        queue.offer(3);
        assert queue.poll() == 1 && queue.peek() == 2;                      // FIFO

        Deque<Integer> mixed = new ArrayDeque<>();            // push works at the head
        mixed.push(1);
        mixed.push(2);
        mixed.offer(3);                                       // offer works at the tail
        assert mixed.poll() == 2 && mixed.pollLast() == 3 && mixed.size() == 1;

        try {
            mixed.offer(null);
            assert false : "ArrayDeque must reject null";
        } catch (NullPointerException expected) { }
        assert new ArrayDeque<Integer>().poll() == null;      // poll on an empty deque: null
        try {
            new ArrayDeque<Integer>().pop();                  // pop on an empty deque: exception
            assert false;
        } catch (NoSuchElementException expected) { }

        List<Integer> list = new ArrayList<>(List.of(1, 2, 3));
        assert list.removeFirst() == 1 && list.getFirst() == 2 && list.getLast() == 3;  // Java 21+
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

In Python the same advice holds: `list` is a dynamic array (append and `pop()` are O(1), `pop(0)` and `insert(0, x)` are O(n)), and `collections.deque` gives O(1) at both ends, but indexing in the middle of a deque is O(n).

**Follow-ups to expect**

- Which structure do you use for a BFS queue? `ArrayDeque` with `offer` and `poll`.
- When is LinkedList right? Rarely: when you walk the list with a `ListIterator` and insert or remove many times at the cursor, or when you need null elements in a deque.
- Why is `ArrayList.get(i)` O(1)? The array address plus i times the slot size gives the element directly.

**Watch out.** `push` adds at the head and `pop` removes from the head, while `offer` adds at the tail and `poll` removes from the head. If you mix `push` and `offer` on one deque, you get a surprising order. Pick one style per deque.

**See also:** [AL1.7](#al1-7) · [AL1.9](#al1-9)

**Read more:** [ArrayList (Java 25)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ArrayList.html) · [LinkedList (Java 25)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/LinkedList.html) · [JEP 431: Sequenced Collections](https://openjdk.org/jeps/431)

---

<a id="al1-4"></a>

#### AL1.4 · ★★★ · Why is a HashMap lookup O(1) on average, and when is it not?

> **SHORT ANSWER**
>
> **A hash table is O(1) on average because a good hash spreads keys evenly, so each bucket holds only a few entries, and the table doubles before buckets get crowded.** It degrades when many keys share a bucket, for example with a poor `hashCode` or attacker-chosen keys. A plain chain then costs O(n). Since Java 8 a crowded bucket becomes a tree, which gives O(log n) for Comparable keys.

**DETAILED ANSWER**

How it works in Java: the table length is a power of two, and the index is `(n - 1) & hash`, where the hash is `h ^ (h >>> 16)` so that high bits also affect the index. Each bucket holds a few nodes. When the size exceeds 0.75 × capacity, the table doubles and the entries are redistributed. One resize costs O(n), but the next one comes only after about n more inserts, so an insert is amortised O(1). With evenly spread keys the expected bucket length is the load factor, at most 0.75, so a lookup is expected O(1).

When is it not O(1)?

- **Bad hash codes.** A constant or low-entropy `hashCode` puts all keys in one bucket. Java's `String.hashCode` is a public formula, so an attacker can build many colliding keys: `"Aa"` and `"BB"` have the same hash, and so do all strings built from these blocks.
- **Crowded buckets.** Once a bucket would hold more than 8 entries and the table has at least 64 buckets, the bucket is converted into a red-black tree. With Comparable keys, such as `String` and `Integer`, lookups are O(log n). With keys that are not Comparable, the tree cannot order the equal-hash keys, so a lookup may visit the whole bucket and is O(n). The comments in the HashMap source admit this case.
- **Iteration.** Iterating costs O(capacity + size), not O(size). A huge initial capacity with few entries makes loops slow.
- **Expensive keys.** The O(1) assumes that hashing and comparing a key is O(1). A long `String` key costs O(length), although `String` caches its hash code.

The demo makes the difference visible: with 2,000 keys that all collide, a lookup of a non-Comparable key makes about 1,000 `equals` calls, and a lookup of a Comparable key makes about 10 comparisons.

```java
import java.util.*;

public class Main {
    static int equalsCalls, compareCalls;

    static class Plain {                         // every key has the same hash, not Comparable
        final int id;
        Plain(int id) { this.id = id; }
        @Override public int hashCode() { return 42; }
        @Override public boolean equals(Object o) {
            equalsCalls++;
            return o instanceof Plain p && p.id == id;
        }
    }

    static class Ordered extends Plain implements Comparable<Ordered> {
        Ordered(int id) { super(id); }
        @Override public int compareTo(Ordered o) {
            compareCalls++;
            return Integer.compare(id, o.id);
        }
    }

    public static void main(String[] args) {
        int n = 2000;
        Map<Plain, Integer> plain = new HashMap<>();
        Map<Ordered, Integer> ordered = new HashMap<>();
        for (int i = 0; i < n; i++) {
            plain.put(new Plain(i), i);
            ordered.put(new Ordered(i), i);
        }
        equalsCalls = 0;
        for (int i = 0; i < n; i++) plain.get(new Plain(i));
        double plainCost = (double) equalsCalls / n;        // about n / 2 calls per lookup

        compareCalls = 0;
        for (int i = 0; i < n; i++) ordered.get(new Ordered(i));
        double orderedCost = (double) compareCalls / n;     // about log2(n) calls per lookup
        assert plainCost > n / 4.0 && orderedCost < 40;

        assert "Aa".hashCode() == "BB".hashCode();          // colliding Strings are easy to build
        assert "AaAa".hashCode() == "BBBB".hashCode() && "AaBB".hashCode() == "BBAa".hashCode();
        System.out.println("plain " + plainCost + " ordered " + orderedCost);
    }
}
```
*tested: compiled and run*

Python's `dict` and `set` use open addressing: all entries live in one table, and a colliding key is placed in another slot found by a probe sequence. The cost is O(1) on average and O(n) per operation if every key collides. The hashes of `str` and `bytes` are salted with a random value for each process, so an attacker cannot predict collisions (hash randomisation is on by default since Python 3.3). Also, `dict` and `set` do not shrink when you delete entries, so iteration can stay slow after mass deletion.

**Watch out.** A mutable key that you change after insertion is lost. An `int[]` key uses identity hashing, so two arrays with equal content are different keys; use a `List<Integer>`, a record or an encoded string instead. If you override `equals`, override `hashCode` too.

**Follow-ups to expect**

- What changed in Java 8? Crowded buckets turn into trees, and the hash mixes high bits into low bits.
- Why a power-of-two table length? The index is a cheap bit mask, and a resize splits each bucket in two without recomputing hashes.
- How do you avoid resizes? Pre-size: `new HashMap<>(expected * 4 / 3 + 1)`, or `HashMap.newHashMap(expected)` since Java 19.

**See also:** [AL1.5](#al1-5) · [AL1.9](#al1-9)

**Read more:** [HashMap (Java 25)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/HashMap.html) · [Python data model: object.\_\_hash\_\_](https://docs.python.org/3/reference/datamodel.html#object.__hash__)

---

<a id="al1-5"></a>

#### AL1.5 · ★★ · When do you use TreeMap, TreeSet or PriorityQueue instead of HashMap or a sorted list, and what do they cost?

> **SHORT ANSWER**
>
> **Use TreeMap or TreeSet when you need sorted order or nearest-key queries (floor, ceiling, range) with O(log n) updates, and PriorityQueue when you only need the smallest or largest element again and again.** HashMap is faster for plain lookup but has no order. For PriorityQueue, offer and poll are O(log n), peek is O(1), `remove(Object)` is O(n), and iteration is not sorted.

**DETAILED ANSWER**

`TreeMap` is a red-black tree. The Javadoc guarantees O(log n) for `containsKey`, `get`, `put` and `remove`. The navigation methods `firstKey`, `lastKey`, `floorKey`, `ceilingKey`, `higherKey`, `lowerKey` and `pollFirstEntry` are tree walks of O(log n), and the views `headMap`, `tailMap` and `subMap` give you ranges. Inserting n keys costs O(n log n). Keys need a natural order or a `Comparator`, and two keys that compare as 0 are the same key, so the ordering should be consistent with `equals`. `TreeSet` is a `TreeMap` that stores only keys. Typical uses: calendar booking (look at the floor and the ceiling to find a clash), "closest value" queries, a multiset for a sliding-window median, and event sweeps.

`PriorityQueue` is a binary heap stored in an array. It orders by natural order or by a `Comparator`. A heap is built in O(n) by Floyd's heapify, which is what `new PriorityQueue<>(collection)` does, while n separate `offer` calls cost O(n log n). The structure has no decrease-key, so Dijkstra's algorithm pushes a new entry and skips stale ones. Ties are broken arbitrarily, so add a sequence number if you need first-in-first-out among equal priorities. Top-K with a heap of size k costs O(n log k).

| Need | Use |
|---|---|
| lookup by key, no order | HashMap |
| insertion order and O(1) lookup | LinkedHashMap |
| sorted keys, floor, ceiling, ranges | TreeMap, TreeSet |
| repeated smallest or largest element | PriorityQueue |
| first-in-first-out | ArrayDeque |

In Python, `heapq` works on a plain list and is a min-heap: `heappush` and `heappop` are O(log n) and `heapify` is O(n). For a max-heap, push negated keys, or use `heappush_max` and its relatives since Python 3.14. Tuples compare from left to right, so use `(priority, counter, task)` to avoid comparing tasks. The standard library has no sorted map: a list with `bisect` finds a position in O(log n), but `insort` still costs O(n).

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        PriorityQueue<Integer> pq = new PriorityQueue<>(List.of(5, 1, 4, 2, 3));  // heapify: O(n)
        assert pq.peek() == 1 && pq.size() == 5;
        List<Integer> out = new ArrayList<>();
        while (!pq.isEmpty()) out.add(pq.poll());            // each poll is O(log n)
        assert out.equals(List.of(1, 2, 3, 4, 5));           // poll order is sorted

        PriorityQueue<Integer> maxHeap = new PriorityQueue<>(Comparator.reverseOrder());
        maxHeap.addAll(List.of(5, 1, 4));
        assert maxHeap.poll() == 5;

        TreeMap<Integer, String> tm = new TreeMap<>();
        for (int k : new int[]{10, 20, 30}) tm.put(k, "v" + k);
        assert tm.floorKey(25) == 20 && tm.ceilingKey(25) == 30;     // nearest-key queries
        assert tm.floorKey(5) == null && tm.firstKey() == 10 && tm.lastKey() == 30;
        assert tm.headMap(30).size() == 2;                   // a view: size() walks entries, O(k)
        Map.Entry<Integer, String> first = tm.pollFirstEntry();
        assert first.getKey() == 10 && tm.size() == 2;

        record Task(int priority, int seq, String name) {}   // seq breaks ties: FIFO among equals
        PriorityQueue<Task> tasks = new PriorityQueue<>(
            Comparator.comparingInt(Task::priority).thenComparingInt(Task::seq));
        tasks.add(new Task(1, 0, "first"));
        tasks.add(new Task(1, 1, "second"));
        tasks.add(new Task(0, 2, "urgent"));
        assert tasks.poll().name().equals("urgent") && tasks.poll().name().equals("first");
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Watch out.** `treeSet.headSet(x).size()` looks like a rank query, but the sub-set view counts its entries one by one, so it is O(k). Do not put it in a loop. Also, the iterator of a `PriorityQueue` does not return elements in sorted order; the Javadoc says to sort `pq.toArray()` if you need that.

**See also:** [AL1.4](#al1-4) · [AL1.6](#al1-6)

**Read more:** [TreeMap (Java 25)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/TreeMap.html) · [PriorityQueue (Java 25)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/PriorityQueue.html) · [Python heapq](https://docs.python.org/3/library/heapq.html)

---

<a id="al1-6"></a>

#### AL1.6 · ★★★ · Which sorting algorithms should you know, what do Java and Python actually use, and does stability matter?

> **SHORT ANSWER**
>
> **Java sorts primitive arrays with dual-pivot quicksort and objects (also `List.sort` and `Collections.sort`) with TimSort, a stable merge sort. Python's `sorted` and `list.sort` use TimSort and are always stable.** All are O(n log n) in the worst case, and TimSort is O(n) on input that is already sorted. A sort is stable if equal keys keep their input order, which matters when you sort objects by one field.

**DETAILED ANSWER**

Know the five classic algorithms from the Notes. Merge sort is the safe one to write in an interview: it is O(n log n) in every case, stable, and needs O(n) extra space. Quicksort is in place but needs a random or median pivot, because a fixed pivot gives O(n^2) on sorted input. Heap sort is O(n log n) in place but not stable and not cache friendly. Insertion sort is O(n^2) but fast on tiny or nearly sorted ranges.

**What the platforms use**

- **Java primitives** (`int[]`, `long[]`, `double[]` and so on): `Arrays.sort` is a dual-pivot quicksort. The Javadoc promises O(n log n) on all data sets. The JDK 25 source shows how: insertion sort on small ranges, merging of runs when the data is nearly sorted, a switch to heap sort if partitioning gets too deep, and counting sort for large `byte`, `short` and `char` arrays. It is not stable, but equal primitives are indistinguishable, so nobody can see that.
- **Java objects** (`Arrays.sort(T[], Comparator)`, `List.sort`, `Collections.sort`): the Javadoc calls it a stable, adaptive, iterative mergesort adapted from Python's list sort, in other words TimSort. It needs far fewer than n log n comparisons on partially sorted data, about n on sorted data, and up to n/2 temporary references. The contract only requires stability; the algorithm is an implementation note.
- **Python:** TimSort, with the powersort merge policy since Python 3.11. The documentation guarantees stability, calls the key function once per element, keeps `reverse=True` stable, and uses only `<`.

TimSort in three lines: it finds natural runs (ascending, or strictly descending and then reversed), extends short runs to a minimum length with binary insertion sort, and merges neighbouring runs in a balanced order, skipping long stretches by galloping.

Stability is how you sort by several keys: in Java use `thenComparing`; in Python sort by the secondary key first and then by the primary key. Java's `Comparator` must be consistent. A comparator that subtracts integers can overflow, and TimSort may then throw `IllegalArgumentException: Comparison method violates its general contract!` (the Javadoc says this check is optional).

The demos count comparisons and check stability.

```java
import java.util.*;

public class Main {
    record Order(String city, int id) {}
    static int calls;

    static int sortAndCount(Integer[] a) {
        calls = 0;
        Arrays.sort(a, (x, y) -> { calls++; return Integer.compare(x, y); });
        return calls;
    }

    public static void main(String[] args) {
        int n = 10_000;
        Integer[] ascending = new Integer[n], descending = new Integer[n], random = new Integer[n];
        Random rnd = new Random(42);
        for (int i = 0; i < n; i++) {
            ascending[i] = i;
            descending[i] = n - i;
            random[i] = rnd.nextInt();
        }
        double nLogN = n * Math.log(n) / Math.log(2);
        assert sortAndCount(ascending) <= n;       // one ascending run: about n comparisons
        assert sortAndCount(descending) <= n;      // one descending run, reversed in place
        int r = sortAndCount(random);
        assert r > 0.8 * nLogN && r < nLogN;       // random data: close to n log2 n

        List<Order> orders = new ArrayList<>();
        String[] cities = {"Utrecht", "Delft", "Utrecht", "Delft", "Utrecht"};
        for (int i = 0; i < cities.length; i++) orders.add(new Order(cities[i], i));
        orders.sort(Comparator.comparing(Order::city));
        List<Integer> ids = orders.stream().map(Order::id).toList();
        assert ids.equals(List.of(1, 3, 0, 2, 4)); // equal cities keep their input order
        System.out.println("comparisons for random data: " + r);
    }
}
```
*tested: compiled and run*

```python
import math
import random

calls = 0

class Counted:
    __slots__ = ("v",)

    def __init__(self, v):
        self.v = v

    def __lt__(self, other):             # sorted() uses only <
        global calls
        calls += 1
        return self.v < other.v

def count_comparisons(values):
    global calls
    items = [Counted(v) for v in values]
    calls = 0
    result = sorted(items)
    assert [c.v for c in result] == sorted(values)
    return calls

n = 10_000
rnd = random.Random(42)
assert count_comparisons(range(n)) <= n                   # already sorted: about n
assert count_comparisons(range(n, 0, -1)) <= n            # reverse sorted: about n
r = count_comparisons([rnd.randrange(10**9) for _ in range(n)])
assert 0.8 * n * math.log2(n) < r < n * math.log2(n)      # random: about n log2 n

orders = [("Utrecht", 0), ("Delft", 1), ("Utrecht", 2), ("Delft", 3), ("Utrecht", 4)]
assert [o[1] for o in sorted(orders, key=lambda o: o[0])] == [1, 3, 0, 2, 4]
assert [o[1] for o in sorted(orders, key=lambda o: o[0], reverse=True)] == [0, 2, 4, 1, 3]
print("ok")
```
*tested: compiled and run*

**Follow-ups to expect**

- Why different algorithms for primitives and objects? Stability only matters for objects, and TimSort minimises comparisons, which are expensive with a `Comparator`. Quicksort on primitives is faster because it is cache friendly and needs no extra array.
- Is `Arrays.sort(int[])` O(n^2) in the worst case? No. The JDK falls back to heap sort, and the Javadoc claims O(n log n) on all data sets.
- Do you need a full sort to find the k-th largest element? No. Quickselect is O(n) on average and a heap of size k is O(n log k).

**Watch out.** `Arrays.sort(int[])` has no comparator and sorts ascending only. To sort descending, box the values to `Integer[]` or sort ascending and walk backwards.

**See also:** [AL1.5](#al1-5) · [AL1.10](#al1-10)

**Read more:** [Arrays (Java 25)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Arrays.html) · [Python Sorting Techniques](https://docs.python.org/3/howto/sorting.html) · [CPython listsort.txt](https://github.com/python/cpython/blob/main/Objects/listsort.txt)

---

<a id="al1-7"></a>

#### AL1.7 · ★★ · Which innocent-looking operations turn a loop quadratic in Java and Python?

> **SHORT ANSWER**
>
> **Anything that copies or scans a whole collection inside a loop turns it quadratic.** The classics are `String +=` in a loop, `contains` or `x in list` for membership, removing from the front of an `ArrayList` or `list.pop(0)`, `LinkedList.get(i)` in a loop, slicing in each recursive call, and `size()` on a `TreeSet` sub-view. Use `StringBuilder` or `''.join`, a `HashSet`, an `ArrayDeque` or `deque`, an iterator, and indexes.

**DETAILED ANSWER**

| Language | Trap | Real cost | Fix |
|---|---|---|---|
| Java | `s += x` in a loop | O(n^2) in total | `StringBuilder.append` |
| Java | `list.contains(x)` in a loop | O(n) each | `HashSet` |
| Java | `ArrayList.remove(0)` or `add(0, x)` | O(n) each | `ArrayDeque` |
| Java | `linkedList.get(i)` in a for loop | O(n) each | for-each or `ArrayList` |
| Java | `treeSet.headSet(x).size()` | O(k) | counts kept elsewhere, offline sort |
| Java | `substring` in recursion | O(k) copy | pass indexes |
| Python | `s += t` in a loop | O(n^2) in total | `''.join(parts)` |
| Python | `x in some_list` | O(n) each | `set` |
| Python | `list.pop(0)`, `insert(0, x)` | O(n) each | `collections.deque` |
| Python | `lst[1:]` in recursion | O(k) copy | pass indexes |
| Python | `a = a + b` for lists in a loop | copies every time | `append` or `extend` |

Strings are immutable in both languages, so every `+` builds a new string and copies both parts. Appending one character n times copies 1 + 2 + … + n characters, which is about n^2 / 2: for n = 100,000 that is 5 × 10^9 characters. Since Java 9, `javac` compiles a single expression such as `a + b + c` to an `invokedynamic` call (JEP 280, "Indify String Concatenation"), so one expression is efficient, but nothing merges the iterations of a loop. The Python FAQ says the same: building a string by concatenating many pieces in a loop is quadratic in the total length, and it recommends collecting the pieces in a list and calling `str.join`. CPython sometimes optimises `s += t` in place, but PEP 8 tells you not to rely on that, because it is fragile and absent in other implementations.

The same pattern hides in other calls: `List.equals`, `String.equals`, `indexOf`, `Collections.max`, `Arrays.asList(...).contains`, `str.count`, `list.index` and `list.remove(value)` are all O(n). One of them inside a loop over n items is O(n^2).

**Example.** Removing duplicates while keeping order. The slow version checks `if x not in result` on a list. The fast version keeps a `seen` set next to the result list, so every check is O(1) on average.

**Watch out.** Amortised O(1) `ArrayList.add` is fine. The trap is `add(0, x)`. Another trap is calling an O(n) method in the loop condition, such as `while (i < list.size())` on a `LinkedList` with `get(i)` inside.

**See also:** [AL1.3](#al1-3) · [AL1.9](#al1-9)

**Read more:** [Python FAQ: concatenating many strings](https://docs.python.org/3/faq/programming.html) · [PEP 8: programming recommendations](https://peps.python.org/pep-0008/) · [JEP 280: Indify String Concatenation](https://openjdk.org/jeps/280)

---

<a id="al1-8"></a>

#### AL1.8 · ★★ · How do you analyse space complexity, and why does recursion depth matter?

> **SHORT ANSWER**
>
> **Space complexity counts the extra memory an algorithm needs beyond its input, and recursion counts: a recursion of depth d keeps d stack frames alive, so it uses O(d) space.** A DFS on a path-shaped tree with 10^5 nodes can overflow the Java stack and exceeds Python's default limit of 1,000 frames. Fix it with an explicit stack or a loop, or run on a bigger stack with care.

**DETAILED ANSWER**

State your convention: "O(1) extra space, not counting the output". Then count three things: the data structures you create (a hash set of seen values is O(n)), the output if it is not returned in place, and the call stack.

| Algorithm | Time | Extra space |
|---|---|---|
| Binary search, iterative | O(log n) | O(1) |
| Binary search, recursive | O(log n) | O(log n) stack |
| Merge sort | O(n log n) | O(n) buffer plus O(log n) stack |
| Quicksort | O(n log n) average | O(log n) expected stack, O(n) worst |
| DFS on a tree | O(n) | O(h), the height, which is n for a path |
| BFS on a tree or graph | O(n) | O(w), the widest level |
| Memoised recursion | O(states) | O(states) plus recursion depth |

Quicksort's stack stays O(log n) if you always recurse into the smaller part first and loop on the larger one. Bottom-up DP often shrinks to a rolling row: a table over n × m cells becomes O(m) when each row needs only the previous one.

Stack limits are real. The `java` launcher documentation lists the default thread stack size as 1024 KB on Linux/x64 and macOS/x64, 2048 KB on Linux/AArch64 and macOS/AArch64, and "depends on virtual memory" on Windows. A trivial recursive method fails after some tens of thousands of calls, and a method with many locals fails much sooner. You can change it with `-Xss`, or run the work in `new Thread(null, task, "worker", 256L << 20)`. In CPython, `sys.getrecursionlimit()` is 1,000 by default. `sys.setrecursionlimit` raises it, but the documentation warns that a limit that is too high can crash the interpreter. Neither Java nor CPython removes tail calls, so converting deep recursion to a loop or an explicit `Deque` stack is your job.

```java
import java.util.*;

public class Main {
    static int recursiveCount(int n) { return n == 0 ? 0 : 1 + recursiveCount(n - 1); }

    static long iterativeCount(int n) {
        Deque<Integer> stack = new ArrayDeque<>();   // the explicit stack lives on the heap
        long total = 0;
        stack.push(n);
        while (!stack.isEmpty()) {
            int v = stack.pop();
            if (v == 0) continue;
            total++;
            stack.push(v - 1);
        }
        return total;
    }

    public static void main(String[] args) {
        assert recursiveCount(1_000) == 1_000;                 // shallow recursion is fine
        boolean overflowed = false;
        try {
            recursiveCount(5_000_000);                         // far deeper than a default stack
        } catch (StackOverflowError expected) {
            overflowed = true;
        }
        assert overflowed;
        assert iterativeCount(5_000_000) == 5_000_000L;        // same work, on the heap
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

```python
import sys

def depth(n):
    return 0 if n == 0 else 1 + depth(n - 1)

def depth_loop(n):
    count = 0
    while n > 0:
        n -= 1
        count += 1
    return count

limit = sys.getrecursionlimit()              # 1000 by default in CPython
assert depth(limit // 2) == limit // 2       # shallow recursion works
try:
    depth(limit + 100)
    raise SystemExit("expected RecursionError")
except RecursionError:
    pass
assert depth_loop(limit * 100) == limit * 100
sys.setrecursionlimit(limit * 3)             # raising the limit works for moderate depths
assert depth(limit * 2) == limit * 2
print("ok")
```
*tested: compiled and run*

**Watch out.** Do not answer "O(1) space" for a recursive solution. If the interviewer asks about space, mention the stack depth, and say what the worst-case depth is (the height of the tree, or n for a skewed input).

**See also:** [AL1.2](#al1-2)

**Read more:** [The java command: -Xss](https://docs.oracle.com/en/java/javase/25/docs/specs/man/java.html) · [Python sys.setrecursionlimit](https://docs.python.org/3/library/sys.html)

---

<a id="al1-9"></a>

#### AL1.9 · ★ · Why is appending to an ArrayList (or a Python list) amortised O(1) when it sometimes copies everything?

> **SHORT ANSWER**
>
> **Because the array grows by a constant factor, copies are rare and their total cost is proportional to the number of appends.** With doubling, the copies add up to 1 + 2 + 4 + … which is less than 2n, so n appends cost fewer than 3n element moves (n writes plus the copies). If the array grew by a fixed amount instead, n appends would cost O(n^2).

**DETAILED ANSWER**

Aggregate method: start with capacity 1 and double it when full. Copies happen when the size is 1, 2, 4, 8, … up to the last power of two below n. That sum is less than 2n. Add the n writes and the total is below 3n, which is fewer than 3 steps per append. For a growth factor r greater than 1, the copies add up to less than n × r / (r - 1): under 2n for doubling, under 3n for growth by 1.5, under 11n for growth by 1.1. Every factor above 1 is amortised O(1); a larger factor trades memory for fewer copies.

Accounting method: charge 3 coins per append. One coin pays for writing the element. The other two are saved on the element. When the array is full, the half of the elements added since the last resize carry two coins each, and these coins pay for copying the whole array. Potential method: define the potential as 2 × size − capacity. A cheap append raises it by 2, and a resize spends exactly the stored potential, so every append has an amortised cost of 3.

Fixed increments fail: growing by c slots each time makes the copies c, 2c, 3c, …, a total of about n^2 / (2c). In the demo, c = 10 and n = 100,000 give about 5 × 10^8 copies, while doubling with 10^6 appends gives about 10^6 copies.

What the real classes do: `ArrayList` allocates 10 slots on the first add and then grows by about 50 percent (`oldCapacity + (oldCapacity >> 1)` in the current source). The Javadoc promises only amortised constant time and does not fix the factor. `ArrayDeque` grows by about 2× when small and 50 percent later, and `HashMap` doubles. CPython's list over-allocates when it grows ("some extra space is allocated", says the FAQ). The Python demo counts the changes of the list's reported size: there are only a few dozen resizes for 10,000 appends.

```java
import java.util.function.IntUnaryOperator;

public class Main {
    // Element copies made by a dynamic array that starts with capacity 1 and ends with n elements.
    static long copies(int n, IntUnaryOperator grow) {
        long copies = 0;
        int capacity = 1;
        for (int size = 0; size < n; size++) {
            if (size == capacity) {              // full: allocate a bigger array, copy every element
                copies += size;
                capacity = grow.applyAsInt(capacity);
            }
        }
        return copies;
    }

    public static void main(String[] args) {
        int n = 1_000_000;
        long doubling = copies(n, c -> c * 2);
        long oneAndHalf = copies(n, c -> c + (c >> 1) + 1);
        long fixedStep = copies(100_000, c -> c + 10);     // grow by a constant: quadratic
        assert doubling < 2L * n;                          // under 2 copies per append
        assert oneAndHalf < 3L * n;                        // still O(1) per append
        assert fixedStep > 100_000L * 100_000L / 40;       // about n * n / 20 copies
        System.out.println(doubling + " " + oneAndHalf + " " + fixedStep);
    }
}
```
*tested: compiled and run*

```python
import sys

values = []
last_size = sys.getsizeof(values)
resizes = 0
n = 10_000
for i in range(n):
    values.append(i)
    size = sys.getsizeof(values)
    if size != last_size:          # the list grew its internal array
        resizes += 1
        last_size = size
assert 10 < resizes < 200          # far fewer resizes than appends: capacity grows geometrically
print(resizes, "resizes for", n, "appends")
```
*tested: compiled and run*

Other amortised O(1) examples: a stack with a "pop many" operation, a queue built from two stacks (each element moves at most once), `StringBuilder.append`, `HashMap` resizing, and incrementing a binary counter.

**Watch out.** Amortised does not mean that every call is fast. A latency-sensitive path should pre-size the collection with the `ArrayList(int)` constructor or `ensureCapacity`.

**See also:** [AL1.1](#al1-1) · [AL1.3](#al1-3)

**Read more:** [ArrayList (Java 25)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ArrayList.html) · [Python FAQ: how are lists implemented](https://docs.python.org/3/faq/design.html)

---

<a id="al1-10"></a>

#### AL1.10 · ★ · Why can no comparison sort beat O(n log n), and how does counting sort get around it?

> **SHORT ANSWER**
>
> **A comparison sort has to tell apart n! possible orderings, and each comparison gives only a yes or no, so it needs at least log2(n!) comparisons, which is Θ(n log n).** Sorts that do not compare keys can beat this. Counting sort runs in O(n + k) for integer keys in 0..k-1, and radix sort handles larger ranges digit by digit. They win when the key range is small compared with n.

**DETAILED ANSWER**

The proof uses a decision tree. Any comparison sort, for a fixed n, can be drawn as a binary tree: each inner node is one comparison, and each leaf is one answer, a permutation of the input. A correct algorithm needs a leaf for each of the n! permutations. A binary tree of height h has at most 2^h leaves, so h is at least log2(n!). Because n! is at least (n/2)^(n/2), log2(n!) is at least (n/2) × log2(n/2), which is Ω(n log n). The same bound holds for the average case. A small example: 10 items have 3,628,800 orderings, and 2^21 is too small, so at least 22 comparisons are needed in the worst case. TimSort comes close to the bound on random data: the CPython notes list 448,885 comparisons for 32,768 random items, against an information-theoretic figure of 444,255.

This does not contradict TimSort's O(n) time for sorted input. The bound is about the worst case (and average case) over all inputs. A specific input that is already ordered needs fewer comparisons.

Counting sort avoids comparisons by using the key as an array index. Count how often each key occurs, turn the counts into starting positions with prefix sums, and then place the items one by one, from left to right, which keeps the sort stable. The cost is O(n + k) time and space. LSD radix sort runs a stable counting sort once per digit, which gives O(d × (n + b)) for d digits in base b; four passes with base 256 sort 32-bit integers. Bucket sort distributes values into ranges and works well on uniformly spread input.

In interviews this appears as "can you sort faster than n log n?". Ask about the key range. Sorting characters or small scores can use a 26-slot or 101-slot count array. The "top K frequent elements" problem can use buckets indexed by frequency to get O(n). The JDK itself uses counting sort inside `Arrays.sort` for large `byte`, `short` and `char` arrays.

```java
import java.util.*;

public class Main {
    record Item(int key, String tag) {}

    // Stable counting sort for keys in [0, k).
    static Item[] countingSort(Item[] in, int k) {
        int[] count = new int[k + 1];
        for (Item it : in) count[it.key() + 1]++;               // histogram, shifted by one
        for (int i = 0; i < k; i++) count[i + 1] += count[i];   // start index of each key
        Item[] out = new Item[in.length];
        for (Item it : in) out[count[it.key()]++] = it;         // left to right keeps stability
        return out;
    }

    public static void main(String[] args) {
        Random rnd = new Random(7);
        Item[] items = new Item[1000];
        for (int i = 0; i < items.length; i++) items[i] = new Item(rnd.nextInt(10), "t" + i);
        Item[] byCount = countingSort(items, 10);
        Item[] byLibrary = items.clone();
        Arrays.sort(byLibrary, Comparator.comparingInt(Item::key));   // stable TimSort
        assert Arrays.equals(byCount, byLibrary);                     // same order, ties included
        for (int i = 1; i < byCount.length; i++) assert byCount[i - 1].key() <= byCount[i].key();
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

```python
import math

for n in range(2, 2001):
    bits = math.log2(math.factorial(n))               # information needed to pick one ordering
    assert (n / 2) * math.log2(n / 2) <= bits <= n * math.log2(n)

assert math.ceil(math.log2(math.factorial(3))) == 3   # 3 items need 3 comparisons at worst
assert math.ceil(math.log2(math.factorial(10))) == 22 # 10 items need at least 22
print("ok")
```
*tested: compiled and run*

**Watch out.** The bound is for comparison sorts only. If someone asks you to "sort in O(n)", the hidden condition is a limited key range. Counting sort with k around n^2 is worse than a comparison sort.

**See also:** [AL1.6](#al1-6)

**Read more:** [Competitive Programmer's Handbook, chapter 3: sorting](https://cses.fi/book/book.pdf) · [CPython listsort.txt](https://github.com/python/cpython/blob/main/Objects/listsort.txt)

<a id="al1-practice"></a>

### Practice

**Exercise 1: count the steps (30 min).** In Python or Java write functions with a single loop, a double loop, a triangular loop, a halving loop, and a recursion that makes two calls on n - 1. Add a step counter. Print the counts for n = 8, 16, 32 and 64. Done when you can predict the count for 2n before you run the code, and can name the complexity of each function.

**Exercise 2: measure the growth (45 min).** Time these pairs for n = 20,000 and n = 40,000 with `System.nanoTime` (Java) or `timeit` (Python): `ArrayList.remove(0)` in a loop against `ArrayDeque.poll`, `list.contains` against `HashSet.contains`, `LinkedList.get(i)` in a loop against `ArrayList`, and `s += "x"` against `StringBuilder` (Python: `s += "x"` against `''.join`). Compare the growth, not the absolute times. Done when you can show that the quadratic cases take about four times longer when n doubles, and the linear ones about twice as long. Say afterwards: "I check the cost of the call in the loop before I trust the loop".

**Exercise 3: sort audit (40 min).** Write a merge sort and a counting sort. Test both against the library sort on 1,000 random arrays that include empty, one-element and all-equal arrays. Then sort records with equal keys using `List.sort` and `sorted`, and print the order of the ties. Done when you can write merge sort from memory in 10 minutes and explain stability with your own example.

<a id="al1-reading"></a>

### Further reading

- [Python: time complexity of built-in types](https://docs.python.org/3/builtins/time-complexity.html) - official costs for list, dict, set and str; this page replaces the old TimeComplexity wiki page
- [Python Sorting Techniques](https://docs.python.org/3/howto/sorting.html) - key functions, stability, `cmp_to_key`
- [CPython listsort.txt](https://github.com/python/cpython/blob/main/Objects/listsort.txt) - Tim Peters's description of TimSort and the powersort merge policy
- [Arrays (Java 25 Javadoc)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Arrays.html) - sort and binarySearch contracts and implementation notes
- [HashMap (Java 25 Javadoc)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/HashMap.html) - capacity, load factor and the cost of iteration
- [PriorityQueue (Java 25 Javadoc)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/PriorityQueue.html) - the cost of each operation in the implementation note
- [ArrayDeque (Java 25 Javadoc)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ArrayDeque.html) - amortised costs and the stack and queue advice
- [Competitive Programmer's Handbook (PDF)](https://cses.fi/book/book.pdf) - a free book; chapters 2 and 3 cover time complexity and sorting

---

<a id="al2"></a>

## AL2 · Arrays, strings, hashing and prefix sums

[↑ Contents](#contents)

**★★★ Must have.** **How deep to prepare.** Asked in almost every timed assessment and as the warm-up of live rounds. Solve the six must-have problems from memory in under 25 minutes each, skim the two-star ones, and read the one-star one once.

<a id="al2-notes"></a>

### Notes

These problems are the warm-up of almost every timed assessment: one array or string, one or two passes, and a small structure that remembers what you have seen. Your first move is always the same. Say the brute force (usually a nested loop, O(n²)), name the repeated work, and remove it with a lookup, a precomputed sum or an in-place trick. Then say the new time and space.

#### The four tools

- **Hash set** answers "have I seen this value?" in O(1) on average. Use it for duplicates, membership and the "is this the start of a run?" test.
- **Hash map** answers "what do I know about this key?". Typical maps: value to index (Two Sum), canonical key to list (anagram groups), prefix sum to count (subarray sums).
- **Prefix sums** turn "sum of a slice" into one subtraction. With `prefix[0] = 0` and `prefix[i + 1] = prefix[i] + a[i]`, the sum of `a[i..j]` is `prefix[j + 1] - prefix[i]`. Build once in O(n), then each query costs O(1). Prefix and suffix products follow the same idea.
- **In-place tricks** give O(1) extra space: a reader and a writer pointer, swaps from both ends, reversal and three-way partition. Write the loop invariant as a comment before you code the loop.

#### Signals in the statement

| If the statement says | Reach for | Problem here |
|---|---|---|
| "two numbers that add up to", "seen before" | hash map from value to index | Two Sum |
| "group", "same letters", "equivalent" | canonical key in a hash map | Group Anagrams |
| "count subarrays with sum K", negatives allowed | prefix sum plus a map of counts | Subarray Sum |
| "longest run of consecutive values" in O(n) | hash set, count from run starts | Longest Consecutive |
| "product of the others", "no division" | prefix and suffix passes | Product Except Self |
| "largest sum of a contiguous part" | Kadane: extend or restart | Maximum Subarray |
| "in place", "O(1) extra space", keep the order | reader and writer pointers | Move Zeroes |
| "shift by k" in place | `k %= n`, three reversals | Rotate Array |
| only a few distinct values, one pass | three-way partition | Sort Colours |
| "visit every cell of a grid in an order" | four boundaries or direction vectors | Spiral Matrix |

#### Costs

| Problem | First idea | Target | Extra space |
|---|---|---|---|
| Two Sum | O(n²) pairs | O(n) | O(n) |
| Group Anagrams | O(n²·k) comparisons | O(n·k) | O(n·k) |
| Product Except Self | O(n²) | O(n) | O(1) |
| Longest Consecutive | O(n log n) sort | O(n) | O(n) |
| Subarray Sum Equals K | O(n²) | O(n) | O(n) |
| Maximum Subarray | O(n²) | O(n) | O(1) |
| Move Zeroes | O(n) with a copy | O(n) | O(1) |
| Rotate Array | O(n) with a copy | O(n) | O(1) |
| Sort Colours | O(n log n) sort | O(n) | O(1) |
| Spiral Matrix | O(m·n) with a visited grid | O(m·n) | O(1) |

Hash operations are O(1) on average. The `HashMap` Javadoc promises constant time only "assuming the hash function disperses the elements properly", and Python documents O(n) as the worst case for `dict` and `set`. Say "O(n) expected" and move on. The extra space column ignores the output.

#### Traps

- **Arrays as keys.** A Java `int[]` uses identity `equals` and `hashCode`, so two arrays with the same content are different keys. Use a `String` or a `List<Integer>` instead. A record with an array component does not help, because its `equals` calls the array's `equals`. In Python a list key raises `TypeError`; use a tuple.
- **Overflow.** The Java Language Specification says integer operators do not indicate overflow, so `int` wraps silently. Use `long` for sums, products and counts, or `Math.addExact` and `Math.multiplyExact` to fail loudly. Python integers have unlimited precision. With a `Map<Long, ...>`, look up with a `long`: `get(5)` boxes an `Integer` and never matches.
- **Negative numbers break sliding windows.** A window needs "adding an element never lowers the sum". With negatives, use prefix sums and a map.
- **Iteration order.** `HashMap` and `HashSet` guarantee no order, so sort before you assert. Do not add or remove entries while you iterate: Java throws `ConcurrentModificationException` on a best-effort basis, and Python may raise `RuntimeError`.
- **Modulo.** Java integer `%` keeps the sign of the dividend and throws on a zero divisor. Use `Math.floorMod` for negative values, and guard empty input.

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Map<int[], String> byArray = new HashMap<>();
        byArray.put(new int[] {1, 2}, "x");
        assert byArray.get(new int[] {1, 2}) == null;           // arrays compare by identity

        Map<List<Integer>, String> byList = new HashMap<>();
        byList.put(List.of(1, 2), "x");
        assert "x".equals(byList.get(Arrays.asList(1, 2)));     // lists compare by content

        Map<Long, String> byLong = new HashMap<>();
        byLong.put(5L, "x");
        assert byLong.get(5) == null;                           // Integer 5 is not Long 5
        assert "x".equals(byLong.get(5L));

        int big = Integer.MAX_VALUE;
        assert big + 1 == Integer.MIN_VALUE;                    // int overflow wraps silently
        assert (long) big + 1 == 2147483648L;
        assert -1 % 5 == -1 && Math.floorMod(-1, 5) == 4;       // % keeps the dividend's sign
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Example.** Take `[3, 4, -2, 5]` and `k = 7`. The prefix sums are 0, 3, 7, 5, 10. At prefix 10 the map holds 3, which is `10 - 7`, so the slice after it, `[4, -2, 5]`, sums to 7. One lookup finds it, and the negative number does no harm.

**Watch out.** The hash-map answers use O(n) extra space, so expect "can you avoid the extra memory?". Know the cases that have an answer: Two Sum on sorted input (two pointers) and subarray sums of positive numbers (sliding window).

**Cheat sheet**

- A nested loop over one array usually means "I am searching": replace the search with a hash set or hash map lookup.
- Two Sum: store `value -> index`, and look up `target - x` before you store `x`.
- Anagram groups: key by the sorted letters or by the 26 letter counts, never by a Java `int[]`.
- Prefix sums: the sum of `a[i..j]` is `prefix[j + 1] - prefix[i]`; seed the map with `{0: 1}`.
- Subarray sum with negative numbers: prefix sum plus hash map, never a sliding window.
- Longest consecutive run: count only from values whose `x - 1` is absent.
- Product except self: left products in one pass, a running right product in the second, no division.
- Kadane: `cur = max(x, cur + x)`; start from the first element so all-negative input works.
- Move zeroes and similar: the writer index follows the reader; keep the invariant in a comment.
- Rotate right by k: `k %= n`, reverse all, reverse the first k, reverse the rest.
- Dutch flag: `lo`, `mid`, `hi`; after a swap with `hi`, do not advance `mid`.
- Spiral: four boundaries; re-check `top <= bottom` and `left <= right` before the return trips.
- Java `int` wraps silently: use `long` for sums and products. Python has no overflow.
- Sort or normalise `HashMap` output before you assert on it.

<a id="al2-questions"></a>

### Questions

- [AL2.1](#al2-1) ★★★ Two Sum: find the positions of two numbers in an array that add up to a given target
- [AL2.2](#al2-2) ★★★ Group anagrams: split a list of words into groups of words that use exactly the same letters
- [AL2.3](#al2-3) ★★★ Product of array except self: for each position, compute the product of all the other elements, without divis…
- [AL2.4](#al2-4) ★★★ Longest consecutive sequence: find the length of the longest run of consecutive integers in an unsorted array
- [AL2.5](#al2-5) ★★★ Subarray sum equals K: count the contiguous subarrays of an integer array whose sum is exactly K
- [AL2.6](#al2-6) ★★★ Maximum subarray: find the largest sum of any non-empty contiguous part of an integer array (Kadane's algorit…
- [AL2.7](#al2-7) ★★ Move zeroes: move all zeros of an array to the end, in place, keeping the order of the other elements
- [AL2.8](#al2-8) ★★ Rotate array: rotate an array to the right by k positions in place
- [AL2.9](#al2-9) ★★ Sort colours (Dutch national flag): sort an array that holds only 0, 1 and 2, in place and in one pass
- [AL2.10](#al2-10) ★ Spiral matrix: list the elements of an m by n matrix in clockwise spiral order, starting at the top-left corn…

---

<a id="al2-1"></a>

#### AL2.1 · ★★★ · Two Sum: find the positions of two numbers in an array that add up to a given target

*Pattern: hashing · Easy · Target 10 min · Practise: LeetCode 1 · [4W-D1]*

> **SHORT ANSWER**
>
> **Remember each value and its index in a hash map, and look up `target - x` for every new `x`.** If the complement was seen earlier, you have the pair. Look up before you store, so an element never pairs with itself.
>
> O(n) time, O(n) space. The brute force over all pairs is O(n²).

**DETAILED ANSWER**

**Problem**

You get an array of integers `nums` and an integer `target`. Return the indices of two different positions whose values add up to `target`. Assume exactly one such pair exists, and return the two indices in any order. Do not use the same position twice. If your code gets input with no pair, return an empty array. Size: 2 to 10,000 elements; values and target between -10^9 and 10^9.

**Examples**

- `nums = [2, 7, 11, 15]`, `target = 9` gives `[0, 1]`, because 2 + 7 = 9.
- `nums = [3, 3]`, `target = 6` gives `[0, 1]`. Equal values at two different positions are allowed.

**Approach**

Brute force: try every pair `(i, j)` with `i < j` and test the sum. That is O(n²) time and O(1) space. It is correct, so say it first, then improve it.

The improvement: the inner loop is really a question, "is there a value equal to `target - nums[i]` somewhere else?". A hash map answers that in O(1) on average. Scan once from left to right and keep a map `value -> index` of everything seen so far. For each `x = nums[i]`:

1. If `target - x` is in the map, return its stored index and `i`.
2. Otherwise store `x -> i` and move on.

Why it works: any valid pair `(j, i)` with `j < i` is found when the scan reaches `i`, because `nums[j]` is already in the map. Checking before storing means an element can never match itself. Equal values still work, because the first 3 in `[3, 3]` is stored before the second 3 is checked.

**Complexity**

Time O(n): one pass, and each lookup and insert is O(1) on average. Space O(n): the map can hold n entries. A hash map slows down when many keys share a hash code, and the Javadoc says so, but for ordinary integer data this does not matter.

**Java solution**

```java
import java.util.*;

public class Main {
    static int[] twoSum(int[] nums, int target) {
        Map<Integer, Integer> seen = new HashMap<>();       // value -> index
        for (int i = 0; i < nums.length; i++) {
            Integer j = seen.get(target - nums[i]);          // index of the complement, if any
            if (j != null) return new int[] {j, i};
            seen.put(nums[i], i);                            // store after the lookup
        }
        return new int[0];                                   // no pair exists
    }

    public static void main(String[] args) {
        assert Arrays.equals(twoSum(new int[] {2, 7, 11, 15}, 9), new int[] {0, 1});
        assert Arrays.equals(twoSum(new int[] {3, 2, 4}, 6), new int[] {1, 2});
        assert Arrays.equals(twoSum(new int[] {3, 3}, 6), new int[] {0, 1});         // duplicates
        assert Arrays.equals(twoSum(new int[] {-3, 4, 3, 90}, 0), new int[] {0, 2}); // negatives
        assert twoSum(new int[] {1, 2}, 10).length == 0;                             // no pair
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Python solution**

```python
def two_sum(nums, target):
    seen = {}                                # value -> index
    for i, x in enumerate(nums):
        if target - x in seen:               # the complement came earlier
            return [seen[target - x], i]
        seen[x] = i                          # store after the lookup
    return []                                # no pair exists


assert two_sum([2, 7, 11, 15], 9) == [0, 1]
assert two_sum([3, 2, 4], 6) == [1, 2]
assert two_sum([3, 3], 6) == [0, 1]              # duplicates
assert two_sum([-3, 4, 3, 90], 0) == [0, 2]      # negatives
assert two_sum([1, 2], 10) == []                 # no pair
print("ok")
```
*tested: compiled and run*

**Edge cases**

- Duplicate values: `[3, 3]` works because you look up before you store.
- Negative numbers and zero: `[-3, 4, 3, 90]` with target 0 gives `[0, 2]`.
- The same element twice: `[3, 2, 4]` with target 6 must give `[1, 2]`, not `[0, 0]`.
- No pair: ask whether a pair is guaranteed. If not, return an empty array or throw.
- Overflow: `target - nums[i]` is safe for values up to 10^9 in size. If values can span the whole `int` range, compute the complement as a `long` and use a `Map<Long, Integer>`.

**Follow-ups to expect**

- *The array is sorted.* Use two pointers, one at each end: if the sum is too small move the left pointer right, if too big move the right pointer left. O(n) time, O(1) space (LeetCode 167).
- *Return all pairs, or count them.* Use a map from value to count, or sort and use two pointers while skipping duplicates. 3Sum builds on this (topic AL3).
- *The numbers arrive as a stream, with `add(x)` and `find(sum)` calls.* Keep a map from value to count. `add` is O(1) and `find` is O(n).

**Sample wording.** The brute force checks every pair in O(n²). The inner loop is only a search, so I will replace it with a hash map from value to index and finish in one pass.

**See also:** [AL2.5](#al2-5)

**Read more:** [HashMap (Java SE 25)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/HashMap.html) · [LeetCode 1: Two Sum](https://leetcode.com/problems/two-sum/)

---

<a id="al2-2"></a>

#### AL2.2 · ★★★ · Group anagrams: split a list of words into groups of words that use exactly the same letters

*Pattern: hashing · Medium · Target 20 min · Practise: LeetCode 49 · [4W-D1]*

> **SHORT ANSWER**
>
> **Give every word a canonical key that is the same for all its anagrams, then group the words by that key in a hash map.** The key is the sorted letters, or the count of each letter.
>
> O(n·k) time with letter counts (O(n·k log k) with sorting) and O(n·k) space, for n words of length k.

**DETAILED ANSWER**

**Problem**

You get a list of words made of the lowercase letters `a` to `z`. Two words are anagrams when one is a rearrangement of the other, so they use the same letters the same number of times. Return the words in groups, so that every group holds only words that are anagrams of each other. The order of the groups and the order inside a group do not matter. Size: up to 10,000 words of up to 100 letters each. A word can be empty.

**Examples**

- `["eat", "tea", "tan", "ate", "nat", "bat"]` gives `[["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]`, in any order.
- `[""]` gives `[[""]]`, and `["a"]` gives `[["a"]]`.

**Approach**

Brute force: for each word, scan the existing groups and compare the word with the first word of each group (compare sorted letters or counts). If every word forms its own group, this costs O(n²·k).

The improvement is a canonical key: a value that is the same for every anagram of a word and different for words that are not anagrams. Two good keys:

- The sorted letters: `"eat"` becomes `"aet"`. It costs O(k log k) per word and works for any alphabet.
- The 26 letter counts: `"eat"` becomes one `a`, one `e`, one `t`. It costs O(k) per word and needs a small, known alphabet.

Then one pass over the words does `groups.computeIfAbsent(key, ...).add(word)`. Why it works: two words are anagrams exactly when their letter counts are equal. Both keys carry the full letter counts, so equal keys mean anagrams. A Java `String` hashes by its content, so equal keys land in the same group. The counts array itself is not a usable key in Java, so the code turns it into text with `Arrays.toString`. In Python, use a tuple.

**Complexity**

Sorted key: O(n·k log k) time. Count key: O(n·k) time, because the alphabet size of 26 is a constant. Space is O(n·k) for the map and the groups.

**Java solution**

```java
import java.util.*;

public class Main {
    static List<List<String>> groupAnagrams(String[] words) {
        Map<String, List<String>> groups = new HashMap<>();
        for (String w : words) {
            int[] counts = new int[26];                       // letters 'a'..'z' only
            for (char c : w.toCharArray()) counts[c - 'a']++;
            String key = Arrays.toString(counts);             // an int[] itself is no usable key
            groups.computeIfAbsent(key, k -> new ArrayList<>()).add(w);
        }
        return new ArrayList<>(groups.values());
    }

    static List<List<String>> normalise(List<List<String>> groups) {  // fixed order for asserts
        List<List<String>> out = new ArrayList<>();
        for (List<String> g : groups) {
            List<String> copy = new ArrayList<>(g);
            Collections.sort(copy);
            out.add(copy);
        }
        out.sort(Comparator.comparing(g -> g.get(0)));
        return out;
    }

    static List<List<String>> run(String... words) {
        return normalise(groupAnagrams(words));
    }

    public static void main(String[] args) {
        assert run("eat", "tea", "tan", "ate", "nat", "bat").equals(
                List.of(List.of("ate", "eat", "tea"), List.of("bat"), List.of("nat", "tan")));
        assert run("").equals(List.of(List.of("")));                              // empty word
        assert run("ab", "ba", "ab").equals(List.of(List.of("ab", "ab", "ba")));  // duplicates
        assert run().isEmpty();                                                   // no words
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Python solution**

```python
from collections import defaultdict


def group_anagrams(words):
    groups = defaultdict(list)
    for w in words:
        counts = [0] * 26                    # letters 'a'..'z' only
        for ch in w:
            counts[ord(ch) - ord("a")] += 1
        groups[tuple(counts)].append(w)      # a tuple is hashable, a list is not
    return list(groups.values())             # simpler key: "".join(sorted(w))


def normalise(groups):                       # fixed order for the asserts
    return sorted(sorted(g) for g in groups)


assert normalise(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])) == [
    ["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]
assert normalise(group_anagrams([""])) == [[""]]                              # empty word
assert normalise(group_anagrams(["ab", "ba", "ab"])) == [["ab", "ab", "ba"]]  # duplicates
assert group_anagrams([]) == []
print("ok")
```
*tested: compiled and run*

**Edge cases**

- The empty string has a key of its own (all counts zero), so empty words form one group. This is a classic missed case.
- Duplicate words stay duplicated: `["ab", "ba", "ab"]` is one group of three.
- No anagrams at all: every word is its own group. All anagrams: one group.
- Letters outside `a` to `z` break the count array (`ArrayIndexOutOfBoundsException`). Use the sorted key instead.
- The order of groups from a `HashMap` is unspecified, so sort before you assert.

**Watch out.** Do not use the `int[]` or `char[]` itself as the key in Java. Arrays use identity `equals` and `hashCode`, so no two words would ever share a key, and every word would be its own group. In Python a list key fails loudly with `TypeError`; in Java it fails silently.

**Follow-ups to expect**

- *Check whether two words are anagrams.* Compare two count arrays, or add counts for one word and subtract for the other: O(k) (LeetCode 242).
- *Find all anagrams of a pattern inside a long string.* Slide a window of the pattern's length and update the counts as it moves, O(n) (topic AL3, LeetCode 438).
- *Unicode or a large alphabet.* Use the sorted key, or build the key from the sorted `(character, count)` pairs.

**Read more:** [The Map Interface, Java Tutorials](https://docs.oracle.com/javase/tutorial/collections/interfaces/map.html) · [collections.defaultdict, Python docs](https://docs.python.org/3/library/collections.html#collections.defaultdict) · [LeetCode 49: Group Anagrams](https://leetcode.com/problems/group-anagrams/)

---

<a id="al2-3"></a>

#### AL2.3 · ★★★ · Product of array except self: for each position, compute the product of all the other elements, without division

*Pattern: prefix and suffix products · Medium · Target 20 min · Practise: LeetCode 238 · [4W-D2]*

> **SHORT ANSWER**
>
> **Multiply what lies left of each index by what lies right of it.** Fill the result with the left products in one pass, then sweep from the right with a running suffix product and multiply it in.
>
> O(n) time, O(1) extra space besides the result. There is no division, so zeros need no special case.

**DETAILED ANSWER**

**Problem**

Given an integer array `nums`, return an array `out` where `out[i]` is the product of every element of `nums` except `nums[i]`. Do not use division, and run in O(n) time. Values can be negative or zero. Size: 2 to 100,000 elements. You may assume that every prefix product, every suffix product and every answer fits in a 32-bit signed integer.

**Examples**

- `[1, 2, 3, 4]` gives `[24, 12, 8, 6]`.
- `[-1, 1, 0, -3, 3]` gives `[0, 0, 9, 0, 0]`.

**Approach**

Brute force: for each `i`, multiply all the other elements. That is O(n²) time and O(1) extra space.

Division: compute the total product and divide it by `nums[i]`. It is O(n), but it is forbidden here and it breaks with zeros. You would have to count the zeros. With no zero, divide. With exactly one zero, only that position gets a non-zero value (the product of the others). With two or more zeros, every result is 0.

The intended answer: `out[i]` is the product of everything left of `i` times the product of everything right of `i`. Compute both parts in two sweeps:

1. Left sweep: set `out[0] = 1`, then `out[i] = out[i - 1] * nums[i - 1]`. Now `out[i]` holds the product of everything left of `i`.
2. Right sweep: keep a variable `suffix`, starting at 1. Walk from the end: `out[i] *= suffix`, then `suffix *= nums[i]`. When the sweep reaches `i`, `suffix` holds the product of everything right of `i`.

The left products live in the output array and the right product is one variable, so the extra memory is O(1). Zeros need no special case, because nothing is divided.

**Complexity**

Time O(n): two passes. Extra space O(1), not counting the output array.

**Java solution**

```java
import java.util.*;

public class Main {
    static int[] productExceptSelf(int[] nums) {
        int n = nums.length;
        int[] out = new int[n];
        if (n == 0) return out;
        out[0] = 1;
        for (int i = 1; i < n; i++) out[i] = out[i - 1] * nums[i - 1];   // product left of i
        int suffix = 1;                                                   // product right of i
        for (int i = n - 1; i >= 0; i--) {
            out[i] *= suffix;
            suffix *= nums[i];
        }
        return out;
    }

    static int[] run(int... a) {
        return productExceptSelf(a);
    }

    public static void main(String[] args) {
        assert Arrays.equals(run(1, 2, 3, 4), new int[] {24, 12, 8, 6});
        assert Arrays.equals(run(-1, 1, 0, -3, 3), new int[] {0, 0, 9, 0, 0});
        assert Arrays.equals(run(1, 0, 3), new int[] {0, 3, 0});             // one zero
        assert Arrays.equals(run(0, 0, 2), new int[] {0, 0, 0});             // two zeros
        assert Arrays.equals(run(5, 7), new int[] {7, 5});
        assert run().length == 0;                                             // empty array
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Python solution**

```python
def product_except_self(nums):
    n = len(nums)
    out = [1] * n
    for i in range(1, n):
        out[i] = out[i - 1] * nums[i - 1]    # product of everything left of i
    suffix = 1                               # product of everything right of i
    for i in range(n - 1, -1, -1):
        out[i] *= suffix
        suffix *= nums[i]
    return out


assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
assert product_except_self([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
assert product_except_self([1, 0, 3]) == [0, 3, 0]       # one zero
assert product_except_self([0, 0, 2]) == [0, 0, 0]       # two zeros
assert product_except_self([5, 7]) == [7, 5]
assert product_except_self([2**40, 2**40]) == [2**40, 2**40]   # Python ints do not overflow
print("ok")
```
*tested: compiled and run*

**Edge cases**

- One zero: only the position of the zero gets a non-zero value. Two or more zeros: every result is 0. The two sweeps handle both with no extra code.
- Negative numbers: the signs just multiply through.
- Overflow: Java `int` multiplication wraps silently. The statement promises that the products fit. If it did not, use `long` or `Math.multiplyExact`. Python needs nothing.
- Length 1 has no "other" elements (the product of nothing is 1 by convention), and length 0 returns an empty array. Ask the interviewer.

**Follow-ups to expect**

- *Division is allowed.* Count the zeros and use the three cases above. It is still O(n).
- *The answer is needed modulo a prime.* Division would need a modular inverse, and a value that is a multiple of the modulus has none. Prefix and suffix products need no inverse, so they stay safe.
- *Where else does the idea help?* Prefix and suffix maximums solve Trapping Rain Water (LeetCode 42), and prefix sums solve Find Pivot Index (LeetCode 724).

**See also:** [AL2.5](#al2-5)

**Read more:** [Array cheatsheet for coding interviews, Tech Interview Handbook](https://www.techinterviewhandbook.org/algorithms/array/) · [LeetCode 238: Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/)

---

<a id="al2-4"></a>

#### AL2.4 · ★★★ · Longest consecutive sequence: find the length of the longest run of consecutive integers in an unsorted array

*Pattern: hash set · Medium · Target 25 min · Practise: LeetCode 128 · [4W-D2]*

> **SHORT ANSWER**
>
> **Put every number in a hash set, and start counting only from numbers whose predecessor `x - 1` is missing.** From each such start, walk `x + 1`, `x + 2`, ... while the numbers are in the set.
>
> O(n) time, O(n) space. Each number is walked over at most once, so the inner loop is not quadratic.

**DETAILED ANSWER**

**Problem**

Given an unsorted array of integers, return the length of the longest run of consecutive values `v, v + 1, v + 2, ...` that all occur in the array. The array may hold duplicates and negative numbers. Only values matter, not positions. Run in O(n). Size: 0 to 100,000 elements, any `int` values.

**Examples**

- `[100, 4, 200, 1, 3, 2]` gives 4, the run 1, 2, 3, 4.
- `[0, 3, 7, 2, 5, 8, 4, 6, 0, 1]` gives 9, the run 0 to 8.

**Approach**

Brute force: for every number, search the array again for `x + 1`, then `x + 2`, and so on. That is O(n²) or worse. The usual fallback is sorting: sort, then scan once, skip equal neighbours and count steps of exactly +1. It is O(n log n) and it is a fine answer if the interviewer does not insist on O(n).

For O(n), use a hash set, which gives O(1) membership. A run has exactly one smallest element, its start, and `x` is a start exactly when `x - 1` is not in the set. So loop over the set and skip every `x` whose predecessor is present. From each start, walk upwards while the next number is present, and keep the longest length.

The loop looks nested, so say why it is still O(n). The inner `while` runs only for starts, and every number belongs to exactly one run, so all inner steps together are at most n. If you drop the start test, a run such as `1, 2, ..., n` is walked from every element, and the cost becomes O(n²).

**Complexity**

Time O(n) expected: n inserts, n predecessor lookups and at most n walk steps. Space O(n) for the set.

**Java solution**

```java
import java.util.*;

public class Main {
    static int longestConsecutive(int[] nums) {
        Set<Integer> set = new HashSet<>();
        for (int x : nums) set.add(x);
        int best = 0;
        for (int x : set) {
            if (x > Integer.MIN_VALUE && set.contains(x - 1)) continue;   // not the start of a run
            int cur = x, len = 1;
            while (cur < Integer.MAX_VALUE && set.contains(cur + 1)) {
                cur++;
                len++;
            }
            best = Math.max(best, len);
        }
        return best;
    }

    public static void main(String[] args) {
        assert longestConsecutive(new int[] {100, 4, 200, 1, 3, 2}) == 4;
        assert longestConsecutive(new int[] {0, 3, 7, 2, 5, 8, 4, 6, 0, 1}) == 9;
        assert longestConsecutive(new int[0]) == 0;                              // empty
        assert longestConsecutive(new int[] {1, 1, 1}) == 1;                     // duplicates
        assert longestConsecutive(new int[] {-2, -1, 0, 1}) == 4;                // negatives
        assert longestConsecutive(new int[] {Integer.MIN_VALUE, Integer.MIN_VALUE + 1,
                Integer.MAX_VALUE}) == 2;                                        // no wrap-around
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Python solution**

```python
def longest_consecutive(nums):
    seen = set(nums)
    best = 0
    for x in seen:
        if x - 1 in seen:                    # not the start of a run
            continue
        end = x
        while end + 1 in seen:
            end += 1
        best = max(best, end - x + 1)
    return best


assert longest_consecutive([100, 4, 200, 1, 3, 2]) == 4
assert longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9
assert longest_consecutive([]) == 0                      # empty
assert longest_consecutive([1, 1, 1]) == 1               # duplicates
assert longest_consecutive([-2, -1, 0, 1]) == 4          # negatives
assert longest_consecutive([-(2**31), -(2**31) + 1, 2**31 - 1]) == 2   # extreme values
print("ok")
```
*tested: compiled and run*

**Edge cases**

- An empty array gives 0.
- Duplicates: the set drops them, so `[1, 1, 1]` gives 1.
- Negative numbers and zero need no special handling.
- Extreme values: in Java, `Integer.MIN_VALUE - 1` wraps to `Integer.MAX_VALUE`, and `Integer.MAX_VALUE + 1` wraps to `Integer.MIN_VALUE`. That creates a false predecessor or a run that wraps around. The code guards both ends, and the test uses `MIN_VALUE`, `MIN_VALUE + 1` and `MAX_VALUE`.
- Do not use a boolean array indexed by value: the range of values can be huge.

**Sample wording.** The inner loop only runs for the first number of a run, and every number belongs to one run, so the total work is linear.

**Follow-ups to expect**

- *Return the run itself.* Remember the start value and the length of the best run.
- *The numbers arrive one by one.* Keep a map from run ends to run lengths. Each insert merges the runs on both sides in O(1).
- *Solve it with Union-Find.* Union `x` with `x + 1` when both are present, then take the largest set. It is the same idea with more code.

**See also:** [AL2.1](#al2-1)

**Read more:** [HashSet (Java SE 25)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/HashSet.html) · [Set types, Python docs](https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset) · [LeetCode 128: Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/)

---

<a id="al2-5"></a>

#### AL2.5 · ★★★ · Subarray sum equals K: count the contiguous subarrays of an integer array whose sum is exactly K

*Pattern: prefix sum with hash map · Medium · Target 25 min · Practise: LeetCode 560 · [4W-D23]*

> **SHORT ANSWER**
>
> **Keep a running prefix sum and a hash map that counts how often each prefix sum has occurred.** A subarray ending here sums to `K` once for every earlier prefix equal to `prefix - K`. Seed the map with `{0: 1}`.
>
> O(n) time, O(n) space. It works with negative numbers, where a sliding window does not.

**DETAILED ANSWER**

**Problem**

Given an integer array `nums` that may contain negative numbers and zeros, and an integer `k`, count the contiguous, non-empty subarrays whose elements add up to exactly `k`. Subarrays at different positions count separately, even when their contents are equal. Size: 1 to 20,000 elements, each between -1000 and 1000, and `k` between -10^7 and 10^7. With these limits the answer fits in an `int`.

**Examples**

- `[1, 1, 1]` with `k = 2` gives 2 (positions 0 to 1, and 1 to 2).
- `[1, 2, 3]` with `k = 3` gives 2 (`[1, 2]` and `[3]`).

**Approach**

Brute force: for every start `i`, extend the end `j` and keep a running sum. That is O(n²) time and O(1) space. Recomputing every sum from scratch would be O(n³).

Why not a sliding window (topic AL3)? A window needs a rule such as "growing raises the sum, shrinking lowers it". Negative numbers break that rule. Take `[1, -1, 1]` with `k = 1`. There are 3 valid subarrays (`[1]`, `[1, -1, 1]` and the last `[1]`), but a window that shrinks only when its sum is above `k` finds 2.

The improvement uses prefix sums. Let `prefix[j]` be the sum of the first `j` elements, with `prefix[0] = 0`. The slice between prefixes `i < j` sums to `prefix[j] - prefix[i]`. That equals `k` exactly when `prefix[i] = prefix[j] - k`. So for each `j` you need one number: how many earlier prefixes have the value `prefix[j] - k`. Keep a hash map from prefix value to the number of times it occurred, and answer each step with one lookup:

1. Start the map with `{0: 1}`. This is the empty prefix, and it counts the subarrays that start at index 0.
2. For each element, add it to `prefix`, add `map[prefix - k]` to the answer, and then increment `map[prefix]`.

The order matters. Look up first and insert afterwards, or for `k = 0` every element would match itself. The method only uses subtraction and equality, never "bigger" or "smaller", and that is why negative numbers are harmless.

```text
nums = [1, 2, 3], k = 3
x  prefix  prefix-k  found  count  map after the step
-  -       -         -      0      {0: 1}
1  1       -2        0      0      {0: 1, 1: 1}
2  3       0         1      1      {0: 1, 1: 1, 3: 1}
3  6       3         1      2      {0: 1, 1: 1, 3: 1, 6: 1}
```

**Complexity**

Time O(n) expected, space O(n): there are at most n + 1 different prefix sums.

**Java solution**

```java
import java.util.*;

public class Main {
    static int subarraySum(int[] nums, int k) {
        Map<Long, Integer> seen = new HashMap<>();   // prefix sum -> how often it occurred
        seen.put(0L, 1);                             // the empty prefix
        long prefix = 0;
        int count = 0;
        for (int x : nums) {
            prefix += x;
            count += seen.getOrDefault(prefix - k, 0);   // earlier prefix = prefix - k
            seen.merge(prefix, 1, Integer::sum);         // record after the lookup
        }
        return count;
    }

    public static void main(String[] args) {
        assert subarraySum(new int[] {1, 1, 1}, 2) == 2;
        assert subarraySum(new int[] {1, 2, 3}, 3) == 2;
        assert subarraySum(new int[] {0, 0, 0}, 0) == 6;                  // zeros, k = 0
        assert subarraySum(new int[] {1, -1, 1}, 1) == 3;                 // negatives
        assert subarraySum(new int[] {3}, 3) == 1;                        // needs the {0: 1} seed
        assert subarraySum(new int[] {1 << 30, 1 << 30, 1 << 30, 1 << 30}, 0) == 0;  // no int wrap
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Python solution**

```python
def subarray_sum(nums, k):
    seen = {0: 1}                            # prefix sum -> how often it occurred; empty prefix
    prefix = count = 0
    for x in nums:
        prefix += x
        count += seen.get(prefix - k, 0)     # earlier prefix = prefix - k
        seen[prefix] = seen.get(prefix, 0) + 1   # record after the lookup
    return count


assert subarray_sum([1, 1, 1], 2) == 2
assert subarray_sum([1, 2, 3], 3) == 2
assert subarray_sum([0, 0, 0], 0) == 6                   # zeros, k = 0
assert subarray_sum([1, -1, 1], 1) == 3                  # negatives
assert subarray_sum([3], 3) == 1                         # needs the {0: 1} seed
assert subarray_sum([2**30] * 4, 0) == 0                 # Python ints do not wrap
print("ok")
```
*tested: compiled and run*

**Edge cases**

- Zeros and `k = 0`: `[0, 0, 0]` gives 6, so the map needs counts, not just a set.
- Negative numbers: `[1, -1, 1]` with `k = 1` gives 3.
- A missing seed: without `{0: 1}`, `[3]` with `k = 3` gives 0 instead of 1.
- Overflow: use a `long` prefix. Four copies of `2^30` add up to `2^32`, which wraps to 0 in an `int`, so an `int` version wrongly counts the whole array when `k = 0`. The test checks this.
- The answer itself can reach n(n+1)/2, which passes the `int` range from n = 65,536. Use a `long` count for bigger arrays.

**Watch out.** With a `Map<Long, Integer>`, every lookup key must be a `long`. A lookup with an `int` expression boxes to `Integer`, never matches a `Long` key, and silently returns the default.

**Follow-ups to expect**

- *Longest subarray with sum `k`.* Store the first index of each prefix sum instead of a count, and take `j - firstIndex[prefix - k]`. Equal numbers of 0 and 1 (Contiguous Array, LeetCode 525) is the same idea with sum 0, after you map 0 to -1.
- *Subarray sums divisible by `k`* (LeetCode 974 and 523). Key the map by `prefix mod k`. In Java, normalise negative remainders with `Math.floorMod`.
- *All numbers are positive.* A sliding window also works, in O(1) space.

**Sample wording.** A sliding window needs the sum to move in one direction, and negative numbers break that, so I use prefix sums and a map of counts.

**See also:** [AL2.1](#al2-1) · [AL2.6](#al2-6)

**Read more:** [Prefix sum, Wikipedia](https://en.wikipedia.org/wiki/Prefix_sum) · [Introduction to Prefix Sums, USACO Guide](https://usaco.guide/silver/prefix-sums) · [LeetCode 560: Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/)

---

<a id="al2-6"></a>

#### AL2.6 · ★★★ · Maximum subarray: find the largest sum of any non-empty contiguous part of an integer array (Kadane's algorithm)

*Pattern: dynamic programming or greedy · Medium · Target 15 min · Practise: LeetCode 53*

> **SHORT ANSWER**
>
> **Track the best sum of a subarray that ends at the current element: extend the previous one, or start again here.** `cur = max(x, cur + x)`, and the answer is the largest `cur` seen. Start from the first element, not from 0.
>
> O(n) time, O(1) space.

**DETAILED ANSWER**

**Problem**

Given an integer array with at least one element, return the largest sum of any non-empty contiguous subarray. Size: 1 to 100,000 elements, values between -10,000 and 10,000.

**Examples**

- `[-2, 1, -3, 4, -1, 2, 1, -5, 4]` gives 6, from `[4, -1, 2, 1]`.
- `[5, 4, -1, 7, 8]` gives 23, the whole array.

**Approach**

Brute force: try every start and end with a running sum. That is O(n²) time and O(1) space.

Kadane's algorithm gives O(n). Let `cur_i` be the best sum of a subarray that ends exactly at index `i`. Such a subarray is either `nums[i]` alone, or `nums[i]` added to the best subarray that ends at `i - 1`. So `cur_i = max(nums[i], cur_(i-1) + nums[i])`. The answer is the largest `cur_i`, because the best subarray has to end somewhere.

As a greedy rule: when the running sum drops below zero, throw it away, because a negative start can only lower any later sum. This is dynamic programming whose state is a single number, which is why the space is O(1). The algorithm is credited to Jay Kadane of Carnegie Mellon University.

Initialise `cur` and `best` with `nums[0]`, not with 0. If every element is negative, the answer is the largest single element. Starting from 0 would silently allow the empty subarray and return 0.

**Complexity**

Time O(n), one pass. Space O(1).

**Java solution**

```java
public class Main {
    static long maxSubArray(int[] nums) {
        long cur = nums[0], best = nums[0];          // best sum ending here, best sum overall
        for (int i = 1; i < nums.length; i++) {
            cur = Math.max(nums[i], cur + nums[i]);  // extend the run, or restart at nums[i]
            best = Math.max(best, cur);
        }
        return best;
    }

    public static void main(String[] args) {
        assert maxSubArray(new int[] {-2, 1, -3, 4, -1, 2, 1, -5, 4}) == 6;
        assert maxSubArray(new int[] {5, 4, -1, 7, 8}) == 23;
        assert maxSubArray(new int[] {1}) == 1;
        assert maxSubArray(new int[] {-3, -1, -2}) == -1;                  // all negative
        assert maxSubArray(new int[] {Integer.MAX_VALUE, Integer.MAX_VALUE}) == 4294967294L;
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Python solution**

```python
def max_sub_array(nums):
    cur = best = nums[0]                     # best sum ending here, best sum overall
    for i in range(1, len(nums)):            # index loop: nums[1:] would copy the list
        cur = max(nums[i], cur + nums[i])    # extend the run, or restart at nums[i]
        best = max(best, cur)
    return best


assert max_sub_array([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
assert max_sub_array([5, 4, -1, 7, 8]) == 23
assert max_sub_array([1]) == 1
assert max_sub_array([-3, -1, -2]) == -1                 # all negative
assert max_sub_array([2**31 - 1, 2**31 - 1]) == 2**32 - 2    # no overflow
print("ok")
```
*tested: compiled and run*

**Edge cases**

- All elements negative: `[-3, -1, -2]` gives -1, not 0.
- One element: the answer is that element.
- Overflow: with the limits above, the sum fits in an `int`. In general use a `long`, as the code does. The test with two `Integer.MAX_VALUE` values would wrap in an `int`.
- If the statement allows the empty subarray, start from 0 and the answer is never negative. Always ask which version you have.

**Follow-ups to expect**

- *Return the subarray, not only the sum.* Remember the index where `cur` last restarted, and update the best start and end whenever `best` improves.
- *The array is circular* (LeetCode 918). The answer is the larger of the normal Kadane result and the total sum minus the smallest subarray sum. If every element is negative, use only the normal result.
- *Maximum product subarray* (LeetCode 152). Track both the largest and the smallest product that ends here, because a negative number swaps them.

**See also:** [AL2.5](#al2-5)

**Read more:** [Maximum subarray problem, Wikipedia](https://en.wikipedia.org/wiki/Maximum_subarray_problem) · [LeetCode 53: Maximum Subarray](https://leetcode.com/problems/maximum-subarray/)

---

<a id="al2-7"></a>

#### AL2.7 · ★★ · Move zeroes: move all zeros of an array to the end, in place, keeping the order of the other elements

*Pattern: two pointers · Easy · Target 10 min · Practise: LeetCode 283*

> **SHORT ANSWER**
>
> **Use a reader that scans every element and a writer that marks the next slot for a non-zero value.** Copy each non-zero element to the writer slot and leave a 0 where it came from.
>
> O(n) time, O(1) space, one pass.

**DETAILED ANSWER**

**Problem**

Given an integer array, move all zeros to the end so that the non-zero elements keep their relative order. Change the array itself (no second array) and return nothing. Size: 1 to 10,000 elements.

**Examples**

- `[0, 1, 0, 3, 12]` becomes `[1, 3, 12, 0, 0]`.
- `[0]` stays `[0]`.

**Approach**

The easy answers are not in place. Copy the non-zero values into a new array and pad it with zeros: O(n) time and O(n) space. Bubbling each zero to the end with one swap at a time is O(n²).

In place, use two indices. The reader `read` visits every element. The writer `write` is the slot where the next non-zero value belongs. The invariant: `nums[0..write)` holds the non-zero values seen so far, in their original order, and `nums[write..read)` is all zeros. When `nums[read]` is not zero, copy it to `nums[write]`, set `nums[read]` to 0, and advance `write`. Nothing is lost, because the slot at `write` is either a zero or `read` itself. When the loop ends, every slot from `write` on is zero.

**Complexity**

Time O(n), space O(1). Each non-zero element that moves is written once, and its old slot is cleared once.

**Java solution**

```java
import java.util.*;

public class Main {
    static void moveZeroes(int[] nums) {
        int write = 0;                       // nums[0..write) = non-zeros seen so far, in order
        for (int read = 0; read < nums.length; read++) {
            if (nums[read] != 0) {           // invariant: nums[write..read) is all zeros
                if (read != write) {
                    nums[write] = nums[read];
                    nums[read] = 0;
                }
                write++;
            }
        }
    }

    static int[] moved(int... a) {
        moveZeroes(a);
        return a;
    }

    public static void main(String[] args) {
        assert Arrays.equals(moved(0, 1, 0, 3, 12), new int[] {1, 3, 12, 0, 0});
        assert Arrays.equals(moved(0), new int[] {0});
        assert Arrays.equals(moved(0, 0, 0), new int[] {0, 0, 0});          // all zeros
        assert Arrays.equals(moved(4, -2, 7), new int[] {4, -2, 7});        // no zeros
        assert Arrays.equals(moved(0, 0, 1), new int[] {1, 0, 0});
        assert moved().length == 0;                                          // empty array
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Python solution**

```python
def move_zeroes(nums):
    write = 0                                # nums[:write] = non-zeros seen so far, in order
    for read in range(len(nums)):
        if nums[read] != 0:                  # invariant: nums[write:read] is all zeros
            if read != write:
                nums[write] = nums[read]
                nums[read] = 0
            write += 1


def moved(nums):
    move_zeroes(nums)
    return nums


assert moved([0, 1, 0, 3, 12]) == [1, 3, 12, 0, 0]
assert moved([0]) == [0]
assert moved([0, 0, 0]) == [0, 0, 0]                     # all zeros
assert moved([4, -2, 7]) == [4, -2, 7]                   # no zeros
assert moved([0, 0, 1]) == [1, 0, 0]
assert moved([]) == []                                   # empty list
print("ok")
```
*tested: compiled and run*

**Edge cases**

- All zeros, or no zeros: nothing moves.
- The guard `read != write` is required, not only an optimisation. When the two are equal, the element is already in place, and "copy then zero" would delete it.
- An empty array: the loop does nothing.
- Negative numbers are non-zero and move like any other value.

**Follow-ups to expect**

- *Remove duplicates from a sorted array in place* (LeetCode 26). Same reader and writer. Keep `nums[read]` when it differs from `nums[write - 1]`, and return `write` as the new length. Remove Element (LeetCode 27) is the same again.
- *Any yes/no rule instead of "is zero".* This is a stable partition by a predicate. If the order does not matter, swap from both ends, which writes less.
- *Move the zeros to the front.* Run the same loop from the right end.

**See also:** [AL2.8](#al2-8) · [AL2.9](#al2-9)

**Read more:** [LeetCode 283: Move Zeroes](https://leetcode.com/problems/move-zeroes/)

---

<a id="al2-8"></a>

#### AL2.8 · ★★ · Rotate array: rotate an array to the right by k positions in place

*Pattern: reversal · Medium · Target 20 min · Practise: LeetCode 189*

> **SHORT ANSWER**
>
> **Reverse the whole array, then reverse the first `k` elements, then reverse the remaining `n - k` elements.** Take `k %= n` first, so that any `k` works.
>
> O(n) time, O(1) extra space.

**DETAILED ANSWER**

**Problem**

Given an integer array `nums` of length `n` and a non-negative integer `k`, rotate the array to the right by `k` places, in place. Every element moves `k` positions to the right, and the last `k` elements wrap around to the front. `k` can be larger than `n`. Size: 1 to 100,000 elements, and `k` from 0 to 2^31 - 1.

**Examples**

- `[1, 2, 3, 4, 5, 6, 7]` with `k = 3` becomes `[5, 6, 7, 1, 2, 3, 4]`.
- `[-1, -100, 3, 99]` with `k = 2` becomes `[3, 99, -1, -100]`.

**Approach**

Extra array: write `copy[(i + k) % n] = nums[i]` and copy back. That is O(n) time but O(n) space, so it is not the in-place answer. Shifting by one position `k` times costs O(n·k), which is too slow.

In place with O(1) space: split the array into `X Y`, where `Y` is the last `k` elements. The goal is `Y X`. Reversing the whole array gives `Yr Xr`, where `r` means reversed. Reversing each part again turns `Yr` back into `Y` and `Xr` back into `X`, so the array reads `Y X`. The steps: `k = k % n`, reverse the range `[0, n-1]`, reverse `[0, k-1]`, reverse `[k, n-1]`. Each reversal is a two-pointer swap loop.

Another O(1) method is cyclic replacement: move each element straight to position `(i + k) % n` and follow the cycles. There are `gcd(n, k)` cycles. It is correct, but it is easier to get wrong under time pressure.

**Complexity**

Time O(n): the three reversals swap about n pairs in total. Space O(1).

**Java solution**

```java
import java.util.*;

public class Main {
    static void rotate(int[] nums, int k) {
        int n = nums.length;
        if (n == 0) return;                  // "k % 0" would throw ArithmeticException
        k %= n;                              // k may be larger than n
        if (k == 0) return;
        reverse(nums, 0, n - 1);             // X Y   becomes   Yr Xr
        reverse(nums, 0, k - 1);             // Yr    becomes   Y
        reverse(nums, k, n - 1);             // Xr    becomes   X
    }

    private static void reverse(int[] a, int i, int j) {
        while (i < j) {
            int t = a[i];
            a[i++] = a[j];
            a[j--] = t;
        }
    }

    static int[] rotated(int k, int... a) {
        rotate(a, k);
        return a;
    }

    public static void main(String[] args) {
        assert Arrays.equals(rotated(3, 1, 2, 3, 4, 5, 6, 7), new int[] {5, 6, 7, 1, 2, 3, 4});
        assert Arrays.equals(rotated(2, -1, -100, 3, 99), new int[] {3, 99, -1, -100});
        assert Arrays.equals(rotated(5, 1, 2), new int[] {2, 1});           // k larger than n
        assert Arrays.equals(rotated(3, 1, 2, 3), new int[] {1, 2, 3});     // k equals n
        assert Arrays.equals(rotated(100, 1), new int[] {1});               // one element
        assert rotated(3).length == 0;                                       // empty array
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Python solution**

```python
def rotate(nums, k):
    n = len(nums)
    if n == 0:
        return                               # "k % 0" would raise ZeroDivisionError
    k %= n                                   # k may be larger than n
    if k == 0:
        return
    reverse(nums, 0, n - 1)                  # X Y  becomes  Yr Xr
    reverse(nums, 0, k - 1)                  # Yr   becomes  Y
    reverse(nums, k, n - 1)                  # Xr   becomes  X


def reverse(a, i, j):
    while i < j:
        a[i], a[j] = a[j], a[i]
        i += 1
        j -= 1


def rotated(nums, k):
    rotate(nums, k)
    return nums


assert rotated([1, 2, 3, 4, 5, 6, 7], 3) == [5, 6, 7, 1, 2, 3, 4]
assert rotated([-1, -100, 3, 99], 2) == [3, 99, -1, -100]
assert rotated([1, 2], 5) == [2, 1]                      # k larger than n
assert rotated([1, 2, 3], 3) == [1, 2, 3]                # k equals n
assert rotated([1], 100) == [1]                          # one element
assert rotated([], 3) == []                              # empty list
print("ok")
```
*tested: compiled and run*

**Edge cases**

- `k >= n`: take `k %= n` first. `k == n` or `k == 0` leaves the array unchanged.
- An empty array: `k % 0` throws `ArithmeticException` in Java (`ZeroDivisionError` in Python), so guard `n == 0`.
- One element.
- Negative `k` (rotate left): Java `%` keeps the sign of the dividend, so `-1 % 5` is `-1`. Use `Math.floorMod(k, n)`. In Python, `%` with a positive divisor is already non-negative.
- Python slicing copies. `nums[:] = nums[-k:] + nums[:-k]` is short, but it builds temporary lists, so it uses O(n) extra memory, and it also needs `k %= n` first.

**Follow-ups to expect**

- *Rotate left by `k`.* Rotate right by `n - k`, or reverse `[0, k-1]`, then `[k, n-1]`, then the whole array.
- *Is string B a rotation of string A?* Check that the lengths are equal, then test whether `A + A` contains `B` (LeetCode 796).
- *Is there a library method?* `Collections.rotate(list, distance)` rotates a `List` in place and accepts any distance, including negative ones. Write it by hand unless the interviewer allows the library call.

**See also:** [AL2.7](#al2-7)

**Read more:** [Collections (Java SE 25)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Collections.html) · [Math (Java SE 25)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Math.html) · [LeetCode 189: Rotate Array](https://leetcode.com/problems/rotate-array/)

---

<a id="al2-9"></a>

#### AL2.9 · ★★ · Sort colours (Dutch national flag): sort an array that holds only 0, 1 and 2, in place and in one pass

*Pattern: three-way partition · Medium · Target 20 min · Practise: LeetCode 75*

> **SHORT ANSWER**
>
> **Keep three pointers: `lo` ends the zeros, `hi` begins the twos, and `mid` scans the unknown middle.** Swap a 0 down to `lo`, swap a 2 up to `hi`, and skip a 1. After a swap with `hi`, do not move `mid`.
>
> O(n) time in one pass, O(1) space.

**DETAILED ANSWER**

**Problem**

An array contains only the values 0, 1 and 2 (think of red, white and blue). Sort it in ascending order, in place, without calling a library sort. Aim for one pass and O(1) extra space. Size: 0 to 300 elements.

**Examples**

- `[2, 0, 2, 1, 1, 0]` becomes `[0, 0, 1, 1, 2, 2]`.
- `[2, 0, 1]` becomes `[0, 1, 2]`.

**Approach**

A library sort is O(n log n) and misses the point. A good safe answer is counting: count the 0s, 1s and 2s, then overwrite the array with that many of each. It is O(n) time and O(1) space, but it needs two passes.

The one-pass answer is the three-way partition that Edsger Dijkstra described for this problem. Keep four regions: `a[0..lo)` holds 0s, `a[lo..mid)` holds 1s, `a[mid..hi]` is unknown, and `a(hi..n)` holds 2s. Start with `lo = mid = 0` and `hi = n - 1`, so everything is unknown. While `mid <= hi`, look at `a[mid]`:

- It is 0: swap it with `a[lo]`, then increase both `lo` and `mid`. The element that arrives at `mid` came from the 1s region (or is the same cell), so it is already classified.
- It is 1: increase `mid`.
- It is 2: swap it with `a[hi]` and decrease `hi`. Do not move `mid`, because the element that arrived from `hi` has not been looked at yet.

Each step either moves `mid` up or `hi` down, so the unknown region shrinks and the loop ends after at most n steps. When it ends, no unknown element is left, so the array is sorted.

```text
lo mid hi  array before the step  action
0  0   5   2 0 2 1 1 0            2: swap with hi, hi--
0  0   4   0 0 2 1 1 2            0: swap with lo, lo++, mid++
1  1   4   0 0 2 1 1 2            0: swap with lo, lo++, mid++
2  2   4   0 0 2 1 1 2            2: swap with hi, hi--
2  2   3   0 0 1 1 2 2            1: mid++
2  3   3   0 0 1 1 2 2            1: mid++     (then mid > hi: done)
```

**Complexity**

Time O(n) in one pass, with at most n swaps. Space O(1).

**Java solution**

```java
import java.util.*;

public class Main {
    static void sortColors(int[] a) {
        int lo = 0, mid = 0, hi = a.length - 1;
        // a[0..lo) = 0s, a[lo..mid) = 1s, a[mid..hi] = unknown, a(hi..n) = 2s
        while (mid <= hi) {
            if (a[mid] == 0) swap(a, lo++, mid++);
            else if (a[mid] == 1) mid++;
            else swap(a, mid, hi--);         // the element that arrives at mid is still unknown
        }
    }

    private static void swap(int[] a, int i, int j) {
        int t = a[i];
        a[i] = a[j];
        a[j] = t;
    }

    public static void main(String[] args) {
        int[] a = {2, 0, 2, 1, 1, 0};
        sortColors(a);
        assert Arrays.equals(a, new int[] {0, 0, 1, 1, 2, 2});
        int[] b = {2, 0, 1};
        sortColors(b);
        assert Arrays.equals(b, new int[] {0, 1, 2});
        sortColors(new int[0]);              // empty array: nothing to do
        for (int n = 0; n <= 6; n++) {       // exhaustive check: every array up to length 6
            for (int code = 0; code < Math.pow(3, n); code++) {
                int[] x = new int[n];
                for (int i = 0, c = code; i < n; i++, c /= 3) x[i] = c % 3;
                int[] expected = x.clone();
                Arrays.sort(expected);
                sortColors(x);
                assert Arrays.equals(x, expected);
            }
        }
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Python solution**

```python
from itertools import product


def sort_colors(a):
    lo, mid, hi = 0, 0, len(a) - 1
    # a[:lo] = 0s, a[lo:mid] = 1s, a[mid:hi + 1] = unknown, a[hi + 1:] = 2s
    while mid <= hi:
        if a[mid] == 0:
            a[lo], a[mid] = a[mid], a[lo]
            lo += 1
            mid += 1
        elif a[mid] == 1:
            mid += 1
        else:
            a[mid], a[hi] = a[hi], a[mid]    # the element that arrives at mid is unknown
            hi -= 1


a = [2, 0, 2, 1, 1, 0]
sort_colors(a)
assert a == [0, 0, 1, 1, 2, 2]
b = [2, 0, 1]
sort_colors(b)
assert b == [0, 1, 2]
sort_colors([])                                          # empty list: nothing to do
for n in range(7):                                       # exhaustive check up to length 6
    for t in product((0, 1, 2), repeat=n):
        x = list(t)
        sort_colors(x)
        assert x == sorted(t)
print("ok")
```
*tested: compiled and run*

**Edge cases**

- An empty array, one element, or all values equal: the loop handles them with no special code.
- Already sorted and reverse sorted arrays.
- No 1s at all (only 0s and 2s).
- The loop condition must be `mid <= hi`. With `<`, the last unknown element is never examined.
- Advancing `mid` after the swap with `hi` is the classic bug. The exhaustive test in the program catches it.

**Follow-ups to expect**

- *More than three values.* Counting sort takes O(n + k) time and O(k) space for k values. In place, partition recursively around the middle value for O(n log k) time.
- *Quicksort with many equal keys.* Use the same loop around a pivot value: less than, equal to, greater than. The equal part is never sorted again.
- *Partition by any yes/no rule.* The two-way version of this loop is the partition step of quicksort.

**See also:** [AL2.7](#al2-7)

**Read more:** [Dutch national flag problem, Wikipedia](https://en.wikipedia.org/wiki/Dutch_national_flag_problem) · [LeetCode 75: Sort Colors](https://leetcode.com/problems/sort-colors/)

---

<a id="al2-10"></a>

#### AL2.10 · ★ · Spiral matrix: list the elements of an m by n matrix in clockwise spiral order, starting at the top-left corner

*Pattern: simulation · Medium · Target 25 min · Practise: LeetCode 54*

> **SHORT ANSWER**
>
> **Walk the four sides of the current outer layer, and shrink `top`, `bottom`, `left` and `right` by one after each side.** Before the two return trips (bottom row, left column), check that a row or a column is still left.
>
> O(m·n) time, O(1) extra space besides the output.

**DETAILED ANSWER**

**Problem**

Given a matrix with `m` rows and `n` columns, return all its elements in clockwise spiral order. Start at the top-left cell. Go along the first row, down the last column, back along the last row and up the first column. Then repeat for the inner layer. Size: 1 to 10 rows and 1 to 10 columns. The matrix can be wider than it is tall, or the other way round.

**Examples**

- `[[1, 2, 3], [4, 5, 6], [7, 8, 9]]` gives `[1, 2, 3, 6, 9, 8, 7, 4, 5]`.
- `[[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]` gives `[1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]`.

**Approach**

Simulation with a direction: keep the current `(row, column)`, a direction `(dr, dc)` and a `visited` grid. Step forward, and turn right when the next cell is outside the matrix or already visited. It is easy to get right and it is O(m·n) time, but it needs an O(m·n) visited grid.

With boundaries you need no extra memory. Keep `top`, `bottom`, `left` and `right`, and repeat while `top <= bottom` and `left <= right`:

1. Walk the top row from `left` to `right`, then `top++`.
2. Walk the right column from `top` to `bottom`, then `right--`.
3. If `top <= bottom`, walk the bottom row from `right` down to `left`, then `bottom--`.
4. If `left <= right`, walk the left column from `bottom` up to `top`, then `left++`.

The two checks in steps 3 and 4 matter. When the remaining part is a single row or a single column, steps 1 and 2 have already consumed it. Without the checks you would walk the same cells again and output duplicates.

**Complexity**

Each cell is output exactly once, so the time is O(m·n). Extra space is O(1), not counting the output list.

**Java solution**

```java
import java.util.*;

public class Main {
    static List<Integer> spiralOrder(int[][] m) {
        List<Integer> out = new ArrayList<>();
        if (m.length == 0 || m[0].length == 0) return out;
        int top = 0, bottom = m.length - 1, left = 0, right = m[0].length - 1;
        while (top <= bottom && left <= right) {
            for (int c = left; c <= right; c++) out.add(m[top][c]);        // top row, rightwards
            top++;
            for (int r = top; r <= bottom; r++) out.add(m[r][right]);      // right column, down
            right--;
            if (top <= bottom) {                                           // a bottom row is left
                for (int c = right; c >= left; c--) out.add(m[bottom][c]);
                bottom--;
            }
            if (left <= right) {                                           // a left column is left
                for (int r = bottom; r >= top; r--) out.add(m[r][left]);
                left++;
            }
        }
        return out;
    }

    public static void main(String[] args) {
        assert spiralOrder(new int[][] {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}})
                .equals(List.of(1, 2, 3, 6, 9, 8, 7, 4, 5));
        assert spiralOrder(new int[][] {{1, 2, 3, 4}, {5, 6, 7, 8}, {9, 10, 11, 12}})
                .equals(List.of(1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7));
        assert spiralOrder(new int[][] {{1, 2, 3}}).equals(List.of(1, 2, 3));        // one row
        assert spiralOrder(new int[][] {{1}, {2}, {3}}).equals(List.of(1, 2, 3));    // one column
        assert spiralOrder(new int[][] {{7}}).equals(List.of(7));
        assert spiralOrder(new int[0][0]).isEmpty();                                // empty matrix
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Python solution**

```python
def spiral_order(matrix):
    out = []
    if not matrix or not matrix[0]:
        return out
    top, bottom, left, right = 0, len(matrix) - 1, 0, len(matrix[0]) - 1
    while top <= bottom and left <= right:
        for c in range(left, right + 1):                     # top row, rightwards
            out.append(matrix[top][c])
        top += 1
        for r in range(top, bottom + 1):                     # right column, downwards
            out.append(matrix[r][right])
        right -= 1
        if top <= bottom:                                    # a bottom row is left
            for c in range(right, left - 1, -1):
                out.append(matrix[bottom][c])
            bottom -= 1
        if left <= right:                                    # a left column is left
            for r in range(bottom, top - 1, -1):
                out.append(matrix[r][left])
            left += 1
    return out


assert spiral_order([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [1, 2, 3, 6, 9, 8, 7, 4, 5]
assert spiral_order([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]) == [
    1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
assert spiral_order([[1, 2, 3]]) == [1, 2, 3]                # one row
assert spiral_order([[1], [2], [3]]) == [1, 2, 3]            # one column
assert spiral_order([[7]]) == [7]
assert spiral_order([]) == [] and spiral_order([[]]) == []   # empty matrix
print("ok")
```
*tested: compiled and run*

**Edge cases**

- A single row `[[1, 2, 3]]` and a single column `[[1], [2], [3]]`: the two checks stop the duplicates.
- One cell. An empty matrix (no rows, or a first row with no columns) must return an empty list, so test `m.length == 0` before you read `m[0]`.
- Non-square shapes such as 3 by 4 and 4 by 3. The innermost layer can be a single row or a single column, and the two checks handle it.
- In Python, build test matrices with `[[0] * n for _ in range(m)]`. The form `[[0] * n] * m` repeats one single row object `m` times.

**Follow-ups to expect**

- *Fill an n by n matrix with 1 to n^2 in spiral order* (Spiral Matrix II, LeetCode 59). Use the same boundaries and write a counter instead of reading.
- *Rotate an n by n matrix by 90 degrees clockwise, in place* (Rotate Image, LeetCode 48). Transpose it, then reverse each row.
- *Spiral outwards from a given start cell* (Spiral Matrix III, LeetCode 885). Walk with direction vectors and step lengths 1, 1, 2, 2, 3, 3, and so on, and record only the cells inside the grid.

**Read more:** [Matrix cheatsheet for coding interviews, Tech Interview Handbook](https://www.techinterviewhandbook.org/algorithms/matrix/) · [LeetCode 54: Spiral Matrix](https://leetcode.com/problems/spiral-matrix/)

<a id="al2-practice"></a>

### Practice

**Exercise 1: three problems from memory (60 min).** Pick three problems from this topic, for example Two Sum, Subarray Sum Equals K and Longest Consecutive Sequence. Give each one a 20 minute timer. Close this document, say the brute force and its complexity aloud, and write the solution on paper or in a plain editor without autocomplete. Then type it in, add the asserts from the problem and run it with `java -ea Main.java`. Java assertions are off unless you pass `-ea`. Done when: all three pass on the first run, or you can name each bug and its fix, and you can state the time and space complexity of each in one sentence.

**Exercise 2: random tester against a brute force (40 min).** This is how you test your own code in a timed round. The program below compares a fast solution with an O(n²) reference on 5,000 random small inputs. Run it, then replace the body of `fast` with your own Subarray Sum solution. Next write the same kind of tester for Maximum Subarray or Longest Consecutive Sequence. Finally break your solution on purpose, for example delete the `{0: 1}` seed, and check that the tester fails within a few cases. Done when: the tester passes with your solution, fails with the broken one, and you can explain in one sentence what the failing input shows.

```python
import random


def brute(nums, k):                          # O(n^2): the trusted reference
    count = 0
    for i in range(len(nums)):
        total = 0
        for j in range(i, len(nums)):
            total += nums[j]
            if total == k:
                count += 1
    return count


def fast(nums, k):                           # replace the body with your own solution
    seen, prefix, count = {0: 1}, 0, 0
    for x in nums:
        prefix += x
        count += seen.get(prefix - k, 0)
        seen[prefix] = seen.get(prefix, 0) + 1
    return count


random.seed(2026)
for _ in range(5000):
    nums = [random.randint(-3, 3) for _ in range(random.randint(0, 8))]
    k = random.randint(-4, 4)
    assert fast(nums, k) == brute(nums, k), (nums, k)
print("5000 random cases agree")
```
*tested: compiled and run*

**Exercise 3: in-place drills with invariants (30 min).** Write Move Zeroes, Rotate Array and Sort Colours as three methods. Above each loop, write its invariant as a comment, as in the examples. For Sort Colours, add an exhaustive test: every array of length 0 to 6 over the values 0, 1 and 2, compared with the result of `Arrays.sort`. Then make two deliberate mistakes, change `mid <= hi` to `mid < hi`, and advance `mid` after the swap with `hi`, and watch the test fail each time. Done when: the exhaustive test passes, both mistakes are caught, and you can explain in one sentence why `mid` stays where it is after a swap with `hi`.

<a id="al2-reading"></a>

### Further reading

- [HashMap (Java SE 25)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/HashMap.html) - the constant-time promise, the iteration-order warning and the fail-fast iterators
- [Map (Java SE 25)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Map.html) - getOrDefault, merge and computeIfAbsent, the methods used in the Java solutions
- [Time complexity of operations on built-in types (Python docs)](https://docs.python.org/3/builtins/time-complexity.html) - average and worst-case costs of list, dict and set operations in CPython
- [collections: defaultdict and Counter (Python docs)](https://docs.python.org/3/library/collections.html) - the containers that make grouping and counting short in Python
- [Array cheatsheet for coding interviews (Tech Interview Handbook)](https://www.techinterviewhandbook.org/algorithms/array/) - corner cases, techniques such as prefix sums and two pointers, and the essential array questions
- [Introduction to Prefix Sums (USACO Guide)](https://usaco.guide/silver/prefix-sums) - prefix sums explained with code and a list of practice problems

---

<a id="al3"></a>

## AL3 · Two pointers and sliding window

[↑ Contents](#contents)

**★★★ Must have.** **How deep to prepare.** Asked in most timed assessments and live coding rounds. Be able to write the expand-then-shrink template and the four must-have problems from memory, and to explain why each pointer move is safe.

<a id="al3-notes"></a>

### Notes

Two pointers and a sliding window both turn a nested loop into one pass. They rest on one idea: when a pointer moves, you can prove that everything it skips can never belong to a better answer, so the pointer never goes back. That proof is the technique. If you cannot state it in one sentence, the pointer logic is probably wrong.

#### Which technique? Signals in the statement

| Signal in the statement | Technique | Examples |
|---|---|---|
| Sorted input, a pair or triple with a target sum | Pointers at both ends, move inwards | Two Sum II, 3Sum |
| Value depends on two ends (width, distance) | Pointers at both ends, move the weaker end | Container With Most Water |
| Symmetry or mirror check | Pointers from both ends to the middle | Valid Palindrome |
| Contiguous part with a rule (unique, at most K, covers T) | Variable window: expand, then shrink | Longest substring, Minimum Window |
| Every block of a fixed length k | Fixed window, a deque for max or min | Sliding Window Maximum |
| Merge, partition or compact in place | Pointers in one direction (reader and writer), often from the back | Merge Sorted Array, Move Zeroes |

If the input is unsorted and you must return the original positions, sorting destroys them: use a hash map instead.

#### Fixed and variable windows

A fixed window always holds k items: add the new item on the right, drop the one that falls off on the left, update the answer. A variable window grows and shrinks. It is correct only when validity is monotone. For "longest" questions, every window inside a valid window must be valid too: "no repeats" and "at most K distinct" qualify. For "shortest" questions, every window that contains a valid window must be valid too: "covers all of T" qualifies. "Sum equals K" is neither.

#### The expand-then-shrink template

For "longest valid window" questions:

```java
int left = 0;
for (int right = 0; right < n; right++) {
    add(item[right]);                          // expand: take the new item in
    while (!valid()) {                         // shrink: restore the invariant
        remove(item[left]);
        left++;
    }
    best = Math.max(best, right - left + 1);   // the window is valid here
}
```

For "shortest valid window" questions, turn it round:

```java
int left = 0;
for (int right = 0; right < n; right++) {
    add(item[right]);
    while (valid()) {                          // shrink while the window is still good
        best = Math.min(best, right - left + 1);
        remove(item[left]);
        left++;
    }
}
```

The invariant in the longest form: after every iteration, `item[left..right]` is valid. In the shortest form, the window is valid inside the loop, and the loop stops as soon as it becomes invalid. To count windows instead of measuring one, add `right - left + 1` after the shrink loop of the longest form: every start between `left` and `right` gives a valid window that ends at `right`.

#### Why it is O(n) with a loop inside a loop

The inner loop never restarts. `left` only moves forward, so over the whole run `right` makes at most n moves and `left` makes at most n moves. The total is at most 2n steps, even if a single iteration shrinks the window a lot. This is amortised analysis: count the total work, not the work per iteration. The monotonic deque in Sliding Window Maximum is the same argument: every index is pushed once and popped once.

#### Pitfalls

- **Not shrinking enough.** Use `while`, not `if`, when one new item can break the window by more than one step.
- **Off by one on the length.** An inclusive window `left..right` has `right - left + 1` items. A half-open window `[left, right)` has `right - left`. Choose one convention and keep it.
- **Forgetting duplicates in 3Sum.** After sorting, skip equal values for the first item, and skip equal values on the left and right after every hit.
- **Negative numbers break sum windows.** With negatives, adding an item can lower the sum and removing one can raise it, so a pointer move has no predictable effect. Use prefix sums with a hash map, or a monotonic deque over the prefix sums.
- **Moving the wrong pointer.** Before you code, say which item is discarded at each move and why it can never be needed again.

**Example.** For `abcabcbb`, the window grows to `abc`. When `right` reaches index 3, the letter `a` repeats, so `left` moves to index 1. The window `bca` is valid again and the best length stays 3.

**Watch out.** Recording the answer before the shrink loop (longest form) counts a window that may be invalid. Update the best only when the invariant holds again.

**Cheat sheet**

- Opposite-end pointers need a rule that says which end to move; sorted order or a "weaker end" argument supplies it.
- A sliding window needs monotone validity: shrinking a valid window keeps it valid.
- Expand with `right`, shrink with `while`, and record the answer when the window is valid.
- An inclusive window `left..right` has `right - left + 1` items.
- Each pointer moves forward at most n times, so the total is O(n), not O(n²).
- 3Sum is O(n²): sort, fix the first item, run two pointers on the rest, skip duplicates.
- Container: move the shorter line; moving the taller one can lose the best pair.
- Trapping water: settle the side whose running maximum is smaller.
- Sliding Window Maximum: a deque of indices with decreasing values; each index enters and leaves once.
- Minimum Window: a `need` count per character plus a `missing` counter; valid when `missing == 0`.
- Merge in place from the back: the write position never overtakes an unread item.
- Negative numbers break window sums; use prefix sums instead.
- Use `long` for sums and areas when values can be large.

<a id="al3-questions"></a>

### Questions

- [AL3.1](#al3-1) ★★ Valid Palindrome: decide whether a string reads the same in both directions when only letters and digits coun…
- [AL3.2](#al3-2) ★★ Two Sum on a sorted array: find the two positions whose values add up to a target, using constant extra space
- [AL3.3](#al3-3) ★★★ 3Sum: list every distinct triplet of values in an array that adds up to zero
- [AL3.4](#al3-4) ★★★ Container With Most Water: choose two vertical lines that hold the most water between them
- [AL3.5](#al3-5) ★★★ Longest substring without repeating characters: find the length of the longest stretch of a string in which n…
- [AL3.6](#al3-6) ★★ Longest substring with at most K distinct characters: find the longest stretch of a string that contains no m…
- [AL3.7](#al3-7) ★★★ Minimum Window Substring: find the shortest part of one string that contains every character of another strin…
- [AL3.8](#al3-8) ★★ Sliding Window Maximum: report the maximum of every block of k consecutive numbers as the block moves along t…
- [AL3.9](#al3-9) ★★ Trapping Rain Water: given the heights of bars standing side by side, compute how much rain water they hold
- [AL3.10](#al3-10) ★ Merge Sorted Array: merge a second sorted array into the first one in place, where the first one has spare ro…

---

<a id="al3-1"></a>

#### AL3.1 · ★★ · Valid Palindrome: decide whether a string reads the same in both directions when only letters and digits count and case is ignored

*Pattern: two pointers · Easy · Target 10 min · Practise: LeetCode 125*

> **SHORT ANSWER**
>
> **Put one pointer at each end and move them towards each other, skipping anything that is not a letter or digit.** Compare the two characters ignoring case and stop at the first mismatch.
>
> O(n) time, O(1) extra space.

**DETAILED ANSWER**

**Problem**

You get a string with spaces, punctuation and mixed case. Look only at its letters and digits, and treat capital and small letters as equal. Decide whether the characters that remain read the same forwards and backwards. If nothing remains, the answer is true. Assume at most 200,000 characters of printable ASCII.

**Examples**

- `"A man, a plan, a canal: Panama"` gives `true`. The kept characters are `amanaplanacanalpanama`.
- `"race a car"` gives `false`. The kept characters are `raceacar`.
- `" "` gives `true`, because nothing is left to compare.

**Approach**

Brute force: build a cleaned, lower-case copy, reverse it and compare the two strings. That is O(n) time, but it needs O(n) extra memory and two passes. The pointer version needs no copy. Put `left` at the first index and `right` at the last. Move `left` forward past every character that is not a letter or digit, and move `right` backward the same way. Compare the two characters after lower-casing them. A mismatch means false. A match means both ends agree, so move both inwards and repeat. When the pointers meet or cross, every pair has matched and the answer is true.

It works because a palindrome is symmetric: the first kept character must equal the last kept character, and then the same rule applies to everything between them. Each pointer moves in one direction only, so the loops make at most n steps in total.

**Complexity**

Time O(n), because each index is visited by one pointer, once. Extra space O(1). The copy-and-reverse version uses O(n) space.

**Java solution**

```java
public class Main {
    static boolean isPalindrome(String s) {
        int left = 0, right = s.length() - 1;
        while (left < right) {
            while (left < right && !Character.isLetterOrDigit(s.charAt(left))) {
                left++;
            }
            while (left < right && !Character.isLetterOrDigit(s.charAt(right))) {
                right--;
            }
            char a = Character.toLowerCase(s.charAt(left));
            char b = Character.toLowerCase(s.charAt(right));
            if (a != b) {
                return false;
            }
            left++;
            right--;
        }
        return true;
    }

    public static void main(String[] args) {
        assert isPalindrome("A man, a plan, a canal: Panama");
        assert isPalindrome("No 'x' in Nixon");
        assert !isPalindrome("race a car");
        assert isPalindrome(" ");              // nothing is left to compare
        assert isPalindrome("");
        assert !isPalindrome("0P");            // '0' and 'p' differ
        assert isPalindrome(".,");             // only punctuation
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Python solution**

```python
def is_palindrome(s):
    left, right = 0, len(s) - 1
    while left < right:
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1
    return True


assert is_palindrome("A man, a plan, a canal: Panama")
assert is_palindrome("No 'x' in Nixon")
assert not is_palindrome("race a car")
assert is_palindrome(" ") and is_palindrome("")
assert not is_palindrome("0P")
assert is_palindrome(".,")
print("ok")
```
*tested: compiled and run*

A shorter Python form builds `t = [c.lower() for c in s if c.isalnum()]` and returns `t == t[::-1]`. It is correct, but it uses O(n) space.

**Edge cases**

- An empty string, a single character, or only punctuation: nothing to compare, so the answer is true.
- Letters mixed with digits: `"0P"` is false. Do not test case-insensitivity with "the codes differ by 32", because `'0'` is 48 and `'P'` is 80, so that trick wrongly matches them. Lower-case both characters instead.
- Keep the `left < right` guard in both inner loops. Without it, a string of only punctuation moves the pointers past each other.
- Non-ASCII input: `Character.isLetterOrDigit(char)` cannot handle supplementary characters (those outside the 16-bit range). Use the `int` code-point overload with `codePointAt` if the input may contain them.

**Follow-ups to expect**

- Valid Palindrome II (LeetCode 680): you may delete one character. Walk inwards with the same two pointers. At the first mismatch, test both options, skip the left character or skip the right one, and run the plain palindrome check on what is left. Still O(n).
- Palindrome Linked List (LeetCode 234): find the middle, reverse the second half in place, and compare the halves. O(n) time and O(1) space.
- Longest Palindromic Substring (LeetCode 5): expand around each of the 2n - 1 centres, O(n²) time.

**See also:** [AL3.2](#al3-2)

**Read more:** [Valid Palindrome on LeetCode](https://leetcode.com/problems/valid-palindrome/) · [Character (Java 25 Javadoc)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Character.html) · [str.isalnum (Python docs)](https://docs.python.org/3/builtins/stdtypes.html#str.isalnum)

---

<a id="al3-2"></a>

#### AL3.2 · ★★ · Two Sum on a sorted array: find the two positions whose values add up to a target, using constant extra space

*Pattern: two pointers · Medium · Target 15 min · Practise: LeetCode 167*

> **SHORT ANSWER**
>
> **Put one pointer at each end of the sorted array and compare the sum with the target.** Sum too small: move the left pointer right. Sum too big: move the right pointer left. Each move discards one value that cannot be in the answer.
>
> O(n) time, O(1) space.

**DETAILED ANSWER**

**Problem**

You get an array of integers sorted in non-decreasing order and a target value. Find two different positions whose values add up to the target, and return them counted from 1, smaller position first. Assume exactly one such pair exists. You may use only constant extra space. Assume up to 30,000 values.

**Examples**

- `[2, 7, 11, 15]` with target 9 gives `[1, 2]`.
- `[1, 2, 4, 6, 10]` with target 8 gives `[2, 4]`, the values 2 and 6.
- `[-1, 0]` with target -1 gives `[1, 2]`.

**Approach**

Brute force: test every pair, O(n²) time. A hash map solves the unsorted version of the problem in O(n) time, but it uses O(n) space and ignores the order, and this task rules it out. Binary-searching the partner of each value gives O(n log n). The sorted order allows O(n) with two pointers.

Start with `left = 0` and `right = n - 1`, and look at `sum = a[left] + a[right]`. If it equals the target, you are done. If it is too small, `a[left]` cannot belong to the answer: its best possible partner is the largest value still in play, `a[right]`, and even that is too small. So discard it with `left++`. If the sum is too big, the same argument discards `a[right]`, so do `right--`. Every step removes one value that cannot be in the answer, so the loop ends after at most n - 1 steps.

The invariant: if a valid pair exists, both of its positions lie between `left` and `right` inclusive.

**Complexity**

O(n) time and O(1) extra space.

**Java solution**

```java
import java.util.Arrays;

public class Main {
    /** Returns the 1-based positions of the pair, or an empty array if there is none. */
    static int[] twoSum(int[] a, int target) {
        int left = 0, right = a.length - 1;
        while (left < right) {
            long sum = (long) a[left] + a[right];
            if (sum == target) {
                return new int[] {left + 1, right + 1};
            }
            if (sum < target) {
                left++;
            } else {
                right--;
            }
        }
        return new int[0];
    }

    public static void main(String[] args) {
        assert Arrays.equals(twoSum(new int[] {2, 7, 11, 15}, 9), new int[] {1, 2});
        assert Arrays.equals(twoSum(new int[] {1, 2, 4, 6, 10}, 8), new int[] {2, 4});
        assert Arrays.equals(twoSum(new int[] {-1, 0}, -1), new int[] {1, 2});
        assert Arrays.equals(twoSum(new int[] {3, 3}, 6), new int[] {1, 2});    // duplicates
        assert twoSum(new int[] {1, 2, 3}, 100).length == 0;                    // no pair
        int big = Integer.MAX_VALUE;
        assert twoSum(new int[] {1, big - 1, big}, -3).length == 0;   // an int sum would wrap
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Python solution**

```python
def two_sum(a, target):
    left, right = 0, len(a) - 1
    while left < right:
        total = a[left] + a[right]
        if total == target:
            return [left + 1, right + 1]
        if total < target:
            left += 1
        else:
            right -= 1
    return []


assert two_sum([2, 7, 11, 15], 9) == [1, 2]
assert two_sum([1, 2, 4, 6, 10], 8) == [2, 4]
assert two_sum([-1, 0], -1) == [1, 2]
assert two_sum([3, 3], 6) == [1, 2]
assert two_sum([1, 2, 3], 100) == []
print("ok")
```
*tested: compiled and run*

**Edge cases**

- Duplicates such as `[3, 3]` with target 6 work, because the two pointers are different positions.
- Negative numbers are fine: only the order matters, not the sign.
- Overflow: `a[left] + a[right]` can overflow `int` when the values are near the limits. Add as `long` in Java. The last test above gives a false match if you add as `int`.
- No valid pair: the problem promises one, but real code should return an empty result instead of looping or failing.

**Follow-ups to expect**

- Why not a hash map? It is the right tool for unsorted input (Two Sum, LeetCode 1). Here the sorted order buys O(1) space.
- Return all distinct pairs? After a hit, move both pointers and skip equal values. This is the inner loop of 3Sum.
- Count the pairs with a sum below a target? If `a[left] + a[right] < target`, then `left` pairs with every position from `left + 1` to `right`, so add `right - left` and move `left` up. Otherwise move `right` down.

**See also:** [AL3.3](#al3-3) · [AL3.1](#al3-1)

**Read more:** [Two Sum II on LeetCode](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) · [Two Pointers (USACO Guide)](https://usaco.guide/silver/two-pointers)

---

<a id="al3-3"></a>

#### AL3.3 · ★★★ · 3Sum: list every distinct triplet of values in an array that adds up to zero

*Pattern: sort plus two pointers, skipping duplicates · Medium · Target 30 min · Practise: LeetCode 15 · [4W-D3]*

> **SHORT ANSWER**
>
> **Sort the array, fix the first number, then run two pointers from both ends of the rest to find pairs that cancel it.** Skip equal values for the first number and after each hit, so no triplet repeats.
>
> O(n²) time, O(1) extra space apart from the sort and the output.

**DETAILED ANSWER**

**Problem**

Given an array of integers that may contain duplicates, return every distinct triplet of values `[a, b, c]` taken from three different positions such that `a + b + c == 0`. A triplet counts once, whatever the order of its numbers and whatever the order of the triplets in the result. Assume up to 3,000 numbers with absolute value at most 100,000.

**Examples**

- `[-1, 0, 1, 2, -1, -4]` gives `[[-1, -1, 2], [-1, 0, 1]]`.
- `[-2, 0, 1, 1, 2]` gives `[[-2, 0, 2], [-2, 1, 1]]`.
- `[0, 1, 1]` gives `[]`, and `[0, 0, 0]` gives `[[0, 0, 0]]`.

**Approach**

Brute force: three nested loops cost O(n³), and you still need a set of sorted triplets to remove repeats. A hash set for the third value brings the time to O(n²), but duplicate handling becomes awkward. The clean answer is to sort and reuse Two Sum II.

Sort the array. For each index `i`, treat `a[i]` as the smallest number of the triplet and look for two numbers to its right that add up to `-a[i]`. That is the sorted two-sum search with `left = i + 1` and `right = n - 1`. Sum too small: `left++`. Sum too big: `right--`. Sum zero: record the triplet and move both pointers.

Sorting also makes duplicates easy to skip, because equal values sit side by side. First, skip `i` when `a[i] == a[i - 1]`, because that first value was already tried. Second, after a hit, move `left` past every value equal to the one just used, and do the same for `right`. Never skip the first copy of a value: a triplet such as `[-1, -1, 2]` needs the same value twice. Finally, once `a[i] > 0` every sum is positive, so stop.

Sorting loses the original positions. That is fine here, because the answer is values, not indices.

**Complexity**

Sorting is O(n log n), and the scan is n rounds of pointer movement that cost O(n) each, so the total is O(n²). Extra space is O(1) apart from the sort's own memory and the output list. Python's `sorted` copies the list, so it uses O(n).

**Java solution**

```java
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class Main {
    static List<List<Integer>> threeSum(int[] nums) {
        int[] a = nums.clone();                       // do not reorder the caller's array
        Arrays.sort(a);
        List<List<Integer>> result = new ArrayList<>();
        for (int i = 0; i < a.length - 2 && a[i] <= 0; i++) {
            if (i > 0 && a[i] == a[i - 1]) {
                continue;                             // this first value was already tried
            }
            int left = i + 1, right = a.length - 1;
            while (left < right) {
                long sum = (long) a[i] + a[left] + a[right];
                if (sum < 0) {
                    left++;
                } else if (sum > 0) {
                    right--;
                } else {
                    result.add(List.of(a[i], a[left], a[right]));
                    left++;
                    right--;
                    while (left < right && a[left] == a[left - 1]) {
                        left++;                       // skip a repeated second value
                    }
                    while (left < right && a[right] == a[right + 1]) {
                        right--;                      // skip a repeated third value
                    }
                }
            }
        }
        return result;
    }

    public static void main(String[] args) {
        assert threeSum(new int[] {-1, 0, 1, 2, -1, -4})
                .equals(List.of(List.of(-1, -1, 2), List.of(-1, 0, 1)));
        assert threeSum(new int[] {-2, 0, 1, 1, 2})
                .equals(List.of(List.of(-2, 0, 2), List.of(-2, 1, 1)));
        assert threeSum(new int[] {0, 1, 1}).isEmpty();
        assert threeSum(new int[] {0, 0, 0, 0, 0}).equals(List.of(List.of(0, 0, 0)));
        assert threeSum(new int[] {}).isEmpty();
        // an int sum would wrap to 0 here and report a false triplet
        assert threeSum(new int[] {Integer.MIN_VALUE, Integer.MIN_VALUE, 0}).isEmpty();
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Python solution**

```python
def three_sum(nums):
    a = sorted(nums)
    result = []
    for i in range(len(a) - 2):
        if a[i] > 0:
            break
        if i > 0 and a[i] == a[i - 1]:
            continue
        left, right = i + 1, len(a) - 1
        while left < right:
            total = a[i] + a[left] + a[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                result.append([a[i], a[left], a[right]])
                left += 1
                right -= 1
                while left < right and a[left] == a[left - 1]:
                    left += 1
                while left < right and a[right] == a[right + 1]:
                    right -= 1
    return result


assert three_sum([-1, 0, 1, 2, -1, -4]) == [[-1, -1, 2], [-1, 0, 1]]
assert three_sum([-2, 0, 1, 1, 2]) == [[-2, 0, 2], [-2, 1, 1]]
assert three_sum([0, 1, 1]) == []
assert three_sum([0, 0, 0, 0, 0]) == [[0, 0, 0]]
assert three_sum([]) == []
print("ok")
```
*tested: compiled and run*

**Edge cases**

- Fewer than three numbers: the loop never runs and the result is empty.
- All zeros: exactly one triplet `[0, 0, 0]`, however many zeros there are.
- All positive or all negative numbers: no triplet.
- Large values: add as `long`. The input `[MIN_VALUE, MIN_VALUE, 0]` wraps to zero in `int` arithmetic and would be reported falsely.
- Do not change the caller's array: sort a copy.

**Example.** With `[-2, 0, 1, 1, 2]` sorted, `i = 0` (value -2) records `[-2, 0, 2]`, then the pointers reach the two 1s and record `[-2, 1, 1]`. The scan for `i = 1` (value 0) finds only positive sums, and `i = 2` has a positive first value, so the loop stops.

**Watch out.** Compare `a[i]` with `a[i - 1]`, not with `a[i + 1]`: skipping the first copy of a value loses triplets that use it twice. Removing repeats with a `HashSet` of lists at the end also works, but it costs memory and ignores the sorted order.

**Sample wording.** I sort first, so I can use two pointers and skip duplicates cheaply. The sort is O(n log n) and the scan is O(n²), so the total is O(n²).

**Follow-ups to expect**

- Can you beat O(n²)? In an interview, answer that O(n²) is the expected optimum. The "3SUM conjecture" says that no algorithm runs in O(n^(2-e)) time for any e > 0. An October 2026 preprint (arXiv 2610.06783) claims to refute it for integers of polynomial size, at about O(n^1.9992). It is theoretical, not something to code.
- 3Sum Closest (LeetCode 16)? Same scan, but keep the sum nearest to the target. Duplicate skipping is optional, because only the sum matters.
- 4Sum (LeetCode 18) and k-Sum? Add one outer loop per extra number and finish with two pointers: O(n³) for four numbers, O(n^(k-1)) in general.

**See also:** [AL3.2](#al3-2) · [AL3.4](#al3-4)

**Read more:** [3Sum on LeetCode](https://leetcode.com/problems/3sum/) · [Arrays (Java 25 Javadoc, sort methods)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Arrays.html) · [3SUM (Wikipedia)](https://en.wikipedia.org/wiki/3SUM) · [Truly Subquadratic 3SUM (arXiv abstract)](https://arxiv.org/abs/2610.06783)

---

<a id="al3-4"></a>

#### AL3.4 · ★★★ · Container With Most Water: choose two vertical lines that hold the most water between them

*Pattern: two pointers · Medium · Target 15 min · Practise: LeetCode 11*

> **SHORT ANSWER**
>
> **Start with the widest container and always move the pointer at the shorter line inwards.** The shorter line caps the height, so keeping it while the width shrinks can never give a bigger area.
>
> O(n) time, O(1) space.

**DETAILED ANSWER**

**Problem**

You get `h[0..n-1]`, the heights of vertical lines standing at positions 0 to n - 1 on a number line. Choose any two lines. With the floor they form a container that is filled up to the height of the shorter line, and its width is the distance between the two positions. Return the largest amount of water that any pair can hold. The container cannot be tilted. Assume 2 to 100,000 lines with heights from 0 to 10,000.

**Examples**

- `[1, 8, 6, 2, 5, 4, 8, 3, 7]` gives 49: the lines at positions 1 and 8 have height 7 and width 7.
- `[4, 3, 2, 1, 4]` gives 16: the two outer lines, height 4 and width 4.
- `[1, 1]` gives 1.

**Approach**

Brute force: compute the area of every pair, O(n²). The two-pointer idea starts with the widest container, `left = 0` and `right = n - 1`, and gives up one line per step.

Look at the current pair and suppose `h[left]` is the shorter line. Any other container that keeps `left` but pairs it with a closer line is narrower, and its height is still capped by `h[left]`, so its area cannot beat the current one. That means `left` can never be part of a better container, and it is safe to move `left` inwards. If `h[right]` is the shorter line, move `right` instead. If the two are equal, either move is fine.

Moving the taller line is wrong, not just useless. Pairs such as `(i, right)` with `left < i < right` are narrower, but they may be taller, and one of them could be the best pair. Discarding `right` throws them away. Moving the shorter line discards only pairs that cannot win.

The invariant: the best pair has already been recorded, or both of its lines lie between `left` and `right`.

**Complexity**

O(n) time, because every step moves one pointer. O(1) space.

**Java solution**

```java
public class Main {
    static long maxArea(int[] h) {
        int left = 0, right = h.length - 1;
        long best = 0;
        while (left < right) {
            long area = (long) Math.min(h[left], h[right]) * (right - left);
            best = Math.max(best, area);
            if (h[left] < h[right]) {
                left++;        // the shorter line cannot do better with a narrower container
            } else {
                right--;
            }
        }
        return best;
    }

    public static void main(String[] args) {
        assert maxArea(new int[] {1, 8, 6, 2, 5, 4, 8, 3, 7}) == 49;
        assert maxArea(new int[] {4, 3, 2, 1, 4}) == 16;
        assert maxArea(new int[] {1, 1}) == 1;
        assert maxArea(new int[] {1, 2, 3, 4, 5}) == 6;
        assert maxArea(new int[] {0, 0, 0}) == 0;
        assert maxArea(new int[] {7}) == 0;                      // fewer than two lines
        int big = Integer.MAX_VALUE;
        assert maxArea(new int[] {big, 1, big}) == 2L * big;     // does not fit in an int
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Python solution**

```python
def max_area(h):
    left, right = 0, len(h) - 1
    best = 0
    while left < right:
        best = max(best, min(h[left], h[right]) * (right - left))
        if h[left] < h[right]:
            left += 1
        else:
            right -= 1
    return best


assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
assert max_area([4, 3, 2, 1, 4]) == 16
assert max_area([1, 1]) == 1
assert max_area([1, 2, 3, 4, 5]) == 6
assert max_area([0, 0]) == 0
assert max_area([7]) == 0
print("ok")
```
*tested: compiled and run*

**Edge cases**

- Exactly two lines: one pair, the loop runs once.
- All heights zero, or a single line: the answer is 0.
- Strictly increasing or decreasing heights: `[1, 2, 3, 4, 5]` gives 6, from the lines of height 2 and 5 (distance 3) or the lines of height 3 and 5 (distance 2). The pointers find it because they always drop the shorter side.
- Large values: the area can exceed the `int` range, so multiply as `long`.

**Follow-ups to expect**

- Can the greedy miss the best pair? No. Every pair that a move discards has an area no bigger than the pair you have just recorded. Give the discard argument from the approach in two sentences.
- Return the two positions as well? Store `left` and `right` whenever you improve `best`.
- How is this different from Trapping Rain Water? Here one container is chosen and the lines in between are ignored. In Trapping Rain Water the bars in between are walls, and water collects above every bar.

**See also:** [AL3.9](#al3-9) · [AL3.2](#al3-2)

**Read more:** [Container With Most Water on LeetCode](https://leetcode.com/problems/container-with-most-water/) · [Two Pointers (USACO Guide)](https://usaco.guide/silver/two-pointers)

---

<a id="al3-5"></a>

#### AL3.5 · ★★★ · Longest substring without repeating characters: find the length of the longest stretch of a string in which no character appears twice

*Pattern: sliding window · Medium · Target 25 min · Practise: LeetCode 3 · [4W-D3]*

> **SHORT ANSWER**
>
> **Slide a window and remember where each character last appeared.** When the new character is already inside the window, move the left edge just past its previous position.
>
> O(n) time, O(k) space for k distinct characters, which is O(1) for a fixed alphabet.

**DETAILED ANSWER**

**Problem**

Given a string, find the length of the longest substring, a contiguous part, in which every character is different. Return only the length. Assume up to 100,000 characters: letters, digits, symbols and spaces.

**Examples**

- `"abcabcbb"` gives 3, from `"abc"`.
- `"bbbbb"` gives 1.
- `"pwwkew"` gives 3, from `"wke"`. The text `"pwke"` is a subsequence, not a substring, so it does not count.
- `"tmmzuxt"` gives 5, from `"mzuxt"`. The empty string gives 0.

**Approach**

Brute force: for every start index, extend to the right until a character repeats, O(n²) time. The sliding window keeps `s[left..right]` free of repeats, and that is the invariant. Move `right` one step at a time. If `s[right]` is already inside the window, move `left` forward until the old copy is gone, then add `s[right]`. With a set and a `while` loop this is O(n), because `left` and `right` only move forward.

A shorter version stores the last index of every character. If `c` was last seen at index `p`, the new left edge is `p + 1`, but only if `p` lies inside the current window. Writing `left = Math.max(left, p + 1)` covers both cases in one line. After each step the window length is `right - left + 1`. The code below stores `p + 1` directly, so a value of 0 means "never seen" and no fill is needed.

**Complexity**

Time O(n). Space O(min(n, alphabet size)). The Java code uses an array of 65,536 ints, one slot for every possible `char`. If you know the input is ASCII, `int[128]` is enough. For code points beyond 16 bits, use a `HashMap<Integer, Integer>` keyed by code point.

**Java solution**

```java
public class Main {
    static int lengthOfLongestSubstring(String s) {
        int[] next = new int[Character.MAX_VALUE + 1];   // next[c] = index after c's last position
        int best = 0, left = 0;
        for (int right = 0; right < s.length(); right++) {
            char c = s.charAt(right);
            left = Math.max(left, next[c]);              // never move the left edge backwards
            best = Math.max(best, right - left + 1);
            next[c] = right + 1;
        }
        return best;
    }

    public static void main(String[] args) {
        assert lengthOfLongestSubstring("abcabcbb") == 3;
        assert lengthOfLongestSubstring("bbbbb") == 1;
        assert lengthOfLongestSubstring("pwwkew") == 3;
        assert lengthOfLongestSubstring("tmmzuxt") == 5;
        assert lengthOfLongestSubstring("") == 0;
        assert lengthOfLongestSubstring(" ") == 1;
        assert lengthOfLongestSubstring("abba") == 2;     // an old 'a' must not pull left back
        assert lengthOfLongestSubstring("dvdf") == 3;     // "vdf": do not clear the whole window
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Python solution**

```python
def length_of_longest_substring(s):
    last = {}                          # character -> index of its latest occurrence
    best = left = 0
    for right, c in enumerate(s):
        if c in last and last[c] >= left:
            left = last[c] + 1         # the old copy is inside the window: jump past it
        last[c] = right
        best = max(best, right - left + 1)
    return best


assert length_of_longest_substring("abcabcbb") == 3
assert length_of_longest_substring("bbbbb") == 1
assert length_of_longest_substring("pwwkew") == 3
assert length_of_longest_substring("tmmzuxt") == 5
assert length_of_longest_substring("") == 0
assert length_of_longest_substring("abba") == 2
print("ok")
```
*tested: compiled and run*

**Edge cases**

- An empty string gives 0. A string of one repeated character gives 1. A string of all different characters gives its length.
- `"abba"` gives 2. At the second `a`, its last position (index 0) is before the window start (index 2). Without the `max`, `left` would jump back to 1 and the window would wrongly contain the repeated `b`.
- Spaces and symbols are ordinary characters.
- Characters outside the 16-bit range, such as many emoji, take two `char` values in Java. Ask the interviewer whether that matters.

**Watch out.** The classic bug is `left = last[c] + 1` without the `max` or the `last[c] >= left` test. It passes the easy examples and fails on `abba` and `tmmzuxt`.

**Follow-ups to expect**

- Return the substring, not just its length? Remember `bestLeft` whenever `best` improves, then cut the string once at the end.
- Allow at most K distinct characters, or each character at most twice? Keep counts instead of last positions: see the next question.
- What if the input is a stream? Keep only the window, in a queue plus a set. Memory is bounded by the alphabet size, because the window never holds a repeat.

**See also:** [AL3.6](#al3-6) · [AL3.7](#al3-7)

**Read more:** [Longest Substring Without Repeating Characters on LeetCode](https://leetcode.com/problems/longest-substring-without-repeating-characters/) · [Sliding Window (USACO Guide)](https://usaco.guide/gold/sliding-window)

---

<a id="al3-6"></a>

#### AL3.6 · ★★ · Longest substring with at most K distinct characters: find the longest stretch of a string that contains no more than K different characters

*Pattern: sliding window · Medium · Target 25 min · Practise: LeetCode 340*

> **SHORT ANSWER**
>
> **Keep a window and a count per character. When the window has more than K distinct characters, shrink it from the left until it has K again.** The size of the count map is the number of distinct characters.
>
> O(n) time, O(K) space.

**DETAILED ANSWER**

**Problem**

Given a string `s` and an integer `k` that is at least 0, return the length of the longest substring that uses at most `k` different characters. Assume up to 100,000 characters. On LeetCode this problem needs a Premium subscription. Fruit Into Baskets (LeetCode 904) is the free version for an integer array with k = 2.

**Examples**

- `"eceba"` with k = 2 gives 3, from `"ece"`.
- `"aa"` with k = 1 gives 2.
- `"aabacbebebe"` with k = 3 gives 7, from `"cbebebe"`.
- `"abc"` with k = 0 gives 0.

**Approach**

Brute force: for every start index, extend to the right while the number of distinct characters stays at most `k`, O(n²). The sliding window does it in one pass. Keep a map from character to count for the window `s[left..right]`. Expand: add `s[right]`. Shrink: while the map holds more than `k` keys, remove `s[left]`, which means decrease its count and delete the key when the count reaches 0, then move `left` forward. After the shrink loop the window is valid, so update the best length.

The method is sound because validity is monotone. If a window has at most `k` distinct characters, every window inside it has too. So the shrink loop always ends. It also never skips a longer valid window: a start that was invalid for an earlier `right` stays invalid for every later `right`. Each index enters the window once and leaves once, so the time is O(n). The map never holds more than `k + 1` keys, so the extra space is O(k).

**Complexity**

O(n) time, and O(k) space for the map. With a small fixed alphabet you can use an `int[]` of counts plus a `distinct` counter.

**Java solution**

```java
import java.util.HashMap;
import java.util.Map;

public class Main {
    static int longestAtMostKDistinct(String s, int k) {
        if (k <= 0) {
            return 0;
        }
        Map<Character, Integer> count = new HashMap<>();
        int best = 0, left = 0;
        for (int right = 0; right < s.length(); right++) {
            count.merge(s.charAt(right), 1, Integer::sum);       // expand
            while (count.size() > k) {                           // shrink until valid
                char out = s.charAt(left++);
                if (count.merge(out, -1, Integer::sum) == 0) {
                    count.remove(out);                           // a zero count is not distinct
                }
            }
            best = Math.max(best, right - left + 1);
        }
        return best;
    }

    public static void main(String[] args) {
        assert longestAtMostKDistinct("eceba", 2) == 3;
        assert longestAtMostKDistinct("aa", 1) == 2;
        assert longestAtMostKDistinct("aabacbebebe", 3) == 7;
        assert longestAtMostKDistinct("abc", 0) == 0;             // k = 0: nothing fits
        assert longestAtMostKDistinct("", 3) == 0;
        assert longestAtMostKDistinct("abc", 10) == 3;           // k larger than the alphabet
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Python solution**

```python
from collections import defaultdict


def longest_at_most_k_distinct(s, k):
    if k <= 0:
        return 0
    count = defaultdict(int)
    best = left = 0
    for right, c in enumerate(s):
        count[c] += 1
        while len(count) > k:
            out = s[left]
            count[out] -= 1
            if count[out] == 0:
                del count[out]
            left += 1
        best = max(best, right - left + 1)
    return best


assert longest_at_most_k_distinct("eceba", 2) == 3
assert longest_at_most_k_distinct("aa", 1) == 2
assert longest_at_most_k_distinct("aabacbebebe", 3) == 7
assert longest_at_most_k_distinct("abc", 0) == 0
assert longest_at_most_k_distinct("", 3) == 0
assert longest_at_most_k_distinct("abc", 10) == 3
print("ok")
```
*tested: compiled and run*

**Edge cases**

- `k = 0` gives 0. The early return also covers a negative `k`: without it, the shrink loop would run past the window and throw an exception.
- `k` at least the number of distinct characters: the answer is the whole string.
- An empty string, or one repeated character: handled without special code.

**Watch out.** When a count drops to 0, delete the key. If you only decrement, `size()` stays too large and the window shrinks more than it should.

**Follow-ups to expect**

- Exactly K distinct? To count the substrings with exactly K distinct characters, compute `atMost(K) - atMost(K - 1)`, where `atMost` adds `right - left + 1` per step. This is Subarrays with K Different Integers (LeetCode 992).
- Other variable windows? Max Consecutive Ones III (LeetCode 1004) is a window with at most K zeros. Longest Repeating Character Replacement (LeetCode 424) is a window where the length minus the most frequent count is at most K.
- A shorter loop? Because only the longest length matters, you may use `if` instead of `while` and return `n - left`: the window never gets smaller than the best size so far. This trick works for "longest" questions only.

**See also:** [AL3.5](#al3-5) · [AL3.7](#al3-7)

**Read more:** [Fruit Into Baskets on LeetCode](https://leetcode.com/problems/fruit-into-baskets/) · [Map (Java 25 Javadoc, merge)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Map.html)

---

<a id="al3-7"></a>

#### AL3.7 · ★★★ · Minimum Window Substring: find the shortest part of one string that contains every character of another string, counting repeats

*Pattern: sliding window with counts · Hard · Target 40 min · Practise: LeetCode 76*

> **SHORT ANSWER**
>
> **Expand the right edge until the window covers all of `t`, then shrink from the left as far as possible, recording the smallest window each time.** Track coverage with a per-character `need` count and one `missing` counter.
>
> O(m + n) time, O(alphabet) space.

**DETAILED ANSWER**

**Problem**

Given strings `s` and `t`, return the shortest substring of `s` that contains every character of `t`, counting repeats: if `t` has two `a` characters, the window needs at least two. If no such substring exists, return the empty string. Upper and lower case letters are different characters. Assume both strings have up to 100,000 characters. If several windows tie, the code below returns the leftmost.

**Examples**

- `s = "ADOBECODEBANC"` and `t = "ABC"` give `"BANC"`.
- `s = "xyyzyzyx"` and `t = "xyz"` give `"zyx"`.
- `s = "a"` and `t = "aa"` give `""`, because `s` has only one `a`.

**Approach**

Brute force: test every substring of `s` against the counts of `t`. That is O(m²) windows, and each check costs more, so it is far too slow for m = 100,000.

The sliding window does it in one pass. First count the characters of `t` in `need[c]`, and set `missing = |t|`. Walk `right` over `s`. If `need[s[right]] > 0`, that character was still missing, so `missing--`. Then always decrement `need[s[right]]`, so extra copies and unrelated characters go negative; a negative value means surplus. When `missing == 0` the window covers `t`. Record it if it is the shortest so far, then drop `s[left]`: increment its `need`, and if the value becomes positive you have lost a needed character, so `missing++`. Then do `left++`. Repeat while `missing == 0`.

The invariant: `need[c]` equals the copies of `c` in `t` minus the copies in the window, and `missing` is the sum of the positive entries. So the window covers `t` exactly when `missing == 0`. The loop never misses the best window: `left` moves past a start only after the valid window that begins there has been recorded, and the best window is valid when `right` reaches its end.

**Complexity**

Time O(m + n) for `|s| = m` and `|t| = n`: `right` makes m moves, `left` at most m moves, and building `need` costs n. Space O(alphabet). The Java code uses 65,536 counters so any `char` works. For ASCII use `int[128]`, and for code points beyond 16 bits use a `HashMap`.

**Java solution**

```java
public class Main {
    static String minWindow(String s, String t) {
        if (t.isEmpty() || s.length() < t.length()) {
            return "";
        }
        int[] need = new int[Character.MAX_VALUE + 1];    // > 0 missing, < 0 surplus
        for (int i = 0; i < t.length(); i++) {
            need[t.charAt(i)]++;
        }
        int missing = t.length();                         // characters of t not yet covered
        int bestStart = 0, bestLen = Integer.MAX_VALUE, left = 0;
        for (int right = 0; right < s.length(); right++) {
            if (need[s.charAt(right)]-- > 0) {
                missing--;
            }
            while (missing == 0) {                        // the window covers t: shrink it
                if (right - left + 1 < bestLen) {
                    bestLen = right - left + 1;
                    bestStart = left;
                }
                if (++need[s.charAt(left++)] > 0) {
                    missing++;                            // we dropped a needed character
                }
            }
        }
        return bestLen == Integer.MAX_VALUE ? "" : s.substring(bestStart, bestStart + bestLen);
    }

    public static void main(String[] args) {
        assert minWindow("ADOBECODEBANC", "ABC").equals("BANC");
        assert minWindow("xyyzyzyx", "xyz").equals("zyx");
        assert minWindow("a", "a").equals("a");
        assert minWindow("a", "aa").isEmpty();            // only one 'a' is available
        assert minWindow("bba", "ab").equals("ba");
        assert minWindow("aa", "aa").equals("aa");
        assert minWindow("abc", "").isEmpty();            // convention: an empty t has no window
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Python solution**

```python
from collections import Counter


def min_window(s, t):
    if not t or len(s) < len(t):
        return ""
    need = Counter(t)                  # > 0 missing, < 0 surplus
    missing = len(t)
    best_start, best_len, left = 0, float("inf"), 0
    for right, c in enumerate(s):
        if need[c] > 0:
            missing -= 1
        need[c] -= 1
        while missing == 0:            # the window covers t: shrink it
            if right - left + 1 < best_len:
                best_len, best_start = right - left + 1, left
            need[s[left]] += 1
            if need[s[left]] > 0:
                missing += 1           # we dropped a needed character
            left += 1
    if best_len == float("inf"):
        return ""
    return s[best_start:best_start + best_len]


assert min_window("ADOBECODEBANC", "ABC") == "BANC"
assert min_window("xyyzyzyx", "xyz") == "zyx"
assert min_window("a", "a") == "a"
assert min_window("a", "aa") == ""
assert min_window("bba", "ab") == "ba"
assert min_window("abc", "") == ""
print("ok")
```
*tested: compiled and run*

**Edge cases**

- `t` longer than `s`: no window exists, return the empty string.
- Repeated characters in `t`: the counts handle them. `"aa"` needs two `a` characters in the window.
- `s` equal to `t`, or the best window at the very end of `s`: the `while` loop still records it, because it runs inside the `for` loop.
- Characters of `s` that are not in `t` only drive their `need` below zero. They never change `missing`.
- An empty `t`: undefined in the problem; state your convention (here the empty string).

**Example.** For `ADOBECODEBANC` and `ABC`, the first valid window is `ADOBEC` (length 6). Dropping `A` makes it invalid. At `right = 10` the window is valid again and shrinks to `CODEBA` (length 6) before `C` is dropped. At `right = 12` it shrinks to `BANC` (length 4), the best.

**Watch out.** Check `need[c] > 0` before you decrement it, and use `while`, not `if`, for the shrink step. With `if`, you shrink only once per new character and miss shorter windows.

**Sample wording.** I keep a need count per character and a counter of what is still missing. When the counter is zero the window is valid, so I shrink it from the left until it is not, and record the shortest.

**Follow-ups to expect**

- Faster when `s` is huge and `t` is short? Build a list of the positions in `s` whose character is in `t`, and slide over that list. It is still O(m + n), but the main loop touches fewer positions.
- Permutation in String (LeetCode 567) and Find All Anagrams in a String (LeetCode 438)? The window has a fixed length of `|t|`. Keep the same counts and report a match when every count is zero.
- Characters must also appear in order (Minimum Window Subsequence, LeetCode 727)? That needs a different technique, a forward and backward scan or dynamic programming.

**See also:** [AL3.5](#al3-5) · [AL3.6](#al3-6)

**Read more:** [Minimum Window Substring on LeetCode](https://leetcode.com/problems/minimum-window-substring/) · [collections: Counter (Python docs)](https://docs.python.org/3/library/collections.html#collections.Counter)

---

<a id="al3-8"></a>

#### AL3.8 · ★★ · Sliding Window Maximum: report the maximum of every block of k consecutive numbers as the block moves along the array

*Pattern: monotonic deque · Hard · Target 35 min · Practise: LeetCode 239*

> **SHORT ANSWER**
>
> **Keep a deque of indices whose values decrease from front to back; the front is always the window maximum.** For each new element, pop smaller values from the back, push the new index, and pop the front if it has left the window.
>
> O(n) time, O(k) space.

**DETAILED ANSWER**

**Problem**

Given an integer array `nums` and a window size `k` with 1 \<= k \<= n, a window of `k` consecutive elements slides from the left end of the array to the right end, one position at a time. Return the maximum of every window position, as an array of `n - k + 1` numbers. Assume up to 100,000 elements with values between -10,000 and 10,000.

**Examples**

- `[1, 3, -1, -3, 5, 3, 6, 7]` with k = 3 gives `[3, 3, 5, 5, 6, 7]`.
- `[4, 2, 12, 11, -5]` with k = 2 gives `[4, 12, 12, 11]`.
- `[9, 11]` with k = 2 gives `[11]`.

**Approach**

Brute force: scan the k elements of every window, O(n\*k). A max-heap of value and index pairs works in O(n log n): push every element, and before you read the top, pop entries whose index is outside the window. The best solution is a monotonic deque and runs in O(n).

The key idea: an older element that is smaller than or equal to a newer one can never be a maximum again, because the newer element is at least as big and stays in the window longer. So when index `i` arrives, pop indices from the back of the deque while their values are `<= nums[i]`, then push `i`. The deque now holds indices in increasing order and values in strictly decreasing order, so the front holds the maximum. Only the front can expire: if its index is `<= i - k`, pop it. One index leaves the window per step, so `if` is enough. Once `i >= k - 1`, record `nums[front]`.

It is O(n) although the `while` loop looks nested, because every index is pushed once and popped at most once. The invariant: the deque holds exactly those window elements that have no later element in the window that is at least as large.

**Complexity**

O(n) time, amortised. O(k) extra space for the deque, plus the output array.

**Java solution**

```java
import java.util.ArrayDeque;
import java.util.Arrays;
import java.util.Deque;

public class Main {
    static int[] maxSlidingWindow(int[] nums, int k) {
        int n = nums.length;
        if (k <= 0 || k > n) {
            return new int[0];
        }
        int[] result = new int[n - k + 1];
        Deque<Integer> window = new ArrayDeque<>();    // indices; values strictly decrease
        for (int i = 0; i < n; i++) {
            while (!window.isEmpty() && nums[window.peekLast()] <= nums[i]) {
                window.pollLast();                     // an older, smaller value can never win
            }
            window.addLast(i);
            if (window.peekFirst() <= i - k) {
                window.pollFirst();                    // the front index left the window
            }
            if (i >= k - 1) {
                result[i - k + 1] = nums[window.peekFirst()];
            }
        }
        return result;
    }

    public static void main(String[] args) {
        assert Arrays.equals(maxSlidingWindow(new int[] {1, 3, -1, -3, 5, 3, 6, 7}, 3),
                new int[] {3, 3, 5, 5, 6, 7});
        assert Arrays.equals(maxSlidingWindow(new int[] {4, 2, 12, 11, -5}, 2),
                new int[] {4, 12, 12, 11});
        assert Arrays.equals(maxSlidingWindow(new int[] {9, 11}, 2), new int[] {11});
        assert Arrays.equals(maxSlidingWindow(new int[] {1, -1}, 1), new int[] {1, -1});
        assert Arrays.equals(maxSlidingWindow(new int[] {4, 4, 4}, 2), new int[] {4, 4});
        assert Arrays.equals(maxSlidingWindow(new int[] {5, 4, 3, 2, 1}, 3),
                new int[] {5, 4, 3});
        assert maxSlidingWindow(new int[] {}, 1).length == 0;
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Python solution**

```python
from collections import deque


def max_sliding_window(nums, k):
    if k <= 0 or k > len(nums):
        return []
    window = deque()                   # indices; values strictly decrease
    result = []
    for i, x in enumerate(nums):
        while window and nums[window[-1]] <= x:
            window.pop()               # an older, smaller value can never win
        window.append(i)
        if window[0] <= i - k:
            window.popleft()           # the front index left the window
        if i >= k - 1:
            result.append(nums[window[0]])
    return result


assert max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
assert max_sliding_window([4, 2, 12, 11, -5], 2) == [4, 12, 12, 11]
assert max_sliding_window([9, 11], 2) == [11]
assert max_sliding_window([1, -1], 1) == [1, -1]
assert max_sliding_window([4, 4, 4], 2) == [4, 4]
assert max_sliding_window([], 1) == []
print("ok")
```
*tested: compiled and run*

**Edge cases**

- `k = 1` returns the array itself. `k = n` returns one number, the maximum.
- Equal values: popping on `<=` keeps the newest copy, which stays in the window longest.
- A strictly decreasing array fills the deque with k indices. A strictly increasing array keeps one index.
- Invalid `k` (zero, negative, or larger than n): define the behaviour. The code returns an empty array.

**Example.** For `[4, 3, 2, 1, 5]` with k = 3 the deque changes as shown below. At `i = 3` the front index 0 leaves the window. At `i = 4` the value 5 removes every older index.

```text
i  value  deque after the step (indices)   output
0  4      [0]
1  3      [0, 1]
2  2      [0, 1, 2]                        4
3  1      [1, 2, 3]  (index 0 expired)     3
4  5      [4]                              5
```

**Watch out.** Store indices, not values, so you can tell when the front has expired. Pop the front with an index test, not by comparing values. In Python do not use `list.pop(0)` as a queue: it is O(n). The `deque` gives O(1) pops at both ends.

**Sample wording.** Each index goes into the deque once and comes out once, so the loops are O(n) in total even though one sits inside the other.

**Follow-ups to expect**

- Sliding window minimum? Flip the comparison. The same code gives minima.
- Why not a heap or a `TreeMap`? A heap with lazy deletion costs O(n log n), and a `TreeMap` of counts costs O(n log k). The deque is O(n) because it drops useless elements for good.
- Java performance? `ArrayDeque<Integer>` boxes the indices. A hand-written `int[]` of size n with a head and a tail index avoids that. For a related negative-numbers problem, Shortest Subarray with Sum at Least K (LeetCode 862) uses a monotonic deque over prefix sums.

**Read more:** [Sliding Window Maximum on LeetCode](https://leetcode.com/problems/sliding-window-maximum/) · [ArrayDeque (Java 25 Javadoc)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ArrayDeque.html) · [Minimum stack and minimum queue (cp-algorithms)](https://cp-algorithms.com/data_structures/stack_queue_modification.html) · [collections: deque (Python docs)](https://docs.python.org/3/library/collections.html#collections.deque)

---

<a id="al3-9"></a>

#### AL3.9 · ★★ · Trapping Rain Water: given the heights of bars standing side by side, compute how much rain water they hold

*Pattern: two pointers · Hard · Target 35 min · Practise: LeetCode 42*

> **SHORT ANSWER**
>
> **The water above a bar is the lower of the tallest bar on its left and on its right, minus the bar's own height.** Two pointers with a running maximum on each side compute this in one pass: always settle the side whose maximum is smaller.
>
> O(n) time, O(1) space.

**DETAILED ANSWER**

**Problem**

An array gives the heights of bars that are one unit wide and stand side by side. After heavy rain, water collects in the gaps between the bars. Water that reaches either end of the row runs off. Compute the total number of units of water that stays. Assume up to 20,000 bars with heights up to 100,000.

**Examples**

- `[0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]` gives 6.
- `[4, 2, 0, 3, 2, 5]` gives 9.
- `[3, 0, 2, 0, 4]` gives 7, and `[2, 0, 2]` gives 2.

**Approach**

Brute force: for every bar, scan left and right for the tallest bars, O(n²). Better: precompute `leftMax[i]` and `rightMax[i]`, the tallest bar up to and from `i`. The water above bar `i` is `min(leftMax[i], rightMax[i]) - h[i]`. This is O(n) time and O(n) space. A monotonic stack also runs in O(n) time and O(n) space, and it adds the water layer by layer.

The two-pointer version drops the arrays. Keep `left` and `right` at the two ends and the running maxima `leftMax` and `rightMax` of the bars passed so far on each side. If `leftMax < rightMax`, the water level above the next left bar is decided by the left side alone: some bar on the right, the one that gave `rightMax`, is already higher than anything on the left so far. So move `left` inwards, update `leftMax`, and add `leftMax - h[left]`. Otherwise do the mirror image on the right. Each bar is settled exactly once.

The invariant: every bar outside the range between `left` and `right` is already in the total, with its final water level. You may also see a version that compares `h[left]` with `h[right]`. It is correct too, but its proof is harder to say aloud.

**Complexity**

Time O(n), because every step moves a pointer. Space O(1).

**Java solution**

```java
public class Main {
    static long trap(int[] h) {
        if (h.length < 3) {
            return 0;
        }
        int left = 0, right = h.length - 1;
        int leftMax = h[left], rightMax = h[right];
        long water = 0;
        while (left < right) {
            if (leftMax < rightMax) {          // the left wall is lower: settle the left side
                left++;
                leftMax = Math.max(leftMax, h[left]);
                water += leftMax - h[left];
            } else {                           // the right wall is lower or equal
                right--;
                rightMax = Math.max(rightMax, h[right]);
                water += rightMax - h[right];
            }
        }
        return water;
    }

    public static void main(String[] args) {
        assert trap(new int[] {0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1}) == 6;
        assert trap(new int[] {4, 2, 0, 3, 2, 5}) == 9;
        assert trap(new int[] {3, 0, 2, 0, 4}) == 7;
        assert trap(new int[] {2, 0, 2}) == 2;
        assert trap(new int[] {}) == 0;
        assert trap(new int[] {1, 2, 3, 4}) == 0;                 // a staircase holds nothing
        int big = Integer.MAX_VALUE;
        assert trap(new int[] {big, 0, big, 0, big}) == 2L * big; // needs a long total
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Python solution**

```python
def trap(h):
    if len(h) < 3:
        return 0
    left, right = 0, len(h) - 1
    left_max, right_max = h[left], h[right]
    water = 0
    while left < right:
        if left_max < right_max:       # the left wall is lower: settle the left side
            left += 1
            left_max = max(left_max, h[left])
            water += left_max - h[left]
        else:                          # the right wall is lower or equal
            right -= 1
            right_max = max(right_max, h[right])
            water += right_max - h[right]
    return water


assert trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6
assert trap([4, 2, 0, 3, 2, 5]) == 9
assert trap([3, 0, 2, 0, 4]) == 7
assert trap([2, 0, 2]) == 2
assert trap([]) == 0
assert trap([1, 2, 3, 4]) == 0
print("ok")
```
*tested: compiled and run*

**Edge cases**

- Fewer than three bars cannot hold water: the answer is 0.
- Heights that only rise or only fall, or a flat row: the answer is 0.
- A bar at either end never holds water, whatever its height, because water runs off the end.
- When `leftMax == rightMax`, the `else` branch runs. Either side would be correct, because both walls are equally high.
- Totals can exceed the `int` range: sum as `long`.

**Watch out.** The proof needs the running maxima to include the bar you have just moved onto. Move the pointer first, then update the maximum, then add the water. If you add before you update the maximum you can get a negative amount.

**Follow-ups to expect**

- How is this different from Container With Most Water? There you choose one pair of lines and ignore the lines between them. Here every bar is a wall, and water collects above all of them.
- The 2D version, Trapping Rain Water II (LeetCode 407)? Start from the border cells with a min-heap and flood inwards: the lowest wall decides the level. It is O(mn log(mn)).
- Which version would you ship? The prefix and suffix arrays are easier to read and test. Use the two-pointer version when the task asks for O(1) space.

**See also:** [AL3.4](#al3-4)

**Read more:** [Trapping Rain Water on LeetCode](https://leetcode.com/problems/trapping-rain-water/) · [Two Pointers (USACO Guide)](https://usaco.guide/silver/two-pointers)

---

<a id="al3-10"></a>

#### AL3.10 · ★ · Merge Sorted Array: merge a second sorted array into the first one in place, where the first one has spare room at the end

*Pattern: two pointers · Easy · Target 10 min · Practise: LeetCode 88*

> **SHORT ANSWER**
>
> **Merge from the back: fill the free slots at the end of the first array with the larger of the two last elements.** The write position never overtakes an unread element, so no extra array is needed.
>
> O(m + n) time, O(1) space.

**DETAILED ANSWER**

**Problem**

Array `a` has length `m + n`. Its first `m` slots hold sorted numbers and its last `n` slots are free, filled with placeholder zeros. Array `b` holds `n` sorted numbers. Merge `b` into `a` so that `a` holds all `m + n` numbers in sorted order. Do it in place; the method returns nothing. The numbers may be negative and may repeat.

**Examples**

- `a = [1, 2, 3, 0, 0, 0]`, `m = 3`, `b = [2, 5, 6]` gives `a = [1, 2, 2, 3, 5, 6]`.
- `a = [4, 5, 6, 0, 0, 0]`, `m = 3`, `b = [1, 2, 3]` gives `a = [1, 2, 3, 4, 5, 6]`.
- `a = [0]`, `m = 0`, `b = [1]` gives `a = [1]`.

**Approach**

Brute force 1: copy `b` into the free slots and sort `a`, O((m + n) log(m + n)). Brute force 2: merge from the front into a new array, O(m + n) time but O(m + n) space. Merging from the front in place does not work, because writing at the front overwrites elements of `a` that you have not read yet.

Merging from the back works. Use three indices: `i = m - 1` is the last real element of `a`, `j = n - 1` is the last element of `b`, and `k = m + n - 1` is the next slot to write. Put the larger of `a[i]` and `b[j]` into `a[k]`, then move that pointer and `k` down by one. The free slots are at the back, so `k` stays ahead of `i`: as long as `b` has items left, `k = i + j + 1 > i`, so a write never destroys a value that is still waiting. Stop when `b` is used up. Whatever remains of `a` is already in the right place. If `a` runs out first, the same loop copies the rest of `b`.

On a tie, take `b[j]` first. Because the writing goes from the back, this puts the equal element from `a` before the one from `b`, so the merge is stable.

**Complexity**

O(m + n) time, because each element is written once. O(1) extra space.

**Java solution**

```java
import java.util.Arrays;

public class Main {
    static void merge(int[] a, int m, int[] b, int n) {
        int i = m - 1, j = n - 1, k = m + n - 1;   // last real item of a, last of b, next slot
        while (j >= 0) {                           // when b is used up, a's rest is in place
            if (i >= 0 && a[i] > b[j]) {
                a[k--] = a[i--];
            } else {
                a[k--] = b[j--];
            }
        }
    }

    static int[] merged(int[] a, int m, int[] b) {
        merge(a, m, b, b.length);
        return a;
    }

    public static void main(String[] args) {
        assert Arrays.equals(merged(new int[] {1, 2, 3, 0, 0, 0}, 3, new int[] {2, 5, 6}),
                new int[] {1, 2, 2, 3, 5, 6});
        assert Arrays.equals(merged(new int[] {4, 5, 6, 0, 0, 0}, 3, new int[] {1, 2, 3}),
                new int[] {1, 2, 3, 4, 5, 6});        // every item of b is smaller
        // b is empty
        assert Arrays.equals(merged(new int[] {1}, 1, new int[] {}), new int[] {1});
        // a has no real items
        assert Arrays.equals(merged(new int[] {0}, 0, new int[] {1}), new int[] {1});
        assert Arrays.equals(merged(new int[] {-3, -1, 0, 0}, 2, new int[] {-2, -2}),
                new int[] {-3, -2, -2, -1});
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

**Python solution**

```python
def merge(a, m, b, n):
    i, j, k = m - 1, n - 1, m + n - 1  # last real item of a, last of b, next slot
    while j >= 0:                      # when b is used up, a's rest is in place
        if i >= 0 and a[i] > b[j]:
            a[k] = a[i]
            i -= 1
        else:
            a[k] = b[j]
            j -= 1
        k -= 1


def merged(a, m, b):
    merge(a, m, b, len(b))
    return a


assert merged([1, 2, 3, 0, 0, 0], 3, [2, 5, 6]) == [1, 2, 2, 3, 5, 6]
assert merged([4, 5, 6, 0, 0, 0], 3, [1, 2, 3]) == [1, 2, 3, 4, 5, 6]
assert merged([1], 1, []) == [1]
assert merged([0], 0, [1]) == [1]
assert merged([-3, -1, 0, 0], 2, [-2, -2]) == [-3, -2, -2, -1]
print("ok")
```
*tested: compiled and run*

**Edge cases**

- `n = 0`: the loop never runs and `a` is unchanged.
- `m = 0`: the loop copies all of `b` into `a`.
- Every item of `b` is smaller than every item of `a`: all of `a` moves right, then `b` fills the front.
- Every item of `b` is larger: `b` is copied to the tail and nothing in `a` moves.
- Duplicates and negative numbers need no special code.

**Watch out.** Loop on `j >= 0`, not on `i >= 0 && j >= 0`. If you stop when `i` runs out, you forget to copy the rest of `b`. If you stop when `b` runs out, there is nothing more to do, because `a`'s remainder is already in place.

**Follow-ups to expect**

- Merge k sorted arrays or lists? Keep a min-heap of the k current heads: O(N log k) for N elements in total (Merge k Sorted Lists, LeetCode 23).
- Merge two sorted linked lists (LeetCode 21)? The same idea works from the front, because relinking nodes needs no shifting.
- Where else does this appear? It is the merge step of merge sort, and external sorting merges sorted runs from disk in the same way.

**See also:** [AL3.2](#al3-2)

**Read more:** [Merge Sorted Array on LeetCode](https://leetcode.com/problems/merge-sorted-array/) · [Arrays (Java 25 Javadoc)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Arrays.html)

<a id="al3-practice"></a>

### Practice

**Exercise 1: the template from memory (30 min).** Close this document and write the expand-then-shrink loop on paper, with its invariant in one sentence. Then solve Longest Substring Without Repeating Characters, Longest Substring with At Most K Distinct Characters and Minimum Window Substring with that one template in Java, and run each on the examples from the questions. Done when: all three pass and you can explain in 30 seconds why the inner loop does not make the solution O(n²). Be able to say: "`left` and `right` each move forward at most n times, so the total work is at most 2n."

**Exercise 2: opposite-end pointers on paper (60 min).** Re-solve 3Sum, Container With Most Water and Trapping Rain Water from memory, 20 minutes each, with no editor. For each one, write a sentence of the form "at each move I discard X because Y". Then type the solutions in and run the examples. Done when: all three give the right answers and each one has its sentence. Be able to say: "I always move the end that cannot be part of a better answer."

**Exercise 3: stress test against a brute force (40 min, Python).** Write a slow but obviously correct version of Sliding Window Maximum (`max(nums[i:i + k])` for every start) and of Longest Substring Without Repeating Characters (try every substring). Compare each with your fast version on 10,000 random small inputs, using `random.seed(1)`. For the string problem use lengths 0 to 12 over the three letters `a`, `b` and `c`. For the window maximum use 1 to 12 numbers between -5 and 5 and a window size between 1 and the length. Then break the fast version on purpose, for example by removing the `last[c] >= left` test, and confirm that the test finds a failing input in under a second. Done when: the correct versions agree on every input and the broken one yields a small counter-example such as `abba`. Be able to say: "I test window code against a brute force, because off-by-one errors hide behind the examples."

<a id="al3-reading"></a>

### Further reading

- [ArrayDeque (Java 25 Javadoc)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ArrayDeque.html) - the deque for Sliding Window Maximum: no null elements, most operations in amortised constant time
- [Map (Java 25 Javadoc)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Map.html) - what `merge` does when a key is absent, present, or ends up with a null result
- [collections: deque and Counter (Python docs)](https://docs.python.org/3/library/collections.html) - O(1) appends and pops at both ends, and the counting helper
- [Two Pointers (USACO Guide)](https://usaco.guide/silver/two-pointers) - free pattern guide: pointers at both ends and the sliding window, with worked solutions
- [Sliding Window (USACO Guide)](https://usaco.guide/gold/sliding-window) - fixed and variable windows, and the monotonic deque for the window maximum
- [Minimum stack and minimum queue (cp-algorithms)](https://cp-algorithms.com/data_structures/stack_queue_modification.html) - the deque idea behind sliding-window minimum, with explanations

---

<a id="al15"></a>

## AL15 · Round playbook and toolkit

[↑ Contents](#contents)

**★★★ Must have.** **How deep to prepare.** Read this before the first timed problem and again before every simulation. A fixed routine, a toolkit you can type without thinking and a checklist of classic bugs are what turn known patterns into passed rounds.

<a id="al15-notes"></a>

### Notes

Most failed coding rounds are not failed algorithms. They are lost minutes: starting to code before the problem is clear, being silent for ten minutes, a bug in an edge case that was never tested, or a solution that is right but explained badly. A routine removes these.

#### The routine (45-minute live round)

| Minutes | Step | What you do |
|---|---|---|
| 0 to 5 | Clarify | Restate the problem. Ask about input size, duplicates, negatives, empty input, sorted or not, what to return when there is no answer. |
| 5 to 8 | Examples | Write one normal example and one edge case, with the expected output. |
| 8 to 12 | Brute force | Say the simple solution and its complexity. Name the bottleneck. |
| 12 to 17 | Improve | Pick the data structure or pattern that removes the bottleneck. State the new complexity. Get a nod before you code. |
| 17 to 35 | Code | Write clean code with meaningful names. Talk while you type. Keep helper functions small. |
| 35 to 42 | Test | Dry-run your own example by hand, then the edge cases. Fix bugs calmly. |
| 42 to 45 | Wrap up | State time and space complexity, and one possible follow-up. |

#### Online assessment (90 minutes, three problems)

Read all three first. Solve the easiest one first, then the next. Allow about 25 minutes for each and keep 15 for the hardest one and for rechecking. Partial credit counts: a correct brute force that passes some hidden tests beats an empty answer. Test edge cases locally; hidden tests are mostly edge cases and large inputs.

#### What interviewers score

Typically: problem solving (do you reach a correct approach), coding (clean, correct, idiomatic), verification (you test your own code), and communication (you think aloud and take hints well). A candidate who solves the problem silently can score lower than one who reaches the same code with a clear dialogue.

#### Java toolkit (all verified)

```java
import java.util.*;
import java.util.stream.*;

public class Main {
    public static void main(String[] args) {
        // sort with a comparator; never compare by subtraction
        int[][] intervals = {{5, 6}, {1, 3}, {2, 4}};
        Arrays.sort(intervals, (a, b) -> Integer.compare(a[0], b[0]));
        assert intervals[0][0] == 1;

        // heaps: min-heap by default, max-heap with a reversed comparator, or order by a field
        PriorityQueue<int[]> byEnd = new PriorityQueue<>((a, b) -> Integer.compare(a[1], b[1]));
        for (int[] iv : intervals) byEnd.offer(iv);
        assert byEnd.poll()[1] == 3;

        // ArrayDeque as stack and as queue
        Deque<Integer> stack = new ArrayDeque<>();
        stack.push(1); stack.push(2);
        assert stack.pop() == 2;
        Deque<Integer> queue = new ArrayDeque<>();
        queue.offer(1); queue.offer(2);
        assert queue.poll() == 1;

        // counting and grouping
        Map<Character, Integer> freq = new HashMap<>();
        for (char c : "banana".toCharArray()) freq.merge(c, 1, Integer::sum);
        assert freq.get('a') == 3;
        Map<Integer, List<String>> byLength = new HashMap<>();
        for (String w : List.of("a", "bb", "cc")) byLength.computeIfAbsent(w.length(), k -> new ArrayList<>()).add(w);
        assert byLength.get(2).equals(List.of("bb", "cc"));
        assert freq.getOrDefault('z', 0) == 0;

        // strings and characters
        assert new StringBuilder("abc").reverse().toString().equals("cba");
        assert (char) ('a' + 2) == 'c' && 'c' - 'a' == 2;
        assert Character.isLetterOrDigit('x') && Character.getNumericValue('7') == 7;

        // numbers
        assert Math.floorMod(-1, 5) == 4 && -1 % 5 == -1;
        long big = (long) Integer.MAX_VALUE + 1;
        assert big == 2147483648L;
        int[] filled = new int[3];
        Arrays.fill(filled, -1);
        assert Arrays.stream(filled).sum() == -3;

        // lists, arrays and a quick stream
        List<Integer> list = new ArrayList<>(List.of(3, 1, 2));
        Collections.sort(list);
        int[] asArray = list.stream().mapToInt(Integer::intValue).toArray();
        assert Arrays.equals(asArray, new int[] {1, 2, 3});
        assert IntStream.rangeClosed(1, 5).sum() == 15;
        System.out.println("ok");
    }
}
```
*tested: compiled and run*

#### Python toolkit (all verified)

```python
from collections import Counter, defaultdict, deque
from functools import lru_cache
import bisect, heapq, itertools, sys

assert Counter("banana")["a"] == 3 and Counter("aab").most_common(1) == [("a", 2)]

groups = defaultdict(list)
for w in ["a", "bb", "cc"]:
    groups[len(w)].append(w)
assert groups[2] == ["bb", "cc"]

q = deque([1, 2])
q.append(3)
assert q.popleft() == 1                       # O(1); list.pop(0) is O(n)

heap = []
for x in [5, 1, 4]:
    heapq.heappush(heap, x)
assert heapq.heappop(heap) == 1               # min-heap; push -x for a max-heap
assert heapq.nlargest(2, [5, 1, 4]) == [5, 4]
pairs = []
heapq.heappush(pairs, (2, "b"))
heapq.heappush(pairs, (1, "a"))
assert heapq.heappop(pairs) == (1, "a")       # tuples order by the first item

assert bisect.bisect_left([1, 3, 5], 3) == 1 and bisect.bisect_right([1, 3, 3, 5], 3) == 3

assert sorted(["bb", "a", "ccc"], key=len, reverse=True) == ["ccc", "bb", "a"]
assert [x * x for x in range(4) if x % 2 == 0] == [0, 4]
assert list(itertools.permutations([1, 2]))[0] == (1, 2) and len(list(itertools.combinations("abc", 2))) == 3
assert "abcdef"[::-1] == "fedcba" and [1, 2, 3, 4][1:3] == [2, 3]
assert divmod(7, 2) == (3, 1) and -7 // 2 == -4 and -7 % 5 == 3       # floor division and non-negative modulo

@lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)
assert fib(50) == 12586269025
assert sys.getrecursionlimit() >= 1000        # deep recursion: raise it with sys.setrecursionlimit
print("ok")
```
*tested: compiled and run*

#### Common-bug checklist

| Bug | Example | Fix |
|---|---|---|
| Overflow in the midpoint | `(lo + hi) / 2` with large ints | `lo + (hi - lo) / 2` or `>>> 1` |
| Off-by-one | `i <= n` on a zero-based array | write the loop bounds as half-open `[0, n)` |
| Aliasing | `list.add(path)` then changing `path` | add a copy: `new ArrayList<>(path)` |
| Comparator by subtraction | `a - b` | `Integer.compare(a, b)` |
| Boxed equality | `Integer a == Integer b` above 127 | `equals`, or unbox |
| Mutating while iterating | removing in a for-each | iterator, `removeIf`, or iterate a copy |
| Recursion depth | 100,000-deep recursion | iterate with an explicit stack |
| Integer division | `1 / 2 == 0` | cast to `double` or multiply first |
| Empty input | `nums[0]` on `[]` | check the length first |
| Wrong default in a map | `get` returns `null` | `getOrDefault`, `merge` |

**Watch out.** In a live round, a silent two minutes feels like ten to the interviewer. Say what you are thinking, even if it is "I am checking the empty case".

**Cheat sheet**

- Routine: clarify, examples, brute force, bottleneck, improve, code, test, complexity.
- Always say the brute force and its complexity first; it shows you understand the problem.
- Ask about input size: it tells you which complexity is needed.
- Get agreement on the approach before you write code.
- Test with your own example by hand before you say "done".
- Edge cases: empty, one element, duplicates, negatives, maximum size, no answer.
- Use meaningful names and small helper functions; the code is read aloud.
- A hint is not a failure: restate it, then use it.
- Midpoint: `lo + (hi - lo) / 2`. Compare ints with `Integer.compare`.
- Java stack and queue: `ArrayDeque`. Python queue: `collections.deque`.
- Copy before you store a mutable list in a result.
- Online assessment: read all problems, easiest first, keep time for rechecking, partial credit counts.
- State time and space complexity at the end, unprompted.

<a id="al15-questions"></a>

### Questions

- [AL15.1](#al15-1) ★★★ How do you approach a problem you have never seen?
- [AL15.2](#al15-2) ★★★ What do you do when you are stuck?
- [AL15.3](#al15-3) ★★★ How do you test your solution before saying you are done?
- [AL15.4](#al15-4) ★★ Should you code in Java or Python in the round?
- [AL15.5](#al15-5) ★★ How do you handle a hint from the interviewer?
- [AL15.6](#al15-6) ★★★ How do you spend the time in a 45-minute live round and in a 90-minute online assessment?
- [AL15.7](#al15-7) ★★ How do you communicate while coding?
- [AL15.8](#al15-8) ★★ What are the typical mistakes that fail strong candidates?

---

<a id="al15-1"></a>

#### AL15.1 · ★★★ · How do you approach a problem you have never seen?

> **SHORT ANSWER**
>
> **Follow a fixed routine: clarify, write examples, say the brute force, find its bottleneck, choose a data structure or pattern that removes it, code, test by hand, state the complexity.** The routine keeps you calm and shows your thinking, which is what the interviewer scores.
>
> **Say the brute force first, even if it is slow.** It proves you understand the problem and gives you a baseline to improve on.

**DETAILED ANSWER**

Detail. Clarifying questions are part of the exercise: input size, value ranges, duplicates, sorted or not, what to return if there is no answer. Examples catch misunderstandings before you write code. The bottleneck is usually a repeated search (use a hash map or sorting), repeated work on overlapping ranges (prefix sums, sliding window) or repeated sub-problems (dynamic programming). Match the signals in the statement to a pattern: "sorted" suggests binary search or two pointers, "top k" a heap, "all combinations" backtracking, "shortest path" BFS or Dijkstra, "dependencies" a topological sort.

**Follow-ups to expect**

- What if you do not see the pattern? Solve a tiny example by hand and watch what you do; that is often the algorithm.
- What if the brute force is already the best? Say so, and explain why with a lower bound or the input size.

**Sample wording.** "Let me restate the problem and check the constraints. My first idea is the brute force, which is O(n squared). The repeated work is the search for the partner value, so I would use a hash map."

**See also:** [AL15.2](#al15-2) · [AL15.3](#al15-3)

**Read more:** [Coding interview preparation (Tech Interview Handbook)](https://www.techinterviewhandbook.org/coding-interview/)

---

<a id="al15-2"></a>

#### AL15.2 · ★★★ · What do you do when you are stuck?

> **SHORT ANSWER**
>
> **Stay in dialogue; do not go silent.** Say where you are stuck, return to a small example and work it by hand, try a simpler version of the problem (a smaller input, a sorted input, one dimension), and look at your brute force for repeated work.
>
> **Ask for a hint at a sensible moment, about three to five minutes after you stop making progress.** Take the hint, restate it in your own words, and continue.

**DETAILED ANSWER**

Useful moves: write the brute force and optimise it step by step; draw the data structure; ask "what information would make this easy?" and keep it in a map or an array; check if sorting the input helps; think of the problem as a graph. Interviewers are often scoring how you take a hint, so a hint taken well is a good signal, not a failure. Do not spend more than a few minutes on a dead end without saying so.

**Follow-ups to expect**

- What if you blank completely? Say "let me write the brute force so we have a working baseline", and code it. A correct slow solution beats no solution.
- How do you recover from a wrong approach? Say it early: "this will not meet the constraints because ...", and switch.

**Watch out.** Silence for several minutes is the thing interviewers remember. Narrate even small steps.

**See also:** [AL15.1](#al15-1) · [AL15.7](#al15-7)

**Read more:** [Coding interview preparation (Tech Interview Handbook)](https://www.techinterviewhandbook.org/coding-interview/)

---

<a id="al15-3"></a>

#### AL15.3 · ★★★ · How do you test your solution before saying you are done?

> **SHORT ANSWER**
>
> **Dry-run your code by hand on your own example, line by line, then on the edge cases.** Check empty input, one element, duplicates, negatives, the maximum size and "no answer". Write down variable values as you go.
>
> **Then state the time and space complexity.** Finding your own bug is a strong signal; being told about it is a weak one.

**DETAILED ANSWER**

How to do it quickly. (1) Pick a small input (four or five elements) that exercises the main branch. (2) Walk through the loop with the actual values, not with what you meant to write. (3) Check boundaries: first and last iteration, loop conditions, index arithmetic. (4) Try the smallest inputs. (5) Check what happens on a huge input (time, recursion depth, overflow). If you have a runnable editor, add two or three asserts, as the solutions in this volume do.

```python
def two_sum(nums, target):
    seen = {}
    for i, x in enumerate(nums):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i
    return []

cases = [([2, 7, 11, 15], 9, [0, 1]),       # normal
         ([3, 3], 6, [0, 1]),               # duplicates
         ([], 1, []),                       # empty
         ([5], 10, []),                     # one element
         ([-1, 1], 0, [0, 1])]              # negatives
for nums, target, expected in cases:
    assert two_sum(nums, target) == expected, (nums, target)
print("ok")
```
*tested: compiled and run*

**Follow-ups to expect**

- What if the interviewer does not let you run code? Dry-run on paper; that is what they want to see.
- How many test cases? Three to five, chosen to cover different branches, not twenty random ones.

**See also:** [AL15.1](#al15-1) · [AL15.6](#al15-6)

**Read more:** [Coding interview preparation (Tech Interview Handbook)](https://www.techinterviewhandbook.org/coding-interview/)

---

<a id="al15-4"></a>

#### AL15.4 · ★★ · Should you code in Java or Python in the round?

> **SHORT ANSWER**
>
> **Use the language you can write correctly under pressure, unless the job is for a specific one.** Python is shorter, which saves minutes in a timed round; Java is what you know best and is the language of the job, which is a fair choice too. Ask the interviewer if both are allowed.
>
> **Whatever you choose, know its toolkit by heart** (collections, sorting, heaps, string and number handling): the toolkits above are the minimum.

**DETAILED ANSWER**

Python advantages: short code (`Counter`, `defaultdict`, slicing, tuples), no overflow, built-in heap and bisect. Disadvantages: recursion depth limit (about 1,000 by default), slower for heavy loops in assessments with strict time limits, easy mistakes with mutable defaults and aliasing. Java advantages: static types catch mistakes, you are fluent in it, performance is predictable. Disadvantages: verbose (a heap with a comparator takes a line more), boxing, integer overflow, no tuples (use `int[]` or a record). For a Java job, solving in Java shows the skill they hire for; for a language-agnostic round Python is a common pick.

**Follow-ups to expect**

- Can you switch language during practice? Yes: solving the same problem in both is a good learning method, which is why the problems here have both.
- Does the interviewer care? Usually about clarity and correctness, not the language.

**See also:** [AL15.1](#al15-1)

**Read more:** [Python data structures](https://docs.python.org/3/tutorial/datastructures.html) · [Java Collections Framework](https://docs.oracle.com/en/java/javase/25/core/java-collections-framework.html)

---

<a id="al15-5"></a>

#### AL15.5 · ★★ · How do you handle a hint from the interviewer?

> **SHORT ANSWER**
>
> **Treat a hint as a collaboration signal, not as a failure.** Pause, restate what you understood in your own words, say how it changes your approach, and continue. Do not ignore it, and do not argue unless you can show it is wrong.
>
> **Interviewers often score how you respond to hints,** because that predicts how you work with colleagues.

**DETAILED ANSWER**

If a hint points to a direction ("think about the order of the elements"), test it quickly on your example. If you disagree, explain why with the example: "I considered sorting, but then the original positions are lost; I would need to keep the indices." If you have already found the idea, say so: "that matches what I was about to try". After a hint, complete the solution cleanly rather than asking for more.

**Follow-ups to expect**

- How many hints are too many? One or two small hints for a hard problem is normal; needing the whole approach is a weak signal.

**See also:** [AL15.2](#al15-2)

**Read more:** [Coding interview preparation (Tech Interview Handbook)](https://www.techinterviewhandbook.org/coding-interview/)

---

<a id="al15-6"></a>

#### AL15.6 · ★★★ · How do you spend the time in a 45-minute live round and in a 90-minute online assessment?

> **SHORT ANSWER**
>
> **Live round: about 5 minutes to clarify, 10 to agree an approach, 20 to code, 7 to test and 3 to wrap up.** Do not start coding before the approach is agreed, and keep 7 minutes for testing.
>
> **Online assessment: read all problems first, solve the easiest first, give each about 25 minutes, keep about 15 for the hardest and a final check.** Partial credit counts, so submit a working brute force if you run out of time.

**DETAILED ANSWER**

Online assessments run your code against hidden tests: a solution that is correct but too slow fails the large tests, so check the constraints. Test the edge cases locally. Many platforms show which test cases passed; use that. Do not leave an unfinished problem with compile errors: it scores zero. Keep the code simple: you will not have time to rewrite. In live rounds the follow-up question usually arrives at about 30 to 35 minutes, so a finished first solution leaves time for it.

**Follow-ups to expect**

- What if you cannot solve the first problem in an assessment? Move on after the time box, and come back.
- What if you finish early? Re-read the statement and test the edge cases once more.

**Watch out.** Reading the statement carelessly (a constraint, "return the index" versus "return the value") is the most expensive mistake of all.

**See also:** [AL15.1](#al15-1) · [AL15.3](#al15-3)

**Read more:** [Technical interview guide (Tech Interview Handbook)](https://www.techinterviewhandbook.org/coding-interview/)

---

<a id="al15-7"></a>

#### AL15.7 · ★★ · How do you communicate while coding?

> **SHORT ANSWER**
>
> **Narrate your intent, not your keystrokes:** "I will keep a map from value to index, so each lookup is constant time." Name variables for what they mean, keep functions short, and pause to check that the interviewer follows.
>
> **Explain decisions and trade-offs briefly** (why a heap, why not sorting), and state the complexity when you finish each piece.

**DETAILED ANSWER**

Habits that score well: summarise the plan before coding; use meaningful names and small helper methods; mention edge cases as you meet them; say when you are making an assumption and ask whether it is fine; when you find a bug, say what is wrong and fix it calmly. Avoid long monologues without looking at the interviewer's reaction, and avoid cleverness that you cannot explain.

**Follow-ups to expect**

- How do you practise? Solve problems aloud, record yourself or use a peer or an AI interviewer, and listen back.
- What if English is a second language? Short sentences and a fixed set of phrases ("my approach is", "the bottleneck is", "the complexity is") work better than complex ones.

**See also:** [AL15.1](#al15-1) · [AL15.2](#al15-2)

**Read more:** [Coding interview preparation (Tech Interview Handbook)](https://www.techinterviewhandbook.org/coding-interview/)

---

<a id="al15-8"></a>

#### AL15.8 · ★★ · What are the typical mistakes that fail strong candidates?

> **SHORT ANSWER**
>
> **Starting to code before the problem and the approach are clear, silence, ignoring the constraints, no testing, and bugs in edge cases and index arithmetic.** Others: over-engineering, giving up the brute force, and arguing with hints.
>
> **The fix for each is in the routine:** clarify, agree the approach, narrate, test with your own cases, and state the complexity.

**DETAILED ANSWER**

Specific traps: assuming the input is sorted, non-empty or positive without asking; modifying a list while iterating; returning a reference to a mutable list that you later change; integer overflow and `Integer` comparison with `==`; forgetting the case where no answer exists; running out of time because of a perfect but unfinished solution. Seniority adds expectations: clean structure, awareness of complexity and memory, and being able to discuss alternatives, production concerns and testing.

**Follow-ups to expect**

- Is a correct but slow solution acceptable? It is a good start. Say it is slow, then improve, or discuss how you would.
- How is a senior round different? More weight on design choices, code quality, trade-offs and communication, and often a follow-up that extends the problem.

**See also:** [AL15.3](#al15-3) · [AL15.6](#al15-6)

**Read more:** [Coding interview preparation (Tech Interview Handbook)](https://www.techinterviewhandbook.org/coding-interview/)

<a id="al15-practice"></a>

### Practice

**Exercise 1: the routine on paper (30 minutes).** Take two problems you have not solved. For each, write only the clarifying questions, one example, the brute force with its complexity, the bottleneck and the improved idea. Do not code. Done when each plan fits on half a page.

**Exercise 2: a silent versus a narrated solve (40 minutes).** Solve one problem in silence, then another of the same difficulty while recording yourself talking. Listen back and count the silences longer than 30 seconds. Done when the narrated one has none.

**Exercise 3: bug hunt (20 minutes).** Take three of your solutions and, for each, write the five edge cases from the checklist. Run them. Done when you have found at least one bug you did not know about, or have a test for each case.

<a id="al15-reading"></a>

### Further reading

- [Coding interview preparation (Tech Interview Handbook)](https://www.techinterviewhandbook.org/coding-interview/) - the process of a coding round, with practice advice
- [Python: collections](https://docs.python.org/3/library/collections.html) - `Counter`, `defaultdict`, `deque`
- [Python: heapq](https://docs.python.org/3/library/heapq.html) - heap functions and priority-queue patterns
- [Python: bisect](https://docs.python.org/3/library/bisect.html) - binary search on sorted lists
- [Java Collections Framework overview](https://docs.oracle.com/en/java/javase/25/core/java-collections-framework.html) - the Java toolkit
- [Arrays Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Arrays.html) - sorting, filling and comparing arrays

---

<a id="keyword-index"></a>

## Keyword index

[↑ Contents](#contents)

#### A

**accounting method** — [AL1.9](#al1-9)

**aggregate method** — [AL1.9](#al1-9)

**alphanumeric** — [AL3.1](#al3-1)

**amortised** — [AL1.1](#al1-1)

**amortised analysis** — [AL1.9](#al1-9)

**amortised o(n)** — [AL3.8](#al3-8)

**anagram** — [AL2.2](#al2-2)

**area** — [AL3.4](#al3-4)

**array** — [AL2.1](#al2-1) · [AL2.3](#al2-3)

**arraydeque** — [AL1.3](#al1-3)

**arraylist** — [AL1.3](#al1-3)

**arrays.sort** — [AL1.6](#al1-6)

**assessment** — [AL15.4](#al15-4)

**asymptotic analysis** — [AL1.1](#al1-1)

**at most k distinct** — [AL3.6](#al3-6)

**auxiliary space** — [AL1.8](#al1-8)

**average case** — [AL1.1](#al1-1)

#### B

**big-o** — [AL1.1](#al1-1)

**bottleneck** — [AL15.1](#al15-1)

**boundaries** — [AL2.10](#al2-10)

**bounds** — [AL1.2](#al1-2)

**brute force** — [AL15.1](#al15-1) · [AL15.2](#al15-2)

**bucket sort** — [AL1.10](#al1-10)

**bugs** — [AL15.8](#al15-8)

#### C

**cache locality** — [AL1.3](#al1-3)

**call stack** — [AL1.8](#al1-8)

**canonical key** — [AL2.2](#al2-2)

**case-insensitive** — [AL3.1](#al3-1)

**ceiling** — [AL1.5](#al1-5)

**character counts** — [AL3.7](#al3-7)

**clarify** — [AL15.1](#al15-1)

**coachability** — [AL15.5](#al15-5)

**code readability** — [AL15.7](#al15-7)

**coding interview** — [AL15.1](#al15-1) · [AL15.4](#al15-4) · [AL15.7](#al15-7) · [AL15.8](#al15-8)

**collaboration** — [AL15.5](#al15-5)

**collision** — [AL1.4](#al1-4)

**communication** — [AL15.2](#al15-2) · [AL15.5](#al15-5) · [AL15.7](#al15-7)

**comparator** — [AL1.6](#al1-6)

**comparison sort** — [AL1.10](#al1-10)

**complement** — [AL2.1](#al2-1)

**consecutive sequence** — [AL2.4](#al2-4)

**constant space** — [AL3.2](#al3-2)

**constraints** — [AL1.2](#al1-2)

**container with most water** — [AL3.4](#al3-4)

**contains** — [AL1.7](#al1-7)

**contiguous sum** — [AL2.6](#al2-6)

**count subarrays** — [AL2.5](#al2-5)

**counting sort** — [AL1.10](#al1-10) · [AL2.9](#al2-9)

**cyclic replacement** — [AL2.8](#al2-8)

#### D

**debugging** — [AL15.3](#al15-3)

**decision tree** — [AL1.10](#al1-10)

**deque** — [AL1.3](#al1-3) · [AL3.8](#al3-8)

**dry run** — [AL15.3](#al15-3)

**dual-pivot quicksort** — [AL1.6](#al1-6)

**duplicates** — [AL3.3](#al3-3)

**dutch national flag** — [AL2.9](#al2-9)

**dynamic array** — [AL1.9](#al1-9)

**dynamic programming** — [AL2.6](#al2-6)

#### E

**edge cases** — [AL15.3](#al15-3) · [AL15.8](#al15-8)

**elevation map** — [AL3.9](#al3-9)

**example** — [AL15.2](#al15-2)

**examples** — [AL15.1](#al15-1)

**explain** — [AL15.7](#al15-7)

#### F

**feedback** — [AL15.5](#al15-5)

**floor** — [AL1.5](#al1-5)

**frequency count** — [AL3.6](#al3-6)

**frequency map** — [AL3.7](#al3-7)

#### G

**geometric growth** — [AL1.9](#al1-9)

**greedy** — [AL2.6](#al2-6) · [AL3.4](#al3-4)

**group by** — [AL2.2](#al2-2)

#### H

**hackerrank** — [AL15.6](#al15-6)

**hash flooding** — [AL1.4](#al1-4)

**hash map** — [AL2.1](#al2-1) · [AL2.2](#al2-2) · [AL2.5](#al2-5) · [AL3.5](#al3-5) · [AL3.6](#al3-6)

**hash set** — [AL2.4](#al2-4)

**hash table** — [AL1.4](#al1-4)

**hashcode** — [AL1.4](#al1-4)

**hashmap** — [AL1.4](#al1-4)

**heap** — [AL1.5](#al1-5)

**heapify** — [AL1.5](#al1-5)

**hidden cost** — [AL1.7](#al1-7)

**hints** — [AL15.2](#al15-2) · [AL15.5](#al15-5)

#### I

**in place** — [AL2.7](#al2-7) · [AL2.8](#al2-8) · [AL2.9](#al2-9) · [AL3.10](#al3-10)

**input size** — [AL1.2](#al1-2)

**interviewer** — [AL15.5](#al15-5)

**invariants** — [AL15.3](#al15-3)

**iterative dfs** — [AL1.8](#al1-8)

#### J

**java** — [AL15.4](#al15-4)

**join** — [AL1.7](#al1-7)

#### K

**kadane** — [AL2.6](#al2-6)

**kadane's algorithm** — [AL2.6](#al2-6)

#### L

**language choice** — [AL15.4](#al15-4)

**last seen index** — [AL3.5](#al3-5)

**layers** — [AL2.10](#al2-10)

**letter counts** — [AL2.2](#al2-2)

**linkedlist** — [AL1.3](#al1-3)

**list.sort** — [AL1.6](#al1-6)

**live round** — [AL15.6](#al15-6)

**load factor** — [AL1.4](#al1-4)

**log2(n!)** — [AL1.10](#al1-10)

**longest substring** — [AL3.5](#al3-5)

#### M

**matrix traversal** — [AL2.10](#al2-10)

**maximum subarray** — [AL2.6](#al2-6)

**merge from the back** — [AL3.10](#al3-10)

**merge sort** — [AL1.6](#al1-6) · [AL3.10](#al3-10)

**merge sorted array** — [AL3.10](#al3-10)

**minimum window substring** — [AL3.7](#al3-7)

**missing counter** — [AL3.7](#al3-7)

**mistakes** — [AL15.8](#al15-8)

**modulo** — [AL2.8](#al2-8)

**monotonic deque** — [AL3.8](#al3-8)

**monotonic queue** — [AL3.8](#al3-8)

**move zeroes** — [AL2.7](#al2-7)

**move zeros** — [AL2.7](#al2-7)

#### N

**naming** — [AL15.7](#al15-7)

**narration** — [AL15.7](#al15-7)

**negative numbers** — [AL2.5](#al2-5)

**no division** — [AL2.3](#al2-3)

**no repeating characters** — [AL3.5](#al3-5)

#### O

**o(1) extra space** — [AL2.3](#al2-3)

**o(n log n)** — [AL1.2](#al1-2)

**o(n)** — [AL2.4](#al2-4)

**omega** — [AL1.1](#al1-1)

**one pass** — [AL2.1](#al2-1)

**online assessment** — [AL15.6](#al15-6)

**operations per second** — [AL1.2](#al1-2)

**overengineering** — [AL15.8](#al15-8)

#### P

**pair sum** — [AL2.1](#al2-1) · [AL3.2](#al3-2)

**palindrome** — [AL3.1](#al3-1)

**partial credit** — [AL15.6](#al15-6)

**planning** — [AL1.2](#al1-2)

**pop(0)** — [AL1.7](#al1-7)

**potential method** — [AL1.9](#al1-9)

**prefix maximum** — [AL3.9](#al3-9)

**prefix product** — [AL2.3](#al2-3)

**prefix sum** — [AL2.5](#al2-5)

**priorityqueue** — [AL1.5](#al1-5)

**problem solving** — [AL15.1](#al15-1)

**python** — [AL15.4](#al15-4)

#### Q

**quadratic** — [AL1.7](#al1-7)

**queue** — [AL1.3](#al1-3)

#### R

**radix sort** — [AL1.10](#al1-10)

**random access** — [AL1.3](#al1-3)

**reader writer** — [AL2.7](#al2-7)

**recursion depth** — [AL1.8](#al1-8)

**recursionerror** — [AL1.8](#al1-8)

**red-black tree** — [AL1.5](#al1-5)

**resize** — [AL1.9](#al1-9)

**reversal** — [AL2.8](#al2-8)

**rotate array** — [AL2.8](#al2-8)

**routine** — [AL15.1](#al15-1)

**run start** — [AL2.4](#al2-4)

**running sum** — [AL2.5](#al2-5)

#### S

**shrink inwards** — [AL3.4](#al3-4)

**shrink window** — [AL3.7](#al3-7)

**silence** — [AL15.8](#al15-8)

**simplify** — [AL15.2](#al15-2)

**simulation** — [AL2.10](#al2-10)

**slicing** — [AL1.7](#al1-7)

**sliding window** — [AL3.5](#al3-5) · [AL3.6](#al3-6) · [AL3.7](#al3-7)

**sliding window maximum** — [AL3.8](#al3-8)

**sort** — [AL3.3](#al3-3)

**sort colors** — [AL2.9](#al2-9)

**sort colours** — [AL2.9](#al2-9)

**sorted array** — [AL3.2](#al3-2)

**sorting** — [AL1.6](#al1-6) · [AL2.2](#al2-2)

**sorting lower bound** — [AL1.10](#al1-10)

**space complexity** — [AL1.8](#al1-8)

**spiral matrix** — [AL2.10](#al2-10)

**stable partition** — [AL2.7](#al2-7)

**stable sort** — [AL1.6](#al1-6)

**stack** — [AL1.3](#al1-3)

**stackoverflowerror** — [AL1.8](#al1-8)

**standard library** — [AL15.4](#al15-4)

**string concatenation** — [AL1.7](#al1-7)

**stringbuilder** — [AL1.7](#al1-7)

**stuck** — [AL15.2](#al15-2)

**subarray sum equals k** — [AL2.5](#al2-5)

**substring** — [AL3.6](#al3-6)

**suffix product** — [AL2.3](#al2-3)

#### T

**test cases** — [AL15.3](#al15-3)

**testing** — [AL15.3](#al15-3)

**theta** — [AL1.1](#al1-1)

**think aloud** — [AL15.2](#al15-2) · [AL15.7](#al15-7)

**three sum** — [AL3.3](#al3-3)

**three-way partition** — [AL2.9](#al2-9)

**time boxing** — [AL15.6](#al15-6)

**time limit** — [AL1.2](#al1-2)

**time management** — [AL15.6](#al15-6)

**timsort** — [AL1.6](#al1-6)

**trapping rain water** — [AL3.9](#al3-9)

**treeify** — [AL1.4](#al1-4)

**treemap** — [AL1.5](#al1-5)

**treeset** — [AL1.5](#al1-5)

**triplets** — [AL3.3](#al3-3)

**two pointers** — [AL2.7](#al2-7) · [AL3.1](#al3-1) · [AL3.2](#al3-2) · [AL3.3](#al3-3) · [AL3.4](#al3-4) · [AL3.9](#al3-9) · [AL3.10](#al3-10)

**two sum** — [AL2.1](#al2-1)

**two sum ii** — [AL3.2](#al3-2)

#### U

**unique characters** — [AL3.5](#al3-5)

**unsorted array** — [AL2.4](#al2-4)

#### V

**valid palindrome** — [AL3.1](#al3-1)

**verbosity** — [AL15.4](#al15-4)

**verification** — [AL15.3](#al15-3) · [AL15.8](#al15-8)

#### W

**water level** — [AL3.9](#al3-9)

**whiteboard** — [AL15.1](#al15-1)

**worst case** — [AL1.1](#al1-1) · [AL1.4](#al1-4)

#### Z

**zeros** — [AL2.3](#al2-3)

#### #

**10^5** — [AL1.2](#al1-2)

**2d array** — [AL2.10](#al2-10)

**3sum** — [AL3.3](#al3-3)
