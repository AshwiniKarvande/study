# V13 · Algorithms and Coding-Round Preparation (Planned Modules `AL4`–`AL18`)

| Topic | Title | Rating | Questions | Status | 
| ----- | ----- | ----- | ----- | ----- | 
| [AL1](https://www.google.com/search?q=V13-algorithms.md%23al1) | Complexity and collection costs | ★★★ Must have | 10 | written *(external)* | 
| [AL2](https://www.google.com/search?q=V13-algorithms.md%23al2) | Arrays, strings, hashing and prefix sums | ★★★ Must have | 10 | written *(external)* | 
| [AL3](https://www.google.com/search?q=V13-algorithms.md%23al3) | Two pointers and sliding window | ★★★ Must have | 10 | written *(external)* | 
| [**AL4**](https://www.google.com/search?q=%23al4) | Stacks, queues and monotonic stack | ★★★ Must have | 3 | Ready | 
| [**AL5**](https://www.google.com/search?q=%23al5) | Binary search, including search on the answer | ★★★ Must have | 3 | Ready | 
| [**AL6**](https://www.google.com/search?q=%23al6) | Linked lists and LRU | ★★★ Must have | 3 | Ready | 
| [**AL7**](https://www.google.com/search?q=%23al7) | Trees, BST and trie | ★★★ Must have | 3 | Ready | 
| [**AL8**](https://www.google.com/search?q=%23al8) | Heaps and top-K | ★★★ Must have | 3 | Ready | 
| [**AL9**](https://www.google.com/search?q=%23al9) | Graphs | ★★★ Must have | 3 | Ready | 
| [**AL10**](https://www.google.com/search?q=%23al10) | Recursion and backtracking | ★★ Should have | 2 | Ready | 
| [**AL11**](https://www.google.com/search?q=%23al11) | Dynamic programming | ★★ Should have | 3 | Ready | 
| [**AL12**](https://www.google.com/search?q=%23al12) | Greedy and intervals | ★★ Should have | 2 | Ready | 
| [**AL13**](https://www.google.com/search?q=%23al13) | Concurrency problems | ★★★ Must have | 3 | Ready | 
| [**AL14**](https://www.google.com/search?q=%23al14) | Practical tasks (Booking and Adyen style) | ★★★ Must have | 3 | Ready | 
| [AL15](https://www.google.com/search?q=V13-algorithms.md%23al15) | Round playbook and toolkit | ★★★ Must have | 8 | written *(external)* | 
| [**AL16**](https://www.google.com/search?q=%23al16) | Timed simulations | ★★★ Must have | 3 | Ready | 
| [**AL17**](https://www.google.com/search?q=%23al17) | Bit tricks and math | ★ Good to have | 2 | Ready | 
| [**AL18**](https://www.google.com/search?q=%23al18) | Advanced structures | ★ Good to have | 2 | Ready | 
| [**ALQ**](https://www.google.com/search?q=%23alq) | Self-check coding-round quiz | ★★ Should have | 6 | Ready | 

## AL4 · Stacks, queues and monotonic stack (★★★ Must have)

#### AL4.1 · ★★★ · Why should you NEVER use `java.util.Stack`, and how do you solve Bracket Validation, Min-Stack, and Expression Parsers cleanly with `ArrayDeque`?

> **SHORT ANSWER**
>
> **`java.util.Stack` extends `Vector`, synchronizing every `push`/`pop` lock unnecessarily and allowing index-based random insertion (`stack.add(0, x)`) that breaks LIFO invariants!** Always use **`Deque<T> stack = new ArrayDeque<>()`** (`push` / `pop` / `peek` at the front, or `addLast` / `removeLast` / `peekLast`—note `ArrayDeque` forbids `null` elements!). Master two foundational LIFO state patterns: **(1) *Min-Stack*** in $O(1)$ time by storing `(val, currentMin)` immutable `record` pairs on the stack, and **(2) *Basic Calculator / Expression Evaluation*** by pushing deferred previous terms onto the stack whenever `'('` or lower-precedence `+`/`-` operators appear!

**DETAILED ANSWER**

In Java coding interviews, typing `new Stack<>()` is a classic code-quality smell that interviewers notice immediately. Using `ArrayDeque` gives cache-friendly contiguous array speed with zero synchronization tax.

```
import java.util.ArrayDeque;
import java.util.Deque;

public class StackFoundations {

    // 1. O(1) MinStack using an immutable Java 21 Record entry (Zero auxiliary stack sync bugs!)
    public static final class MinStack {
        private record Node(int val, int minSoFar) {}
        private final Deque<Node> stack = new ArrayDeque<>();

        public void push(int val) {
            int nextMin = stack.isEmpty() ? val : Math.min(val, stack.peek().minSoFar());
            stack.push(new Node(val, nextMin));
        }
        public int pop()    { return stack.pop().val(); }
        public int top()    { return stack.peek().val(); }
        public int getMin() { return stack.peek().minSoFar(); }
    }

    // 2. Basic Calculator II ("3 + 2 * 2 - 4 / 2") in O(N) time without parentheses:
    // Defer '+' and '-' onto stack; evaluate '*' and '/' immediately against stack.pop()!
    public static int calculateExpr(String s) {
        Deque<Integer> stack = new ArrayDeque<>();
        int num = 0;
        char prevOp = '+';

        for (int i = 0; i < s.length(); i++) {
            char ch = s.charAt(i);
            if (Character.isDigit(ch)) {
                num = num * 10 + (ch - '0');
            }
            if ((!Character.isDigit(ch) && ch != ' ') || i == s.length() - 1) {
                switch (prevOp) {
                    case '+' -> stack.push(num);
                    case '-' -> stack.push(-num);
                    case '*' -> stack.push(stack.pop() * num);
                    case '/' -> stack.push(stack.pop() / num); // Truncates toward zero in Java!
                }
                prevOp = ch;
                num = 0;
            }
        }
        int sum = 0;
        for (int term : stack) sum += term;
        return sum;
    }

    public static void main(String[] args) {
        MinStack ms = new MinStack();
        ms.push(5); ms.push(2); ms.push(8);
        assert ms.getMin() == 2;
        ms.pop(); ms.pop();
        assert ms.getMin() == 5;
        assert calculateExpr(" 3 + 5 / 2 * 4 - 1 ") == 10;
    }
}

```

*tested: compiled and run on JDK 21+*

**Watch out.** Watch out for `ArrayDeque`'s two sharp edges: **(1) `ArrayDeque` throws `NullPointerException` if you push `null`**, and **(2) pay attention to `push`/`pop` (head) vs `offer`/`poll` (FIFO: `offerLast` + `pollFirst`)** so you never mix stack and queue ends on the same `ArrayDeque`!

**See also:** [AL4.2](https://www.google.com/search?q=%23al4-2) · [AL4.3](https://www.google.com/search?q=%23al4-3)

#### AL4.2 · ★★★ · What is the universal **Monotonic Stack** template (`Next Greater Element`, `Daily Temperatures`, `Largest Rectangle in Histogram`)?

> **SHORT ANSWER**
>
> **Whenever a problem asks for the *nearest element to the left or right that is strictly greater or smaller* than `nums[i]` (or max area bounded by smaller neighbor bars), replace an** $O(N^2)$ **nested scan with an** $O(N)$ ****Monotonic Stack storing array INDICES (not values!)**: each index is pushed at most once and popped at most once (**$2N$ **operations total!).** Maintain a **monotonically decreasing stack** (`nums[stack.peek()] >= current`) so the moment a larger `nums[i]` arrives, every popped smaller index `idx` immediately discovers `i` as its **Next Greater Element**! Maintain a **monotonically increasing stack** to pop taller bars when a shorter boundary bar arrives (*Largest Rectangle in Histogram*).

**DETAILED ANSWER**

Storing **indices** rather than raw values lets you compute *both* distance (`i - prevIdx`, e.g., *Daily Temperatures*) and width (`rightBoundary - leftBoundary - 1`, e.g., *Largest Rectangle in Histogram* & *Trapping Rain Water*).

```
import java.util.ArrayDeque;
import java.util.Deque;

public class MonotonicStackPatterns {

    // Pattern 1: Daily Temperatures / Next Greater Distance — Monotonic Decreasing Stack
    public static int[] dailyTemperatures(int[] temps) {
        int n = temps.length;
        int[] waitDays = new int[n];
        Deque<Integer> stack = new ArrayDeque<>(); // Stores indices with strictly decreasing temps

        for (int i = 0; i < n; i++) {
            while (!stack.isEmpty() && temps[stack.peek()] < temps[i]) {
                int colderIdx = stack.pop();
                waitDays[colderIdx] = i - colderIdx; // 'i' is the first warmer day to the right!
            }
            stack.push(i);
        }
        return waitDays;
    }

    // Pattern 2: Largest Rectangle in Histogram — Monotonic Increasing Stack + Sentinel height 0 at i == n!
    public static int largestRectangleArea(int[] heights) {
        int n = heights.length;
        int maxArea = 0;
        Deque<Integer> stack = new ArrayDeque<>(); // Increasing bar heights

        for (int i = 0; i <= n; i++) {
            int currHeight = (i == n) ? 0 : heights[i]; // Virtual 0-height bar flushes all remaining bars cleanly!
            while (!stack.isEmpty() && heights[stack.peek()] > currHeight) {
                int h = heights[stack.pop()];
                // Left boundary is the new stack.peek() (first bar strictly shorter on the left); right boundary is 'i'!
                int width = stack.isEmpty() ? i : (i - stack.peek() - 1);
                maxArea = Math.max(maxArea, h * width);
            }
            stack.push(i);
        }
        return maxArea;
    }

    public static void main(String[] args) {
        assert java.util.Arrays.equals(
                dailyTemperatures(new int[]{73, 74, 75, 71, 69, 72, 76, 73}),
                new int[]{1, 1, 4, 2, 1, 1, 0, 0});
        assert largestRectangleArea(new int[]{2, 1, 5, 6, 2, 3}) == 10;
    }
}

```

*tested: compiled and run*

**Watch out.** Notice the **`i == n` virtual `0`-height sentinel trick** in `largestRectangleArea`: without it, ascending inputs like `[2, 4, 6]` never pop during the main loop, forcing a messy duplicated post-loop `while (!stack.isEmpty())` block where off-by-one width bugs frequently hide!

**See also:** [AL4.1](https://www.google.com/search?q=%23al4-1) · [AL4.3](https://www.google.com/search?q=%23al4-3)

#### AL4.3 · ★★★ · How does a **Monotonic Deque** find the Sliding Window Maximum/Minimum in $O(N)$ (and beat a $O(N \log K)$ Heap)?

> **SHORT ANSWER**
>
> **A `PriorityQueue` (Heap) struggles with sliding windows because removing an outgoing element `nums[i - k]` that isn't at the heap top takes** $O(K)$ **linear search (or lazy deletion bloating the heap to** $O(N \log N)$**).** A **Monotonic Decreasing `ArrayDeque<Integer>` of indices** solves *Sliding Window Maximum* in strict $O(N)$ **time (**$O(K)$ **space)**: **(1)** evict expired front index if `dq.peekFirst() <= i - k`, **(2)** pop all tail indices `dq.peekLast()` whose values are `<= nums[i]` (because `nums[i]` is *both newer and larger*, those older smaller elements can *never* be a future window maximum!), **(3)** `dq.addLast(i)`, and **(4)** read `nums[dq.peekFirst()]`!

**DETAILED ANSWER**

Monotonic Deque also unlocks **Shortest/Longest Subarray with Sum** $\ge K$ **with Negative Numbers** (where standard two-pointer sliding windows break because negative numbers violate prefix-sum monotonicity!) and **Jump Game VI** ($O(N)$ DP optimization).

```
import java.util.ArrayDeque;
import java.util.Deque;

public class MonotonicDequeDemo {

    public static int[] maxSlidingWindow(int[] nums, int k) {
        if (nums.length == 0 || k <= 0) return new int[0];
        int n = nums.length;
        int[] out = new int[n - k + 1];
        Deque<Integer> dq = new ArrayDeque<>(); // Decreasing values: front is always window max!

        for (int i = 0; i < n; i++) {
            // 1. Evict index that just slid out of the left edge [i - k + 1 .. i]
            if (!dq.isEmpty() && dq.peekFirst() <= i - k) {
                dq.pollFirst();
            }
            // 2. Pop dominated smaller/equal elements from the back
            while (!dq.isEmpty() && nums[dq.peekLast()] <= nums[i]) {
                dq.pollLast();
            }
            // 3. Push current index; once first full window forms (i >= k - 1), front is max!
            dq.addLast(i);
            if (i >= k - 1) {
                out[i - k + 1] = nums[dq.peekFirst()];
            }
        }
        return out;
    }

    public static void main(String[] args) {
        int[] res = maxSlidingWindow(new int[]{1, 3, -1, -3, 5, 3, 6, 7}, 3);
        assert java.util.Arrays.equals(res, new int[]{3, 3, 5, 5, 6, 7});
    }
}

```

*tested: compiled and run*

**Watch out.** If the interviewer follows up with *"Now support arbitrary stream queries for **both** `windowMax()` and `windowMedian()`,"* recognize the boundary immediately: Monotonic Deque handles `max`/`min` in $O(1)$ amortized, whereas `median` requires the **Two-Heaps + Lazy Deletion** pattern ([AL8.2](https://www.google.com/search?q=%23al8-2))!

**See also:** [AL4.2](https://www.google.com/search?q=%23al4-2) · [AL8.2](https://www.google.com/search?q=%23al8-2)

## AL5 · Binary search, including search on the answer (★★★ Must have)

#### AL5.1 · ★★★ · How do you write **Zero-Off-By-One Binary Search** (`lower_bound` / `upper_bound` monotonic predicate template) that never infinite-loops or overflows?

> **SHORT ANSWER**
>
> **Stop memorizing three fragile flavors of `while (lo <= hi)` vs `lo < hi` vs `hi = mid - 1`—model every binary search as finding the **exact boundary point where a monotonic boolean predicate flips from `false` to `true`** (`[F, F, F, T, T, T]`) over the half-open search space `[lo, hi)` (`lo = 0, hi = n`)!** Using `int mid = lo + ((hi - lo) >>> 1)` (immune to `(lo + hi)` 32-bit signed integer overflow!): if `predicate(mid)` is `true`, set `hi = mid` (`mid` might be the first `true`); else set `lo = mid + 1` (`mid` is definitely `false`). When `while (lo < hi)` finishes, `lo == hi` is guaranteed to be the **first index where `predicate` is `true`** (or `n` if all are `false`)!

**DETAILED ANSWER**

Watch how **one single 8-line template** solves exact search, `lowerBound` (first $\ge target$), `upperBound` (first $> target$), count of duplicates (`upperBound - lowerBound`), and `firstBadVersion` with **zero infinite-loop risk**:

```
import java.util.function.IntPredicate;

public class UnifiedBinarySearch {

    // Finds smallest x in [lo, hi) such that predicate.test(x) is TRUE (returns hi if none is TRUE)
    public static int firstTrue(int lo, int hi, IntPredicate predicate) {
        while (lo < hi) {
            int mid = lo + ((hi - lo) >>> 1); // Overflow-safe midpoint!
            if (predicate.test(mid)) {
                hi = mid;       // Keep mid in candidate space [lo, mid)
            } else {
                lo = mid + 1;   // Discard mid -> [mid + 1, hi)
            }
        }
        return lo;
    }

    public static int lowerBound(int[] nums, int target) { // First index with nums[i] >= target
        return firstTrue(0, nums.length, i -> nums[i] >= target);
    }

    public static int upperBound(int[] nums, int target) { // First index with nums[i] > target
        return firstTrue(0, nums.length, i -> nums[i] > target);
    }

    public static void main(String[] args) {
        int[] arr = {10, 20, 20, 20, 30, 40};
        int first20 = lowerBound(arr, 20);
        int after20 = upperBound(arr, 20);
        assert first20 == 1 && after20 == 4;
        assert (after20 - first20) == 3; // Exact count of 20s in O(log N)!
        assert lowerBound(arr, 99) == arr.length; // Insertion index at end
    }
}

```

*tested: compiled and run*

**Why `(lo + hi) / 2` Is Still Tested as a Bug:**
When `lo = 1_500_000_000` and `hi = 1_800_000_000`, `lo + hi` overflows `Integer.MAX_VALUE` (`2,147,483,647`) into negative `-994,967,296`, crashing immediately with `ArrayIndexOutOfBoundsException`! That exact bug lurked undetected inside `java.util.Arrays.binarySearch` in the JDK for 9 years until Joshua Bloch patched it with `(lo + hi) >>> 1`!

**Watch out.** If you instead need the **LAST `true`** in `[T, T, T, F, F]`, don't invent a fragile `mid = (lo + hi + 1) / 2` ceiling midpoint—simply find `firstTrue(lo, hi, x -> !isTrue(x)) - 1`! Reusing one rock-solid invariant eliminates off-by-one bugs under 35-minute clock stress.

**See also:** [AL5.2](https://www.google.com/search?q=%23al5-2) · [AL5.3](https://www.google.com/search?q=%23al5-3)

#### AL5.2 · ★★★ · How do you recognize and solve **"Binary Search on the Answer"** (*Koko Eating Bananas*, *Capacity to Ship Packages Within* $D$ *Days*, *Split Array Largest Sum*)?

> **SHORT ANSWER**
>
> **Suspect *Binary Search on the Answer* whenever a problem asks to *"minimize the maximum"* or *"maximize the minimum"* resource/rate/capacity** $X$**, AND checking *"Is capacity*** $X$ ***sufficient?"*** **is a fast** $O(N)$ **greedy boolean function `canFinish(X)` that is monotonic (`if X works, X + 1 definitely works`)!** Instead of searching an input array, binary-search the **value range `[minPossibleAnswer, maxPossibleAnswer]`** in $O(N \cdot \log(\text{Max} - \text{Min}))$ time—turning brutal-looking DP problems like *Split Array Largest Sum* into a 15-line greedy predicate + binary search!

**DETAILED ANSWER**

Check the two conditions on *Capacity to Ship Packages Within* $D$ *Days* (ordered packages `weights[]`, must ship in order using $\le D$ days, find minimum ship weight capacity $C$):

1. **Tight Bounds:** Minimum conceivable capacity `lo = max(weights)` (must carry the single heaviest box!); maximum needed capacity `hi = sum(weights)` (carry everything in 1 day!).

2. **Monotonic** $O(N)$ **Feasibility Check:** Pack boxes greedily day-by-day up to capacity `C`; if `daysNeeded <= D`, `C` is feasible (`true`)!

```
public class BinarySearchOnAnswer {

    public static int shipWithinDays(int[] weights, int maxDays) {
        int lo = 0, hi = 0;
        for (int w : weights) {
            lo = Math.max(lo, w);
            hi += w;
        }
        // Binary search in [lo, hi] for the smallest capacity C where canShip(C) is true!
        while (lo < hi) {
            int midCap = lo + ((hi - lo) >>> 1);
            if (canShip(weights, maxDays, midCap)) {
                hi = midCap;
            } else {
                lo = midCap + 1;
            }
        }
        return lo;
    }

    private static boolean canShip(int[] weights, int maxDays, int capacity) {
        int daysUsed = 1, currentLoad = 0;
        for (int w : weights) {
            if (currentLoad + w > capacity) {
                daysUsed++;
                currentLoad = 0;
                if (daysUsed > maxDays) return false; // Early exit optimization!
            }
            currentLoad += w;
        }
        return true;
    }

    public static void main(String[] args) {
        assert shipWithinDays(new int[]{1, 2, 3, 4, 5, 6, 7, 8, 9, 10}, 5) == 15;
    }
}

```

*tested: compiled and run*

**Watch out.** Watch integer division ceilings inside `canFinish` predicates (like *Koko Eating Bananas*: hours to eat pile `p` at speed `k` is $\lceil p / k \rceil$): never use floating-point `(int) Math.ceil((double) p / k)` on `long` values (loses precision above $2^{53}$!)—always write pure integer ceiling arithmetic **`(p + k - 1) / k`** (or `1 + (p - 1) / k` to avoid `p + k` overflow)!

**See also:** [AL5.1](https://www.google.com/search?q=%23al5-1) · [AL5.3](https://www.google.com/search?q=%23al5-3)

#### AL5.3 · ★★ · How do you modify Binary Search for **Rotated Sorted Arrays** and **Time-Based Key-Value Stores**?

> **SHORT ANSWER**
>
> **In a *Rotated Sorted Array* (`[4, 5, 6, 7, 0, 1, 2]`), cutting at `mid` guarantees that **at least ONE of the two halves `[lo..mid]` or `[mid..hi]` is strictly sorted**: test whether `nums[lo] <= nums[mid]` (left half is sorted) and check if `target` falls inside that sorted range `[nums[lo], nums[mid])`; if yes, go left, otherwise go right!** In systems problems like **`TimeMap` (`set(key, val, timestamp)` / `get(key, timestamp)`)**, store `Map<String, List<TimedValue>>` (when timestamps arrive strictly increasing, `add` is $O(1)$!) and binary-search the list for the **largest `entry.ts <= queryTs`** (`upperBound - 1`) in $O(\log N)$!

**DETAILED ANSWER**

`TimeMap` is one of the top practical DSA questions at **Booking.com, Adyen, Uber, and Databricks** because it models versioned FX rates, feature flags, and MVCC database snapshots directly:

```
import java.util.*;

public class ModifiedBinarySearch {

    // 1. Search in Rotated Sorted Array (Distinct values) — O(log N)
    public static int searchRotated(int[] nums, int target) {
        int lo = 0, hi = nums.length - 1;
        while (lo <= hi) {
            int mid = lo + ((hi - lo) >>> 1);
            if (nums[mid] == target) return mid;

            if (nums[lo] <= nums[mid]) { // Left half [lo..mid] is unbroken sorted!
                if (nums[lo] <= target && target < nums[mid]) hi = mid - 1;
                else lo = mid + 1;
            } else {                     // Right half [mid..hi] is unbroken sorted!
                if (nums[mid] < target && target <= nums[hi]) lo = mid + 1;
                else hi = mid - 1;
            }
        }
        return -1;
    }

    // 2. Versioned Time-Based KV Store (MVCC / Historical FX Rate Lookup)
    public static final class TimeMap {
        private record Entry(int ts, String val) {}
        private final Map<String, List<Entry>> store = new HashMap<>();

        // Assumes timestamps per key arrive monotonically non-decreasing (O(1) append; else TreeMap floorEntry!)
        public void set(String key, String value, int timestamp) {
            store.computeIfAbsent(key, _ -> new ArrayList<>()).add(new Entry(timestamp, value));
        }

        public String get(String key, int timestamp) {
            List<Entry> history = store.get(key);
            if (history == null || history.getFirst().ts() > timestamp) return "";

            // Find first index with entry.ts > timestamp (upperBound), then step back 1!
            int lo = 0, hi = history.size();
            while (lo < hi) {
                int mid = lo + ((hi - lo) >>> 1);
                if (history.get(mid).ts() > timestamp) hi = mid;
                else lo = mid + 1;
            }
            return history.get(lo - 1).val();
        }
    }

    public static void main(String[] args) {
        assert searchRotated(new int[]{4, 5, 6, 7, 0, 1, 2}, 0) == 4;
        TimeMap fx = new TimeMap();
        fx.set("EUR_INR", "89.50", 10);
        fx.set("EUR_INR", "90.10", 20);
        assert fx.get("EUR_INR", 15).equals("89.50") && fx.get("EUR_INR", 25).equals("90.10");
        assert fx.get("EUR_INR", 5).isEmpty();
    }
}

```

*tested: compiled and run*

**Watch out.** In `TimeMap`, proactively tell the interviewer: *"If `set()` timestamps are monotonically increasing (like real wall-clock event logs), `ArrayList` + binary search beats `TreeMap` in both RAM (`3x` less pointer overhead) and CPU cache locality; if out-of-order historical backfills are allowed, I switch the value to `NavigableMap<Integer, String>` (`TreeMap.floorEntry(timestamp)` in* $O(\log N)$*)!"*

**See also:** [AL5.1](https://www.google.com/search?q=%23al5-1) · [AL14.1](https://www.google.com/search?q=%23al14-1)

## AL6 · Linked lists and LRU (★★★ Must have)

#### AL6.1 · ★★★ · Master the 4 Core **Pointer-Manipulation Primitives** (`Dummy Sentinel Head`, `In-Place Reverse`, `Fast/Slow Floyd Cycle & Midpoint`, `Reverse in K-Groups`)!

> **SHORT ANSWER**
>
> **90% of Singly Linked List bugs happen when the head node itself changes or deletes (`NullPointerException` on empty/1-node lists)—always allocate a stack-trivial **`ListNode dummy = new ListNode(0, head)`** whenever the head might move!** Combine three zero-allocation $O(1)$-space primitives: **(1) 3-pointer Iterative Reversal** (`prev, curr, next`), **(2) Fast & Slow Tortoise-Hare Pointers** (`slow = slow.next; fast = fast.next.next`—finds exact midpoint, $k$-th from end, or cycle entry point via Floyd's algorithm!), and **(3) Splice/Merge** (allowing *Reorder List*, *Palindrome Linked List*, and *Reverse Nodes in* $k$*-Group* to snap together like Lego bricks!).

**DETAILED ANSWER**

Never use recursive linked-list reversal in production/interviews on lists of length $10^5$—recursion consumes $O(N)$ call-stack frames and blows `StackOverflowError`, whereas iterative 3-pointer reversal uses strictly $O(1)$ **space**:

```
public class LinkedListPrimitives {
    public static class ListNode {
        int val; ListNode next;
        ListNode(int val) { this.val = val; }
        ListNode(int val, ListNode next) { this.val = val; this.next = next; }
    }

    // Primitive 1: Iterative O(1)-space Reversal
    public static ListNode reverse(ListNode head) {
        ListNode prev = null, curr = head;
        while (curr != null) {
            ListNode nextTemp = curr.next;
            curr.next = prev;
            prev = curr;
            curr = nextTemp;
        }
        return prev;
    }

    // Primitive 2: Floyd's Cycle Entry Detection — O(N) time, O(1) space!
    // Math proof: Distance(head -> entry) == Distance(meetingPoint -> entry) modulo cycle length!
    public static ListNode detectCycleEntry(ListNode head) {
        ListNode slow = head, fast = head;
        while (fast != null && fast.next != null) {
            slow = slow.next;
            fast = fast.next.next;
            if (slow == fast) {
                ListNode finder = head;
                while (finder != slow) {
                    finder = finder.next;
                    slow = slow.next;
                }
                return finder;
            }
        }
        return null;
    }

    // Primitive 3: Reverse Nodes in K-Group using Dummy Sentinel — O(N) time, O(1) space!
    public static ListNode reverseKGroup(ListNode head, int k) {
        ListNode dummy = new ListNode(0, head);
        ListNode groupPrev = dummy;

        while (true) {
            ListNode kth = groupPrev;
            for (int i = 0; i < k && kth != null; i++) kth = kth.next;
            if (kth == null) break; // Fewer than k nodes left -> leave untouched!

            ListNode groupNext = kth.next;
            // Reverse [groupPrev.next .. kth], pointing first node's new .next straight to groupNext!
            ListNode prev = groupNext, curr = groupPrev.next;
            while (curr != groupNext) {
                ListNode tmp = curr.next;
                curr.next = prev;
                prev = curr;
                curr = tmp;
            }
            ListNode newGroupTail = groupPrev.next;
            groupPrev.next = kth;
            groupPrev = newGroupTail;
        }
        return dummy.next;
    }

    public static void main(String[] args) {
        ListNode list = new ListNode(1, new ListNode(2, new ListNode(3, new ListNode(4, new ListNode(5)))));
        ListNode rev2 = reverseKGroup(list, 2); // Expect: 2 -> 1 -> 4 -> 3 -> 5
        assert rev2.val == 2 && rev2.next.val == 1 && rev2.next.next.val == 4 && rev2.next.next.next.next.val == 5;
    }
}

```

*tested: compiled and run*

**Watch out.** Whenever splitting a list in half at the midpoint (for *Merge Sort on Linked List* or *Reorder List*), remember to **sever the tail of the first half (`mid.next = null`)**—forgetting that single line creates an infinite pointer cycle between the two halves!

**See also:** [AL6.2](https://www.google.com/search?q=%23al6-2) · [AL6.3](https://www.google.com/search?q=%23al6-3)

#### AL6.2 · ★★★ · Design and implement an $O(1)$ **LRU Cache** from scratch (Doubly-Linked Sentinel Ring + `HashMap`), and compare it with Java's `LinkedHashMap`!

> **SHORT ANSWER**
>
> **An** $O(1)$ **`get` and `put` LRU Cache combines a **`HashMap<K, Node>`** (for** $O(1)$ **lookup by key) with an intrusive **Doubly-Linked List bounded by permanent `head` and `tail` dummy sentinels** (for** $O(1)$ **`unlink(node)` and `insertAfterHead(node)` without a single `if (node.prev == null)` null check!).** Always store **`key` inside `Node`** as well as `value` so when evicting `tail.prev`, you know which key to `map.remove(lru.key)` in $O(1)$! Know *both*: in a DSA round, implement the doubly-linked nodes explicitly; in a practical machine-coding round, show you also know Java's 5-line `LinkedHashMap(cap, 0.75f, true)` (`accessOrder = true` + `removeEldestEntry`)!

**DETAILED ANSWER**

Using **two permanent sentinel nodes (`head <-> ... <-> tail`)** eliminates 100% of null-pointer edge cases on empty lists, 1-element lists, and head/tail swaps—turning a notoriously bug-prone 90-line interview struggle into a rock-solid 35-line implementation:

```
import java.util.HashMap;
import java.util.Map;

public final class LruCache {
    private static final class Node {
        final int key;
        int value;
        Node prev, next;
        Node(int key, int value) { this.key = key; this.value = value; }
    }

    private final int capacity;
    private final Map<Integer, Node> map;
    private final Node head = new Node(0, 0); // Most Recently Used sits at head.next
    private final Node tail = new Node(0, 0); // Least Recently Used sits at tail.prev

    public LruCache(int capacity) {
        if (capacity <= 0) throw new IllegalArgumentException("capacity must be > 0");
        this.capacity = capacity;
        this.map = HashMap.newHashMap(capacity);
        head.next = tail;
        tail.prev = head;
    }

    public int get(int key) {
        Node node = map.get(key);
        if (node == null) return -1;
        moveToFront(node);
        return node.value;
    }

    public void put(int key, int value) {
        Node existing = map.get(key);
        if (existing != null) {
            existing.value = value;
            moveToFront(existing);
            return;
        }
        if (map.size() == capacity) {
            Node lru = tail.prev;
            unlink(lru);
            map.remove(lru.key); // Why Node MUST store 'key'!
        }
        Node fresh = new Node(key, value);
        insertAfterHead(fresh);
        map.put(key, fresh);
    }

    private void moveToFront(Node node) {
        unlink(node);
        insertAfterHead(node);
    }

    private static void unlink(Node node) {
        node.prev.next = node.next;
        node.next.prev = node.prev;
    }

    private void insertAfterHead(Node node) {
        node.next = head.next;
        node.prev = head;
        head.next.prev = node;
        head.next = node;
    }

    public static void main(String[] args) {
        LruCache cache = new LruCache(2);
        cache.put(1, 10); cache.put(2, 20);
        assert cache.get(1) == 10;       // 1 becomes MRU; 2 is now LRU
        cache.put(3, 30);                // Evicts 2
        assert cache.get(2) == -1 && cache.get(3) == 30;
    }
}

```

*tested: compiled and run on JDK 21+*

**Common Senior Follow-Up: *"How do you make this LRU Cache thread-safe at `200,000 QPS` without a single global lock?"***

* *Naive:* `ReentrantLock` around `get` and `put` (even `get` mutates `prev`/`next` pointers, so `ReentrantReadWriteLock` **cannot** use a shared `readLock()` for `get()`!).

* *Production (`Caffeine` / Sharded LRU):* **(1)** Shard the keyspace across 16 or 64 independent `LruSegment` instances (`hash(key) & 63`), AND **(2)** do what **Caffeine** does: buffer read-access hits into a **lock-free ring buffer**, draining pointer promotions asynchronously in batches rather than locking the doubly-linked list on every single cache hit!

**Watch out.** Explaining *why* `ReadWriteLock.readLock()` **fails on `LRU.get()`** (*"Because `get()` mutates doubly-linked list `prev`/`next` pointers to promote the entry to MRU!"*) is a classic senior Java follow-up trap.

**See also:** [AL6.1](https://www.google.com/search?q=%23al6-1) · [AL6.3](https://www.google.com/search?q=%23al6-3) · [AL13.2](https://www.google.com/search?q=%23al13-2)

#### AL6.3 · ★★ · How do you extend `LRU` to an $O(1)$ **LFU Cache** (*Least Frequently Used*) or **TTL-Expiring LRU Cache**?

> **SHORT ANSWER**
>
> **For an** $O(1)$ ****LFU Cache** (evict lowest access frequency `freq`, breaking ties by LRU!), maintain **two `HashMap`s + `int minFreq`**: `keyToNode` (`Map<K, Node>`) and `freqToList` (`Map<Integer, DoublyLinkedList>` bucketing all keys currently at frequency** $f$ **in LRU order!).** On `get(k)`, move `node` from `freqToList[f]` into `freqToList[f + 1]`; if `f == minFreq` and `freqToList[f]` just became empty, increment `minFreq++` in $O(1)$! On `put` of a brand-new key when full, evict `freqToList[minFreq].removeLruTail()` and reset `minFreq = 1`!

**DETAILED ANSWER**

Many candidates panic on LFU and propose a `PriorityQueue` ($O(\log N)$ or broken $O(N)$ frequency updates!). Recognizing that **frequency only ever changes by** $+1$ **per operation** lets `minFreq` track the exact minimum bucket in $O(1)$ **without a heap**:

* **State Invariants for** $O(1)$ **LFU:**

  1. `Map<Integer, Node> nodes`: `Node` holds `(key, val, freq, prev, next)`.

  2. `Map<Integer, DoublyLinkedList> freqBuckets`: Each frequency integer maps to its own sentinel-ring doubly-linked list (`MRU` at head, `LRU` at tail).

  3. `int minFreq`:

     * Whenever `get(existingKey)` or `put(existingKey, newVal)` promotes a node from `freq = f` to `f + 1`: unlink from `freqBuckets.get(f)`. If `freqBuckets.get(f).isEmpty()` **and `minFreq == f`**, set **`minFreq = f + 1`**!

     * Whenever `put(brandNewKey, val)` inserts a new node: first evict `freqBuckets.get(minFreq).popTail()` if `nodes.size() == capacity`, then insert `brandNewNode` into `freqBuckets.get(1)` and set **`minFreq = 1`**!

* **Adding Lazy + Proactive TTL Expiry (`LRU + TTL`):**

  1. Store `long expiresAtNanos` on each `Node` (using injected `LongSupplier nanoClock` for deterministic tests!).

  2. **Lazy Check on `get(key)`:** If `clock.getAsLong() >= node.expiresAtNanos`, unlink `node`, remove from `map`, and return `-1`!

  3. **Fixed-TTL Optimization:** If all entries share the *same* fixed TTL (e.g., `60s`), write-expiry order is already strictly monotonic in an insertion-ordered `expiryHead <-> expiryTail` list (`O(1)` tail check on `put`)! If entries carry *arbitrary* per-key TTLs, avoid scanning everything—either pair with a secondary lazy min-heap / timing wheel or sample 5 random keys on `put` (Redis's exact probabilistic active-expiry algorithm!).

**Watch out.** Mentioning **Redis's probabilistic active-expiry sampling + lazy `get` expiry** when discussing arbitrary-TTL caches connects DSA directly to real distributed-systems internals.

**See also:** [AL6.2](https://www.google.com/search?q=%23al6-2) · [AL8.1](https://www.google.com/search?q=%23al8-1)

## AL7 · Trees, BST and trie (★★★ Must have)

#### AL7.1 · ★★★ · Contrast Recursive Bottom-Up Tree DP (`Diameter`, `Max Path Sum`, `LCA`) with Level-Order BFS, and prevent the BST "Local Check Only" validation trap!

> **SHORT ANSWER**
>
> **For Binary Tree path/structure problems (*Diameter*, *Binary Tree Maximum Path Sum*, *Balanced Height*, *Lowest Common Ancestor*), separate **two distinct values** at every node: (1) what the recursive helper *returns upward to its parent* (a single downward branch `node.val + max(0, max(left, right))`), vs (2) the *split-arch candidate touching `left + node + right`* used to update a global/holder best answer!** When **Validating a Binary Search Tree (`isValidBST`)**, checking only `node.left.val < node.val < node.right.val` is a **classic bug** (allows a deep node `99` inside the left subtree of root `50`!)—always pass strict **`(Long minExclusive, Long maxExclusive)` bounds** (`null` for $-\infty / +\infty$ so `Integer.MIN_VALUE` / `MAX_VALUE` edge test cases never fail!).

**DETAILED ANSWER**

Study these three clean, bug-free recursive & BFS templates—together they solve over 30 LeetCode Medium/Hard tree questions:

```
import java.util.*;

public class TreePatterns {
    public static class TreeNode {
        int val; TreeNode left, right;
        TreeNode(int val) { this.val = val; }
        TreeNode(int val, TreeNode l, TreeNode r) { this.val = val; this.left = l; this.right = r; }
    }

    // 1. Validate BST safely even when node.val == Integer.MIN_VALUE or Integer.MAX_VALUE!
    public static boolean isValidBST(TreeNode root) {
        return validate(root, null, null);
    }
    private static boolean validate(TreeNode node, Integer minExcl, Integer maxExcl) {
        if (node == null) return true;
        if ((minExcl != null && node.val <= minExcl) || (maxExcl != null && node.val >= maxExcl)) {
            return false;
        }
        return validate(node.left, minExcl, node.val) && validate(node.right, node.val, maxExcl);
    }

    // 2. Binary Tree Maximum Path Sum (LC 124 Hard) — O(N) time, O(H) stack!
    public static int maxPathSum(TreeNode root) {
        int[] best = {Integer.MIN_VALUE};
        maxDownwardGain(root, best);
        return best[0];
    }
    private static int maxDownwardGain(TreeNode node, int[] best) {
        if (node == null) return 0;
        int leftGain  = Math.max(0, maxDownwardGain(node.left, best));  // Clamp negative subtrees to 0!
        int rightGain = Math.max(0, maxDownwardGain(node.right, best));
        best[0] = Math.max(best[0], node.val + leftGain + rightGain);   // Arch splitting at 'node'
        return node.val + Math.max(leftGain, rightGain);                // Single branch returned to parent!
    }

    // 3. Lowest Common Ancestor (LCA) in 6 lines — O(N) time, O(H) stack!
    public static TreeNode lowestCommonAncestor(TreeNode root, TreeNode p, TreeNode q) {
        if (root == null || root == p || root == q) return root;
        TreeNode left  = lowestCommonAncestor(root.left, p, q);
        TreeNode right = lowestCommonAncestor(root.right, p, q);
        if (left != null && right != null) return root; // p and q found on opposite sides -> root is LCA!
        return (left != null) ? left : right;
    }

    public static void main(String[] args) {
        assert isValidBST(new TreeNode(Integer.MIN_VALUE, null, new TreeNode(Integer.MAX_VALUE)));
        TreeNode t = new TreeNode(-10, new TreeNode(9), new TreeNode(20, new TreeNode(15), new TreeNode(7)));
        assert maxPathSum(t) == 42; // 15 -> 20 -> 7
    }
}

```

*tested: compiled and run*

**Watch out.** Two instant edge-case checks to voice out loud in every Tree round:

1. **In `lowestCommonAncestor`:** Ask *"Are both `p` and `q` guaranteed to exist in the tree?"* (The classic 6-line shortcut short-circuits as soon as it sees `p`, so if `q` isn't in the tree at all, it falsely returns `p` instead of `null`! If existence isn't guaranteed, count matches in post-order first!).

2. **Skewed Tree Stack Overflow:** On degenerate $N = 100,000$ linked-list-shaped trees ($H = N$), JVM recursion hits `StackOverflowError` around depth $\sim 8,000$—mention converting DFS to an explicit `ArrayDeque<TreeNode>` stack if $H$ can be unbounded!

**See also:** [AL7.2](https://www.google.com/search?q=%23al7-2) · [AL7.3](https://www.google.com/search?q=%23al7-3)

#### AL7.2 · ★★★ · How do you leverage **BST In-Order Sorted Properties** and `TreeMap` / `TreeSet` (`floor`, `ceiling`, `subMap`) in Java coding rounds?

> **SHORT ANSWER**
>
> **An in-order traversal (`Left -> Node -> Right`) of a BST visits keys in strictly ascending sorted order—letting you solve *Kth Smallest Element in a BST* in** $O(H + K)$ **time via an iterative explicit stack without visiting the rest of the tree, and *LCA of a BST* in** $O(H)$ **time &** $O(1)$ **space by simply walking down until `p` and `q` split across `curr.val`!** Even better, Java's Red-Black-Tree-backed **`TreeSet<E>`** and **`TreeMap<K, V>`** give you a self-balancing BST out of the box with $O(\log N)$ **`floorKey` (**$\le x$**)**, **`lowerKey` (**$< x$**)**, **`ceilingKey` (**$\ge x$**)**, **`higherKey` (**$> x$**)**, and **`subMap` range views**—making *My Calendar (Interval Overlap Booking)* and *Stock Price Fluctuation* trivial 10-line solutions!

**DETAILED ANSWER**

Python lacks a built-in balanced BST in its standard library, giving **Java developers a huge unfair advantage** on dynamic ordered-interval and range-query problems via `TreeMap` and `TreeSet`!

```
import java.util.*;

public class BstAndTreeMapPower {

    // 1. Kth Smallest in BST (1-indexed) using Iterative In-Order Stack — stops immediately at K! O(H + K)
    public static int kthSmallest(TreePatterns.TreeNode root, int k) {
        Deque<TreePatterns.TreeNode> stack = new ArrayDeque<>();
        TreePatterns.TreeNode curr = root;
        while (curr != null || !stack.isEmpty()) {
            while (curr != null) {
                stack.push(curr);
                curr = curr.left;
            }
            curr = stack.pop();
            if (--k == 0) return curr.val;
            curr = curr.right;
        }
        throw new IllegalArgumentException("k exceeds tree size");
    }

    // 2. Dynamic Non-Overlapping Room Booking ("My Calendar I" — Booking.com classic!) in O(log N) per book()!
    public static final class RoomCalendar {
        // Maps start_time -> end_time of confirmed non-overlapping half-open bookings [start, end)
        private final NavigableMap<Integer, Integer> bookings = new TreeMap<>();

        public boolean book(int start, int end) {
            var prev = bookings.floorEntry(start);   // Latest booking starting <= 'start'
            if (prev != null && prev.getValue() > start) return false; // Overlaps on left!

            var next = bookings.ceilingEntry(start); // Earliest booking starting >= 'start'
            if (next != null && next.getKey() < end) return false;     // Overlaps on right!

            bookings.put(start, end);
            return true;
        }
    }

    public static void main(String[] args) {
        RoomCalendar cal = new RoomCalendar();
        assert cal.book(10, 20);
        assert !cal.book(15, 25); // Conflict!
        assert cal.book(20, 30);  // Half-open [10,20) and [20,30) touch cleanly without conflict!
    }
}

```

*tested: compiled and run*

**Watch out.** Never write `new TreeSet<>((a, b) -> a.score() - b.score())` for two fatal reasons:

1. **Subtraction Overflow (`Integer.MIN_VALUE - 5` overflows positive!)** — always use **`Integer.compare(a.score(), b.score())`** or `Comparator.comparingInt(...)`!

2. **Duplicate Tie Destruction in `TreeSet`!** `TreeSet` determines element uniqueness using `compare(a, b) == 0` (**NOT `equals()`!**). If two distinct players have `score == 100` and your comparator only compares `score`, **`TreeSet.add(player2)` returns `false` and silently drops Player 2**! Always break ties on a unique ID field: `Comparator.comparingInt(Player::score).thenComparing(Player::id)`!

**See also:** [AL7.1](https://www.google.com/search?q=%23al7-1) · [AL12.2](https://www.google.com/search?q=%23al12-2) · [AL14.1](https://www.google.com/search?q=%23al14-1)

#### AL7.3 · ★★★ · When and how do you implement a **Prefix Trie** (`startsWith`, Wildcard `.` Search, and Pruning `Word Search II` on a 2D Board)?

> **SHORT ANSWER**
>
> **A `Trie` stores strings character-by-character along shared prefix paths so prefix lookups (`startsWith(p)`), Longest-Prefix Routing (IP CIDR / BIN card-prefix routing at Adyen!), and simultaneously matching 10,000 dictionary words during a 2D Grid DFS (*Word Search II*) run in** $O(L)$ ****time independent of dictionary size**** $W$**!** Use a fixed `TrieNode[26]` array (`ch - 'a'`) when restricted to lowercase ASCII (`5x` faster and lower GC overhead than `HashMap<Character, TrieNode>`!), or `HashMap<Integer, TrieNode>` for arbitrary Unicode / digits.

**DETAILED ANSWER**

Look at how storing `String matchedWord` directly on terminal `TrieNode`s (and nulling it out on first discovery + pruning empty leaf nodes!) makes *Word Search II* and **Adyen Card-BIN Longest-Prefix Match** ultra-clean:

```
public final class PrefixTrie {
    private static final class Node {
        final Node[] children = new Node[26];
        boolean isWord;
        String value; // Optional payload for Longest-Prefix Match routing!
    }

    private final Node root = new Node();

    public void insert(String word, String payload) {
        Node curr = root;
        for (int i = 0; i < word.length(); i++) {
            int idx = word.charAt(i) - 'a';
            if (curr.children[idx] == null) curr.children[idx] = new Node();
            curr = curr.children[idx];
        }
        curr.isWord = true;
        curr.value = payload;
    }

    public boolean startsWith(String prefix) {
        return walk(prefix) != null;
    }

    // Returns payload of the LONGEST registered prefix matching 'input' in O(L) time!
    public String longestPrefixMatch(String input) {
        Node curr = root;
        String bestMatch = null;
        for (int i = 0; i < input.length(); i++) {
            int idx = input.charAt(i) - 'a';
            if (idx < 0 || idx >= 26 || curr.children[idx] == null) break;
            curr = curr.children[idx];
            if (curr.isWord) bestMatch = curr.value;
        }
        return bestMatch;
    }

    private Node walk(String s) {
        Node curr = root;
        for (int i = 0; i < s.length(); i++) {
            int idx = s.charAt(i) - 'a';
            if (idx < 0 || idx >= 26 || curr.children[idx] == null) return null;
            curr = curr.children[idx];
        }
        return curr;
    }

    public static void main(String[] args) {
        PrefixTrie router = new PrefixTrie();
        router.insert("eu", "DEFAULT_EU_ACQUIRER");
        router.insert("eunl", "IDEAL_NL_ACQUIRER");
        assert "IDEAL_NL_ACQUIRER".equals(router.longestPrefixMatch("eunlamsterdam"));
        assert "DEFAULT_EU_ACQUIRER".equals(router.longestPrefixMatch("eudeberlin"));
    }
}

```

*tested: compiled and run*

**Watch out.** In **Adyen** interviews, **Longest-Prefix Matching on 6-to-8 digit Credit Card IIN/BIN ranges** (using `Node[10]` indexed by `ch - '0'`) is a signature real-world domain question—being able to code a 20-line digit Trie (`longestPrefixMatch`) in 4 minutes flat is pure gold!

**See also:** [AL7.1](https://www.google.com/search?q=%23al7-1) · [AL10.1](https://www.google.com/search?q=%23al10-1) · [AL14.2](https://www.google.com/search?q=%23al14-2)

## AL8 · Heaps and top-K (★★★ Must have)

#### AL8.1 · ★★★ · Compare **Size-**$K$ **Min-Heap** ($O(N \log K)$) vs **Quickselect** ($O(N)$ average) for Top-$K$ Problems—when should you pick each in an interview?

> **SHORT ANSWER**
>
> **To find the *Top-***$K$ ***Largest*** **elements in a stream of** $N$ **items, maintain a **Min-Heap (`PriorityQueue`) capped at size**** $K$ **(NOT a size-**$N$ **Max-Heap!): whenever `heap.size() > k`, `heap.poll()` evicts the smallest element in** $O(\log K)$**, finishing in** $O(N \log K)$ ****time and**** $O(K)$ ****memory** and handling unbounded infinite streams effortlessly!** **Quickselect** (Hoare/Lomuto randomized partition recursing into *only one* side) finds the $K$-th largest / unordered Top-$K$ in $O(N)$ **average time and** $O(1)$ **extra space**, *at the cost of mutating the input array in-place, not working on live streams, and degrading to* $O(N^2)$ *worst-case if pivots aren't randomized*!

**DETAILED ANSWER**

Always default to coding the **Size-**$K$ **`PriorityQueue` first** in an interview (clean, 8 lines, zero off-by-one pivot traps, streaming-friendly), and proactively explain Quickselect's $O(N)$ trade-off in 20 seconds so you only write Quickselect if the interviewer explicitly asks to optimize $O(N \log K) \rightarrow O(N)$!

```
import java.util.*;
import java.util.concurrent.ThreadLocalRandom;

public class TopKStrategies {

    // 1. Top-K Frequent Elements via Size-K Min-Heap — O(N log K) time, O(U) map + O(K) heap space
    public static int[] topKFrequent(int[] nums, int k) {
        Map<Integer, Integer> counts = new HashMap<>();
        for (int x : nums) counts.merge(x, 1, Integer::sum);

        // Min-heap ordered by frequency ascending -> smallest frequency sits at root for O(log K) eviction!
        PriorityQueue<Map.Entry<Integer, Integer>> minHeap =
                new PriorityQueue<>(k + 1, Comparator.comparingInt(Map.Entry::getValue));

        for (var entry : counts.entrySet()) {
            minHeap.offer(entry);
            if (minHeap.size() > k) minHeap.poll();
        }
        return minHeap.stream().mapToInt(Map.Entry::getKey).toArray();
    }

    // 2. Quickselect with 3-Way Dutch National Flag Partitioning (Handles all-duplicate arrays in O(N)!)
    public static int findKthLargestQuickselect(int[] nums, int k) {
        int targetIdx = nums.length - k; // Kth largest == (N - K)th smallest in 0-indexed sorted order!
        int lo = 0, hi = nums.length - 1;
        while (lo <= hi) {
            int pivot = nums[ThreadLocalRandom.current().nextInt(lo, hi + 1)];
            // 3-way partition: [lo .. lt-1] < pivot | [lt .. gt] == pivot | [gt+1 .. hi] > pivot
            int lt = lo, i = lo, gt = hi;
            while (i <= gt) {
                if (nums[i] < pivot)      swap(nums, lt++, i++);
                else if (nums[i] > pivot) swap(nums, i, gt--);
                else                      i++;
            }
            if (targetIdx >= lt && targetIdx <= gt) return pivot; // Landed inside equal-pivot band!
            if (targetIdx < lt) hi = lt - 1;
            else                lo = gt + 1;
        }
        throw new IllegalArgumentException();
    }

    private static void swap(int[] a, int i, int j) { int t = a[i]; a[i] = a[j]; a[j] = t; }

    public static void main(String[] args) {
        assert findKthLargestQuickselect(new int[]{3, 2, 3, 1, 2, 4, 5, 5, 6}, 4) == 4;
        assert topKFrequent(new int[]{1, 1, 1, 2, 2, 3}, 2).length == 2;
    }
}

```

*tested: compiled and run*

**Watch out.** Standard 2-way Lomuto Quickselect degrades to $O(N^2)$ **even with random pivots** if the array contains `100,000` identical elements (`[5, 5, 5, ..., 5]`)! Using **3-Way Dutch National Flag Partitioning** (`lt`, `i`, `gt` above) collapses all duplicates in **1 single** $O(N)$ **pass**!

**See also:** [AL8.2](https://www.google.com/search?q=%23al8-2) · [AL8.3](https://www.google.com/search?q=%23al8-3)

#### AL8.2 · ★★★ · Explain the **Two-Heaps Pattern** (*Find Median from Data Stream* & *Lazy Deletion for Sliding Window Median*)!

> **SHORT ANSWER**
>
> **Split streaming numbers across two balanced heaps in** $O(\log N)$ **per insert and** $O(1)$ **per median read: a **Max-Heap `lowerHalf`** holding the smaller half of numbers and a **Min-Heap `upperHalf`** holding the larger half!** Enforce two simple invariants on every `addNum(x)`: **(1) Order invariant** (push `x` to `lowerHalf`, then move `lowerHalf.poll()` to `upperHalf` so every element in `lowerHalf <= upperHalf`), and **(2) Size invariant** (if `upperHalf.size() > lowerHalf.size()`, move `upperHalf.poll()` back to `lowerHalf` so `lowerHalf` always holds either `N/2` or `(N/2) + 1` elements!).

**DETAILED ANSWER**

Memorize this 18-line Two-Heaps engine—zero special-case `if/else` branching on initial elements!

```
import java.util.Comparator;
import java.util.PriorityQueue;

public final class MedianFinder {
    // Max-heap of smaller half (size == K or K + 1)
    private final PriorityQueue<Integer> lowerMaxHeap = new PriorityQueue<>(Comparator.reverseOrder());
    // Min-heap of larger half  (size == K)
    private final PriorityQueue<Integer> upperMinHeap = new PriorityQueue<>();

    public void addNum(int num) {
        lowerMaxHeap.offer(num);
        upperMinHeap.offer(lowerMaxHeap.poll()); // Guarantees max(lower) <= min(upper)!
        if (upperMinHeap.size() > lowerMaxHeap.size()) {
            lowerMaxHeap.offer(upperMinHeap.poll()); // Guarantees lower.size() >= upper.size()!
        }
    }

    public double findMedian() {
        if (lowerMaxHeap.size() > upperMinHeap.size()) {
            return lowerMaxHeap.peek();
        }
        // Cast to double BEFORE adding so (Integer.MAX_VALUE + Integer.MAX_VALUE) NEVER overflows!
        return ((double) lowerMaxHeap.peek() + upperMinHeap.peek()) / 2.0;
    }

    public static void main(String[] args) {
        MedianFinder mf = new MedianFinder();
        mf.addNum(10); mf.addNum(20);
        assert mf.findMedian() == 15.0;
        mf.addNum(30);
        assert mf.findMedian() == 20.0;
    }
}

```

*tested: compiled and run*

**How to Handle Removals (*Sliding Window Median*): Lazy Deletion vs `TreeSet`!**
Calling `priorityQueue.remove(outgoingObj)` in Java scans the backing array linearly in $O(K)$! Two $O(\log K)$ alternatives:

1. **Two `TreeSet<IndexedVal>`s (Cleanest in Java!):** Store `record IndexedVal(int val, int idx)` ordered by `Comparator.comparingInt(IndexedVal::val).thenComparingInt(IndexedVal::idx)`. Both `add` and `remove(exactRecord)` run in **strict** $O(\log K)$ with zero lazy-tombstone bookkeeping!

2. **Heap Lazy Deletion:** Track `Map<Integer, Integer> delayedRemovals` + logical `validLowerCount`/`validUpperCount`, pruning tombstones only when they float to `heap.peek()`.

**Watch out.** Notice `((double) lowerMaxHeap.peek() + upperMinHeap.peek()) / 2.0`: writing `(a + b) / 2.0` adds two `int`s **before** promoting to `double`—failing LeetCode's `[2147483647, 2147483647]` overflow test case every time!

**See also:** [AL4.3](https://www.google.com/search?q=%23al4-3) · [AL7.2](https://www.google.com/search?q=%23al7-2) · [AL8.3](https://www.google.com/search?q=%23al8-3)

#### AL8.3 · ★★★ · Explain the **K-Way Merge & Greedy Cooldown Heap** patterns (*Merge K Sorted Streams*, *Smallest Range Covering K Lists*, *Task Scheduler*)!

> **SHORT ANSWER**
>
> **Whenever merging or scanning across** $K$ **sorted sequences (log files from** $K$ **pods, SSTable compaction, sorted linked lists), push **only the current front cursor `(val, listIdx, elemIdx)` from each of the**** $K$ ****lists** into a Min-Heap of size** $K$**: popping the global minimum and pushing that list's next item processes** $N$ **total items in** $O(N \log K)$ ****time and**** $O(K)$ ****memory**!** For greedy cooldown scheduling (*Task Scheduler* with cooldown $n$ between identical task types), always schedule the **highest remaining-frequency available task** first (Max-Heap + a FIFO cooldown queue `(remainingCount, availableAtTick)`) so high-frequency tasks spread out maximally and minimize idle CPU slots!

**DETAILED ANSWER**

*Merge* $K$ *Sorted Log Files* is a real-world favorite at **Booking.com, Datadog, and Cloud Infrastructure loops** (merging timestamped event logs across 50 microservice pods when total log size is 200 GB and RAM is 512 MB!):

```
import java.util.*;

public class KWayMergeDemo {
    private record Cursor(int value, Iterator<Integer> source) {}

    // Streams N elements across K sorted Iterators in O(N log K) time and O(K) heap RAM!
    public static List<Integer> mergeKSortedStreams(List<Iterator<Integer>> streams) {
        PriorityQueue<Cursor> minHeap = new PriorityQueue<>(
                Math.max(1, streams.size()), Comparator.comparingInt(Cursor::value));

        for (Iterator<Integer> it : streams) {
            if (it.hasNext()) minHeap.offer(new Cursor(it.next(), it));
        }

        List<Integer> merged = new ArrayList<>();
        while (!minHeap.isEmpty()) {
            Cursor smallest = minHeap.poll();
            merged.add(smallest.value());
            if (smallest.source().hasNext()) {
                minHeap.offer(new Cursor(smallest.source().next(), smallest.source()));
            }
        }
        return merged;
    }

    public static void main(String[] args) {
        List<Iterator<Integer>> logs = List.of(
                List.of(1, 5, 9).iterator(),
                List.of().iterator(),
                List.of(2, 5, 12).iterator()
        );
        assert mergeKSortedStreams(logs).equals(List.of(1, 2, 5, 5, 9, 12));
    }
}

```

*tested: compiled and run*

**Watch out.** Writing `mergeKSortedStreams` over **`Iterator<T>`** (rather than `int[][]` indexing) works identically on `ListNode`s, `BufferedReader` disk log lines, and lazy database cursors—mentioning how this exact $K$-way merge powers **LSM-Tree SSTable Compaction and External Merge Sort** connects your code straight to systems mastery.

**See also:** [AL6.1](https://www.google.com/search?q=%23al6-1) · [AL8.1](https://www.google.com/search?q=%23al8-1)

## AL9 · Graphs (★★★ Must have)

#### AL9.1 · ★★★ · Master Unweighted Graph Traversal: **Multi-Source BFS** (*Rotting Oranges*, *01 Matrix*), **Grid Connected Components**, and why marking `visited` *on pop* instead of *on push* blows up memory!

> **SHORT ANSWER**
>
> **CRITICAL BFS RULE: Always mark a node/cell `visited` at the exact instant you **`enqueue` (`offer`)** it—NEVER wait until you `dequeue` (`poll`) it!** Marking `visited` on `poll` lets 4 neighbors enqueue the exact same unpopped cell up to 4 times per layer, causing exponential queue duplicate explosion (`Memory Limit Exceeded` / `TLE` on grids!). Whenever finding shortest distances from *multiple starting sources* to all cells (*Rotting Oranges*, *Walls and Gates*, *01 Matrix*), enqueue **ALL starting sources at distance `0` into the `ArrayDeque` upfront** (**Multi-Source BFS**) to solve the entire grid in **one single** $O(R \cdot C)$ **pass**!

**DETAILED ANSWER**

Compare single-source BFS (running BFS separately from 2,000 cells $\rightarrow O((R \cdot C)^2)$ `TLE`) against **Multi-Source BFS** ($O(R \cdot C)$):

```
import java.util.ArrayDeque;
import java.util.Deque;

public class GraphBfsPatterns {
    private static final int[][] DIRS = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};

    // Multi-Source BFS (Rotting Oranges): 0 = empty, 1 = fresh, 2 = initially rotten
    public static int orangesRotting(int[][] grid) {
        int rows = grid.length, cols = grid[0].length;
        Deque<int[]> queue = new ArrayDeque<>();
        int freshCount = 0;

        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] == 2) queue.offer(new int[]{r, c}); // Enqueue ALL sources at t = 0!
                else if (grid[r][c] == 1) freshCount++;
            }
        }
        if (freshCount == 0) return 0;

        int minutes = 0;
        while (!queue.isEmpty() && freshCount > 0) {
            minutes++;
            int levelSize = queue.size(); // Snapshot current BFS wave size!
            for (int i = 0; i < levelSize; i++) {
                int[] cell = queue.poll();
                for (int[] d : DIRS) {
                    int nr = cell[0] + d[0], nc = cell[1] + d[1];
                    if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && grid[nr][nc] == 1) {
                        grid[nr][nc] = 2; // CRITICAL: Mark visited IMMEDIATELY upon enqueue!
                        freshCount--;
                        queue.offer(new int[]{nr, nc});
                    }
                }
            }
        }
        return freshCount == 0 ? minutes : -1;
    }

    public static void main(String[] args) {
        assert orangesRotting(new int[][]{{2, 1, 1}, {1, 1, 0}, {0, 1, 1}}) == 4;
    }
}

```

*tested: compiled and run*

**0-1 BFS Bonus Pattern (Edge Weights Strictly `0` or `1`!):**
If a graph has edge weights **only `0` or `1`** (*Minimum Obstacle Removal to Reach Corner*), you don't even need $O(E \log V)$ Dijkstra! Use a single **`ArrayDeque`**: push `weight == 0` neighbors to the **front (`addFirst`)** and `weight == 1` neighbors to the **back (`addLast`)**—maintaining sorted queue distances in linear $O(V + E)$ **time**!

**Watch out.** In interviews, ask before mutating `grid[nr][nc] = 2` in-place: *"Is mutating the input grid acceptable to save the `boolean[][] visited` allocation, or would you prefer the input array treated as read-only?"* That 5-second courtesy question signals production engineering polish.

**See also:** [AL9.2](https://www.google.com/search?q=%23al9-2) · [AL9.3](https://www.google.com/search?q=%23al9-3)

#### AL9.2 · ★★★ · Contrast **Topological Sort** (Kahn's Indegree BFS vs 3-Color Cycle DFS) and **Union-Find (Disjoint Set Union — DSU)**—when does each win?

> **SHORT ANSWER**
>
> **For **Directed** dependency graphs (*Course Schedule*, *Build Package Order*, *Alien Dictionary*), use **Kahn's Indegree BFS** (`indegree[v] == 0` queue): it produces a valid topological ordering AND detects directed cycles in** $O(V + E)$ **simply by checking `processedCount < numNodes`—with zero recursion stack-overflow risk!** For **Undirected** dynamic connectivity, cycle detection, and Kruskal's Minimum Spanning Tree (*Accounts Merge*, *Number of Provinces*, *Redundant Connection*), **Union-Find (DSU)** with **Path Compression + Union by Rank/Size** answers `union` and `connected` queries in near-constant $O(\alpha(V)) \approx O(1)$ amortized time and minimal code!

**DETAILED ANSWER**

Keep both templates at your fingertips—a 20-line DSU class solves otherwise messy graph-merging problems like *Accounts Merge* in minutes:

```
import java.util.*;

public class TopoAndUnionFind {

    // 1. Kahn's Topological Sort + Cycle Detection — O(V + E)
    public static int[] findCourseOrder(int numCourses, int[][] prerequisites) {
        List<List<Integer>> adj = new ArrayList<>(numCourses);
        for (int i = 0; i < numCourses; i++) adj.add(new ArrayList<>());
        int[] indegree = new int[numCourses];

        for (int[] pre : prerequisites) { // pre = [course, mustTakeFirst]
            adj.get(pre[1]).add(pre[0]);
            indegree[pre[0]]++;
        }

        Deque<Integer> ready = new ArrayDeque<>();
        for (int i = 0; i < numCourses; i++) {
            if (indegree[i] == 0) ready.offer(i);
        }

        int[] order = new int[numCourses];
        int idx = 0;
        while (!ready.isEmpty()) {
            int u = ready.poll();
            order[idx++] = u;
            for (int next : adj.get(u)) {
                if (--indegree[next] == 0) ready.offer(next);
            }
        }
        return (idx == numCourses) ? order : new int[0]; // Empty if directed cycle blocked progress!
    }

    // 2. Disjoint Set Union (DSU) with Path Compression & Union by Size — O(alpha(N))
    public static final class UnionFind {
        private final int[] parent;
        private final int[] size;
        private int components;

        public UnionFind(int n) {
            this.parent = new int[n];
            this.size = new int[n];
            this.components = n;
            for (int i = 0; i < n; i++) { parent[i] = i; size[i] = 1; }
        }

        public int find(int x) {
            if (parent[x] != x) parent[x] = find(parent[x]); // Path compression flattens tree!
            return parent[x];
        }

        public boolean union(int a, int b) {
            int rootA = find(a), rootB = find(b);
            if (rootA == rootB) return false; // Already connected (undirected cycle detected!)
            if (size[rootA] < size[rootB]) { int t = rootA; rootA = rootB; rootB = t; }
            parent[rootB] = rootA;
            size[rootA] += size[rootB];
            components--;
            return true;
        }

        public int componentCount() { return components; }
    }

    public static void main(String[] args) {
        assert findCourseOrder(4, new int[][]{{1, 0}, {2, 0}, {3, 1}, {3, 2}}).length == 4;
        assert findCourseOrder(2, new int[][]{{1, 0}, {0, 1}}).length == 0; // Cycle!
        UnionFind uf = new UnionFind(5);
        uf.union(0, 1); uf.union(1, 2); uf.union(3, 4);
        assert uf.componentCount() == 2 && !uf.union(0, 2);
    }
}

```

*tested: compiled and run*

**Watch out.** Never try to use **Union-Find** to detect cycles in a **Directed Graph**! In a directed diamond `A -> B`, `A -> C`, `B -> C`, there is **zero directed cycle**, yet DSU treats edges as undirected (`{A, B, C}`) and falsely flags `B -> C` as a cycle! Directed cycles require **Kahn's Indegree BFS** or **3-Color DFS (`0 = UNVISITED`, `1 = VISITING_ON_CURRENT_STACK`, `2 = DONE`)**.

**See also:** [AL9.1](https://www.google.com/search?q=%23al9-1) · [AL9.3](https://www.google.com/search?q=%23al9-3)

#### AL9.3 · ★★★ · Write **Dijkstra's Shortest Path** cleanly in Java (with the `d > dist[u]` lazy skip!), and explain when Dijkstra fails (`Negative Edges` $\rightarrow$ Bellman-Ford, `Max K Stops`)!

> **SHORT ANSWER**
>
> **Dijkstra finds shortest paths from a source in graphs with **non-negative edge weights (****$\ge 0$****)** in** $O((V + E) \log V)$ **using a Min-Heap of `(distFromSrc, node)`!** Because Java's `PriorityQueue` has no $O(\log V)$ `decreaseKey`, simply push a fresh shorter `(newDist, v)` entry onto the heap and add the **1-line lazy staleness check `if (curr.dist() > dist[curr.node()]) continue;`** right after `heap.poll()`! Dijkstra's greedy assumption breaks on **negative edge weights** (where a longer initial path can later drop via a `-100` edge—use **Bellman-Ford** in $O(V \cdot E)$) AND requires modifying state to `(node, stopsUsed)` on constrained problems like *Cheapest Flights Within* $K$ *Stops*!

**DETAILED ANSWER**

Forgetting `if (d > dist[u]) continue;` is the #1 bug that causes Dijkstra implementations to hit `Time Limit Exceeded` on dense graphs (re-expanding stale heap entries exponentially on tricky test graphs!):

```
import java.util.*;

public class DijkstraPatterns {
    public record Edge(int to, long weight) {}
    private record State(int node, long dist) {}

    public static long[] dijkstra(int n, List<List<Edge>> adj, int src) {
        long[] dist = new long[n];
        Arrays.fill(dist, Long.MAX_VALUE);
        dist[src] = 0L;

        PriorityQueue<State> pq = new PriorityQueue<>(Comparator.comparingLong(State::dist));
        pq.offer(new State(src, 0L));

        while (!pq.isEmpty()) {
            State curr = pq.poll();
            // CRITICAL 1-LINE LAZY SKIP: discards outdated worse paths sitting in the heap!
            if (curr.dist() > dist[curr.node()]) continue;

            for (Edge e : adj.get(curr.node())) {
                long cand = curr.dist() + e.weight();
                if (cand < dist[e.to()]) {
                    dist[e.to()] = cand;
                    pq.offer(new State(e.to(), cand));
                }
            }
        }
        return dist;
    }

    public static void main(String[] args) {
        List<List<Edge>> g = List.of(
                List.of(new Edge(1, 10), new Edge(2, 3)),
                List.of(new Edge(3, 2)),
                List.of(new Edge(1, 4), new Edge(3, 8)),
                List.of()
        );
        long[] d = dijkstra(4, g, 0); // 0 -> 2 (3) -> 1 (7) -> 3 (9)
        assert d[1] == 7L && d[3] == 9L;
    }
}

```

*tested: compiled and run*

**Shortest-Path Decision Compass (State Out Loud in 15 Seconds!):**

* All edge weights equal (`1`): **Standard BFS** — $O(V + E)$.

* Edge weights only `0` or `1`: **0-1 Deque BFS** — $O(V + E)$.

* Non-negative weights ($\ge 0$): **Dijkstra** — $O((V + E) \log V)$ (or **A\*** with admissible heuristic $h(u) \le d^*(u, \text{goal})$ for point-to-point map routing!).

* Negative weights / at most $K$ edges (*Cheapest Flights Within* $K$ *Stops*) / Currency Arbitrage Negative Cycle detection ($\sum -\ln(\text{fx\_rate}) < 0$!): **Bellman-Ford** — $O(K \cdot E)$ / $O(V \cdot E)$.

* All-pairs shortest paths on tiny graph ($V \le 400$): **Floyd-Warshall** — $O(V^3)$ in 4 nested lines!

**Watch out.** Notice `long[] dist` instead of `int[] dist`: summing $10^5$ edges of weight $10^5$ reaches $10^{10}$, overflowing 32-bit `int` (`2.14e9`)! Using `long` distances in Dijkstra costs almost nothing and prevents sneaky overflow WA failures.

**See also:** [AL8.1](https://www.google.com/search?q=%23al8-1) · [AL9.1](https://www.google.com/search?q=%23al9-1) · [AL14.2](https://www.google.com/search?q=%23al14-2)

## AL10 · Recursion and backtracking (★★ Should have)

#### AL10.1 · ★★ · Master the **Choose** $\rightarrow$ **Explore** $\rightarrow$ **Unchoose** Backtracking Template across Subsets, Permutations, Combination Sum, and Duplicate Pruning!

> **SHORT ANSWER**
>
> **Every backtracking problem explores an implicit decision tree in-place using one mutable `List<T> path` buffer: **`path.add(choice)`**** $\rightarrow$ ****`dfs(...)`**** $\rightarrow$ ****`path.removeLast()`** (remembering to snapshot **`results.add(new ArrayList<>(path))`** at base cases—adding `path` directly stores** $K$ **references to the exact same empty list!).** Avoid duplicate outputs when input contains duplicate numbers (`[1, 2, 2]`) by **sorting the input array first** and skipping equal siblings at the *same tree depth*: **`if (i > startIdx && nums[i] == nums[i - 1]) continue;`**!

**DETAILED ANSWER**

See how changing just 2 lines inside one unified skeleton switches between **Subsets/Combinations** (`startIdx` advances forward so order doesn't repeat) and **Permutations** (`boolean[] used` tracks every position):

```
import java.util.*;

public class BacktrackingTemplates {

    // Combination Sum II (Each element used at most ONCE; input has duplicates; must emit unique combinations!)
    public static List<List<Integer>> combinationSumUnique(int[] candidates, int target) {
        Arrays.sort(candidates); // Enablesboth duplicate-sibling skip AND early > target pruning!
        List<List<Integer>> results = new ArrayList<>();
        backtrack(candidates, 0, target, new ArrayList<>(), results);
        return results;
    }

    private static void backtrack(int[] nums, int start, int remaining,
                                  List<Integer> path, List<List<Integer>> results) {
        if (remaining == 0) {
            results.add(new ArrayList<>(path)); // CRITICAL: defensive snapshot copy!
            return;
        }
        for (int i = start; i < nums.length; i++) {
            if (nums[i] > remaining) break; // Sorted pruning: all subsequent nums[j] are also > remaining!
            if (i > start && nums[i] == nums[i - 1]) continue; // Skip duplicate sibling at THIS depth!

            path.add(nums[i]);                                  // 1. Choose
            backtrack(nums, i + 1, remaining - nums[i], path, results); // 2. Explore (use 'i' instead of 'i+1' if unlimited reuse!)
            path.removeLast();                                  // 3. Unchoose (Java 21 SequencedCollection.removeLast()!)
        }
    }

    public static void main(String[] args) {
        List<List<Integer>> res = combinationSumUnique(new int[]{10, 1, 2, 7, 6, 1, 5}, 8);
        assert res.size() == 4; // [1,1,6], [1,2,5], [1,7], [2,6]
    }
}

```

*tested: compiled and run on JDK 21+*

**Complexity Quick-Reference (State Accurately—Don't Guess "Exponential"!):**

* **Subsets:** $O(N \cdot 2^N)$ ($2^N$ subsets $\times O(N)$ copy cost per subset).

* **Permutations:** $O(N \cdot N!)$ ($N!$ leaf permutations $\times O(N)$ copy cost).

* $K$**-Combinations of** $N$**:** $O(K \cdot \binom{N}{K})$.

**Watch out.** Understand *why* `i > start && nums[i] == nums[i - 1]` works cleanly: when `i == start`, we are stepping **downward** into a child depth (allowing `[1, 1, 6]` using both `1`s!), whereas when `i > start`, we just backtracked from trying the first `1` at this exact depth and are stepping **sideways** to a duplicate sibling `1` (which would generate an identical subtree!).

**See also:** [AL7.3](https://www.google.com/search?q=%23al7-3) · [AL10.2](https://www.google.com/search?q=%23al10-2)

#### AL10.2 · ★★ · How do you prune Constraint-Satisfaction Backtracking (*N-Queens*, *Word Search*, *Generate Parentheses*) to beat brute-force timeouts?

> **SHORT ANSWER**
>
> **Prune dead branches *before* recursing rather than validating full leaf candidates at the bottom!** In *Generate Parentheses*, only branch `'('` when `open < n` and `')'` when `close < open` (generating **100% valid Catalan strings** with zero wasted branches!). In *N-Queens*, track occupied columns, main diagonals (`row - col`), and anti-diagonals (`row + col`) in $O(1)$ boolean arrays/bitmasks instead of scanning the 2D board in $O(N)$ at every cell! In *2D Grid Word Search*, temporarily mark `board[r][c] = '#'` in-place during DFS and restore `board[r][c] = savedChar` on backtrack for zero `boolean[][]` allocation!

**DETAILED ANSWER**

```
import java.util.*;

public class PrunedBacktracking {

    // Generate Parentheses — Zero invalid branches explored! Catalan C_n complexity.
    public static List<String> generateParenthesis(int n) {
        List<String> out = new ArrayList<>();
        char[] buf = new char[2 * n]; // Pre-allocated char[] beats StringBuilder append/setLength overhead!
        dfsParens(0, 0, n, buf, out);
        return out;
    }

    private static void dfsParens(int open, int close, int n, char[] buf, List<String> out) {
        int pos = open + close;
        if (pos == buf.length) {
            out.add(new String(buf));
            return;
        }
        if (open < n) {
            buf[pos] = '(';
            dfsParens(open + 1, close, n, buf, out);
        }
        if (close < open) {
            buf[pos] = ')';
            dfsParens(open, close + 1, n, buf, out);
        }
    }

    public static void main(String[] args) {
        assert generateParenthesis(3).size() == 5;
    }
}

```

*tested: compiled and run*

**Watch out.** Notice `char[] buf = new char[2 * n]`: because fixed-depth backtracking overwrites `buf[pos]` deterministically on every branch, you don't even need an explicit "unchoose" step!

**See also:** [AL7.3](https://www.google.com/search?q=%23al7-3) · [AL10.1](https://www.google.com/search?q=%23al10-1)

## AL11 · Dynamic programming (★★ Should have)

#### AL11.1 · ★★ · How do you transition systematically from **Top-Down Memoization** to **Space-Optimized Bottom-Up DP** (`House Robber`, `Decode Ways`, `Word Break`, `LIS`)?

> **SHORT ANSWER**
>
> **Never stare at a blank editor guessing a 2D DP table—follow the 4-step mechanical progression: (1) Define the *exact state* (`dp(i)` = optimal answer for prefix/suffix at `i`) and write the *recurrence choices*, (2) Add a `memo` array (`Integer[]`, NOT `HashMap`, whenever indices are dense `0..N`!) to get** $O(\text{states} \times \text{transitions})$ **Top-Down, (3) Flip the topological dependency order into a Bottom-Up `for` loop, and (4) if `dp[i]` only reads `dp[i - 1]` and `dp[i - 2]`, compress the array down to 2 rolling variables (**$O(1)$ **space)!** For *Longest Increasing Subsequence (LIS)*, know both standard $O(N^2)$ DP and the $O(N \log N)$ **Patience-Sorting Tails + Binary Search** algorithm!

**DETAILED ANSWER**

Compare $O(1)$-space 1D rolling DP (*House Robber*) with the famous $O(N \log N)$ **Longest Increasing Subsequence**:

```
import java.util.Arrays;

public class OneDimensionalDp {

    // 1. House Robber — Compressed from dp[n] down to 2 rolling variables: O(N) time, O(1) space!
    public static int rob(int[] nums) {
        int prev2 = 0, prev1 = 0; // dp[i-2], dp[i-1]
        for (int money : nums) {
            int curr = Math.max(prev1, prev2 + money); // Skip house vs Rob house!
            prev2 = prev1;
            prev1 = curr;
        }
        return prev1;
    }

    // 2. Longest Increasing Subsequence (LIS) in O(N log N) via Patience Sorting + Binary Search!
    // tails[len] = smallest possible ending tail value of any increasing subsequence of length (len + 1)
    public static int lengthOfLIS(int[] nums) {
        int[] tails = new int[nums.length];
        int size = 0;
        for (int x : nums) {
            int idx = Arrays.binarySearch(tails, 0, size, x);
            if (idx < 0) idx = -(idx + 1); // Insertion point (first element >= x)
            tails[idx] = x;
            if (idx == size) size++;
        }
        return size;
    }

    public static void main(String[] args) {
        assert rob(new int[]{2, 7, 9, 3, 1}) == 12;
        assert lengthOfLIS(new int[]{10, 9, 2, 5, 3, 7, 101, 18}) == 4; // [2, 3, 7, 18]
    }
}

```

*tested: compiled and run*

**Watch out.** A common top-down memoization bug in Java is using `int[] memo` initialized to `0` when **`0` (or `-1`) is a legitimate computed DP answer**—causing your recursion to recompute `0`-valued states exponentially (`TLE`)! Either initialize `Arrays.fill(memo, UNVISITED_SENTINEL)` outside the valid range, or use `Integer[]` / `boolean[] computed`.

**See also:** [AL5.1](https://www.google.com/search?q=%23al5-1) · [AL11.2](https://www.google.com/search?q=%23al11-2)

#### AL11.2 · ★★ · Explain the **0/1 Knapsack vs Unbounded Knapsack** loop-direction rule (*Coin Change*, *Partition Equal Subset Sum*),!

> **SHORT ANSWER**
>
> **Both 1D space-optimized Knapsack templates iterate `for (int item : items)` on the outer loop, differing *only in the inner `capacity` loop direction*: iterate capacity **BACKWARDS (`for (int c = target; c >= item; c--)`) for 0/1 Knapsack** (so each item can only build on *previous* items' states without reusing itself twice!), and iterate capacity **FORWARDS (`for (int c = item; c <= target; c++)`) for Unbounded Knapsack** (*Coin Change*—where reusing the current coin multiple times is explicitly desired)!**

**DETAILED ANSWER**

That single backward-vs-forward loop insight unlocks an entire family of interview problems (*Partition Equal Subset Sum*, *Target Sum*, *Coin Change I & II*, *Perfect Squares*) in 10 lines of $O(N \cdot W)$ time and $O(W)$ space:

```
import java.util.Arrays;

public class KnapsackPatterns {

    // 1. 0/1 Knapsack: Partition Equal Subset Sum (Each number used AT MOST ONCE -> BACKWARD inner loop!)
    public static boolean canPartition(int[] nums) {
        int sum = 0;
        for (int x : nums) sum += x;
        if ((sum & 1) == 1) return false;
        int target = sum / 2;

        boolean[] dp = new boolean[target + 1];
        dp[0] = true;
        for (int num : nums) {
            for (int c = target; c >= num; c--) { // BACKWARDS prevents using 'num' twice!
                dp[c] = dp[c] || dp[c - num];
            }
            if (dp[target]) return true; // Early exit!
        }
        return dp[target];
    }

    // 2. Unbounded Knapsack: Coin Change Min Coins (Unlimited coin reuse -> FORWARD inner loop!)
    public static int coinChangeMinCoins(int[] coins, int amount) {
        int INF = amount + 1;
        int[] dp = new int[amount + 1];
        Arrays.fill(dp, INF);
        dp[0] = 0;

        for (int coin : coins) {
            for (int c = coin; c <= amount; c++) { // FORWARDS allows reusing 'coin' repeatedly!
                dp[c] = Math.min(dp[c], dp[c - coin] + 1);
            }
        }
        return dp[amount] > amount ? -1 : dp[amount];
    }

    public static void main(String[] args) {
        assert canPartition(new int[]{1, 5, 11, 5});
        assert coinChangeMinCoins(new int[]{1, 2, 5}, 11) == 3; // 5 + 5 + 1
    }
}

```

*tested: compiled and run*

**Bonus Trap on *Coin Change II* (Counting *Combinations* vs *Permutations*!):**

* Outer loop `coins`, inner loop `amount` $\rightarrow$ counts **Unique Combinations** (`{1 + 2}` counted once!).

* Outer loop `amount`, inner loop `coins` (*Combination Sum IV*) $\rightarrow$ counts **Ordered Permutations** (`1 + 2` and `2 + 1` counted as 2 distinct sequences)!

**Watch out.** Explaining **why `coins`-outer counts combinations while `amount`-outer counts permutations** is one of the cleanest signals of genuine DP understanding vs rote memorization.

**See also:** [AL11.1](https://www.google.com/search?q=%23al11-1) · [AL11.3](https://www.google.com/search?q=%23al11-3)

#### AL11.3 · ★★ · Master Two-Sequence & Grid 2D DP (*Longest Common Subsequence — LCS*, *Edit Distance*) with 1D Rolling-Row Space Compression!

> **SHORT ANSWER**
>
> **For two strings `s1` (length** $M$**) and `s2` (length** $N$**), define `dp[i][j]` over prefixes `s1[0..i)` and `s2[0..j)`: if `s1[i-1] == s2[j-1]`, characters match diagonally (`dp[i-1][j-1]`); otherwise take the optimal among the 3 neighbor operations (`insert`: `dp[i][j-1]`, `delete`: `dp[i-1][j]`, `replace`: `dp[i-1][j-1]`).** Because row `i` only ever reads row `i - 1`, compress $O(M \cdot N)$ space down to $O(\min(M, N))$ by swapping two 1D `int[]` arrays (`prevRow` and `currRow`—far cleaner and less error-prone than mutating 1 array with a `prevDiag` temp variable!).

**DETAILED ANSWER**

```
public class TwoSequenceDp {

    // Edit Distance (Levenshtein) in O(M * N) time and O(min(M, N)) space using 2 clean rolling rows!
    public static int minEditDistance(String word1, String word2) {
        // Ensure word2 is the shorter string so row size is strictly min(M, N)!
        if (word1.length() < word2.length()) return minEditDistance(word2, word1);
        int m = word1.length(), n = word2.length();

        int[] prev = new int[n + 1];
        int[] curr = new int[n + 1];
        for (int j = 0; j <= n; j++) prev[j] = j; // Base case: transforming "" -> word2[0..j)

        for (int i = 1; i <= m; i++) {
            curr[0] = i; // Transforming word1[0..i) -> "" takes i deletions
            for (int j = 1; j <= n; j++) {
                if (word1.charAt(i - 1) == word2.charAt(j - 1)) {
                    curr[j] = prev[j - 1];
                } else {
                    curr[j] = 1 + Math.min(prev[j - 1], Math.min(prev[j], curr[j - 1]));
                }
            }
            int[] swap = prev; prev = curr; curr = swap; // Zero-allocation array pointer swap!
        }
        return prev[n];
    }

    public static void main(String[] args) {
        assert minEditDistance("intention", "execution") == 5;
    }
}

```

*tested: compiled and run*

**Watch out.** Notice the **`int[] swap = prev; prev = curr; curr = swap;`** two-row pattern: allocating `new int[n + 1]` **twice total** outside the outer loop achieves the exact same $O(\min(M, N))$ asymptotic space as a single-array trick with zero risk of overwriting `dp[j - 1]` before reading the diagonal!

**See also:** [AL11.1](https://www.google.com/search?q=%23al11-1) · [AL11.2](https://www.google.com/search?q=%23al11-2)

## AL12 · Greedy and intervals (★★ Should have)

#### AL12.1 · ★★ · Why do Interval problems require **different sort keys** (*Sort by Start* for Merging vs *Sort by End* for Max Non-Overlapping Selection), and how does **Line-Sweep** count peak concurrency?

> **SHORT ANSWER**
>
> **Memorize the crucial sort-key distinction: (1) To *Merge Overlapping Intervals* or *Insert an Interval*, sort by **`start` ascending** (`a[0] <= b[0]`) so overlapping segments sit adjacent; (2) To *Select the Maximum Number of Non-Overlapping Intervals* (*Erase Minimum Overlaps*, *Minimum Arrows to Burst Balloons*), sort by **`end` ascending** (`Integer.compare(a[1], b[1])`)—because finishing as early as possible leaves maximum room on the timeline for remaining intervals!** To find **Peak Concurrent Overlaps** (*Meeting Rooms II* / *Booking.com Peak Concurrent Hotel Stays*), use **Line-Sweep (`+1` at `checkIn`, `-1` at `checkOut`)** in $O(N \log N)$!

**DETAILED ANSWER**

Booking.com asks **Hotel Room Availability / Peak Concurrent Occupancy** variations constantly—pay close attention to **tie-breaking `checkOut (-1)` BEFORE `checkIn (+1)`** at identical timestamps when `[10, 14)` checks out at 14:00 and `[14, 18)` checks into that same freed room at 14:00!

```
import java.util.*;

public class IntervalPatterns {

    // 1. Minimum Removals for Non-Overlapping Intervals — Sort by END ascending! O(N log N)
    public static int eraseOverlapIntervals(int[][] intervals) {
        if (intervals.length == 0) return 0;
        Arrays.sort(intervals, Comparator.comparingInt(a -> a[1])); // MUST sort by END!
        int kept = 1, lastEnd = intervals[0][1];

        for (int i = 1; i < intervals.length; i++) {
            if (intervals[i][0] >= lastEnd) {
                kept++;
                lastEnd = intervals[i][1];
            }
        }
        return intervals.length - kept;
    }

    // 2. Line-Sweep Peak Concurrent Bookings (Half-open [checkIn, checkOut): checkOut frees room FIRST!)
    public static int maxConcurrentRooms(int[][] stays) {
        List<int[]> events = new ArrayList<>(stays.length * 2);
        for (int[] s : stays) {
            events.add(new int[]{s[0], +1}); // Arrival
            events.add(new int[]{s[1], -1}); // Departure
        }
        // Sort by timestamp ascending; on tie, process Departure (-1) BEFORE Arrival (+1)!
        events.sort((a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(a[1], b[1]));

        int active = 0, peak = 0;
        for (int[] ev : events) {
            active += ev[1];
            peak = Math.max(peak, active);
        }
        return peak;
    }

    public static void main(String[] args) {
        assert eraseOverlapIntervals(new int[][]{{1, 100}, {11, 22}, {1, 11}, {2, 12}}) == 2;
        assert maxConcurrentRooms(new int[][]{{10, 14}, {14, 18}, {12, 16}}) == 2; // 14:00 departure frees room before 14:00 arrival!
    }
}

```

*tested: compiled and run*

**Watch out.** In *Minimum Arrows to Burst Balloons* (`[[-2147483646, -2147483645], [2147483646, 2147483647]]`), LeetCode specifically includes an extreme negative/positive test case solely to fail anyone who wrote `(a, b) -> a[1] - b[1]`! **Always write `Comparator.comparingInt(a -> a[1])` or `Integer.compare(a[1], b[1])`!**

**See also:** [AL7.2](https://www.google.com/search?q=%23al7-2) · [AL12.2](https://www.google.com/search?q=%23al12-2) · [AL14.1](https://www.google.com/search?q=%23al14-1)

#### AL12.2 · ★★ · How do you tell when a **Greedy** algorithm works vs when **DP** is required (*Jump Game I & II*, *Gas Station*)?

> **SHORT ANSWER**
>
> **Greedy works *only* when a locally optimal choice never blocks a globally optimal future (*Greedy-Choice Property*, provable via a quick **Exchange Argument**: *"Could swapping my greedy pick for another pick ever do strictly better? No."*).** Test your intuition instantly with **1 tiny counterexample**: for Coin Change with arbitrary coins `[1, 3, 4]` and target `6`, greedy picks `4 + 1 + 1` (`3` coins) while optimal is `3 + 3` (`2` coins $\implies$ **Greedy FAILS; use DP**!). For *Jump Game II* (min jumps to reach end) and *Gas Station*, tracking the **furthest reachable horizon** dominates any shorter jump (`reach >= shorterReach` always $\implies$ **Greedy WINS in** $O(N)$ **time &** $O(1)$ **space**!).

**DETAILED ANSWER**

```
public class GreedyHorizonPatterns {

    // 1. Jump Game II (Minimum jumps to reach n - 1) — Implicit BFS wave boundaries in O(N) time, O(1) space!
    public static int minJumps(int[] nums) {
        int jumps = 0, currentJumpEnd = 0, farthest = 0;
        for (int i = 0; i < nums.length - 1; i++) {
            farthest = Math.max(farthest, i + nums[i]);
            if (i == currentJumpEnd) { // Exhausted current BFS jump layer -> commit 1 jump to reach 'farthest'!
                jumps++;
                currentJumpEnd = farthest;
            }
        }
        return jumps;
    }

    // 2. Gas Station Circular Tour — O(N) time, O(1) space!
    // If totalGas >= totalCost, a solution MUST exist; whenever tank drops < 0 at 'i', NONE of [start..i] can be the valid start!
    public static int canCompleteCircuit(int[] gas, int[] cost) {
        int totalSurplus = 0, currTank = 0, startStation = 0;
        for (int i = 0; i < gas.length; i++) {
            int net = gas[i] - cost[i];
            totalSurplus += net;
            currTank += net;
            if (currTank < 0) {
                startStation = i + 1;
                currTank = 0;
            }
        }
        return totalSurplus >= 0 ? startStation : -1;
    }

    public static void main(String[] args) {
        assert minJumps(new int[]{2, 3, 1, 1, 4}) == 2;
        assert canCompleteCircuit(new int[]{1, 2, 3, 4, 5}, new int[]{3, 4, 5, 1, 2}) == 3;
    }
}

```

*tested: compiled and run*

**Watch out.** In an interview, spending 15 seconds trying a 3-element counterexample out loud (*"Let me check if greedy holds or if a counterexample like `[1, 3, 4]` forces DP..."*) saves you from wasting 20 minutes implementing a wrong greedy hunch!

**See also:** [AL11.1](https://www.google.com/search?q=%23al11-1) · [AL12.1](https://www.google.com/search?q=%23al12-1)

## AL13 · Concurrency problems (★★★ Must have)

#### AL13.1 · ★★★ · Implement a **Bounded Blocking Queue** from scratch using `ReentrantLock` + two `Condition`s (`notFull` & `notEmpty`)—and explain why `while` (NEVER `if`!) is mandatory around `await()`!

> **SHORT ANSWER**
>
> **Classic `synchronized` + `wait()` / `notifyAll()` shares a *single* monitor wait-set across both producers and consumers—waking all blocked producers pointlessly when an item is enqueued!** Using **`ReentrantLock` with TWO separate `Condition` queues (`notFull` and `notEmpty`)** lets `enqueue` wake *only* one waiting consumer (`notEmpty.signal()`) and `dequeue` wake *only* one waiting producer (`notFull.signal()`)! Always wrap `condition.await()` inside a **`while (count == capacity)` loop, NEVER an `if`**, because threads can wake up from **OS spurious wakeups** OR another fast thread barging in and grabbing the slot between `signal()` and lock re-acquisition!

**DETAILED ANSWER**

Implementing `BoundedBlockingQueue<T>` (exact core of JDK `ArrayBlockingQueue`) is the #1 live concurrency coding question for Senior Java Backend engineers:

```
import java.util.Objects;
import java.util.concurrent.locks.Condition;
import java.util.concurrent.locks.ReentrantLock;

public final class BoundedBlockingQueue<E> {
    private final Object[] items;
    private int takeIndex = 0, putIndex = 0, count = 0;

    private final ReentrantLock lock = new ReentrantLock();
    private final Condition notEmpty = lock.newCondition();
    private final Condition notFull  = lock.newCondition();

    public BoundedBlockingQueue(int capacity) {
        if (capacity <= 0) throw new IllegalArgumentException("capacity must be > 0");
        this.items = new Object[capacity];
    }

    public void put(E item) throws InterruptedException {
        Objects.requireNonNull(item, "null elements prohibited");
        lock.lockInterruptibly();
        try {
            while (count == items.length) { // MUST be 'while' (guards spurious wakeups & lock barging!)
                notFull.await();
            }
            items[putIndex] = item;
            if (++putIndex == items.length) putIndex = 0; // Circular ring buffer!
            count++;
            notEmpty.signal(); // Wakes strictly 1 waiting consumer!
        } finally {
            lock.unlock();
        }
    }

    @SuppressWarnings("unchecked")
    public E take() throws InterruptedException {
        lock.lockInterruptibly();
        try {
            while (count == 0) {
                notEmpty.await();
            }
            E item = (E) items[takeIndex];
            items[takeIndex] = null; // CRITICAL: Null out slot to prevent GC memory leak!
            if (++takeIndex == items.length) takeIndex = 0;
            count--;
            notFull.signal(); // Wakes strictly 1 waiting producer!
            return item;
        } finally {
            lock.unlock();
        }
    }

    public static void main(String[] args) throws Exception {
        var q = new BoundedBlockingQueue<Integer>(2);
        Thread producer = Thread.ofVirtual().start(() -> {
            try { for (int i = 1; i <= 5; i++) q.put(i); } catch (InterruptedException ignored) {}
        });
        int sum = 0;
        for (int i = 0; i < 5; i++) sum += q.take();
        producer.join();
        assert sum == 15;
    }
}

```

*tested: compiled and run on JDK 21+*

**Watch out.** Three senior details inside `BoundedBlockingQueue` earn instant top scores:

1. **`items[takeIndex] = null;`** — forgetting to clear the array reference retains dequeued objects in heap until the ring buffer wraps around (**loitering memory leak**!).

2. **`lock.lockInterruptibly()`** — respects thread cancellation while waiting for the lock.

3. **Why `LinkedBlockingQueue` sometimes beats `ArrayBlockingQueue` at extreme core counts:** `LinkedBlockingQueue` uses **two separate locks (`putLock` and `takeLock` + `AtomicInteger count`)** so producers and consumers don't even contend on the same lock!

**See also:** [AL13.2](https://www.google.com/search?q=%23al13-2) · [AL13.3](https://www.google.com/search?q=%23al13-3)

#### AL13.2 · ★★★ · Design a Thread-Safe **Single-Flight Request Coalescing Cache** (`ConcurrentHashMap` + `CompletableFuture`, Zero Stampede, and No Deadlock inside `computeIfAbsent`)!

> **SHORT ANSWER**
>
> **If 500 concurrent threads ask for missing cache key `"fx:EUR_INR"` simultaneously, naive `get -> loadFromDb -> put` hammers the DB 500 times (*Cache Stampede*), while running blocking network I/O *directly inside* `ConcurrentHashMap.computeIfAbsent(k, _ -> blockingHttpCall())` holds the hash-bucket lock for seconds (blocking unrelated keys sharing that bucket AND deadlocking if the loader touches the same map!).** Instead, store **`ConcurrentHashMap<K, CompletableFuture<V>>`**: `computeIfAbsent` completes in **nanoseconds** creating an empty `CompletableFuture`, **only the single winning thread executes the blocking I/O *outside* the map lock** to complete the future (which all 499 waiting threads share!), and on exception, **`inFlight.remove(key, failedFuture)`** cleans up so future retries aren't permanently poisoned!

**DETAILED ANSWER**

This **Single-Flight / Request-Coalescing Memoizer** (Go `singleflight.Group` / Caffeine `AsyncCache` core pattern) is a favorite Senior/Staff concurrency round problem at **Adyen, Booking.com, Uber, and Stripe**:

```
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.function.Function;

public final class SingleFlightCache<K, V> {
    private final ConcurrentHashMap<K, CompletableFuture<V>> cache = new ConcurrentHashMap<>();

    public V getOrLoad(K key, Function<K, V> expensiveLoader) {
        CompletableFuture<V> created = new CompletableFuture<>();
        // putIfAbsent is atomic & instantaneous — NEVER runs blocking I/O while holding CHM bucket lock!
        CompletableFuture<V> existing = cache.putIfAbsent(key, created);

        if (existing == null) { // THIS thread won the race to load 'key'!
            try {
                V value = expensiveLoader.apply(key);
                created.complete(value);
                return value;
            } catch (Throwable ex) {
                // CRITICAL: Evict failed future (matching exact 'created' ref!) so failures aren't cached forever!
                cache.remove(key, created);
                created.completeExceptionally(ex);
                throw ex;
            }
        }
        // Lost the race -> coalesce onto the in-flight or already-completed future!
        return existing.join();
    }

    public static void main(String[] args) throws Exception {
        var sf = new SingleFlightCache<String, String>();
        AtomicInteger dbHits = new AtomicInteger(0);

        try (var pool = Executors.newVirtualThreadPerTaskExecutor()) {
            var futures = java.util.stream.IntStream.range(0, 100)
                    .mapToObj(_ -> CompletableFuture.supplyAsync(() -> sf.getOrLoad("EUR", k -> {
                        dbHits.incrementAndGet();
                        try { Thread.sleep(20); } catch (InterruptedException ignored) {}
                        return k + ":90.25";
                    }), pool))
                    .toList();
            for (var f : futures) assert "EUR:90.25".equals(f.get());
        }
        assert dbHits.get() == 1; // 100 concurrent virtual threads -> strictly 1 DB query!
    }
}

```

*tested: compiled and run on JDK 21+*

**Watch out.** Two lines in `SingleFlightCache` separate Senior/Staff passes from Mid-level partial credit:

1. **Why `putIfAbsent(key, new CompletableFuture<>())` beats `computeIfAbsent(key, _ -> supplyAsync(...))`:** Zero extra thread-pool starvation (the caller thread itself executes the load directly outside the CHM lock!) and zero recursive `IllegalStateException: Recursive update` deadlock!

2. **Two-arg conditional `cache.remove(key, created)` on exception:** Unconditional `cache.remove(key)` could accidentally delete a *newer* valid entry if eviction/refresh intervened!

**See also:** [AL6.2](https://www.google.com/search?q=%23al6-2) · [AL13.1](https://www.google.com/search?q=%23al13-1) · [AL13.3](https://www.google.com/search?q=%23al13-3)

#### AL13.3 · ★★★ · Solve Classic Thread-Coordination Puzzles (*Dining Philosophers*, *Read-Write Web Crawler*, *Ordered Barrier / `Semaphore`*) without Deadlock or Starvation!

> **SHORT ANSWER**
>
> **Break *Dining Philosophers* deadlocks by breaking Coffman's *Circular Wait* condition—always acquire `(Math.min(leftFork, rightFork))` BEFORE `(Math.max(leftFork, rightFork))` (or cap concurrent diners at** $N - 1$ **via `new Semaphore(N - 1)`)!** For **Multi-Threaded Web Crawlers**, termination detection is the classic trap (`while (!queue.isEmpty())` exits prematurely when Queue is empty while 3 worker threads are mid-HTTP-fetch about to discover 20 new links!): track **`AtomicInteger inFlightTasks`** (increment *before* submitting each URL, decrement in `finally`, and shut down *only* when `inFlightTasks.decrementAndGet() == 0 && queue.isEmpty()`) or use `Phaser` / `ForkJoinPool`!

**DETAILED ANSWER**

Look at the clean **Multi-Threaded Same-Hostname Web Crawler** termination pattern using Java 21 Virtual Threads + `ConcurrentHashMap.newKeySet()` + `Phaser` / `inFlight` counting:

```
import java.net.URI;
import java.util.*;
import java.util.concurrent.*;
import java.util.function.Function;

public class ConcurrentWebCrawler {

    public static Set<String> crawlSameHost(String startUrl, Function<String, List<String>> htmlParser, int maxConcurrency) {
        String targetHost = URI.create(startUrl).getHost();
        Set<String> visited = ConcurrentHashMap.newKeySet();
        Semaphore bulkhead = new Semaphore(maxConcurrency); // Politeness concurrency cap!
        Phaser phaser = new Phaser(1); // '1' represents the main coordinating party

        try (ExecutorService executor = Executors.newVirtualThreadPerTaskExecutor()) {
            submitIfNew(startUrl, targetHost, visited, phaser, bulkhead, executor, htmlParser);
            phaser.arriveAndAwaitAdvance(); // Blocks cleanly until ALL recursively spawned tasks arrive & deregister!
        }
        return visited;
    }

    private static void submitIfNew(String url, String host, Set<String> visited, Phaser phaser,
                                    Semaphore bulkhead, ExecutorService exec, Function<String, List<String>> parser) {
        if (!host.equals(URI.create(url).getHost()) || !visited.add(url)) {
            return; // Atomic check-and-mark via ConcurrentHashMap.newKeySet().add()!
        }
        phaser.register(); // Increment active in-flight task count BEFORE submitting!
        exec.submit(() -> {
            try {
                bulkhead.acquire();
                List<String> links;
                try {
                    links = parser.apply(url);
                } finally {
                    bulkhead.release();
                }
                for (String next : links) {
                    submitIfNew(next, host, visited, phaser, bulkhead, exec, parser);
                }
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
            } finally {
                phaser.arriveAndDeregister(); // Decrements active task count reliably even on exception!
            }
        });
    }

    public static void main(String[] args) {
        Map<String, List<String>> web = Map.of(
                "http://booking.com/a", List.of("http://booking.com/b", "http://evil.com/x"),
                "http://booking.com/b", List.of("http://booking.com/a", "http://booking.com/c"),
                "http://booking.com/c", List.of()
        );
        Set<String> found = crawlSameHost("http://booking.com/a", u -> web.getOrDefault(u, List.of()), 4);
        assert found.equals(Set.of("http://booking.com/a", "http://booking.com/b", "http://booking.com/c"));
    }
}

```

*tested: compiled and run on JDK 21+*

**Watch out.** Notice **`!visited.add(url)`** on `ConcurrentHashMap.newKeySet()`: never write `if (!visited.contains(url)) { visited.add(url); ... }`—two threads checking `contains` simultaneously will both crawl the exact same URL! `Set.add()` on a concurrent set is a single atomic CAS operation returning `true` *only* to the single winning thread!

**See also:** [AL9.1](https://www.google.com/search?q=%23al9-1) · [AL13.1](https://www.google.com/search?q=%23al13-1) · [AL13.2](https://www.google.com/search?q=%23al13-2)

## AL14 · Practical tasks (Booking and Adyen style) (★★★ Must have)

#### AL14.1 · ★★★ · **Booking.com Style Practical Coding**: Hotel Availability, Consecutive Multi-Night Stay Pricing, & Top-$K$ Ranked Hotels from Reviews!

> **SHORT ANSWER**
>
> **Booking.com coding rounds avoid obscure math tricks in favor of **messy real-world travel domain rules**: modeling half-open stay dates **`[checkIn, checkOut)`** (a guest checking in Day 10 and checking out Day 13 occupies nights **`10, 11, 12` — NOT Day 13**!), finding contiguous night availability + cheapest combination of room tiers covering `guestCount`, and ranking hotels from raw review texts (tokenizing punctuation, deduplicating multiple reviews from the same `userId` or counting positive minus negative keyword weights with deterministic tie-breaking by `hotelId ASC`)!**

**DETAILED ANSWER**

Watch how clean domain records + **Prefix Sums over daily rates** make multi-night hotel stay availability and total-price search run in $O(1)$ per candidate hotel once indexed:

```
import java.util.*;

public class BookingHotelSearchTask {

    public record NightlyInventory(int availableRooms, long priceMinorUnits) {}
    public record StayQuote(int hotelId, long totalStayPriceMinor) {}

    // Given hotelId -> Map<epochDay, NightlyInventory>, find top K cheapest hotels able to host
    // 'roomsNeeded' EVERY consecutive night in [checkInDay, checkOutDay)!
    // Tie-breaker: lowest total price first, then smaller hotelId ascending!
    public static List<StayQuote> searchAvailableHotels(
            Map<Integer, Map<Integer, NightlyInventory>> catalog,
            int checkInDay, int checkOutDay, int roomsNeeded, int topK) {

        if (checkOutDay <= checkInDay || roomsNeeded <= 0) {
            throw new IllegalArgumentException("Invalid stay window or room count");
        }

        // Max-heap of size K keeps the K CHEAPEST quotes (worst of the top K sits at root for eviction!)
        Comparator<StayQuote> bestFirst = Comparator
                .comparingLong(StayQuote::totalStayPriceMinor)
                .thenComparingInt(StayQuote::hotelId);
        PriorityQueue<StayQuote> maxHeap = new PriorityQueue<>(topK + 1, bestFirst.reversed());

        for (var entry : catalog.entrySet()) {
            int hotelId = entry.getKey();
            Map<Integer, NightlyInventory> calendar = entry.getValue();

            long totalMinor = 0L;
            boolean availableAllNights = true;
            // Half-open [checkInDay, checkOutDay): guest does NOT occupy night of checkOutDay!
            for (int day = checkInDay; day < checkOutDay; day++) {
                NightlyInventory inv = calendar.get(day);
                if (inv == null || inv.availableRooms() < roomsNeeded) {
                    availableAllNights = false;
                    break;
                }
                totalMinor += inv.priceMinorUnits() * roomsNeeded;
            }

            if (availableAllNights) {
                maxHeap.offer(new StayQuote(hotelId, totalMinor));
                if (maxHeap.size() > topK) maxHeap.poll();
            }
        }

        List<StayQuote> result = new ArrayList<>(maxHeap);
        result.sort(bestFirst);
        return result;
    }

    public static void main(String[] args) {
        Map<Integer, Map<Integer, NightlyInventory>> catalog = Map.of(
                101, Map.of(1, new NightlyInventory(2, 10000), 2, new NightlyInventory(2, 12000)),
                102, Map.of(1, new NightlyInventory(5, 9000),  2, new NightlyInventory(0, 9000)), // Sold out night 2!
                103, Map.of(1, new NightlyInventory(3, 11000), 2, new NightlyInventory(3, 11000))
        );
        List<StayQuote> quotes = searchAvailableHotels(catalog, 1, 3, 2, 5);
        // Hotel 101: (10000+12000)*2 = 44000; Hotel 103: (11000+11000)*2 = 44000 -> 101 wins tie!
        assert quotes.equals(List.of(new StayQuote(101, 44000), new StayQuote(103, 44000)));
    }
}

```

*tested: compiled and run*

**Follow-Up Scale Optimization (Always Propose Proactively in Booking Rounds!):**
*"If `checkOut - checkIn` spans up to 30 nights across 100,000 hotels at `10,000 QPS`, we precompute per-hotel 365-day arrays: **(1) Prefix Sum of prices `pricePrefix[d]`** (`O(1)` range sum `pricePrefix[out] - pricePrefix[in]`), and **(2) Sparse Table / Segment Tree of `minAvailableRooms[in..out)`** (`O(1)` range-minimum availability check)!"*

**Watch out.** At Booking.com, **read every tie-breaking, punctuation-stripping, and half-open `[checkIn, checkOut)` boundary rule twice** before writing code, and structure your solution with clean domain `record`s rather than cryptically indexed `int[]` arrays!

**See also:** [AL7.2](https://www.google.com/search?q=%23al7-2) · [AL8.1](https://www.google.com/search?q=%23al8-1) · [AL12.1](https://www.google.com/search?q=%23al12-1)

#### AL14.2 · ★★★ · **Adyen Style Practical Coding**: Idempotent Payment Ledger, Exact Minor-Unit Fee Split (Zero Lost Cents!), and BIN Range Acquirer Routing!

> **SHORT ANSWER**
>
> **Adyen practical coding tasks grade heavily on **production fintech craftsmanship, exact arithmetic, concurrency safety, and clean OOP interfaces** (rather than dynamic programming puzzles): (1) **NEVER use `double` or `float` for money**—use `long` minor currency units (`cents`/`paise`) or `BigDecimal` with explicit `RoundingMode.HALF_EVEN`/`HALF_UP`; (2) When splitting a payment or fee across** $N$ **merchants/installments, distribute the **`remainder = totalMinor % N` pennies deterministically** so** $\sum \text{parts} == \text{totalMinor}$ **identically; (3) Enforce **`Idempotency-Key` deduplication**; and (4) Route 16-digit PANs against overlapping **BIN `[startBin, endBin]` ranges** using a `TreeMap` or Digit Trie (`0..9`) where the **most specific (longest prefix / narrowest range) rule wins**!**

**DETAILED ANSWER**

Study this clean, zero-dependency, concurrency-safe **Idempotent Payment & Exact Split Settlement Engine**—it hits every single rubric point Adyen engineers evaluate in live pairing and take-home reviews:

```
import java.util.*;
import java.util.concurrent.ConcurrentHashMap;

public class AdyenPaymentEngineTask {

    public record SplitShare(String accountId, int weight) {
        public SplitShare {
            Objects.requireNonNull(accountId);
            if (weight <= 0) throw new IllegalArgumentException("Weight must be > 0");
        }
    }

    public record LedgerPosting(String accountId, long amountMinor, String currency) {}
    public record PaymentReceipt(String paymentId, String status, List<LedgerPosting> postings) {}

    private final ConcurrentHashMap<String, PaymentReceipt> idempotencyStore = new ConcurrentHashMap<>();
    private final NavigableMap<Long, BinRule> binTable = new TreeMap<>();
    private record BinRule(long start6, long end6, String acquirerCode) {}

    // 1. Register non-overlapping 6-digit BIN range [start6, end6] -> O(log R) lookup!
    public void registerBinRange(long start6, long end6, String acquirerCode) {
        binTable.put(start6, new BinRule(start6, end6, acquirerCode));
    }

    public Optional<String> routeCardPan(String panDigits) {
        long bin6 = Long.parseLong(panDigits.substring(0, 6));
        var floor = binTable.floorEntry(bin6);
        if (floor != null && bin6 <= floor.getValue().end6()) {
            return Optional.of(floor.getValue().acquirerCode());
        }
        return Optional.empty();
    }

    // 2. Exact Weighted Minor-Unit Allocation (Largest Remainder / Penny-Conservation Guarantee!)
    // Guarantees sum(allocations) == totalMinor down to the exact cent — ZERO lost or invented pennies!
    public static List<LedgerPosting> allocateExactMinorUnits(
            long totalMinor, String currency, List<SplitShare> shares) {
        if (totalMinor < 0 || shares.isEmpty()) throw new IllegalArgumentException();
        long totalWeight = 0;
        for (SplitShare s : shares) totalWeight += s.weight();

        long[] exactFloors = new long[shares.size()];
        long[] remainders  = new long[shares.size()];
        long allocatedSum  = 0;

        for (int i = 0; i < shares.size(); i++) {
            long numerator = Math.multiplyExact(totalMinor, shares.get(i).weight());
            exactFloors[i] = numerator / totalWeight;
            remainders[i]  = numerator % totalWeight;
            allocatedSum  += exactFloors[i];
        }

        // Distribute leftover pennies (strictly < shares.size()) to highest fractional remainders!
        long leftoverPennies = totalMinor - allocatedSum;
        Integer[] order = new Integer[shares.size()];
        for (int i = 0; i < order.length; i++) order[i] = i;
        Arrays.sort(order, (a, b) -> Long.compare(remainders[b], remainders[a]));

        for (int i = 0; i < leftoverPennies; i++) {
            exactFloors[order[i]]++;
        }

        List<LedgerPosting> out = new ArrayList<>(shares.size());
        for (int i = 0; i < shares.size(); i++) {
            out.add(new LedgerPosting(shares.get(i).accountId(), exactFloors[i], currency));
        }
        return out;
    }

    // 3. Idempotent Capture Endpoint
    public PaymentReceipt captureIdempotent(String merchantId, String idempotencyKey,
                                            long totalMinor, String currency, List<SplitShare> splits) {
        String compositeKey = merchantId + ":" + idempotencyKey;
        return idempotencyStore.computeIfAbsent(compositeKey, _ ->
                new PaymentReceipt("PAY-" + UUID.randomUUID(), "CAPTURED",
                        allocateExactMinorUnits(totalMinor, currency, splits)));
    }

    public static void main(String[] args) {
        // Splitting €10.00 (1000 cents) equally 3 ways (1:1:1) -> MUST produce 334 + 333 + 333 == 1000!
        List<LedgerPosting> split = allocateExactMinorUnits(1000L, "EUR", List.of(
                new SplitShare("M1", 1), new SplitShare("M2", 1), new SplitShare("M3", 1)));
        assert split.stream().mapToLong(LedgerPosting::amountMinor).sum() == 1000L;
        assert split.get(0).amountMinor() == 334L && split.get(1).amountMinor() == 333L;

        AdyenPaymentEngineTask engine = new AdyenPaymentEngineTask();
        engine.registerBinRange(400000, 400999, "VISA_EU");
        assert engine.routeCardPan("4005129999999999").orElseThrow().equals("VISA_EU");
    }
}

```

*tested: compiled and run*

**Watch out.** Notice **`Math.multiplyExact(totalMinor, weight)`** and **Largest-Remainder Penny Conservation (`334 + 333 + 333 == 1000`)**! Naive `Math.round(1000 / 3.0)` gives `333 + 333 + 333 = 999` (losing 1 cent!) or on `2000 / 3.0` gives `667 + 667 + 667 = 2001` (inventing 1 cent out of thin air—an instant fail in double-entry accounting!).

**See also:** [AL7.2](https://www.google.com/search?q=%23al7-2) · [AL7.3](https://www.google.com/search?q=%23al7-3) · [AL13.2](https://www.google.com/search?q=%23al13-2)

#### AL14.3 · ★★★ · **Production Stateful Service Task**: Implement an In-Memory **Sliding-Window Fraud Velocity / Hit Counter** and **Webhook Signature & Replay Validator**!

> **SHORT ANSWER**
>
> **When asked to count events in the last `5 minutes (300s)` at `50,000 events/sec` (*Hit Counter / Card Velocity Fraud Rule: "Reject if > 5 attempts or > €2,000 on same card in last 300s"*), appending every individual timestamp into a `Deque` works great for low per-card velocity, whereas high-throughput global counters use a **Fixed-Size Circular Bucket Array (`long[300]` of 1-second buckets)** for strictly** $O(1)$ ****memory and**** $O(1)$ ****writes**!** Always inject `java.time.Clock` (or `LongSupplier epochMillis`) so unit tests verify window roll-over deterministically without `Thread.sleep()`!

**DETAILED ANSWER**

```
import java.util.ArrayDeque;
import java.util.Deque;
import java.util.concurrent.ConcurrentHashMap;
import java.util.function.LongSupplier;

public final class CardVelocityGuard {
    private record Attempt(long timestampMs, long amountMinor) {}

    private static final class CardWindow {
        final Deque<Attempt> attempts = new ArrayDeque<>();
        long rollingAmountMinor = 0L;
    }

    private final long windowMs;
    private final int maxCount;
    private final long maxVolumeMinor;
    private final LongSupplier clockMs;
    private final ConcurrentHashMap<String, CardWindow> windows = new ConcurrentHashMap<>();

    public CardVelocityGuard(long windowMs, int maxCount, long maxVolumeMinor, LongSupplier clockMs) {
        this.windowMs = windowMs;
        this.maxCount = maxCount;
        this.maxVolumeMinor = maxVolumeMinor;
        this.clockMs = clockMs;
    }

    // Per-card fine-grained locking: Card A's check NEVER blocks Card B!
    public boolean allowAndRecord(String cardHash, long amountMinor) {
        long now = clockMs.getAsLong();
        long cutoff = now - windowMs;
        CardWindow win = windows.computeIfAbsent(cardHash, _ -> new CardWindow());

        synchronized (win) {
            while (!win.attempts.isEmpty() && win.attempts.peekFirst().timestampMs() <= cutoff) {
                win.rollingAmountMinor -= win.attempts.pollFirst().amountMinor();
            }
            if (win.attempts.size() + 1 > maxCount || win.rollingAmountMinor + amountMinor > maxVolumeMinor) {
                return false; // Velocity fraud rule triggered!
            }
            win.attempts.addLast(new Attempt(now, amountMinor));
            win.rollingAmountMinor += amountMinor;
            return true;
        }
    }

    public static void main(String[] args) {
        long[] fakeClock = {1_000_000L};
        var guard = new CardVelocityGuard(60_000L, 2, 50_000L, () -> fakeClock[0]);
        assert guard.allowAndRecord("card_1", 30_000L);
        assert guard.allowAndRecord("card_1", 20_000L);
        assert !guard.allowAndRecord("card_1", 100L);    // Blocked: count 3 > maxCount 2!
        fakeClock[0] += 60_001L;                         // Advance clock past 60s window!
        assert guard.allowAndRecord("card_1", 40_000L);  // Old attempts expired cleanly!
    }
}

```

*tested: compiled and run*

**Watch out.** Proactively call out two production extensions after coding `CardVelocityGuard`: **(1)** wrap `windows` in a bounded **Caffeine cache (`expireAfterAccess(windowMs)`)** so inactive card hashes don't leak heap over months, and **(2)** in a multi-pod deployment, port the exact same logic to a 10-line atomic **Redis `ZSET` Lua script** (`ZREMRANGEBYSCORE` $\rightarrow$ `ZCARD` $\rightarrow$ `ZADD` $\rightarrow$ `PEXPIRE`).

**See also:** [AL4.3](https://www.google.com/search?q=%23al4-3) · [AL13.2](https://www.google.com/search?q=%23al13-2) · [AL14.2](https://www.google.com/search?q=%23al14-2)

## AL16 · Timed simulations (★★★ Must have)

#### AL16.1 · ★★★ · **Mock Round 1 (`45 Min` — Standard Big Tech Two-Problem Loop):** Warmup Medium (`15m`) + Graph/Heap Medium-Hard (`25m`) + Buffer (`5m`)!

> **SHORT ANSWER**
>
> **Target Pacing:**
>
> * **`00:00–02:00`:** Clarify constraints, nulls/duplicates, tie-breakers, and state brute-force $\rightarrow$ optimal Big-O *before* typing code!
>
> * **`02:00–14:00` (Problem 1 — *Group Shifted / Anagram Logs* or *Subarray Sum*):** Clean bug-free code + dry-run 1 normal case & 1 empty/edge case (`12m`).
>
> * **`14:00–40:00` (Problem 2 — *Cheapest Flights Within*** $K$ ***Stops*** **or *Network Delay Time + Path Reconstruction*):** Clarify why standard stateless Dijkstra needs modification for hop limits, code cleanly with helper `record`s, trace edge cases, and state exact Time & Space complexity!

**DETAILED ANSWER**

Set a real `45:00` phone timer right now and code both prompts below **without IDE autocomplete** (in a plain text buffer or CoderPad):

1. **Prompt 1A (`12 mins`):** Given `String[] logs` formatted `"<userId> <timestampSec> <action>"`, return all `userId`s (sorted ascending) who performed **at least `threshold` actions within any sliding `60-second` inclusive window `[t, t + 60]`**. *(Beware: logs are NOT guaranteed to arrive sorted by timestamp!)*

   * *Key Checkpoints:* Group timestamps per `userId` (`Map<String, List<Integer>>`), sort each user's list, run a 2-pointer sliding window `while (ts.get(right) - ts.get(left) > 60) left++; if (right - left + 1 >= threshold) break;` in $O(N \log N)$!

2. **Prompt 1B (`25 mins`):** Given $N$ cities, directed flights `[from, to, price]`, `src`, `dst`, and max stops `k`, return the **cheapest total price AND the actual list of cities visited `[src, ..., dst]`** using at most `k` intermediate stops (or empty list if unreachable).

   * *Key Checkpoints:* Bellman-Ford over `k + 1` relaxation rounds cloning `prevCost[]` + `parent[][]` (so a single round doesn't chain multiple hops!), OR Dijkstra tracking `minStopsVisited[city]` pruning states only when *both* `cost >= bestCost` AND `stops >= minStopsVisited[city]`!

**Self-Grading Rubric (`Pass` = 4/4):**

* Asked whether timestamps in 1A were sorted and whether `[t, t+60]` was inclusive?

* Avoided single-array Bellman-Ford mutation bug (relaxing an already-relaxed node in the same round chains `>1` edge per round!)?

* Zero integer-subtraction comparators?

* Finished dry-run trace by Minute `41:00`?

**See also:** [AL9.3](https://www.google.com/search?q=%23al9-3) · [AL16.2](https://www.google.com/search?q=%23al16-2)

#### AL16.2 · ★★★ · **Mock Round 2 (`60 Min` — Booking.com / Adyen Progressive 3-Part Domain Evolution Round)**!

> **SHORT ANSWER**
>
> **European product/fintech live-coding interviews (`Booking.com`, `Adyen`, `Uber Amsterdam`, `Stripe`) heavily favor a **3-Stage Progressive Requirement Evolution** where Part 1 takes 12 minutes, Part 2 changes a core assumption at Minute 20, and Part 3 adds concurrency or scale at Minute 38—testing whether your Part 1 code was *modular and readable enough to extend without rewriting from scratch*!**

**DETAILED ANSWER**

Set a `60:00` timer and build this 3-part **Merchant Payout Settlement Matcher** progressively (don't peek at Part 3 while coding Part 1!):

* **Part 1 (`00:00–18:00` — Core Domain & Exact Math):**
  Implement `PayoutService` processing `PaymentCaptured(paymentId, merchantId, grossMinor, currency)` events. Deduct a configurable tiered fee (`1.5%` rounded `HALF_EVEN` + fixed `10` minor units per transaction), reject duplicate `paymentId`s idempotently, and expose `long getPendingBalance(String merchantId, String currency)`.

* **Part 2 (`18:00–38:00` — Refunds, Chargebacks & Currency Isolation):**
  Support `PartialRefund(refundId, paymentId, refundMinor)`: validate `sum(allRefundsForPayment) <= originalGrossMinor` (throwing `DomainValidationException` if exceeded!), refund merchant balance accordingly (note: Adyen processing fixed `10`-cent fee is *non-refundable*), and expose `Optional<PayoutBatch> sweepPayout(merchantId, currency, minPayoutThresholdMinor)` which atomically zeroes out and returns all unsettled items *only if* net balance $\ge$ threshold (accounts in temporary negative chargeback balance roll forward!).

* **Part 3 (`38:00–55:00` — High-Concurrency Safety & Auditability):**
  Make `capture`, `refund`, and `sweepPayout` **100% thread-safe** under concurrent PSP webhooks *without* locking unrelated `(merchantId, currency)` pairs, and write 4 self-contained JUnit/`assert` tests proving zero lost cents under 50 concurrent threads!

**Self-Grading Rubric (`Strong Hire` Signals):**

* Used `record CurrencyAccountKey(String merchantId, String currency)` as map key rather than string-concatenated `"m1_EUR"`!

* Kept `PaymentState` immutable or locked finely per `merchantAccount` (`ConcurrentHashMap.compute` / per-account lock) rather than `synchronized` on the whole service!

* Wrote unit assertions as you finished each part instead of waiting until Minute 56!

**See also:** [AL13.2](https://www.google.com/search?q=%23al13-2) · [AL14.2](https://www.google.com/search?q=%23al14-2)

#### AL16.3 · ★★★ · **Mock Round 3 (`45 Min` — High-Difficulty DSA + Optimization Pivot):** *LRU with Min-Heap / Tree / Monotonic Stack* Under Live Pushback!

> **SHORT ANSWER**
>
> **Simulate the stressful moment when your initial** $O(N \log N)$ **or** $O(N^2)$ **idea works, and at Minute 18 the interviewer asks: *"Can we bring query time down to*** $O(1)$ ***/*** $O(N)$ ***if memory is bounded?"*** Practice thinking out loud calmly through the **Bottleneck Identification Trigger**: *"Right now my bottleneck is repeated linear scanning for the next smaller boundary (`O(N)`)* $\rightarrow$ *replace with Monotonic Stack (`O(1)` amortized); or repeated sorting of top-K (`O(N log N)`)* $\rightarrow$ *replace with Size-K Heap (`O(N log K)`) or Bucket Sort (`O(N)` when frequencies* $\le N$*)!"*

**DETAILED ANSWER**

Set a `45:00` timer and solve both under strict optimal-complexity constraints:

1. **Prompt 3A (`20 mins` — *Trapping Rain Water*, LC 42 Hard):** Given elevation bars `int[] height`, compute trapped water in $O(N)$ **time AND** $O(1)$ **auxiliary space** (Two-Pointer `leftMax` / `rightMax` inward squeeze—be ready to explain *why* moving the shorter side `height[left] <= height[right]` guarantees `leftMax` is the true bottleneck regardless of unseen taller mountains in the middle!).

2. **Prompt 3B (`20 mins` — *Serialize and Deserialize Binary Tree*, LC 297 Hard):** Design `String serialize(TreeNode root)` and `TreeNode deserialize(String data)` supporting arbitrary negative integers and duplicate node values (Pre-order DFS with explicit `"#"` null markers and `","` delimiters—avoiding `String.split(",")` regex overhead if streaming via index pointer!).

**See also:** [AL4.2](https://www.google.com/search?q=%23al4-2) · [AL7.1](https://www.google.com/search?q=%23al7-1)

## AL17 · Bit tricks and math (★ Good to have)

#### AL17.1 · ★ · What 5 **Bitwise Primitives** (`XOR` cancellation, `n & (n - 1)`, unsigned shift `>>>`, Bitmask Subsets) actually appear in modern interviews?

> **SHORT ANSWER**
>
> **You only need five practical bit tricks: (1) **`x ^ x == 0` and `x ^ 0 == x`** (commutative/associative cancellation: *Single Number*, *Missing Number*), (2) **`n & (n - 1)` clears the lowest set `1`-bit** (`n > 0 && (n & (n - 1)) == 0` tests Power-of-Two in** $O(1)$**, and looping clears** $k$ **set bits in** $O(k)$**—or call `Integer.bitCount(n)`!), (3) **`n & -n` isolates the lowest set `1`-bit** (Fenwick Tree / Single Number III), (4) **`>>>` logical unsigned right-shift** (fills top sign bit with `0` instead of sign-extending negative numbers endlessly like `>>`!), and (5) **`int mask` (`0 .. (1 << N) - 1`)** representing subsets/visited states for** $N \le 20$ **in** $O(1)$ **register ops!**

**DETAILED ANSWER**

```
public class EssentialBitTricks {

    // Single Number III: Every element appears twice EXCEPT two distinct numbers [a, b]. Find [a, b] in O(N) time, O(1) space!
    public static int[] singleNumberTwoUniques(int[] nums) {
        int xorAll = 0;
        for (int x : nums) xorAll ^= x; // Equals (a ^ b); guaranteed != 0 since a != b!

        int diffBit = xorAll & -xorAll; // Isolates rightmost bit where 'a' and 'b' differ!
        int a = 0, b = 0;
        for (int x : nums) {
            if ((x & diffBit) == 0) a ^= x; // Duplicates fall into the same bucket and XOR-cancel to 0!
            else                    b ^= x;
        }
        return new int[]{a, b};
    }

    public static boolean isPowerOfTwo(int n) {
        return n > 0 && (n & (n - 1)) == 0;
    }

    public static void main(String[] args) {
        int[] pair = singleNumberTwoUniques(new int[]{1, 2, 1, 3, 2, 5});
        assert (pair[0] == 3 && pair[1] == 5) || (pair[0] == 5 && pair[1] == 3);
        assert isPowerOfTwo(1024) && !isPowerOfTwo(0) && !isPowerOfTwo(Integer.MIN_VALUE);
    }
}

```

*tested: compiled and run*

**Watch out.** Know built-in JDK intrinsics (`Integer.bitCount(x)`, `Integer.numberOfLeadingZeros(x)`, `Integer.highestOneBit(x)`)—HotSpot JIT compiles them directly into **single-cycle hardware CPU instructions (`POPCNT`, `LZCNT`)**!

**See also:** [AL5.1](https://www.google.com/search?q=%23al5-1) · [AL17.2](https://www.google.com/search?q=%23al17-2)

#### AL17.2 · ★ · Cover Essential Coding-Round Math: **GCD / LCM**, **Fast Modular Exponentiation**, **Reservoir Sampling**, and **Fisher-Yates Shuffle**!

> **SHORT ANSWER**
>
> **Memorize four compact 6-line math utilities: (1) **Euclidean `gcd(a, b)`** (`b == 0 ? a : gcd(b, a % b)`, computing `lcm = (a / gcd(a, b)) * b`—divide *before* multiplying to avoid overflow!), (2) **Binary Exponentiation (`pow(x, n)`)** in** $O(\log n)$ **squaring steps (handling `n == Integer.MIN_VALUE` by casting exponent to `long`!), (3) **Fisher-Yates Shuffle** (`j = rand.nextInt(i + 1)`—using `rand.nextInt(n)` creates biased non-uniform permutations!), and (4) **Reservoir Sampling** (picking** $K$ **uniformly random samples from an unknown-length infinite stream in 1 pass and** $O(K)$ **RAM)!**

**DETAILED ANSWER**

```
import java.util.concurrent.ThreadLocalRandom;

public class MathAndSampling {

    // 1. Binary Exponentiation mod M in O(log exp) — Handles huge exponents cleanly!
    public static long modPow(long base, long exp, long mod) {
        long result = 1L;
        base %= mod;
        while (exp > 0) {
            if ((exp & 1L) == 1L) result = (result * base) % mod;
            base = (base * base) % mod;
            exp >>>= 1;
        }
        return result;
    }

    // 2. Unbiased In-Place Fisher-Yates Shuffle (All N! permutations have exact 1/N! probability!)
    public static void shuffle(int[] arr) {
        var rng = ThreadLocalRandom.current();
        for (int i = arr.length - 1; i > 0; i--) {
            int j = rng.nextInt(i + 1); // MUST pick from [0 .. i], NEVER [0 .. n - 1]!
            int tmp = arr[i]; arr[i] = arr[j]; arr[j] = tmp;
        }
    }

    // 3. Reservoir Sampling (Size K = 1 shown; generalizes to K): Uniform 1/N probability on streaming Iterator!
    public static <T> T sampleOneFromStream(Iterable<T> stream) {
        var rng = ThreadLocalRandom.current();
        T chosen = null;
        long count = 0;
        for (T item : stream) {
            count++;
            if (rng.nextLong(count) == 0L) { // Replace with probability 1 / count!
                chosen = item;
            }
        }
        return chosen;
    }

    public static void main(String[] args) {
        assert modPow(2, 10, 1_000_000_007L) == 1024L;
        int[] deck = {1, 2, 3, 4, 5};
        shuffle(deck);
        assert sampleOneFromStream(java.util.List.of("only")).equals("only");
    }
}

```

*tested: compiled and run*

**Watch out.** If `pow(double x, int n)` passes `n = Integer.MIN_VALUE (-2,147,483,648)`, writing `n = -n` on an `int` **overflows right back to `-2,147,483,648`**! Always widen `long exp = n; if (exp < 0) { x = 1.0 / x; exp = -exp; }` first!

**See also:** [AL17.1](https://www.google.com/search?q=%23al17-1)

## AL18 · Advanced structures (★ Good to have)

#### AL18.1 · ★ · When do you need a **Fenwick Tree (Binary Indexed Tree)** or **Segment Tree** instead of a Prefix-Sum array?

> **SHORT ANSWER**
>
> **Static Prefix Sums (`prefix[r + 1] - prefix[l]`) answer range sums in** $O(1)$**, *but* updating 1 element `nums[i] += delta` forces rebuilding the rest of the prefix array in** $O(N)$**!** Whenever an array receives **interleaved Point Updates AND Range Sum Queries** (*Range Sum Query Mutable*, *Count of Smaller Numbers After Self*), a **15-line Fenwick Tree (Binary Indexed Tree)** gives $O(\log N)$ **updates and** $O(\log N)$ **prefix sums** in a single flat `long[n + 1]` array using `i += i & -i` and `i -= i & -i`! Reach for a full **Segment Tree** ($4N$ array) only when the range operator is **non-invertible** (like dynamic `Range Minimum / Maximum` where you cannot subtract `prefixMin(l-1)` from `prefixMin(r)`!) or requires lazy range updates.

**DETAILED ANSWER**

A **Fenwick Tree** is `4x` shorter to type under interview time pressure than a Segment Tree—memorize its two 4-line loops:

```
public final class FenwickTree {
    private final long[] bit; // 1-indexed!

    public FenwickTree(int size) {
        this.bit = new long[size + 1];
    }

    // Adds 'delta' to 0-indexed position 'idx' in O(log N)
    public void add(int idx, long delta) {
        for (int i = idx + 1; i < bit.length; i += i & -i) {
            bit[i] += delta;
        }
    }

    // Prefix sum of [0 .. idxInclusive] in O(log N)
    public long prefixSum(int idxInclusive) {
        long sum = 0L;
        for (int i = idxInclusive + 1; i > 0; i -= i & -i) {
            sum += bit[i];
        }
        return sum;
    }

    // Range sum of [left .. rightInclusive] in O(log N)
    public long rangeSum(int left, int rightInclusive) {
        return prefixSum(rightInclusive) - (left > 0 ? prefixSum(left - 1) : 0L);
    }

    public static void main(String[] args) {
        FenwickTree ft = new FenwickTree(5);
        ft.add(0, 10); ft.add(2, 20); ft.add(4, 30);
        assert ft.rangeSum(0, 4) == 60L && ft.rangeSum(1, 3) == 20L;
        ft.add(2, 5); // Update index 2: 20 -> 25
        assert ft.rangeSum(1, 3) == 25L;
    }
}

```

*tested: compiled and run*

**See also:** [AL14.1](https://www.google.com/search?q=%23al14-1) · [AL17.1](https://www.google.com/search?q=%23al17-1) · [AL18.2](https://www.google.com/search?q=%23al18-2)

#### AL18.2 · ★ · Explain **Rolling Hash (Rabin-Karp)** / **KMP** for Linear Substring Search and **Bloom Filters / HyperLogLog** Probabilistic Structures!

> **SHORT ANSWER**
>
> **Java's `String.indexOf` runs naive two-way scanning (**$O(N \cdot M)$ **worst-case on pathological `"aaa...ab"` strings): **Rabin-Karp Rolling Polynomial Hash** slides a fixed-width hash window in** $O(1)$ **per character—powering *Longest Duplicate Substring* (Binary Search on length** $L$ **+ Rolling Hash!), multi-pattern plagiarism search, and Dropbox content-defined chunking!** For massive streaming sets that cannot fit in RAM: a **Bloom Filter** ($k$ hash functions over $m$-bit array) answers set membership with **zero false negatives** and tunable false positives (`~1%` at `10 bits/element`, deletions require Counting/Cuckoo filters), while **HyperLogLog** estimates distinct cardinality (`COUNT(DISTINCT userId)` over 1 billion events) inside **`12 KB` of RAM with `~0.81%` standard error**!

**DETAILED ANSWER**

```
import java.util.BitSet;

public final class SimpleBloomFilter {
    private final BitSet bits;
    private final int bitSize;
    private final int numHashes;

    public SimpleBloomFilter(int expectedElements, double falsePositiveRate) {
        // Optimal bit array size: m = -n * ln(p) / (ln 2)^2; optimal hashes: k = (m / n) * ln 2
        this.bitSize = Math.max(64, (int) Math.ceil(-expectedElements * Math.log(falsePositiveRate) / Math.pow(Math.log(2), 2)));
        this.numHashes = Math.max(1, (int) Math.round(((double) bitSize / expectedElements) * Math.log(2)));
        this.bits = new BitSet(bitSize);
    }

    public void add(String item) {
        int h1 = item.hashCode();
        int h2 = Integer.rotateLeft(h1, 16) ^ 0x5bd1e995;
        for (int i = 0; i < numHashes; i++) {
            int combined = Math.floorMod(h1 + i * h2, bitSize); // Kirsch-Mitzenmacher double-hashing trick!
            bits.set(combined);
        }
    }

    public boolean mightContain(String item) {
        int h1 = item.hashCode();
        int h2 = Integer.rotateLeft(h1, 16) ^ 0x5bd1e995;
        for (int i = 0; i < numHashes; i++) {
            int combined = Math.floorMod(h1 + i * h2, bitSize);
            if (!bits.get(combined)) return false; // 100% DEFINITELY NOT PRESENT!
        }
        return true; // Probably present (within falsePositiveRate)
    }

    public static void main(String[] args) {
        var bf = new SimpleBloomFilter(1000, 0.01);
        bf.add("ord_9981");
        assert bf.mightContain("ord_9981") && !bf.mightContain("never_inserted_xyz");
    }
}

```

*tested: compiled and run*

**Watch out.** Notice **`Math.floorMod(hash, bitSize)`** instead of `Math.abs(hash) % bitSize`! In Java, **`Math.abs(Integer.MIN_VALUE)` returns negative `-2,147,483,648`** (because two's complement `MAX_VALUE` is `2,147,483,647`), crashing `bits.set(...)` with `IndexOutOfBoundsException` 1 in 4 billion times in production! Always use **`Math.floorMod(h, m)`** or `(h & 0x7fffffff) % m`!

**See also:** [AL17.1](https://www.google.com/search?q=%23al17-1) · [AL18.1](https://www.google.com/search?q=%23al18-1)

## ALQ · Self-check coding-round quiz (★★ Should have)

Spot the hidden time-limit, overflow, or concurrency bug in each of these 6 interview snippets!

#### ALQ.1 · ★★★ · Bug Hunt: In a Graph BFS over a $1000 \times 1000$ grid, a candidate writes:

```
queue.offer(start);
while (!queue.isEmpty()) {
    int[] curr = queue.poll();
    visited[curr[0]][curr[1]] = true;
    for (int[] next : neighbors(curr)) {
        if (!visited[next[0]][next[1]]) queue.offer(next);
    }
}

```

Why does this hit `Time Limit Exceeded` / `OutOfMemoryError` on a simple open $1000 \times 1000$ grid?

> **SHORT ANSWER**
>
> **Marking `visited = true` on **`poll()` instead of `offer()`** allows multiple cells in wave** $d$ **to enqueue the exact same unpopped cell in wave** $d + 1$ **repeatedly—causing exponential duplicate blow-up in the queue!**

**DETAILED ANSWER**

Set `visited[startR][startC] = true` before the loop, and set **`visited[nr][nc] = true` right inside the `if (!visited[nr][nc])` block immediately before calling `queue.offer(...)`**, guaranteeing every grid cell enters the queue **at most once** ($1,000,000$ enqueues max).

**See also:** [AL9.1](https://www.google.com/search?q=%23al9-1)

#### ALQ.2 · ★★★ · Bug Hunt: A candidate stores `Player(String id, int score)` inside `TreeSet<Player> leaderboard = new TreeSet<>((a, b) -> b.score() - a.score())`. Two bugs fail hidden test cases immediately—name both!

> **SHORT ANSWER**
>
> **Bug 1 (Silent Data Loss!): `TreeSet` uses `compare(a, b) == 0`—NOT `equals()`—to define set uniqueness, so adding a second distinct player with the same score (`1500`) returns `false` and **silently drops them from the leaderboard**! Bug 2 (32-Bit Signed Overflow!): `b.score() - a.score()` overflows when scores have opposite signs (e.g., `1_500_000_000 - (-1_500_000_000)` wraps negative!).**

**DETAILED ANSWER**

Fix both cleanly in 1 line:

```
Comparator.comparingInt(Player::score).reversed().thenComparing(Player::id)

```

**See also:** [AL7.2](https://www.google.com/search?q=%23al7-2) · [AL12.1](https://www.google.com/search?q=%23al12-1)

#### ALQ.3 · ★★★ · Bug Hunt: A candidate implements positive bucket routing in Java: `int bucket = Math.abs(key.hashCode()) % numBuckets;`. Every test passes in QA, then once a day in production a user request crashes with `ArrayIndexOutOfBoundsException: Index -8 out of bounds for length 16`! Why?

> **SHORT ANSWER**
>
> **Whenever `key.hashCode()` happens to equal `Integer.MIN_VALUE (-2,147,483,648)` (e.g., string `"polygenelubricants"`!), **`Math.abs(Integer.MIN_VALUE)` overflows and returns negative `-2,147,483,648`**, and Java's `%` remainder operator preserves the negative sign (`-8`)!**

**DETAILED ANSWER**

Never use `Math.abs(h) % n` for hash bucketing in Java! Always write **`Math.floorMod(key.hashCode(), numBuckets)`** (guaranteed `[0 .. numBuckets - 1]`) or bitmask `(key.hashCode() & 0x7fffffff) % numBuckets`.

**See also:** [AL18.2](https://www.google.com/search?q=%23al18-2)

#### ALQ.4 · ★★ · Bug Hunt: In an Adyen payment-splitting interview, a candidate splits `€100.00` across 3 equal installments via `double part = Math.round((100.0 / 3.0) * 100.0) / 100.0;`. Give TWO reasons why a fintech interviewer immediately flags this!

> **SHORT ANSWER**
>
> **(1) Binary IEEE-754 `double` cannot represent `0.10` or base-10 cents accurately (accumulating rounding drift across additions), and (2) `33.33 + 33.33 + 33.33 = 99.99`, **losing `€0.01`** and breaking the double-entry ledger invariant** $\sum \text{installments} == \text{total}$**!**

**DETAILED ANSWER**

Represent money strictly in `long` minor units (`10000L` cents) or `BigDecimal`, compute integer quotients `10000 / 3 = 3333`, and distribute the `10000 % 3 = 1` remainder cent deterministically (`[3334, 3333, 3333]`) so the sum equals `10000L` identically!

**See also:** [AL14.2](https://www.google.com/search?q=%23al14-2)

#### ALQ.5 · ★★★ · Bug Hunt: Inside a thread-safe cache, a candidate writes:

```
ConcurrentHashMap<String, Profile> cache = new ConcurrentHashMap<>();
public Profile getProfile(String userId) {
    return cache.computeIfAbsent(userId, id -> slowHttpFetchProfile(id));
}

```

Why can this severely degrade throughput on *unrelated* user IDs (or even deadlock)?

> **SHORT ANSWER**
>
> **`ConcurrentHashMap.computeIfAbsent` holds an internal **synchronized lock on the hash-bin head node** for the entire duration of the mapping lambda—so a 3-second `slowHttpFetchProfile` blocks *every other thread reading/writing ANY distinct `userId` that happens to collide into that same hash bucket* (and throws `IllegalStateException` / deadlocks if the callback touches `cache` recursively)!**

**DETAILED ANSWER**

Store `ConcurrentHashMap<String, CompletableFuture<Profile>>` instead ([AL13.2](https://www.google.com/search?q=%23al13-2)), where `putIfAbsent(id, new CompletableFuture<>())` releases the bucket lock in nanoseconds and executes the slow HTTP fetch **outside** the map lock while still coalescing duplicate concurrent requests for the same `userId`!

**See also:** [AL13.2](https://www.google.com/search?q=%23al13-2)

#### ALQ.6 · ★★ · Bug Hunt: In *Dijkstra's Shortest Path*, a candidate pushes updated distances into `PriorityQueue<State> pq` whenever `newDist < dist[v]`, and inside `while (!pq.isEmpty())` immediately iterates `for (Edge e : adj.get(curr.node()))` WITHOUT checking `if (curr.dist() > dist[curr.node()]) continue;`. Is the final `dist[]` answer wrong, or what breaks?

> **SHORT ANSWER**
>
> **Final `dist[]` values are still mathematically correct (on non-negative weights), **HOWEVER time complexity degrades catastrophically from**** $O((V + E) \log V)$ ****to exponential /**** $O(V \cdot E)$ ****on dense adversarial graphs** because every outdated, superseded `(node, oldHigherDist)` entry sitting in the heap re-scans all outgoing edges of `node`!**

**DETAILED ANSWER**

Adding that single 1-line guard **`if (curr.dist() > dist[curr.node()]) continue;`** right after `pq.poll()` skips every stale heap entry in $O(1)$ and guarantees each vertex's adjacency list is relaxed **at most once**!

**See also:** [AL9.3](https://www.google.com/search?q=%23al9-3)