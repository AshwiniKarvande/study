# AL1 · Complexity and collection costs
RATING: 3
DEPTH: Asked in every coding round, as "what is the complexity?" and as collection-cost questions. Learn the cost tables and the reason behind each number until you can say them without notes.

## Notes
Complexity describes how the cost of an algorithm grows when the input grows. It is not a stopwatch reading. In a coding round you use it in three ways: to choose an approach from the input size, to state the cost of your own solution, and to know what each library call really costs.

### Notation and cases
- **O(g)** is an upper bound, **Ω(g)** (Omega) is a lower bound, and **Θ(g)** (Theta) is a tight bound: both at once. In an interview, "O(n)" usually means the tight bound for the case you name.
- Always name the case: **worst** (the most expensive input), **average** (over a stated input distribution), or **amortised** (cost per operation over a whole sequence of operations, guaranteed, no luck involved).
- Drop constants and smaller terms, but name every variable: O(n + m), O(rows × cols), O(V + E).
- Space means extra memory. The recursion stack counts: a recursion of depth d costs O(d).

### Target complexity from the input size
Plan for about 10^8 simple operations per second in Java and about 10^7 in Python. These are planning numbers, not promises.

| Input size n | Target | Typical technique |
|---|---|---|
| up to 10 | O(n!) | permutations, brute force |
| up to 20 | O(2^n) | subsets, bitmask, backtracking |
| up to 500 | O(n^3) | triple loop, small DP |
| up to 5,000 | O(n^2) | double loop, 2D DP table |
| up to 10^5 or 10^6 | O(n log n) or O(n) | sort, heap, binary search, hash map, two pointers |
| 10^9 or more | O(log n) or O(1) | binary search on the answer, maths |

### Java collection costs
| Structure | Lookup | Insert | Delete | Note |
|---|---|---|---|---|
| ArrayList | get(i) O(1), contains O(n) | end O(1) amortised, middle O(n) | middle O(n), removeFirst O(n) | low constant factor |
| LinkedList | get(i) O(n) | ends O(1), by index O(n) | ends O(1), by value O(n) | one object per node |
| ArrayDeque | peek O(1), contains O(n) | both ends O(1) amortised | both ends O(1) amortised | best stack and queue, no nulls |
| HashMap, HashSet | O(1) average | O(1) amortised | O(1) average | worst case: see hash tables |
| TreeMap, TreeSet | O(log n) | O(log n) | O(log n) | sorted, floor and ceiling O(log n) |
| PriorityQueue | peek O(1), contains O(n) | offer O(log n) | poll O(log n), remove(Object) O(n) | min-heap, iteration not sorted |

### Python costs (CPython)
| Type | O(1) | Slower | Note |
|---|---|---|---|
| list | l[i], append (amortised), pop() | insert(i), pop(i), del: O(n - i); `x in l`: O(n) | sort O(n log n) |
| dict, set | get, set, delete, `in` (average) | worst case O(n); copy and iteration O(n) | intersection O(min of sizes) |
| deque | append, appendleft, pop, popleft | d[i] in the middle O(n) | `maxlen` drops items from the far end |
| heapq | h[0] | heappush, heappop O(log n); heapify O(n) | min-heap (max-heap functions since 3.14) |
| str | s[i], len(s) | `s + t` copies both; `s += t` in a loop is O(n^2) | `''.join(parts)` is linear |

### Sorting
| Algorithm | Average | Worst | Extra space | Stable |
|---|---|---|---|---|
| Insertion | O(n^2) | O(n^2) | O(1) | yes |
| Merge | O(n log n) | O(n log n) | O(n) | yes |
| Quick | O(n log n) | O(n^2) | O(log n) stack | no |
| Heap | O(n log n) | O(n log n) | O(1) | no |
| Counting | O(n + k) | O(n + k) | O(n + k) | yes |

Java sorts primitive arrays with dual-pivot quicksort (not stable, which is harmless because equal primitives look the same) and objects with TimSort (stable). Python's `list.sort` and `sorted` use TimSort and are always stable. TimSort needs only about n comparisons on input that is already sorted.

### Hash tables
A hash table turns a key into a bucket number. If the hash spreads the keys evenly and the table grows before buckets fill up (Java doubles the table at load factor 0.75), each bucket holds only a few entries, so lookups are O(1) on average. The cost rises when many keys share a bucket. Since Java 8, a crowded bucket (more than 8 entries, in a table of at least 64 buckets) becomes a red-black tree, so Comparable keys cost O(log n). CPython uses open addressing and salts string hashes with a random value for each process.

EXAMPLE: A loop checks `contains(x)` on an `ArrayList` for n = 100,000 values. That is up to 100,000 × 100,000 = 10^10 comparisons. A `HashSet` makes each check O(1) on average, so the loop becomes O(n).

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

WATCH: The usual accidental O(n^2) comes from a cheap-looking call inside a loop: `String +=`, `list.contains`, `list.remove(0)`, `LinkedList.get(i)`, or slicing in a recursive call. Also remember that "O(1)" for a hash lookup assumes that hashing and comparing a key is O(1); a long string key costs O(length).

CHEAT:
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

## Questions
### 1. ★★★ What do Big-O, Big-Theta and Big-Omega mean, and how do worst-case, average-case and amortised cost differ?
KEYWORDS: big-o, theta, omega, worst case, average case, amortised, asymptotic analysis
> **Big-O is an upper bound, Big-Omega is a lower bound, and Big-Theta is a tight bound that is both.** In an interview "O(n)" usually means the tight bound for a case you name.
> The cases are a separate idea. Worst case is the most expensive input, average case assumes a distribution of inputs, and amortised cost is the guaranteed average per operation over a whole sequence of operations.

Formally, f(n) is O(g(n)) if there are constants c and n0 such that f(n) is at most c × g(n) for every n above n0. Ω reverses the inequality, and Θ means both hold. These symbols describe how a function grows. They do not say which input produces that function; the word *case* says that. So you can say "insertion sort is Θ(n^2) in the worst case and Θ(n) in the best case", or "quicksort is Θ(n log n) on average and O(n^2) in the worst case". The common slip is "Big-O means worst case". It does not. It is a bound, and you can attach it to any case.

Average and amortised are the pair that senior interviewers like to test. An average-case cost depends on an assumption about the inputs or the hash function: HashMap lookups are O(1) on average if the hash codes spread the keys well. An amortised cost makes no assumption. It is a worst-case guarantee on the total cost of any sequence of operations, shared out per operation. `ArrayList.add` is the standard example: most adds cost O(1), an add into a full array copies every element, and still n adds cost O(n) in total. One add can be slow, so amortised O(1) is not a promise about the latency of a single request.

To derive a complexity, add the costs of blocks that run one after another, multiply the costs of nested loops, and count a loop that halves its range as log n. For recursion, count the nodes of the call tree and multiply by the work per node: two calls on n - 1 give about 2^n nodes, and two calls on n/2 plus linear work give n log n. With two inputs, keep two variables.

EXAMPLE: Counting steps shows the growth rate directly. When n doubles, a single loop does twice the work, a double loop four times the work, and a halving loop one extra step.

```python run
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

WATCH: Do not write O(2n) or O(n + 5); write O(n). Do not claim O(1) for a hash lookup without saying "on average". Small inputs follow other rules: the JDK sorts ranges of under about 44 elements with insertion sort, which is O(n^2), because the constants win there.

SAY: "This is O(n log n) time in the worst case because of the sort, and O(n) extra space for the hash map. The append is amortised O(1)."

**Follow-ups to expect**
- What is the difference between O(n) and Θ(n)? O(n) only promises "no worse than linear". Θ(n) says the cost really is linear, with matching upper and lower bounds.
- Is amortised the same as average? No. Average needs an assumption about the input. Amortised is a guarantee over any sequence of operations.
- Is an O(n^2) algorithm always slower than an O(n log n) one? Only for large enough n. Constants, memory access and input shape can reverse the order for small n.

SEE: AL1.2, AL1.9
READ: [Competitive Programmer's Handbook, chapter 2: time complexity](https://cses.fi/book/book.pdf) · [Python: time complexity of built-in types](https://docs.python.org/3/builtins/time-complexity.html)

### 2. ★★ How do you choose the target complexity from the input size and the time limit?
KEYWORDS: constraints, input size, time limit, operations per second, o(n log n), 10^5, planning, bounds
> **Work backwards from n.** Plan for about 10^8 simple operations per second in Java and about 10^7 in Python. So n up to 10^5 needs O(n log n) or better, n up to 5,000 allows O(n^2), n up to 500 allows O(n^3), n up to 20 allows O(2^n), n up to 10 allows O(n!), and n beyond 10^8 needs O(log n) or O(1).

The rule works because the constraints are a hint about the intended solution. Compute the number of steps for the idea you have, and compare it with the budget of about 10^8. For n = 10^5, a double loop does 10^10 steps, which is about 100 seconds at 10^8 per second, so it fails. A sort followed by a linear scan does about 1.7 × 10^6 steps, so it passes easily.

| n | n log2 n | n^2 | Verdict |
|---|---|---|---|
| 1,000 | 10^4 | 10^6 | anything works |
| 10,000 | 1.3 × 10^5 | 10^8 | quadratic is borderline |
| 100,000 | 1.7 × 10^6 | 10^10 | quadratic is too slow |
| 1,000,000 | 2 × 10^7 | 10^12 | only O(n) or O(n log n) |

Use the table in both directions. If n is at most 20, expect subsets, bitmasks or backtracking. If n is up to 10^5 with many queries, expect sorting, a heap, binary search, prefix sums or hashing. If a value goes up to 10^9, you cannot allocate an array of that size, so look for binary search on the answer or a hash map. The same logic works for memory: an n × n table of ints with n = 5,000 has 25 million cells, which is 100 MB in Java, so use a rolling row. A `List<Integer>` with 10^6 elements uses several times the memory of an `int[]`, because every element is an object.

In a live round nobody gives you a time limit, so ask: "How large can n be?" Then say the target aloud: "With n up to 10^5 I need better than quadratic." That one sentence shows that you reason from constraints.

EXAMPLE: Two Sum with n = 10^5. Two nested loops are 10^10 steps and fail. One pass with a hash map from value to index is about 10^5 steps and passes.

WATCH: The estimate is rough. Constants matter: an O(n log n) solution that allocates objects in the inner loop can be slower than an O(n^2) solution with a tiny inner loop for small n. In Python, prefer built-ins (`sorted`, `sum`, `Counter`) that run in C, because a pure Python loop of 10^7 steps already takes seconds. Also check the output size: printing all subsets of 20 items is 2^20 lines.

SEE: AL1.1
READ: [Competitive Programmer's Handbook, section 2.3: estimating efficiency](https://cses.fi/book/book.pdf)

### 3. ★★★ ArrayList or LinkedList: what do they cost, and where does ArrayDeque fit?
KEYWORDS: arraylist, linkedlist, arraydeque, deque, queue, stack, random access, cache locality
> **Use ArrayList by default, ArrayDeque for stacks and queues, and almost never LinkedList.** ArrayList has O(1) indexed access and amortised O(1) append, and one contiguous array is kind to the CPU cache. LinkedList is O(1) for insert and remove only after you hold the node; finding the position costs O(n). ArrayDeque gives O(1) at both ends.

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

```java run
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

In Python the same advice holds: `list` is a dynamic array (append and `pop()` are O(1), `pop(0)` and `insert(0, x)` are O(n)), and `collections.deque` gives O(1) at both ends, but indexing in the middle of a deque is O(n).

**Follow-ups to expect**
- Which structure do you use for a BFS queue? `ArrayDeque` with `offer` and `poll`.
- When is LinkedList right? Rarely: when you walk the list with a `ListIterator` and insert or remove many times at the cursor, or when you need null elements in a deque.
- Why is `ArrayList.get(i)` O(1)? The array address plus i times the slot size gives the element directly.

WATCH: `push` adds at the head and `pop` removes from the head, while `offer` adds at the tail and `poll` removes from the head. If you mix `push` and `offer` on one deque, you get a surprising order. Pick one style per deque.

SEE: AL1.7, AL1.9
READ: [ArrayList (Java 25)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ArrayList.html) · [LinkedList (Java 25)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/LinkedList.html) · [JEP 431: Sequenced Collections](https://openjdk.org/jeps/431)

### 4. ★★★ Why is a HashMap lookup O(1) on average, and when is it not?
KEYWORDS: hashmap, hash table, collision, load factor, treeify, hashcode, worst case, hash flooding
> **A hash table is O(1) on average because a good hash spreads keys evenly, so each bucket holds only a few entries, and the table doubles before buckets get crowded.** It degrades when many keys share a bucket, for example with a poor `hashCode` or attacker-chosen keys. A plain chain then costs O(n). Since Java 8 a crowded bucket becomes a tree, which gives O(log n) for Comparable keys.

How it works in Java: the table length is a power of two, and the index is `(n - 1) & hash`, where the hash is `h ^ (h >>> 16)` so that high bits also affect the index. Each bucket holds a few nodes. When the size exceeds 0.75 × capacity, the table doubles and the entries are redistributed. One resize costs O(n), but the next one comes only after about n more inserts, so an insert is amortised O(1). With evenly spread keys the expected bucket length is the load factor, at most 0.75, so a lookup is expected O(1).

When is it not O(1)?
- **Bad hash codes.** A constant or low-entropy `hashCode` puts all keys in one bucket. Java's `String.hashCode` is a public formula, so an attacker can build many colliding keys: `"Aa"` and `"BB"` have the same hash, and so do all strings built from these blocks.
- **Crowded buckets.** Once a bucket would hold more than 8 entries and the table has at least 64 buckets, the bucket is converted into a red-black tree. With Comparable keys, such as `String` and `Integer`, lookups are O(log n). With keys that are not Comparable, the tree cannot order the equal-hash keys, so a lookup may visit the whole bucket and is O(n). The comments in the HashMap source admit this case.
- **Iteration.** Iterating costs O(capacity + size), not O(size). A huge initial capacity with few entries makes loops slow.
- **Expensive keys.** The O(1) assumes that hashing and comparing a key is O(1). A long `String` key costs O(length), although `String` caches its hash code.

The demo makes the difference visible: with 2,000 keys that all collide, a lookup of a non-Comparable key makes about 1,000 `equals` calls, and a lookup of a Comparable key makes about 10 comparisons.

```java run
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

Python's `dict` and `set` use open addressing: all entries live in one table, and a colliding key is placed in another slot found by a probe sequence. The cost is O(1) on average and O(n) per operation if every key collides. The hashes of `str` and `bytes` are salted with a random value for each process, so an attacker cannot predict collisions (hash randomisation is on by default since Python 3.3). Also, `dict` and `set` do not shrink when you delete entries, so iteration can stay slow after mass deletion.

WATCH: A mutable key that you change after insertion is lost. An `int[]` key uses identity hashing, so two arrays with equal content are different keys; use a `List<Integer>`, a record or an encoded string instead. If you override `equals`, override `hashCode` too.

**Follow-ups to expect**
- What changed in Java 8? Crowded buckets turn into trees, and the hash mixes high bits into low bits.
- Why a power-of-two table length? The index is a cheap bit mask, and a resize splits each bucket in two without recomputing hashes.
- How do you avoid resizes? Pre-size: `new HashMap<>(expected * 4 / 3 + 1)`, or `HashMap.newHashMap(expected)` since Java 19.

SEE: AL1.5, AL1.9
READ: [HashMap (Java 25)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/HashMap.html) · [Python data model: object.__hash__](https://docs.python.org/3/reference/datamodel.html#object.__hash__)

### 5. ★★ When do you use TreeMap, TreeSet or PriorityQueue instead of HashMap or a sorted list, and what do they cost?
KEYWORDS: treemap, treeset, priorityqueue, heap, red-black tree, floor, ceiling, heapify
> **Use TreeMap or TreeSet when you need sorted order or nearest-key queries (floor, ceiling, range) with O(log n) updates, and PriorityQueue when you only need the smallest or largest element again and again.** HashMap is faster for plain lookup but has no order. For PriorityQueue, offer and poll are O(log n), peek is O(1), `remove(Object)` is O(n), and iteration is not sorted.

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

```java run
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

WATCH: `treeSet.headSet(x).size()` looks like a rank query, but the sub-set view counts its entries one by one, so it is O(k). Do not put it in a loop. Also, the iterator of a `PriorityQueue` does not return elements in sorted order; the Javadoc says to sort `pq.toArray()` if you need that.

SEE: AL1.4, AL1.6
READ: [TreeMap (Java 25)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/TreeMap.html) · [PriorityQueue (Java 25)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/PriorityQueue.html) · [Python heapq](https://docs.python.org/3/library/heapq.html)

### 6. ★★★ Which sorting algorithms should you know, what do Java and Python actually use, and does stability matter?
KEYWORDS: sorting, timsort, dual-pivot quicksort, merge sort, stable sort, arrays.sort, list.sort, comparator
> **Java sorts primitive arrays with dual-pivot quicksort and objects (also `List.sort` and `Collections.sort`) with TimSort, a stable merge sort. Python's `sorted` and `list.sort` use TimSort and are always stable.** All are O(n log n) in the worst case, and TimSort is O(n) on input that is already sorted. A sort is stable if equal keys keep their input order, which matters when you sort objects by one field.

Know the five classic algorithms from the Notes. Merge sort is the safe one to write in an interview: it is O(n log n) in every case, stable, and needs O(n) extra space. Quicksort is in place but needs a random or median pivot, because a fixed pivot gives O(n^2) on sorted input. Heap sort is O(n log n) in place but not stable and not cache friendly. Insertion sort is O(n^2) but fast on tiny or nearly sorted ranges.

**What the platforms use**
- **Java primitives** (`int[]`, `long[]`, `double[]` and so on): `Arrays.sort` is a dual-pivot quicksort. The Javadoc promises O(n log n) on all data sets. The JDK 25 source shows how: insertion sort on small ranges, merging of runs when the data is nearly sorted, a switch to heap sort if partitioning gets too deep, and counting sort for large `byte`, `short` and `char` arrays. It is not stable, but equal primitives are indistinguishable, so nobody can see that.
- **Java objects** (`Arrays.sort(T[], Comparator)`, `List.sort`, `Collections.sort`): the Javadoc calls it a stable, adaptive, iterative mergesort adapted from Python's list sort, in other words TimSort. It needs far fewer than n log n comparisons on partially sorted data, about n on sorted data, and up to n/2 temporary references. The contract only requires stability; the algorithm is an implementation note.
- **Python:** TimSort, with the powersort merge policy since Python 3.11. The documentation guarantees stability, calls the key function once per element, keeps `reverse=True` stable, and uses only `<`.

TimSort in three lines: it finds natural runs (ascending, or strictly descending and then reversed), extends short runs to a minimum length with binary insertion sort, and merges neighbouring runs in a balanced order, skipping long stretches by galloping.

Stability is how you sort by several keys: in Java use `thenComparing`; in Python sort by the secondary key first and then by the primary key. Java's `Comparator` must be consistent. A comparator that subtracts integers can overflow, and TimSort may then throw `IllegalArgumentException: Comparison method violates its general contract!` (the Javadoc says this check is optional).

The demos count comparisons and check stability.

```java run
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

```python run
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

**Follow-ups to expect**
- Why different algorithms for primitives and objects? Stability only matters for objects, and TimSort minimises comparisons, which are expensive with a `Comparator`. Quicksort on primitives is faster because it is cache friendly and needs no extra array.
- Is `Arrays.sort(int[])` O(n^2) in the worst case? No. The JDK falls back to heap sort, and the Javadoc claims O(n log n) on all data sets.
- Do you need a full sort to find the k-th largest element? No. Quickselect is O(n) on average and a heap of size k is O(n log k).

WATCH: `Arrays.sort(int[])` has no comparator and sorts ascending only. To sort descending, box the values to `Integer[]` or sort ascending and walk backwards.

SEE: AL1.5, AL1.10
READ: [Arrays (Java 25)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Arrays.html) · [Python Sorting Techniques](https://docs.python.org/3/howto/sorting.html) · [CPython listsort.txt](https://github.com/python/cpython/blob/main/Objects/listsort.txt)

### 7. ★★ Which innocent-looking operations turn a loop quadratic in Java and Python?
KEYWORDS: string concatenation, stringbuilder, join, quadratic, hidden cost, contains, pop(0), slicing
> **Anything that copies or scans a whole collection inside a loop turns it quadratic.** The classics are `String +=` in a loop, `contains` or `x in list` for membership, removing from the front of an `ArrayList` or `list.pop(0)`, `LinkedList.get(i)` in a loop, slicing in each recursive call, and `size()` on a `TreeSet` sub-view. Use `StringBuilder` or `''.join`, a `HashSet`, an `ArrayDeque` or `deque`, an iterator, and indexes.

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

EXAMPLE: Removing duplicates while keeping order. The slow version checks `if x not in result` on a list. The fast version keeps a `seen` set next to the result list, so every check is O(1) on average.

WATCH: Amortised O(1) `ArrayList.add` is fine. The trap is `add(0, x)`. Another trap is calling an O(n) method in the loop condition, such as `while (i < list.size())` on a `LinkedList` with `get(i)` inside.

SEE: AL1.3, AL1.9
READ: [Python FAQ: concatenating many strings](https://docs.python.org/3/faq/programming.html) · [PEP 8: programming recommendations](https://peps.python.org/pep-0008/) · [JEP 280: Indify String Concatenation](https://openjdk.org/jeps/280)

### 8. ★★ How do you analyse space complexity, and why does recursion depth matter?
KEYWORDS: space complexity, auxiliary space, call stack, recursion depth, stackoverflowerror, recursionerror, iterative dfs
> **Space complexity counts the extra memory an algorithm needs beyond its input, and recursion counts: a recursion of depth d keeps d stack frames alive, so it uses O(d) space.** A DFS on a path-shaped tree with 10^5 nodes can overflow the Java stack and exceeds Python's default limit of 1,000 frames. Fix it with an explicit stack or a loop, or run on a bigger stack with care.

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

```java run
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

```python run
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

WATCH: Do not answer "O(1) space" for a recursive solution. If the interviewer asks about space, mention the stack depth, and say what the worst-case depth is (the height of the tree, or n for a skewed input).

SEE: AL1.2
READ: [The java command: -Xss](https://docs.oracle.com/en/java/javase/25/docs/specs/man/java.html) · [Python sys.setrecursionlimit](https://docs.python.org/3/library/sys.html)

### 9. ★ Why is appending to an ArrayList (or a Python list) amortised O(1) when it sometimes copies everything?
KEYWORDS: amortised analysis, dynamic array, geometric growth, aggregate method, accounting method, potential method, resize
> **Because the array grows by a constant factor, copies are rare and their total cost is proportional to the number of appends.** With doubling, the copies add up to 1 + 2 + 4 + … which is less than 2n, so n appends cost fewer than 3n element moves (n writes plus the copies). If the array grew by a fixed amount instead, n appends would cost O(n^2).

Aggregate method: start with capacity 1 and double it when full. Copies happen when the size is 1, 2, 4, 8, … up to the last power of two below n. That sum is less than 2n. Add the n writes and the total is below 3n, which is fewer than 3 steps per append. For a growth factor r greater than 1, the copies add up to less than n × r / (r - 1): under 2n for doubling, under 3n for growth by 1.5, under 11n for growth by 1.1. Every factor above 1 is amortised O(1); a larger factor trades memory for fewer copies.

Accounting method: charge 3 coins per append. One coin pays for writing the element. The other two are saved on the element. When the array is full, the half of the elements added since the last resize carry two coins each, and these coins pay for copying the whole array. Potential method: define the potential as 2 × size − capacity. A cheap append raises it by 2, and a resize spends exactly the stored potential, so every append has an amortised cost of 3.

Fixed increments fail: growing by c slots each time makes the copies c, 2c, 3c, …, a total of about n^2 / (2c). In the demo, c = 10 and n = 100,000 give about 5 × 10^8 copies, while doubling with 10^6 appends gives about 10^6 copies.

What the real classes do: `ArrayList` allocates 10 slots on the first add and then grows by about 50 percent (`oldCapacity + (oldCapacity >> 1)` in the current source). The Javadoc promises only amortised constant time and does not fix the factor. `ArrayDeque` grows by about 2× when small and 50 percent later, and `HashMap` doubles. CPython's list over-allocates when it grows ("some extra space is allocated", says the FAQ). The Python demo counts the changes of the list's reported size: there are only a few dozen resizes for 10,000 appends.

```java run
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

```python run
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

Other amortised O(1) examples: a stack with a "pop many" operation, a queue built from two stacks (each element moves at most once), `StringBuilder.append`, `HashMap` resizing, and incrementing a binary counter.

WATCH: Amortised does not mean that every call is fast. A latency-sensitive path should pre-size the collection with the `ArrayList(int)` constructor or `ensureCapacity`.

SEE: AL1.1, AL1.3
READ: [ArrayList (Java 25)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ArrayList.html) · [Python FAQ: how are lists implemented](https://docs.python.org/3/faq/design.html)

### 10. ★ Why can no comparison sort beat O(n log n), and how does counting sort get around it?
KEYWORDS: sorting lower bound, decision tree, log2(n!), counting sort, radix sort, bucket sort, comparison sort
> **A comparison sort has to tell apart n! possible orderings, and each comparison gives only a yes or no, so it needs at least log2(n!) comparisons, which is Θ(n log n).** Sorts that do not compare keys can beat this. Counting sort runs in O(n + k) for integer keys in 0..k-1, and radix sort handles larger ranges digit by digit. They win when the key range is small compared with n.

The proof uses a decision tree. Any comparison sort, for a fixed n, can be drawn as a binary tree: each inner node is one comparison, and each leaf is one answer, a permutation of the input. A correct algorithm needs a leaf for each of the n! permutations. A binary tree of height h has at most 2^h leaves, so h is at least log2(n!). Because n! is at least (n/2)^(n/2), log2(n!) is at least (n/2) × log2(n/2), which is Ω(n log n). The same bound holds for the average case. A small example: 10 items have 3,628,800 orderings, and 2^21 is too small, so at least 22 comparisons are needed in the worst case. TimSort comes close to the bound on random data: the CPython notes list 448,885 comparisons for 32,768 random items, against an information-theoretic figure of 444,255.

This does not contradict TimSort's O(n) time for sorted input. The bound is about the worst case (and average case) over all inputs. A specific input that is already ordered needs fewer comparisons.

Counting sort avoids comparisons by using the key as an array index. Count how often each key occurs, turn the counts into starting positions with prefix sums, and then place the items one by one, from left to right, which keeps the sort stable. The cost is O(n + k) time and space. LSD radix sort runs a stable counting sort once per digit, which gives O(d × (n + b)) for d digits in base b; four passes with base 256 sort 32-bit integers. Bucket sort distributes values into ranges and works well on uniformly spread input.

In interviews this appears as "can you sort faster than n log n?". Ask about the key range. Sorting characters or small scores can use a 26-slot or 101-slot count array. The "top K frequent elements" problem can use buckets indexed by frequency to get O(n). The JDK itself uses counting sort inside `Arrays.sort` for large `byte`, `short` and `char` arrays.

```java run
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

```python run
import math

for n in range(2, 2001):
    bits = math.log2(math.factorial(n))               # information needed to pick one ordering
    assert (n / 2) * math.log2(n / 2) <= bits <= n * math.log2(n)

assert math.ceil(math.log2(math.factorial(3))) == 3   # 3 items need 3 comparisons at worst
assert math.ceil(math.log2(math.factorial(10))) == 22 # 10 items need at least 22
print("ok")
```

WATCH: The bound is for comparison sorts only. If someone asks you to "sort in O(n)", the hidden condition is a limited key range. Counting sort with k around n^2 is worse than a comparison sort.

SEE: AL1.6
READ: [Competitive Programmer's Handbook, chapter 3: sorting](https://cses.fi/book/book.pdf) · [CPython listsort.txt](https://github.com/python/cpython/blob/main/Objects/listsort.txt)

## Practice
**Exercise 1: count the steps (30 min).** In Python or Java write functions with a single loop, a double loop, a triangular loop, a halving loop, and a recursion that makes two calls on n - 1. Add a step counter. Print the counts for n = 8, 16, 32 and 64. Done when you can predict the count for 2n before you run the code, and can name the complexity of each function.

**Exercise 2: measure the growth (45 min).** Time these pairs for n = 20,000 and n = 40,000 with `System.nanoTime` (Java) or `timeit` (Python): `ArrayList.remove(0)` in a loop against `ArrayDeque.poll`, `list.contains` against `HashSet.contains`, `LinkedList.get(i)` in a loop against `ArrayList`, and `s += "x"` against `StringBuilder` (Python: `s += "x"` against `''.join`). Compare the growth, not the absolute times. Done when you can show that the quadratic cases take about four times longer when n doubles, and the linear ones about twice as long. Say afterwards: "I check the cost of the call in the loop before I trust the loop".

**Exercise 3: sort audit (40 min).** Write a merge sort and a counting sort. Test both against the library sort on 1,000 random arrays that include empty, one-element and all-equal arrays. Then sort records with equal keys using `List.sort` and `sorted`, and print the order of the ties. Done when you can write merge sort from memory in 10 minutes and explain stability with your own example.

## Further reading
- [Python: time complexity of built-in types](https://docs.python.org/3/builtins/time-complexity.html) - official costs for list, dict, set and str; this page replaces the old TimeComplexity wiki page
- [Python Sorting Techniques](https://docs.python.org/3/howto/sorting.html) - key functions, stability, `cmp_to_key`
- [CPython listsort.txt](https://github.com/python/cpython/blob/main/Objects/listsort.txt) - Tim Peters's description of TimSort and the powersort merge policy
- [Arrays (Java 25 Javadoc)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Arrays.html) - sort and binarySearch contracts and implementation notes
- [HashMap (Java 25 Javadoc)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/HashMap.html) - capacity, load factor and the cost of iteration
- [PriorityQueue (Java 25 Javadoc)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/PriorityQueue.html) - the cost of each operation in the implementation note
- [ArrayDeque (Java 25 Javadoc)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ArrayDeque.html) - amortised costs and the stack and queue advice
- [Competitive Programmer's Handbook (PDF)](https://cses.fi/book/book.pdf) - a free book; chapters 2 and 3 cover time complexity and sorting
