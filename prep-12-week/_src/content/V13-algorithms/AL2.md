# AL2 · Arrays, strings, hashing and prefix sums
RATING: 3
DEPTH: Asked in almost every timed assessment and as the warm-up of live rounds. Solve the six must-have problems from memory in under 25 minutes each, skim the two-star ones, and read the one-star one once.

## Notes
These problems are the warm-up of almost every timed assessment: one array or string, one or two passes, and a small structure that remembers what you have seen. Your first move is always the same. Say the brute force (usually a nested loop, O(n²)), name the repeated work, and remove it with a lookup, a precomputed sum or an in-place trick. Then say the new time and space.

### The four tools
- **Hash set** answers "have I seen this value?" in O(1) on average. Use it for duplicates, membership and the "is this the start of a run?" test.
- **Hash map** answers "what do I know about this key?". Typical maps: value to index (Two Sum), canonical key to list (anagram groups), prefix sum to count (subarray sums).
- **Prefix sums** turn "sum of a slice" into one subtraction. With `prefix[0] = 0` and `prefix[i + 1] = prefix[i] + a[i]`, the sum of `a[i..j]` is `prefix[j + 1] - prefix[i]`. Build once in O(n), then each query costs O(1). Prefix and suffix products follow the same idea.
- **In-place tricks** give O(1) extra space: a reader and a writer pointer, swaps from both ends, reversal and three-way partition. Write the loop invariant as a comment before you code the loop.

### Signals in the statement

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

### Costs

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

### Traps
- **Arrays as keys.** A Java `int[]` uses identity `equals` and `hashCode`, so two arrays with the same content are different keys. Use a `String` or a `List<Integer>` instead. A record with an array component does not help, because its `equals` calls the array's `equals`. In Python a list key raises `TypeError`; use a tuple.
- **Overflow.** The Java Language Specification says integer operators do not indicate overflow, so `int` wraps silently. Use `long` for sums, products and counts, or `Math.addExact` and `Math.multiplyExact` to fail loudly. Python integers have unlimited precision. With a `Map<Long, ...>`, look up with a `long`: `get(5)` boxes an `Integer` and never matches.
- **Negative numbers break sliding windows.** A window needs "adding an element never lowers the sum". With negatives, use prefix sums and a map.
- **Iteration order.** `HashMap` and `HashSet` guarantee no order, so sort before you assert. Do not add or remove entries while you iterate: Java throws `ConcurrentModificationException` on a best-effort basis, and Python may raise `RuntimeError`.
- **Modulo.** Java integer `%` keeps the sign of the dividend and throws on a zero divisor. Use `Math.floorMod` for negative values, and guard empty input.

```java run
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

EXAMPLE: Take `[3, 4, -2, 5]` and `k = 7`. The prefix sums are 0, 3, 7, 5, 10. At prefix 10 the map holds 3, which is `10 - 7`, so the slice after it, `[4, -2, 5]`, sums to 7. One lookup finds it, and the negative number does no harm.

WATCH: The hash-map answers use O(n) extra space, so expect "can you avoid the extra memory?". Know the cases that have an answer: Two Sum on sorted input (two pointers) and subarray sums of positive numbers (sliding window).

CHEAT:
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

## Questions
### 1. ★★★ Two Sum: find the positions of two numbers in an array that add up to a given target
KEYWORDS: two sum, hash map, complement, one pass, array, pair sum
PROBLEM: pattern=hashing; level=easy; target=10 min; practice=LeetCode 1; 4w=D1
> **Remember each value and its index in a hash map, and look up `target - x` for every new `x`.** If the complement was seen earlier, you have the pair. Look up before you store, so an element never pairs with itself.
> O(n) time, O(n) space. The brute force over all pairs is O(n²).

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

```java run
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

**Python solution**

```python run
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

SAY: The brute force checks every pair in O(n²). The inner loop is only a search, so I will replace it with a hash map from value to index and finish in one pass.
SEE: AL2.5
READ: [HashMap (Java SE 25)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/HashMap.html) · [LeetCode 1: Two Sum](https://leetcode.com/problems/two-sum/)

### 2. ★★★ Group anagrams: split a list of words into groups of words that use exactly the same letters
KEYWORDS: anagram, group by, canonical key, hash map, sorting, letter counts
PROBLEM: pattern=hashing; level=medium; target=20 min; practice=LeetCode 49; 4w=D1
> **Give every word a canonical key that is the same for all its anagrams, then group the words by that key in a hash map.** The key is the sorted letters, or the count of each letter.
> O(n·k) time with letter counts (O(n·k log k) with sorting) and O(n·k) space, for n words of length k.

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

```java run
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

**Python solution**

```python run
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

**Edge cases**

- The empty string has a key of its own (all counts zero), so empty words form one group. This is a classic missed case.
- Duplicate words stay duplicated: `["ab", "ba", "ab"]` is one group of three.
- No anagrams at all: every word is its own group. All anagrams: one group.
- Letters outside `a` to `z` break the count array (`ArrayIndexOutOfBoundsException`). Use the sorted key instead.
- The order of groups from a `HashMap` is unspecified, so sort before you assert.

WATCH: Do not use the `int[]` or `char[]` itself as the key in Java. Arrays use identity `equals` and `hashCode`, so no two words would ever share a key, and every word would be its own group. In Python a list key fails loudly with `TypeError`; in Java it fails silently.

**Follow-ups to expect**

- *Check whether two words are anagrams.* Compare two count arrays, or add counts for one word and subtract for the other: O(k) (LeetCode 242).
- *Find all anagrams of a pattern inside a long string.* Slide a window of the pattern's length and update the counts as it moves, O(n) (topic AL3, LeetCode 438).
- *Unicode or a large alphabet.* Use the sorted key, or build the key from the sorted `(character, count)` pairs.

READ: [The Map Interface, Java Tutorials](https://docs.oracle.com/javase/tutorial/collections/interfaces/map.html) · [collections.defaultdict, Python docs](https://docs.python.org/3/library/collections.html#collections.defaultdict) · [LeetCode 49: Group Anagrams](https://leetcode.com/problems/group-anagrams/)

### 3. ★★★ Product of array except self: for each position, compute the product of all the other elements, without division
KEYWORDS: prefix product, suffix product, no division, zeros, array, O(1) extra space
PROBLEM: pattern=prefix and suffix products; level=medium; target=20 min; practice=LeetCode 238; 4w=D2
> **Multiply what lies left of each index by what lies right of it.** Fill the result with the left products in one pass, then sweep from the right with a running suffix product and multiply it in.
> O(n) time, O(1) extra space besides the result. There is no division, so zeros need no special case.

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

```java run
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

**Python solution**

```python run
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

**Edge cases**

- One zero: only the position of the zero gets a non-zero value. Two or more zeros: every result is 0. The two sweeps handle both with no extra code.
- Negative numbers: the signs just multiply through.
- Overflow: Java `int` multiplication wraps silently. The statement promises that the products fit. If it did not, use `long` or `Math.multiplyExact`. Python needs nothing.
- Length 1 has no "other" elements (the product of nothing is 1 by convention), and length 0 returns an empty array. Ask the interviewer.

**Follow-ups to expect**

- *Division is allowed.* Count the zeros and use the three cases above. It is still O(n).
- *The answer is needed modulo a prime.* Division would need a modular inverse, and a value that is a multiple of the modulus has none. Prefix and suffix products need no inverse, so they stay safe.
- *Where else does the idea help?* Prefix and suffix maximums solve Trapping Rain Water (LeetCode 42), and prefix sums solve Find Pivot Index (LeetCode 724).

SEE: AL2.5
READ: [Array cheatsheet for coding interviews, Tech Interview Handbook](https://www.techinterviewhandbook.org/algorithms/array/) · [LeetCode 238: Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/)

### 4. ★★★ Longest consecutive sequence: find the length of the longest run of consecutive integers in an unsorted array
KEYWORDS: hash set, consecutive sequence, run start, unsorted array, O(n)
PROBLEM: pattern=hash set; level=medium; target=25 min; practice=LeetCode 128; 4w=D2
> **Put every number in a hash set, and start counting only from numbers whose predecessor `x - 1` is missing.** From each such start, walk `x + 1`, `x + 2`, ... while the numbers are in the set.
> O(n) time, O(n) space. Each number is walked over at most once, so the inner loop is not quadratic.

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

```java run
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

**Python solution**

```python run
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

**Edge cases**

- An empty array gives 0.
- Duplicates: the set drops them, so `[1, 1, 1]` gives 1.
- Negative numbers and zero need no special handling.
- Extreme values: in Java, `Integer.MIN_VALUE - 1` wraps to `Integer.MAX_VALUE`, and `Integer.MAX_VALUE + 1` wraps to `Integer.MIN_VALUE`. That creates a false predecessor or a run that wraps around. The code guards both ends, and the test uses `MIN_VALUE`, `MIN_VALUE + 1` and `MAX_VALUE`.
- Do not use a boolean array indexed by value: the range of values can be huge.

SAY: The inner loop only runs for the first number of a run, and every number belongs to one run, so the total work is linear.

**Follow-ups to expect**

- *Return the run itself.* Remember the start value and the length of the best run.
- *The numbers arrive one by one.* Keep a map from run ends to run lengths. Each insert merges the runs on both sides in O(1).
- *Solve it with Union-Find.* Union `x` with `x + 1` when both are present, then take the largest set. It is the same idea with more code.

SEE: AL2.1
READ: [HashSet (Java SE 25)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/HashSet.html) · [Set types, Python docs](https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset) · [LeetCode 128: Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/)

### 5. ★★★ Subarray sum equals K: count the contiguous subarrays of an integer array whose sum is exactly K
KEYWORDS: subarray sum equals k, prefix sum, hash map, running sum, negative numbers, count subarrays
PROBLEM: pattern=prefix sum with hash map; level=medium; target=25 min; practice=LeetCode 560; 4w=D23
> **Keep a running prefix sum and a hash map that counts how often each prefix sum has occurred.** A subarray ending here sums to `K` once for every earlier prefix equal to `prefix - K`. Seed the map with `{0: 1}`.
> O(n) time, O(n) space. It works with negative numbers, where a sliding window does not.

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

```java run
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

**Python solution**

```python run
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

**Edge cases**

- Zeros and `k = 0`: `[0, 0, 0]` gives 6, so the map needs counts, not just a set.
- Negative numbers: `[1, -1, 1]` with `k = 1` gives 3.
- A missing seed: without `{0: 1}`, `[3]` with `k = 3` gives 0 instead of 1.
- Overflow: use a `long` prefix. Four copies of `2^30` add up to `2^32`, which wraps to 0 in an `int`, so an `int` version wrongly counts the whole array when `k = 0`. The test checks this.
- The answer itself can reach n(n+1)/2, which passes the `int` range from n = 65,536. Use a `long` count for bigger arrays.

WATCH: With a `Map<Long, Integer>`, every lookup key must be a `long`. A lookup with an `int` expression boxes to `Integer`, never matches a `Long` key, and silently returns the default.

**Follow-ups to expect**

- *Longest subarray with sum `k`.* Store the first index of each prefix sum instead of a count, and take `j - firstIndex[prefix - k]`. Equal numbers of 0 and 1 (Contiguous Array, LeetCode 525) is the same idea with sum 0, after you map 0 to -1.
- *Subarray sums divisible by `k`* (LeetCode 974 and 523). Key the map by `prefix mod k`. In Java, normalise negative remainders with `Math.floorMod`.
- *All numbers are positive.* A sliding window also works, in O(1) space.

SAY: A sliding window needs the sum to move in one direction, and negative numbers break that, so I use prefix sums and a map of counts.
SEE: AL2.1, AL2.6
READ: [Prefix sum, Wikipedia](https://en.wikipedia.org/wiki/Prefix_sum) · [Introduction to Prefix Sums, USACO Guide](https://usaco.guide/silver/prefix-sums) · [LeetCode 560: Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/)

### 6. ★★★ Maximum subarray: find the largest sum of any non-empty contiguous part of an integer array (Kadane's algorithm)
KEYWORDS: kadane, kadane's algorithm, maximum subarray, dynamic programming, greedy, contiguous sum
PROBLEM: pattern=dynamic programming or greedy; level=medium; target=15 min; practice=LeetCode 53
> **Track the best sum of a subarray that ends at the current element: extend the previous one, or start again here.** `cur = max(x, cur + x)`, and the answer is the largest `cur` seen. Start from the first element, not from 0.
> O(n) time, O(1) space.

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

```java run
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

**Python solution**

```python run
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

**Edge cases**

- All elements negative: `[-3, -1, -2]` gives -1, not 0.
- One element: the answer is that element.
- Overflow: with the limits above, the sum fits in an `int`. In general use a `long`, as the code does. The test with two `Integer.MAX_VALUE` values would wrap in an `int`.
- If the statement allows the empty subarray, start from 0 and the answer is never negative. Always ask which version you have.

**Follow-ups to expect**

- *Return the subarray, not only the sum.* Remember the index where `cur` last restarted, and update the best start and end whenever `best` improves.
- *The array is circular* (LeetCode 918). The answer is the larger of the normal Kadane result and the total sum minus the smallest subarray sum. If every element is negative, use only the normal result.
- *Maximum product subarray* (LeetCode 152). Track both the largest and the smallest product that ends here, because a negative number swaps them.

SEE: AL2.5
READ: [Maximum subarray problem, Wikipedia](https://en.wikipedia.org/wiki/Maximum_subarray_problem) · [LeetCode 53: Maximum Subarray](https://leetcode.com/problems/maximum-subarray/)

### 7. ★★ Move zeroes: move all zeros of an array to the end, in place, keeping the order of the other elements
KEYWORDS: move zeroes, move zeros, two pointers, in place, stable partition, reader writer
PROBLEM: pattern=two pointers; level=easy; target=10 min; practice=LeetCode 283
> **Use a reader that scans every element and a writer that marks the next slot for a non-zero value.** Copy each non-zero element to the writer slot and leave a 0 where it came from.
> O(n) time, O(1) space, one pass.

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

```java run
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

**Python solution**

```python run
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

**Edge cases**

- All zeros, or no zeros: nothing moves.
- The guard `read != write` is required, not only an optimisation. When the two are equal, the element is already in place, and "copy then zero" would delete it.
- An empty array: the loop does nothing.
- Negative numbers are non-zero and move like any other value.

**Follow-ups to expect**

- *Remove duplicates from a sorted array in place* (LeetCode 26). Same reader and writer. Keep `nums[read]` when it differs from `nums[write - 1]`, and return `write` as the new length. Remove Element (LeetCode 27) is the same again.
- *Any yes/no rule instead of "is zero".* This is a stable partition by a predicate. If the order does not matter, swap from both ends, which writes less.
- *Move the zeros to the front.* Run the same loop from the right end.

SEE: AL2.8, AL2.9
READ: [LeetCode 283: Move Zeroes](https://leetcode.com/problems/move-zeroes/)

### 8. ★★ Rotate array: rotate an array to the right by k positions in place
KEYWORDS: rotate array, reversal, in place, modulo, cyclic replacement
PROBLEM: pattern=reversal; level=medium; target=20 min; practice=LeetCode 189
> **Reverse the whole array, then reverse the first `k` elements, then reverse the remaining `n - k` elements.** Take `k %= n` first, so that any `k` works.
> O(n) time, O(1) extra space.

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

```java run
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

**Python solution**

```python run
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

SEE: AL2.7
READ: [Collections (Java SE 25)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Collections.html) · [Math (Java SE 25)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Math.html) · [LeetCode 189: Rotate Array](https://leetcode.com/problems/rotate-array/)

### 9. ★★ Sort colours (Dutch national flag): sort an array that holds only 0, 1 and 2, in place and in one pass
KEYWORDS: dutch national flag, three-way partition, sort colors, sort colours, in place, counting sort
PROBLEM: pattern=three-way partition; level=medium; target=20 min; practice=LeetCode 75
> **Keep three pointers: `lo` ends the zeros, `hi` begins the twos, and `mid` scans the unknown middle.** Swap a 0 down to `lo`, swap a 2 up to `hi`, and skip a 1. After a swap with `hi`, do not move `mid`.
> O(n) time in one pass, O(1) space.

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

```java run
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

**Python solution**

```python run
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

SEE: AL2.7
READ: [Dutch national flag problem, Wikipedia](https://en.wikipedia.org/wiki/Dutch_national_flag_problem) · [LeetCode 75: Sort Colors](https://leetcode.com/problems/sort-colors/)

### 10. ★ Spiral matrix: list the elements of an m by n matrix in clockwise spiral order, starting at the top-left corner
KEYWORDS: spiral matrix, matrix traversal, boundaries, simulation, 2d array, layers
PROBLEM: pattern=simulation; level=medium; target=25 min; practice=LeetCode 54
> **Walk the four sides of the current outer layer, and shrink `top`, `bottom`, `left` and `right` by one after each side.** Before the two return trips (bottom row, left column), check that a row or a column is still left.
> O(m·n) time, O(1) extra space besides the output.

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

```java run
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

**Python solution**

```python run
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

**Edge cases**

- A single row `[[1, 2, 3]]` and a single column `[[1], [2], [3]]`: the two checks stop the duplicates.
- One cell. An empty matrix (no rows, or a first row with no columns) must return an empty list, so test `m.length == 0` before you read `m[0]`.
- Non-square shapes such as 3 by 4 and 4 by 3. The innermost layer can be a single row or a single column, and the two checks handle it.
- In Python, build test matrices with `[[0] * n for _ in range(m)]`. The form `[[0] * n] * m` repeats one single row object `m` times.

**Follow-ups to expect**

- *Fill an n by n matrix with 1 to n^2 in spiral order* (Spiral Matrix II, LeetCode 59). Use the same boundaries and write a counter instead of reading.
- *Rotate an n by n matrix by 90 degrees clockwise, in place* (Rotate Image, LeetCode 48). Transpose it, then reverse each row.
- *Spiral outwards from a given start cell* (Spiral Matrix III, LeetCode 885). Walk with direction vectors and step lengths 1, 1, 2, 2, 3, 3, and so on, and record only the cells inside the grid.

READ: [Matrix cheatsheet for coding interviews, Tech Interview Handbook](https://www.techinterviewhandbook.org/algorithms/matrix/) · [LeetCode 54: Spiral Matrix](https://leetcode.com/problems/spiral-matrix/)

## Practice
**Exercise 1: three problems from memory (60 min).** Pick three problems from this topic, for example Two Sum, Subarray Sum Equals K and Longest Consecutive Sequence. Give each one a 20 minute timer. Close this document, say the brute force and its complexity aloud, and write the solution on paper or in a plain editor without autocomplete. Then type it in, add the asserts from the problem and run it with `java -ea Main.java`. Java assertions are off unless you pass `-ea`. Done when: all three pass on the first run, or you can name each bug and its fix, and you can state the time and space complexity of each in one sentence.

**Exercise 2: random tester against a brute force (40 min).** This is how you test your own code in a timed round. The program below compares a fast solution with an O(n²) reference on 5,000 random small inputs. Run it, then replace the body of `fast` with your own Subarray Sum solution. Next write the same kind of tester for Maximum Subarray or Longest Consecutive Sequence. Finally break your solution on purpose, for example delete the `{0: 1}` seed, and check that the tester fails within a few cases. Done when: the tester passes with your solution, fails with the broken one, and you can explain in one sentence what the failing input shows.

```python run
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

**Exercise 3: in-place drills with invariants (30 min).** Write Move Zeroes, Rotate Array and Sort Colours as three methods. Above each loop, write its invariant as a comment, as in the examples. For Sort Colours, add an exhaustive test: every array of length 0 to 6 over the values 0, 1 and 2, compared with the result of `Arrays.sort`. Then make two deliberate mistakes, change `mid <= hi` to `mid < hi`, and advance `mid` after the swap with `hi`, and watch the test fail each time. Done when: the exhaustive test passes, both mistakes are caught, and you can explain in one sentence why `mid` stays where it is after a swap with `hi`.

## Further reading
- [HashMap (Java SE 25)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/HashMap.html) - the constant-time promise, the iteration-order warning and the fail-fast iterators
- [Map (Java SE 25)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Map.html) - getOrDefault, merge and computeIfAbsent, the methods used in the Java solutions
- [Time complexity of operations on built-in types (Python docs)](https://docs.python.org/3/builtins/time-complexity.html) - average and worst-case costs of list, dict and set operations in CPython
- [collections: defaultdict and Counter (Python docs)](https://docs.python.org/3/library/collections.html) - the containers that make grouping and counting short in Python
- [Array cheatsheet for coding interviews (Tech Interview Handbook)](https://www.techinterviewhandbook.org/algorithms/array/) - corner cases, techniques such as prefix sums and two pointers, and the essential array questions
- [Introduction to Prefix Sums (USACO Guide)](https://usaco.guide/silver/prefix-sums) - prefix sums explained with code and a list of practice problems
