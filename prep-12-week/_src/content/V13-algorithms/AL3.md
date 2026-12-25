# AL3 · Two pointers and sliding window
RATING: 3
DEPTH: Asked in most timed assessments and live coding rounds. Be able to write the expand-then-shrink template and the four must-have problems from memory, and to explain why each pointer move is safe.

## Notes
Two pointers and a sliding window both turn a nested loop into one pass. They rest on one idea: when a pointer moves, you can prove that everything it skips can never belong to a better answer, so the pointer never goes back. That proof is the technique. If you cannot state it in one sentence, the pointer logic is probably wrong.

### Which technique? Signals in the statement

| Signal in the statement | Technique | Examples |
|---|---|---|
| Sorted input, a pair or triple with a target sum | Pointers at both ends, move inwards | Two Sum II, 3Sum |
| Value depends on two ends (width, distance) | Pointers at both ends, move the weaker end | Container With Most Water |
| Symmetry or mirror check | Pointers from both ends to the middle | Valid Palindrome |
| Contiguous part with a rule (unique, at most K, covers T) | Variable window: expand, then shrink | Longest substring, Minimum Window |
| Every block of a fixed length k | Fixed window, a deque for max or min | Sliding Window Maximum |
| Merge, partition or compact in place | Pointers in one direction (reader and writer), often from the back | Merge Sorted Array, Move Zeroes |

If the input is unsorted and you must return the original positions, sorting destroys them: use a hash map instead.

### Fixed and variable windows
A fixed window always holds k items: add the new item on the right, drop the one that falls off on the left, update the answer. A variable window grows and shrinks. It is correct only when validity is monotone. For "longest" questions, every window inside a valid window must be valid too: "no repeats" and "at most K distinct" qualify. For "shortest" questions, every window that contains a valid window must be valid too: "covers all of T" qualifies. "Sum equals K" is neither.

### The expand-then-shrink template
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

### Why it is O(n) with a loop inside a loop
The inner loop never restarts. `left` only moves forward, so over the whole run `right` makes at most n moves and `left` makes at most n moves. The total is at most 2n steps, even if a single iteration shrinks the window a lot. This is amortised analysis: count the total work, not the work per iteration. The monotonic deque in Sliding Window Maximum is the same argument: every index is pushed once and popped once.

### Pitfalls
- **Not shrinking enough.** Use `while`, not `if`, when one new item can break the window by more than one step.
- **Off by one on the length.** An inclusive window `left..right` has `right - left + 1` items. A half-open window `[left, right)` has `right - left`. Choose one convention and keep it.
- **Forgetting duplicates in 3Sum.** After sorting, skip equal values for the first item, and skip equal values on the left and right after every hit.
- **Negative numbers break sum windows.** With negatives, adding an item can lower the sum and removing one can raise it, so a pointer move has no predictable effect. Use prefix sums with a hash map, or a monotonic deque over the prefix sums.
- **Moving the wrong pointer.** Before you code, say which item is discarded at each move and why it can never be needed again.

EXAMPLE: For `abcabcbb`, the window grows to `abc`. When `right` reaches index 3, the letter `a` repeats, so `left` moves to index 1. The window `bca` is valid again and the best length stays 3.

WATCH: Recording the answer before the shrink loop (longest form) counts a window that may be invalid. Update the best only when the invariant holds again.

CHEAT:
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

## Questions
### 1. ★★ Valid Palindrome: decide whether a string reads the same in both directions when only letters and digits count and case is ignored
KEYWORDS: valid palindrome, palindrome, two pointers, alphanumeric, case-insensitive
PROBLEM: pattern=two pointers; level=easy; target=10 min; practice=LeetCode 125
> **Put one pointer at each end and move them towards each other, skipping anything that is not a letter or digit.** Compare the two characters ignoring case and stop at the first mismatch.
> O(n) time, O(1) extra space.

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

```java run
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

**Python solution**

```python run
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

SEE: AL3.2
READ: [Valid Palindrome on LeetCode](https://leetcode.com/problems/valid-palindrome/) · [Character (Java 25 Javadoc)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Character.html) · [str.isalnum (Python docs)](https://docs.python.org/3/builtins/stdtypes.html#str.isalnum)

### 2. ★★ Two Sum on a sorted array: find the two positions whose values add up to a target, using constant extra space
KEYWORDS: two sum ii, sorted array, two pointers, pair sum, constant space
PROBLEM: pattern=two pointers; level=medium; target=15 min; practice=LeetCode 167
> **Put one pointer at each end of the sorted array and compare the sum with the target.** Sum too small: move the left pointer right. Sum too big: move the right pointer left. Each move discards one value that cannot be in the answer.
> O(n) time, O(1) space.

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

```java run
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

**Python solution**

```python run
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

**Edge cases**
- Duplicates such as `[3, 3]` with target 6 work, because the two pointers are different positions.
- Negative numbers are fine: only the order matters, not the sign.
- Overflow: `a[left] + a[right]` can overflow `int` when the values are near the limits. Add as `long` in Java. The last test above gives a false match if you add as `int`.
- No valid pair: the problem promises one, but real code should return an empty result instead of looping or failing.

**Follow-ups to expect**
- Why not a hash map? It is the right tool for unsorted input (Two Sum, LeetCode 1). Here the sorted order buys O(1) space.
- Return all distinct pairs? After a hit, move both pointers and skip equal values. This is the inner loop of 3Sum.
- Count the pairs with a sum below a target? If `a[left] + a[right] < target`, then `left` pairs with every position from `left + 1` to `right`, so add `right - left` and move `left` up. Otherwise move `right` down.

SEE: AL3.3, AL3.1
READ: [Two Sum II on LeetCode](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) · [Two Pointers (USACO Guide)](https://usaco.guide/silver/two-pointers)

### 3. ★★★ 3Sum: list every distinct triplet of values in an array that adds up to zero
KEYWORDS: 3sum, three sum, triplets, sort, two pointers, duplicates
PROBLEM: pattern=sort plus two pointers, skipping duplicates; level=medium; target=30 min; practice=LeetCode 15; 4w=D3
> **Sort the array, fix the first number, then run two pointers from both ends of the rest to find pairs that cancel it.** Skip equal values for the first number and after each hit, so no triplet repeats.
> O(n²) time, O(1) extra space apart from the sort and the output.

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

```java run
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

**Python solution**

```python run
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

**Edge cases**
- Fewer than three numbers: the loop never runs and the result is empty.
- All zeros: exactly one triplet `[0, 0, 0]`, however many zeros there are.
- All positive or all negative numbers: no triplet.
- Large values: add as `long`. The input `[MIN_VALUE, MIN_VALUE, 0]` wraps to zero in `int` arithmetic and would be reported falsely.
- Do not change the caller's array: sort a copy.

EXAMPLE: With `[-2, 0, 1, 1, 2]` sorted, `i = 0` (value -2) records `[-2, 0, 2]`, then the pointers reach the two 1s and record `[-2, 1, 1]`. The scan for `i = 1` (value 0) finds only positive sums, and `i = 2` has a positive first value, so the loop stops.

WATCH: Compare `a[i]` with `a[i - 1]`, not with `a[i + 1]`: skipping the first copy of a value loses triplets that use it twice. Removing repeats with a `HashSet` of lists at the end also works, but it costs memory and ignores the sorted order.

SAY: I sort first, so I can use two pointers and skip duplicates cheaply. The sort is O(n log n) and the scan is O(n²), so the total is O(n²).

**Follow-ups to expect**
- Can you beat O(n²)? In an interview, answer that O(n²) is the expected optimum. The "3SUM conjecture" says that no algorithm runs in O(n^(2-e)) time for any e > 0. An October 2026 preprint (arXiv 2610.06783) claims to refute it for integers of polynomial size, at about O(n^1.9992). It is theoretical, not something to code.
- 3Sum Closest (LeetCode 16)? Same scan, but keep the sum nearest to the target. Duplicate skipping is optional, because only the sum matters.
- 4Sum (LeetCode 18) and k-Sum? Add one outer loop per extra number and finish with two pointers: O(n³) for four numbers, O(n^(k-1)) in general.

SEE: AL3.2, AL3.4
READ: [3Sum on LeetCode](https://leetcode.com/problems/3sum/) · [Arrays (Java 25 Javadoc, sort methods)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Arrays.html) · [3SUM (Wikipedia)](https://en.wikipedia.org/wiki/3SUM) · [Truly Subquadratic 3SUM (arXiv abstract)](https://arxiv.org/abs/2610.06783)

### 4. ★★★ Container With Most Water: choose two vertical lines that hold the most water between them
KEYWORDS: container with most water, two pointers, area, greedy, shrink inwards
PROBLEM: pattern=two pointers; level=medium; target=15 min; practice=LeetCode 11
> **Start with the widest container and always move the pointer at the shorter line inwards.** The shorter line caps the height, so keeping it while the width shrinks can never give a bigger area.
> O(n) time, O(1) space.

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

```java run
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

**Python solution**

```python run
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

**Edge cases**
- Exactly two lines: one pair, the loop runs once.
- All heights zero, or a single line: the answer is 0.
- Strictly increasing or decreasing heights: `[1, 2, 3, 4, 5]` gives 6, from the lines of height 2 and 5 (distance 3) or the lines of height 3 and 5 (distance 2). The pointers find it because they always drop the shorter side.
- Large values: the area can exceed the `int` range, so multiply as `long`.

**Follow-ups to expect**
- Can the greedy miss the best pair? No. Every pair that a move discards has an area no bigger than the pair you have just recorded. Give the discard argument from the approach in two sentences.
- Return the two positions as well? Store `left` and `right` whenever you improve `best`.
- How is this different from Trapping Rain Water? Here one container is chosen and the lines in between are ignored. In Trapping Rain Water the bars in between are walls, and water collects above every bar.

SEE: AL3.9, AL3.2
READ: [Container With Most Water on LeetCode](https://leetcode.com/problems/container-with-most-water/) · [Two Pointers (USACO Guide)](https://usaco.guide/silver/two-pointers)

### 5. ★★★ Longest substring without repeating characters: find the length of the longest stretch of a string in which no character appears twice
KEYWORDS: longest substring, no repeating characters, sliding window, hash map, last seen index, unique characters
PROBLEM: pattern=sliding window; level=medium; target=25 min; practice=LeetCode 3; 4w=D3
> **Slide a window and remember where each character last appeared.** When the new character is already inside the window, move the left edge just past its previous position.
> O(n) time, O(k) space for k distinct characters, which is O(1) for a fixed alphabet.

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

```java run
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

**Python solution**

```python run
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

**Edge cases**
- An empty string gives 0. A string of one repeated character gives 1. A string of all different characters gives its length.
- `"abba"` gives 2. At the second `a`, its last position (index 0) is before the window start (index 2). Without the `max`, `left` would jump back to 1 and the window would wrongly contain the repeated `b`.
- Spaces and symbols are ordinary characters.
- Characters outside the 16-bit range, such as many emoji, take two `char` values in Java. Ask the interviewer whether that matters.

WATCH: The classic bug is `left = last[c] + 1` without the `max` or the `last[c] >= left` test. It passes the easy examples and fails on `abba` and `tmmzuxt`.

**Follow-ups to expect**
- Return the substring, not just its length? Remember `bestLeft` whenever `best` improves, then cut the string once at the end.
- Allow at most K distinct characters, or each character at most twice? Keep counts instead of last positions: see the next question.
- What if the input is a stream? Keep only the window, in a queue plus a set. Memory is bounded by the alphabet size, because the window never holds a repeat.

SEE: AL3.6, AL3.7
READ: [Longest Substring Without Repeating Characters on LeetCode](https://leetcode.com/problems/longest-substring-without-repeating-characters/) · [Sliding Window (USACO Guide)](https://usaco.guide/gold/sliding-window)

### 6. ★★ Longest substring with at most K distinct characters: find the longest stretch of a string that contains no more than K different characters
KEYWORDS: at most k distinct, sliding window, hash map, substring, frequency count
PROBLEM: pattern=sliding window; level=medium; target=25 min; practice=LeetCode 340
> **Keep a window and a count per character. When the window has more than K distinct characters, shrink it from the left until it has K again.** The size of the count map is the number of distinct characters.
> O(n) time, O(K) space.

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

```java run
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

**Python solution**

```python run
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

**Edge cases**
- `k = 0` gives 0. The early return also covers a negative `k`: without it, the shrink loop would run past the window and throw an exception.
- `k` at least the number of distinct characters: the answer is the whole string.
- An empty string, or one repeated character: handled without special code.

WATCH: When a count drops to 0, delete the key. If you only decrement, `size()` stays too large and the window shrinks more than it should.

**Follow-ups to expect**
- Exactly K distinct? To count the substrings with exactly K distinct characters, compute `atMost(K) - atMost(K - 1)`, where `atMost` adds `right - left + 1` per step. This is Subarrays with K Different Integers (LeetCode 992).
- Other variable windows? Max Consecutive Ones III (LeetCode 1004) is a window with at most K zeros. Longest Repeating Character Replacement (LeetCode 424) is a window where the length minus the most frequent count is at most K.
- A shorter loop? Because only the longest length matters, you may use `if` instead of `while` and return `n - left`: the window never gets smaller than the best size so far. This trick works for "longest" questions only.

SEE: AL3.5, AL3.7
READ: [Fruit Into Baskets on LeetCode](https://leetcode.com/problems/fruit-into-baskets/) · [Map (Java 25 Javadoc, merge)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Map.html)

### 7. ★★★ Minimum Window Substring: find the shortest part of one string that contains every character of another string, counting repeats
KEYWORDS: minimum window substring, sliding window, character counts, frequency map, shrink window, missing counter
PROBLEM: pattern=sliding window with counts; level=hard; target=40 min; practice=LeetCode 76
> **Expand the right edge until the window covers all of `t`, then shrink from the left as far as possible, recording the smallest window each time.** Track coverage with a per-character `need` count and one `missing` counter.
> O(m + n) time, O(alphabet) space.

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

```java run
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

**Python solution**

```python run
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

**Edge cases**
- `t` longer than `s`: no window exists, return the empty string.
- Repeated characters in `t`: the counts handle them. `"aa"` needs two `a` characters in the window.
- `s` equal to `t`, or the best window at the very end of `s`: the `while` loop still records it, because it runs inside the `for` loop.
- Characters of `s` that are not in `t` only drive their `need` below zero. They never change `missing`.
- An empty `t`: undefined in the problem; state your convention (here the empty string).

EXAMPLE: For `ADOBECODEBANC` and `ABC`, the first valid window is `ADOBEC` (length 6). Dropping `A` makes it invalid. At `right = 10` the window is valid again and shrinks to `CODEBA` (length 6) before `C` is dropped. At `right = 12` it shrinks to `BANC` (length 4), the best.

WATCH: Check `need[c] > 0` before you decrement it, and use `while`, not `if`, for the shrink step. With `if`, you shrink only once per new character and miss shorter windows.

SAY: I keep a need count per character and a counter of what is still missing. When the counter is zero the window is valid, so I shrink it from the left until it is not, and record the shortest.

**Follow-ups to expect**
- Faster when `s` is huge and `t` is short? Build a list of the positions in `s` whose character is in `t`, and slide over that list. It is still O(m + n), but the main loop touches fewer positions.
- Permutation in String (LeetCode 567) and Find All Anagrams in a String (LeetCode 438)? The window has a fixed length of `|t|`. Keep the same counts and report a match when every count is zero.
- Characters must also appear in order (Minimum Window Subsequence, LeetCode 727)? That needs a different technique, a forward and backward scan or dynamic programming.

SEE: AL3.5, AL3.6
READ: [Minimum Window Substring on LeetCode](https://leetcode.com/problems/minimum-window-substring/) · [collections: Counter (Python docs)](https://docs.python.org/3/library/collections.html#collections.Counter)

### 8. ★★ Sliding Window Maximum: report the maximum of every block of k consecutive numbers as the block moves along the array
KEYWORDS: sliding window maximum, monotonic deque, monotonic queue, deque, amortised O(n)
PROBLEM: pattern=monotonic deque; level=hard; target=35 min; practice=LeetCode 239
> **Keep a deque of indices whose values decrease from front to back; the front is always the window maximum.** For each new element, pop smaller values from the back, push the new index, and pop the front if it has left the window.
> O(n) time, O(k) space.

**Problem**

Given an integer array `nums` and a window size `k` with 1 <= k <= n, a window of `k` consecutive elements slides from the left end of the array to the right end, one position at a time. Return the maximum of every window position, as an array of `n - k + 1` numbers. Assume up to 100,000 elements with values between -10,000 and 10,000.

**Examples**
- `[1, 3, -1, -3, 5, 3, 6, 7]` with k = 3 gives `[3, 3, 5, 5, 6, 7]`.
- `[4, 2, 12, 11, -5]` with k = 2 gives `[4, 12, 12, 11]`.
- `[9, 11]` with k = 2 gives `[11]`.

**Approach**

Brute force: scan the k elements of every window, O(n*k). A max-heap of value and index pairs works in O(n log n): push every element, and before you read the top, pop entries whose index is outside the window. The best solution is a monotonic deque and runs in O(n).

The key idea: an older element that is smaller than or equal to a newer one can never be a maximum again, because the newer element is at least as big and stays in the window longer. So when index `i` arrives, pop indices from the back of the deque while their values are `<= nums[i]`, then push `i`. The deque now holds indices in increasing order and values in strictly decreasing order, so the front holds the maximum. Only the front can expire: if its index is `<= i - k`, pop it. One index leaves the window per step, so `if` is enough. Once `i >= k - 1`, record `nums[front]`.

It is O(n) although the `while` loop looks nested, because every index is pushed once and popped at most once. The invariant: the deque holds exactly those window elements that have no later element in the window that is at least as large.

**Complexity**

O(n) time, amortised. O(k) extra space for the deque, plus the output array.

**Java solution**

```java run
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

**Python solution**

```python run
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

**Edge cases**
- `k = 1` returns the array itself. `k = n` returns one number, the maximum.
- Equal values: popping on `<=` keeps the newest copy, which stays in the window longest.
- A strictly decreasing array fills the deque with k indices. A strictly increasing array keeps one index.
- Invalid `k` (zero, negative, or larger than n): define the behaviour. The code returns an empty array.

EXAMPLE: For `[4, 3, 2, 1, 5]` with k = 3 the deque changes as shown below. At `i = 3` the front index 0 leaves the window. At `i = 4` the value 5 removes every older index.

```text
i  value  deque after the step (indices)   output
0  4      [0]
1  3      [0, 1]
2  2      [0, 1, 2]                        4
3  1      [1, 2, 3]  (index 0 expired)     3
4  5      [4]                              5
```

WATCH: Store indices, not values, so you can tell when the front has expired. Pop the front with an index test, not by comparing values. In Python do not use `list.pop(0)` as a queue: it is O(n). The `deque` gives O(1) pops at both ends.

SAY: Each index goes into the deque once and comes out once, so the loops are O(n) in total even though one sits inside the other.

**Follow-ups to expect**
- Sliding window minimum? Flip the comparison. The same code gives minima.
- Why not a heap or a `TreeMap`? A heap with lazy deletion costs O(n log n), and a `TreeMap` of counts costs O(n log k). The deque is O(n) because it drops useless elements for good.
- Java performance? `ArrayDeque<Integer>` boxes the indices. A hand-written `int[]` of size n with a head and a tail index avoids that. For a related negative-numbers problem, Shortest Subarray with Sum at Least K (LeetCode 862) uses a monotonic deque over prefix sums.

READ: [Sliding Window Maximum on LeetCode](https://leetcode.com/problems/sliding-window-maximum/) · [ArrayDeque (Java 25 Javadoc)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ArrayDeque.html) · [Minimum stack and minimum queue (cp-algorithms)](https://cp-algorithms.com/data_structures/stack_queue_modification.html) · [collections: deque (Python docs)](https://docs.python.org/3/library/collections.html#collections.deque)

### 9. ★★ Trapping Rain Water: given the heights of bars standing side by side, compute how much rain water they hold
KEYWORDS: trapping rain water, two pointers, prefix maximum, elevation map, water level
PROBLEM: pattern=two pointers; level=hard; target=35 min; practice=LeetCode 42
> **The water above a bar is the lower of the tallest bar on its left and on its right, minus the bar's own height.** Two pointers with a running maximum on each side compute this in one pass: always settle the side whose maximum is smaller.
> O(n) time, O(1) space.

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

```java run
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

**Python solution**

```python run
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

**Edge cases**
- Fewer than three bars cannot hold water: the answer is 0.
- Heights that only rise or only fall, or a flat row: the answer is 0.
- A bar at either end never holds water, whatever its height, because water runs off the end.
- When `leftMax == rightMax`, the `else` branch runs. Either side would be correct, because both walls are equally high.
- Totals can exceed the `int` range: sum as `long`.

WATCH: The proof needs the running maxima to include the bar you have just moved onto. Move the pointer first, then update the maximum, then add the water. If you add before you update the maximum you can get a negative amount.

**Follow-ups to expect**
- How is this different from Container With Most Water? There you choose one pair of lines and ignore the lines between them. Here every bar is a wall, and water collects above all of them.
- The 2D version, Trapping Rain Water II (LeetCode 407)? Start from the border cells with a min-heap and flood inwards: the lowest wall decides the level. It is O(mn log(mn)).
- Which version would you ship? The prefix and suffix arrays are easier to read and test. Use the two-pointer version when the task asks for O(1) space.

SEE: AL3.4
READ: [Trapping Rain Water on LeetCode](https://leetcode.com/problems/trapping-rain-water/) · [Two Pointers (USACO Guide)](https://usaco.guide/silver/two-pointers)

### 10. ★ Merge Sorted Array: merge a second sorted array into the first one in place, where the first one has spare room at the end
KEYWORDS: merge sorted array, in place, two pointers, merge from the back, merge sort
PROBLEM: pattern=two pointers; level=easy; target=10 min; practice=LeetCode 88
> **Merge from the back: fill the free slots at the end of the first array with the larger of the two last elements.** The write position never overtakes an unread element, so no extra array is needed.
> O(m + n) time, O(1) space.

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

```java run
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

**Python solution**

```python run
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

**Edge cases**
- `n = 0`: the loop never runs and `a` is unchanged.
- `m = 0`: the loop copies all of `b` into `a`.
- Every item of `b` is smaller than every item of `a`: all of `a` moves right, then `b` fills the front.
- Every item of `b` is larger: `b` is copied to the tail and nothing in `a` moves.
- Duplicates and negative numbers need no special code.

WATCH: Loop on `j >= 0`, not on `i >= 0 && j >= 0`. If you stop when `i` runs out, you forget to copy the rest of `b`. If you stop when `b` runs out, there is nothing more to do, because `a`'s remainder is already in place.

**Follow-ups to expect**
- Merge k sorted arrays or lists? Keep a min-heap of the k current heads: O(N log k) for N elements in total (Merge k Sorted Lists, LeetCode 23).
- Merge two sorted linked lists (LeetCode 21)? The same idea works from the front, because relinking nodes needs no shifting.
- Where else does this appear? It is the merge step of merge sort, and external sorting merges sorted runs from disk in the same way.

SEE: AL3.2
READ: [Merge Sorted Array on LeetCode](https://leetcode.com/problems/merge-sorted-array/) · [Arrays (Java 25 Javadoc)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Arrays.html)

## Practice
**Exercise 1: the template from memory (30 min).** Close this document and write the expand-then-shrink loop on paper, with its invariant in one sentence. Then solve Longest Substring Without Repeating Characters, Longest Substring with At Most K Distinct Characters and Minimum Window Substring with that one template in Java, and run each on the examples from the questions. Done when: all three pass and you can explain in 30 seconds why the inner loop does not make the solution O(n²). Be able to say: "`left` and `right` each move forward at most n times, so the total work is at most 2n."

**Exercise 2: opposite-end pointers on paper (60 min).** Re-solve 3Sum, Container With Most Water and Trapping Rain Water from memory, 20 minutes each, with no editor. For each one, write a sentence of the form "at each move I discard X because Y". Then type the solutions in and run the examples. Done when: all three give the right answers and each one has its sentence. Be able to say: "I always move the end that cannot be part of a better answer."

**Exercise 3: stress test against a brute force (40 min, Python).** Write a slow but obviously correct version of Sliding Window Maximum (`max(nums[i:i + k])` for every start) and of Longest Substring Without Repeating Characters (try every substring). Compare each with your fast version on 10,000 random small inputs, using `random.seed(1)`. For the string problem use lengths 0 to 12 over the three letters `a`, `b` and `c`. For the window maximum use 1 to 12 numbers between -5 and 5 and a window size between 1 and the length. Then break the fast version on purpose, for example by removing the `last[c] >= left` test, and confirm that the test finds a failing input in under a second. Done when: the correct versions agree on every input and the broken one yields a small counter-example such as `abba`. Be able to say: "I test window code against a brute force, because off-by-one errors hide behind the examples."

## Further reading
- [ArrayDeque (Java 25 Javadoc)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ArrayDeque.html) - the deque for Sliding Window Maximum: no null elements, most operations in amortised constant time
- [Map (Java 25 Javadoc)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Map.html) - what `merge` does when a key is absent, present, or ends up with a null result
- [collections: deque and Counter (Python docs)](https://docs.python.org/3/library/collections.html) - O(1) appends and pops at both ends, and the counting helper
- [Two Pointers (USACO Guide)](https://usaco.guide/silver/two-pointers) - free pattern guide: pointers at both ends and the sliding window, with worked solutions
- [Sliding Window (USACO Guide)](https://usaco.guide/gold/sliding-window) - fixed and variable windows, and the monotonic deque for the window maximum
- [Minimum stack and minimum queue (cp-algorithms)](https://cp-algorithms.com/data_structures/stack_queue_modification.html) - the deque idea behind sliding-window minimum, with explanations
