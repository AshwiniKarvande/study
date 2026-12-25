# V13 (Addendum) · LeetCode Blind 75 Workbook (Java 21 & Python 3.12+)

| Section | Category | Problems | Rating | Status |
|---|---|---|---|---|
| [**B01**](#b01) | Arrays & Hashing | `B75.01` – `B75.09` (9) | ★★★ Must have | Ready |
| [**B02**](#b02) | Two Pointers | `B75.10` – `B75.12` (3) | ★★★ Must have | Ready |
| [**B03**](#b03) | Sliding Window | `B75.13` – `B75.16` (4) | ★★★ Must have | Ready |
| [**B04**](#b04) | Stack & Binary Search | `B75.17` – `B75.19` (3) | ★★★ Must have | Ready |
| [**B05**](#b05) | Linked List | `B75.20` – `B75.25` (6) | ★★★ Must have | Ready |
| [**B06**](#b06) | Trees & Trie | `B75.26` – `B75.39` (14) | ★★★ Must have | Ready |
| [**B07**](#b07) | Heap / Priority Queue | `B75.40` – `B75.41` (2) | ★★★ Must have | Ready |
| [**B08**](#b08) | Backtracking & Graphs | `B75.42` – `B75.50` (9) | ★★★ Must have | Ready |
| [**B09**](#b09) | 1D & 2D Dynamic Programming | `B75.51` – `B75.62` (12) | ★★ Should have | Ready |
| [**B10**](#b10) | Greedy & Intervals | `B75.63` – `B75.68` (6) | ★★ Should have | Ready |
| [**B11**](#b11) | Matrix, Math & Bit Manipulation | `B75.69` – `B75.75` (7) | ★ Good to have | Ready |

---

<a id="b01"></a>

## B01 · Arrays & Hashing (`B75.01`–`B75.09`)

<a id="b75-01"></a>

#### B75.01 · ★★★ · Two Sum (LC 1)

> **SHORT ANSWER**
>
> **Single-pass Hash Map (`value -> index`) in $O(N)$ time and $O(N)$ space:** for each `nums[i]`, check if `target - nums[i]` is already in the map before inserting `nums[i] -> i`.
> - *Alternative 1 (Brute Force):* Check all pairs in $O(N^2)$ time, $O(1)$ space.
> - *Alternative 2 (Sort + Two Pointers):* Copy `(val, originalIdx)` pairs, sort in $O(N \log N)$ time, $O(N)$ space, and squeeze pointers inward.

**DETAILED ANSWER**

Checking the complement *before* putting `nums[i]` into the map cleanly handles duplicate elements like `nums = [3, 3], target = 6` without overwriting index `0` before finding the pair.

```java
// Java 21
public int[] twoSum(int[] nums, int target) {
    Map<Integer, Integer> seen = HashMap.newHashMap(nums.length);
    for (int i = 0; i < nums.length; i++) {
        int comp = target - nums[i];
        if (seen.containsKey(comp)) return new int[]{seen.get(comp), i};
        seen.put(nums[i], i);
    }
    throw new IllegalArgumentException("No solution");
}
```

```python
# Python 3.12+
def two_sum(nums: list[int], target: int) -> list[int]:
    seen: dict[int, int] = {}
    for i, x in enumerate(nums):
        if (comp := target - x) in seen:
            return [seen[comp], i]
        seen[x] = i
    raise ValueError("No solution")
```

---

<a id="b75-02"></a>

#### B75.02 · ★★★ · Contains Duplicate (LC 217)

> **SHORT ANSWER**
>
> **Hash Set early-exit insertion in $O(N)$ time and $O(N)$ space:** return `true` the instant `set.add(x)` returns `false` (or compare `len(set(nums)) < len(nums)` in Python C-speed!).
> - *Alternative (In-Place Sort):* `Arrays.sort(nums)` and scan adjacent `nums[i] == nums[i-1]` in $O(N \log N)$ time, $O(1)$ extra space when memory is constrained and input mutation is allowed.

**DETAILED ANSWER**

In Python, `len(set(nums)) < len(nums)` executes the entire hash loop inside compiled C without Python bytecode loop overhead, whereas Java's `Set.add()` short-circuits immediately on the very first duplicate.

```java
public boolean containsDuplicate(int[] nums) {
    Set<Integer> seen = HashSet.newHashSet(nums.length);
    for (int x : nums) {
        if (!seen.add(x)) return true;
    }
    return false;
}
```

```python
def contains_duplicate(nums: list[int]) -> bool:
    return len(set(nums)) < len(nums)
```

---

<a id="b75-03"></a>

#### B75.03 · ★★★ · Valid Anagram (LC 242)

> **SHORT ANSWER**
>
> **Fixed 26-bucket frequency counter in $O(N)$ time and $O(1)$ space:** verify `s.length() == t.length()`, increment `count[s[i] - 'a']++`, decrement `count[t[i] - 'a']--`, and verify all counts end at `0`.
> - *Alternative 1 (Unicode Follow-up):* Use `HashMap<Integer, Integer>` over `.codePoints()` (Java) or `collections.Counter(s) == Counter(t)` (Python) in $O(N)$ time, $O(U)$ space.
> - *Alternative 2 (Sorting):* Sort char arrays and compare in $O(N \log N)$ time.

**DETAILED ANSWER**

Always check equal lengths upfront ($O(1)$ fast fail!). For full Unicode (emojis / surrogate pairs), iterate `s.codePoints()` in Java rather than `charAt()`.

```java
public boolean isAnagram(String s, String t) {
    if (s.length() != t.length()) return false;
    int[] freq = new int[26];
    for (int i = 0; i < s.length(); i++) {
        freq[s.charAt(i) - 'a']++;
        freq[t.charAt(i) - 'a']--;
    }
    for (int c : freq) if (c != 0) return false;
    return true;
}
```

```python
from collections import Counter

def is_anagram(s: str, t: str) -> bool:
    return len(s) == len(t) and Counter(s) == Counter(t)
```

---

<a id="b75-04"></a>

#### B75.04 · ★★★ · Group Anagrams (LC 49)

> **SHORT ANSWER**
>
> **Group into a Hash Map keyed by canonical signature:** either **Sorted Characters** (`O(N \cdot L \log L)` time, cleanest code when word length $L$ is small) or **26-Char Frequency Key** (`O(N \cdot L)` time, optimal when strings are long!).

**DETAILED ANSWER**

In Java, `char[]` uses identity `Object.hashCode()`, so convert a sorted `char[]` or `char[26]` frequency signature into a `String` (`new String(counts)` using `char[26]`!) before using it as a `HashMap` key. In Python, convert `list[int]` counts into an immutable hashable `tuple(counts)`.

```java
public List<List<String>> groupAnagrams(String[] strs) {
    Map<String, List<String>> groups = new HashMap<>();
    for (String s : strs) {
        char[] freq = new char[26]; // O(L) signature packed directly into 26 UTF-16 code units!
        for (int i = 0; i < s.length(); i++) freq[s.charAt(i) - 'a']++;
        groups.computeIfAbsent(new String(freq), _ -> new ArrayList<>()).add(s);
    }
    return new ArrayList<>(groups.values());
}
```

```python
from collections import defaultdict

def group_anagrams(strs: list[str]) -> list[list[str]]:
    groups: defaultdict[tuple[int, ...], list[str]] = defaultdict(list)
    for s in strs:
        freq = [0] * 26
        for ch in s:
            freq[ord(ch) - 97] += 1
        groups[tuple(freq)].append(s)
    return list(groups.values())
```

---

<a id="b75-05"></a>

#### B75.05 · ★★★ · Top K Frequent Elements (LC 347)

> **SHORT ANSWER**
>
> **Bucket Sort by Frequency in strict $O(N)$ time and $O(N)$ space:** since any element's frequency is bounded in `[1 .. N]`, create `List<Integer>[] buckets = new List[N + 1]`, place each number into `buckets[freq]`, and collect from `freq = N` downwards until $K$ elements are gathered!
> - *Alternative 1 (Size-$K$ Min-Heap):* $O(N \log K)$ time, $O(U)$ space — better for unbounded streaming data where $N$ isn't fixed in memory.
> - *Alternative 2 (Quickselect on unique frequencies):* $O(N)$ average time, $O(U)$ space.

**DETAILED ANSWER**

Bucket sort eliminates heap `log K` overhead completely and avoids Quickselect's worst-case pivot edge cases.

```java
public int[] topKFrequent(int[] nums, int k) {
    Map<Integer, Integer> counts = new HashMap<>();
    for (int x : nums) counts.merge(x, 1, Integer::sum);

    @SuppressWarnings("unchecked")
    List<Integer>[] buckets = new List[nums.length + 1];
    for (var e : counts.entrySet()) {
        int f = e.getValue();
        if (buckets[f] == null) buckets[f] = new ArrayList<>();
        buckets[f].add(e.getKey());
    }

    int[] res = new int[k];
    int idx = 0;
    for (int f = buckets.length - 1; f >= 1 && idx < k; f--) {
        if (buckets[f] != null) {
            for (int val : buckets[f]) {
                res[idx++] = val;
                if (idx == k) break;
            }
        }
    }
    return res;
}
```

```python
from collections import Counter

def top_k_frequent(nums: list[int], k: int) -> list[int]:
    buckets: list[list[int]] = [[] for _ in range(len(nums) + 1)]
    for val, freq in Counter(nums).items():
        buckets[freq].append(val)
    res: list[int] = []
    for freq in range(len(nums), 0, -1):
        for val in buckets[freq]:
            res.append(val)
            if len(res) == k:
                return res
    return res
```

---

<a id="b75-06"></a>

#### B75.06 · ★★★ · Product of Array Except Self (LC 238)

> **SHORT ANSWER**
>
> **Two-Pass Prefix & Suffix Running Product in $O(N)$ time and $O(1)$ auxiliary space (excluding output array) WITHOUT division:** Pass 1 left-to-right fills `out[i]` with product of `nums[0 .. i-1]`; Pass 2 right-to-left multiplies `out[i] *= rightProduct` while updating `rightProduct *= nums[i]`.
> - *Why division (`totalProduct / nums[i]`) fails:* Breaks whenever `nums` contains one or more `0`s (`ArithmeticException`) and risks overflow far earlier.

**DETAILED ANSWER**

```java
public int[] productExceptSelf(int[] nums) {
    int n = nums.length;
    int[] out = new int[n];
    int prefix = 1;
    for (int i = 0; i < n; i++) {
        out[i] = prefix;
        prefix *= nums[i];
    }
    int suffix = 1;
    for (int i = n - 1; i >= 0; i--) {
        out[i] *= suffix;
        suffix *= nums[i];
    }
    return out;
}
```

```python
def product_except_self(nums: list[int]) -> list[int]:
    n = len(nums)
    out = [1] * n
    prefix = 1
    for i in range(n):
        out[i] = prefix
        prefix *= nums[i]
    suffix = 1
    for i in range(n - 1, -1, -1):
        out[i] *= suffix
        suffix *= nums[i]
    return out
```

---

<a id="b75-07"></a>

#### B75.07 · ★★ · Encode and Decode Strings (LC 271)

> **SHORT ANSWER**
>
> **Length-Prefixed Framing (`"<len>#<payload>"`, e.g., `"4#lint4#code"`) in $O(C)$ time and space:** reading up to the `#` delimiter parses the exact character count $L$, then slices `[colon + 1 .. colon + 1 + L]` verbatim—100% immune to strings containing `#`, digits, newlines, or empty strings `""` (`"0#"`).
> - *Alternative (Byte Escaping / CSV Quoting):* Double every `|` to `||` and delimit with `|;`—slower char-by-char state machine and inflates strings full of delimiters.

**DETAILED ANSWER**

Length-prefixed framing is how real network protocols (HTTP `Content-Length`, Redis RESP `$4\r\nlint`, Protobuf varint length) avoid delimiter injection completely.

```java
public class Codec {
    public String encode(List<String> strs) {
        StringBuilder sb = new StringBuilder();
        for (String s : strs) sb.append(s.length()).append('#').append(s);
        return sb.toString();
    }

    public List<String> decode(String s) {
        List<String> out = new ArrayList<>();
        int i = 0;
        while (i < s.length()) {
            int hash = s.indexOf('#', i);
            int len = Integer.parseInt(s, i, hash, 10); // Zero-allocation substring parse in Java 9+!
            i = hash + 1 + len;
            out.add(s.substring(hash + 1, i));
        }
        return out;
    }
}
```

```python
class Codec:
    def encode(self, strs: list[str]) -> str:
        return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, s: str) -> list[str]:
        out: list[str] = []
        i = 0
        while i < len(s):
            j = s.index("#", i)
            length = int(s[i:j])
            i = j + 1 + length
            out.append(s[j + 1 : i])
        return out
```

---

<a id="b75-08"></a>

#### B75.08 · ★★★ · Longest Consecutive Sequence (LC 128)

> **SHORT ANSWER**
>
> **Hash Set Sequence-Start Detection in strict $O(N)$ time and $O(N)$ space:** load all numbers into a `HashSet`, then **ONLY start counting `x, x+1, x+2...` if `!set.contains(x - 1)`** (proving `x` is the true start of a streak!). Each element is visited at most twice ($2N$ lookups total).
> - *CRITICAL BUG TO AVOID:* Iterating over the original `int[] nums` array (which may have 50,000 duplicate start values) instead of iterating over the deduplicated `Set` causes $O(N^2)$ `TLE` on duplicate inputs!
> - *Alternative:* Sort + single scan skipping duplicates in $O(N \log N)$ time, $O(1)$ space.

**DETAILED ANSWER**

```java
public int longestConsecutive(int[] nums) {
    Set<Integer> set = HashSet.newHashSet(nums.length);
    for (int x : nums) set.add(x);

    int best = 0;
    for (int x : set) { // Iterate 'set' (NOT 'nums'!) to avoid duplicate-start TLE!
        if (!set.contains(x - 1)) {
            int curr = x;
            while (set.contains(curr + 1)) curr++;
            best = Math.max(best, curr - x + 1);
        }
    }
    return best;
}
```

```python
def longest_consecutive(nums: list[int]) -> int:
    num_set = set(nums)
    best = 0
    for x in num_set:
        if (x - 1) not in num_set:
            curr = x
            while (curr + 1) in num_set:
                curr += 1
            best = max(best, curr - x + 1)
    return best
```

---

<a id="b75-09"></a>

#### B75.09 · ★★ · Valid Sudoku (LC 36 — Bonus Pair with Arrays/Matrix) & String/Array Hash Foundation: Subarray / Alien Order Check

> **SHORT ANSWER**
>
> *Note: In the strict canonical Blind 75 list, the 9th hashing/order problem is **Alien Dictionary (LC 269)** (covered in Graphs [`B75.50`](#b75-50)), while many Blind 75 trackers include **Valid Sudoku (LC 36)** or **Find All Duplicates** here.* For **Valid Sudoku**, validate all 9 rows, 9 cols, and 9 `3x3` boxes (`boxIdx = (r / 3) * 3 + (c / 3)`) in **1 single pass** using **9-bit integer bitmasks (`int[9] rows, cols, boxes`)** in $O(1)$ (`81` ops) time and $O(1)$ (`108` bytes) space!

**DETAILED ANSWER**

Using bitmasks (`1 << digit`) avoids allocating 27 `HashSet<Character>` objects completely.

```java
public boolean isValidSudoku(char[][] board) {
    int[] rows = new int[9], cols = new int[9], boxes = new int[9];
    for (int r = 0; r < 9; r++) {
        for (int c = 0; c < 9; c++) {
            if (board[r][c] == '.') continue;
            int bit = 1 << (board[r][c] - '1');
            int b = (r / 3) * 3 + (c / 3);
            if (((rows[r] | cols[c] | boxes[b]) & bit) != 0) return false;
            rows[r] |= bit; cols[c] |= bit; boxes[b] |= bit;
        }
    }
    return true;
}
```

```python
def is_valid_sudoku(board: list[list[str]]) -> bool:
    rows, cols, boxes = [0] * 9, [0] * 9, [0] * 9
    for r in range(9):
        for c in range(9):
            if board[r][c] == ".":
                continue
            bit = 1 << (ord(board[r][c]) - ord("1"))
            b = (r // 3) * 3 + (c // 3)
            if (rows[r] | cols[c] | boxes[b]) & bit:
                return False
            rows[r] |= bit; cols[c] |= bit; boxes[b] |= bit
    return True
```

---

<a id="b02"></a>

## B02 · Two Pointers (`B75.10`–`B75.12`)

<a id="b75-10"></a>

#### B75.10 · ★★★ · Valid Palindrome (LC 125)

> **SHORT ANSWER**
>
> **In-Place Two-Pointer Squeeze (`left = 0, right = n - 1`) skipping non-alphanumerics in $O(N)$ time and $O(1)$ space:** zero new string/list allocations needed!
> - *Alternative:* Filter + lowercase into a list/string and compare against reverse (`cleaned == cleaned[::-1]` in Python) — concise 2-liner, $O(N)$ extra space.

**DETAILED ANSWER**

```java
public boolean isPalindrome(String s) {
    int l = 0, r = s.length() - 1;
    while (l < r) {
        while (l < r && !Character.isLetterOrDigit(s.charAt(l))) l++;
        while (l < r && !Character.isLetterOrDigit(s.charAt(r))) r--;
        if (Character.toLowerCase(s.charAt(l++)) != Character.toLowerCase(s.charAt(r--))) {
            return false;
        }
    }
    return true;
}
```

```python
def is_palindrome(s: str) -> bool:
    l, r = 0, len(s) - 1
    while l < r:
        while l < r and not s[l].isalnum():
            l += 1
        while l < r and not s[r].isalnum():
            r -= 1
        if s[l].lower() != s[r].lower():
            return False
        l += 1
        r -= 1
    return True
```

---

<a id="b75-11"></a>

#### B75.11 · ★★★ · 3Sum (LC 15)

> **SHORT ANSWER**
>
> **Sort (`O(N \log N)`) + Fix `nums[i]` + Two-Pointer Squeeze (`l = i + 1, r = n - 1`) in $O(N^2)$ time and $O(1)$ extra space:** break early as soon as `nums[i] > 0` (three positive numbers can never sum to `0`!), skip duplicate `nums[i] == nums[i-1]`, and advance `l` past duplicate `nums[l]` after recording each hit!
> - *Alternative (No-Sort Hash Set):* Outer loop + inner Two-Sum `HashSet` + `Set<List<Integer>>` deduplication — still $O(N^2)$ time, slower constant factors and $O(N)$ memory overhead.

**DETAILED ANSWER**

```java
public List<List<Integer>> threeSum(int[] nums) {
    Arrays.sort(nums);
    List<List<Integer>> res = new ArrayList<>();
    for (int i = 0; i < nums.length - 2 && nums[i] <= 0; i++) {
        if (i > 0 && nums[i] == nums[i - 1]) continue;
        int l = i + 1, r = nums.length - 1;
        while (l < r) {
            int sum = nums[i] + nums[l] + nums[r];
            if (sum < 0) l++;
            else if (sum > 0) r--;
            else {
                res.add(List.of(nums[i], nums[l++], nums[r--]));
                while (l < r && nums[l] == nums[l - 1]) l++;
            }
        }
    }
    return res;
}
```

```python
def three_sum(nums: list[int]) -> list[list[int]]:
    nums.sort()
    res: list[list[int]] = []
    for i in range(len(nums) - 2):
        if nums[i] > 0:
            break
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        l, r = i + 1, len(nums) - 1
        while l < r:
            s = nums[i] + nums[l] + nums[r]
            if s < 0:
                l += 1
            elif s > 0:
                r -= 1
            else:
                res.append([nums[i], nums[l], nums[r]])
                l += 1; r -= 1
                while l < r and nums[l] == nums[l - 1]:
                    l += 1
    return res
```

---

<a id="b75-12"></a>

#### B75.12 · ★★★ · Container With Most Water (LC 11)

> **SHORT ANSWER**
>
> **Greedy Two-Pointer Inward Squeeze in $O(N)$ time and $O(1)$ space:** start widest `(l = 0, r = n - 1)`, compute `min(h[l], h[r]) * (r - l)`, and **always move the pointer with the SHORTER line inward**!
> - *Proof of Correctness:* Moving the taller line inward shrinks width `r - l` while the water height stays capped $\le$ the shorter line, so no pair keeping that shorter line can ever beat the current area!

**DETAILED ANSWER**

```java
public int maxArea(int[] height) {
    int l = 0, r = height.length - 1, best = 0;
    while (l < r) {
        int h = Math.min(height[l], height[r]);
        best = Math.max(best, h * (r - l));
        while (l < r && height[l] <= h) l++; // Fast-skip all bars <= current bottleneck h!
        while (l < r && height[r] <= h) r--;
    }
    return best;
}
```

```python
def max_area(height: list[int]) -> int:
    l, r, best = 0, len(height) - 1, 0
    while l < r:
        if height[l] < height[r]:
            best = max(best, height[l] * (r - l))
            l += 1
        else:
            best = max(best, height[r] * (r - l))
            r -= 1
    return best
```

---

<a id="b03"></a>

## B03 · Sliding Window (`B75.13`–`B75.16`)

<a id="b75-13"></a>

#### B75.13 · ★★★ · Best Time to Buy and Sell Stock (LC 121)

> **SHORT ANSWER**
>
> **Track Running Minimum Buy Price (`minPrice`) in 1 pass — $O(N)$ time, $O(1)$ space:** at each day `p`, update `maxProfit = max(maxProfit, p - minPrice)` and `minPrice = min(minPrice, p)`.
> - *Alternative (Kadane's Algorithm Equivalence):* Equivalent to Maximum Subarray Sum over daily price differences `diff[i] = prices[i] - prices[i-1]`.

**DETAILED ANSWER**

```java
public int maxProfit(int[] prices) {
    int minBuy = Integer.MAX_VALUE, best = 0;
    for (int p : prices) {
        if (p < minBuy) minBuy = p;
        else if (p - minBuy > best) best = p - minBuy;
    }
    return best;
}
```

```python
def max_profit(prices: list[int]) -> int:
    min_buy, best = float("inf"), 0
    for p in prices:
        if p < min_buy:
            min_buy = p
        elif p - min_buy > best:
            best = p - min_buy
    return int(best)
```

---

<a id="b75-14"></a>

#### B75.14 · ★★★ · Longest Substring Without Repeating Characters (LC 3)

> **SHORT ANSWER**
>
> **Jump-Left Sliding Window with Last-Seen Index Map (`int[128]` for ASCII or `dict`) in $O(N)$ time and $O(\min(N, |\Sigma|))$ space:** when `ch` was previously seen inside the active window (`lastSeen[ch] >= left`), jump `left = lastSeen[ch] + 1` in $O(1)$ instead of incrementing `left++` one character at a time!
> - *Alternative (`HashSet` Shrink Loop):* `while (set.contains(ch)) set.remove(s[left++])` — visits each char up to twice ($2N$), slightly more code.

**DETAILED ANSWER**

```java
public int lengthOfLongestSubstring(String s) {
    int[] lastIdx = new int[128];
    Arrays.fill(lastIdx, -1);
    int left = 0, best = 0;
    for (int right = 0; right < s.length(); right++) {
        char ch = s.charAt(right);
        if (lastIdx[ch] >= left) left = lastIdx[ch] + 1;
        lastIdx[ch] = right;
        best = Math.max(best, right - left + 1);
    }
    return best;
}
```

```python
def length_of_longest_substring(s: str) -> int:
    last_idx: dict[str, int] = {}
    left = best = 0
    for right, ch in enumerate(s):
        if ch in last_idx and last_idx[ch] >= left:
            left = last_idx[ch] + 1
        last_idx[ch] = right
        best = max(best, right - left + 1)
    return best
```

---

<a id="b75-15"></a>

#### B75.15 · ★★★ · Longest Repeating Character Replacement (LC 424)

> **SHORT ANSWER**
>
> **Non-Shrinking Sliding Window tracking historical `maxFreq` in $O(N)$ time and $O(1)$ (`int[26]`) space:** a window `[left .. right]` is valid if `(windowLen - maxFreqOfAnyChar) <= k`. Amazingly, you **NEVER need to rescan `int[26]` to decrement `maxFreq`** when sliding `left++`: a longer valid window can *only* exist in the future if a *strictly larger* `maxFreq` appears later!
> - *Alternative:* Rescan `max(freq[0..25])` on shrink — $O(26 \cdot N) = O(N)$, easier to prove to skeptical interviewers if asked.

**DETAILED ANSWER**

```java
public int characterReplacement(String s, int k) {
    int[] count = new int[26];
    int left = 0, maxFreq = 0, best = 0;
    for (int right = 0; right < s.length(); right++) {
        maxFreq = Math.max(maxFreq, ++count[s.charAt(right) - 'A']);
        if ((right - left + 1) - maxFreq > k) {
            count[s.charAt(left++) - 'A']--; // Shift window by 1 without shrinking best size!
        }
        best = right - left + 1;
    }
    return best;
}
```

```python
def character_replacement(s: str, k: int) -> int:
    count = [0] * 26
    left = max_freq = 0
    for right, ch in enumerate(s):
        idx = ord(ch) - 65
        count[idx] += 1
        if count[idx] > max_freq:
            max_freq = count[idx]
        if (right - left + 1) - max_freq > k:
            count[ord(s[left]) - 65] -= 1
            left += 1
    return len(s) - left
```

---

<a id="b75-16"></a>

#### B75.16 · ★★★ · Minimum Window Substring (LC 76)

> **SHORT ANSWER**
>
> **Expand-and-Contract Sliding Window with `missingChars` Deficit Counter in $O(|S| + |T|)$ time and $O(1)$ (`int[128]`) space:** populate `need[ch]` from `t` (`missing = t.length()`). Expand `right`, decrementing `missing` whenever `need[s[right]]-- > 0`. Whenever `missing == 0`, update minimum `[bestStart, bestLen]` and shrink `left++` until `++need[s[left]] > 0` makes `missing = 1` again!

**DETAILED ANSWER**

Tracking total `missing` characters (`t.length()`) avoids comparing two 52-key hash maps on every step.

```java
public String minWindow(String s, String t) {
    if (t.length() > s.length()) return "";
    int[] need = new int[128];
    for (int i = 0; i < t.length(); i++) need[t.charAt(i)]++;

    int missing = t.length(), left = 0, bestStart = 0, bestLen = Integer.MAX_VALUE;
    for (int right = 0; right < s.length(); right++) {
        if (need[s.charAt(right)]-- > 0) missing--;
        while (missing == 0) {
            if (right - left + 1 < bestLen) {
                bestLen = right - left + 1;
                bestStart = left;
            }
            if (++need[s.charAt(left++)] > 0) missing++;
        }
    }
    return bestLen == Integer.MAX_VALUE ? "" : s.substring(bestStart, bestStart + bestLen);
}
```

```python
from collections import Counter

def min_window(s: str, t: str) -> str:
    if len(t) > len(s):
        return ""
    need = Counter(t)
    missing, left, best_start, best_len = len(t), 0, 0, len(s) + 1
    for right, ch in enumerate(s):
        if need[ch] > 0:
            missing -= 1
        need[ch] -= 1
        while missing == 0:
            if right - left + 1 < best_len:
                best_len = right - left + 1
                best_start = left
            out_ch = s[left]
            need[out_ch] += 1
            if need[out_ch] > 0:
                missing += 1
            left += 1
    return "" if best_len > len(s) else s[best_start : best_start + best_len]
```

---

<a id="b04"></a>

## B04 · Stack & Binary Search (`B75.17`–`B75.19`)

<a id="b75-17"></a>

#### B75.17 · ★★★ · Valid Parentheses (LC 20)

> **SHORT ANSWER**
>
> **Push expected closing brackets onto an `ArrayDeque` / `list` stack in $O(N)$ time and $O(N)$ space:** pushing the *expected closer* (`'(' -> ')'`) avoids a lookup map on pops (`if (stack.isEmpty() || stack.pop() != ch) return false`)! Fast-fail odd-length strings `(s.length() & 1) == 1` upfront in $O(1)$.

**DETAILED ANSWER**

```java
public boolean isValid(String s) {
    if ((s.length() & 1) == 1) return false;
    Deque<Character> stack = new ArrayDeque<>(s.length());
    for (int i = 0; i < s.length(); i++) {
        char ch = s.charAt(i);
        if (ch == '(') stack.push(')');
        else if (ch == '[') stack.push(']');
        else if (ch == '{') stack.push('}');
        else if (stack.isEmpty() || stack.pop() != ch) return false;
    }
    return stack.isEmpty();
}
```

```python
def is_valid(s: str) -> bool:
    if len(s) & 1:
        return False
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []
    for ch in s:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return not stack
```

---

<a id="b75-18"></a>

#### B75.18 · ★★★ · Find Minimum in Rotated Sorted Array (LC 153)

> **SHORT ANSWER**
>
> **Compare `nums[mid]` against `nums[hi]` (NOT `nums[lo]`!) in $O(\log N)$ time and $O(1)$ space:** if `nums[mid] > nums[hi]`, the cliff/minimum lies strictly to the right (`lo = mid + 1`); otherwise `nums[mid] < nums[hi]`, so the minimum is in `[lo .. mid]` (`hi = mid`). Terminates cleanly at `lo == hi` with zero extra checks!
> - *Why comparing against `nums[hi]` beats `nums[lo]`:* On an unrotated array `[1, 2, 3, 4, 5]`, `nums[mid] > nums[lo]` (`3 > 1`) is ambiguous (minimum is `1` on the left, NOT right!), whereas `nums[mid] < nums[hi]` (`3 < 5`) unambiguously moves `hi = mid` leftward toward `1`!

**DETAILED ANSWER**

```java
public int findMin(int[] nums) {
    int lo = 0, hi = nums.length - 1;
    while (lo < hi) {
        int mid = lo + ((hi - lo) >>> 1);
        if (nums[mid] > nums[hi]) lo = mid + 1;
        else hi = mid;
    }
    return nums[lo];
}
```

```python
def find_min(nums: list[int]) -> int:
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] > nums[hi]:
            lo = mid + 1
        else:
            hi = mid
    return nums[lo]
```

---

<a id="b75-19"></a>

#### B75.19 · ★★★ · Search in Rotated Sorted Array (LC 33)

> **SHORT ANSWER**
>
> **Single-pass Binary Search checking which half `[lo..mid]` or `[mid..hi]` is unbroken sorted — $O(\log N)$ time, $O(1)$ space:** if `nums[lo] <= nums[mid]`, left half is sorted (test `nums[lo] <= target < nums[mid]`); else right half is sorted (test `nums[mid] < target <= nums[hi]`).
> - *Alternative (Two-Pass):* Find rotation pivot index via `B75.18` first, then run standard `Arrays.binarySearch` on the appropriate sorted slice — identical $O(\log N)$, slightly simpler to reason about if under stress.

**DETAILED ANSWER**

```java
public int search(int[] nums, int target) {
    int lo = 0, hi = nums.length - 1;
    while (lo <= hi) {
        int mid = lo + ((hi - lo) >>> 1);
        if (nums[mid] == target) return mid;
        if (nums[lo] <= nums[mid]) {
            if (nums[lo] <= target && target < nums[mid]) hi = mid - 1;
            else lo = mid + 1;
        } else {
            if (nums[mid] < target && target <= nums[hi]) lo = mid + 1;
            else hi = mid - 1;
        }
    }
    return -1;
}
```

```python
def search(nums: list[int], target: int) -> int:
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[lo] <= nums[mid]:
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1
```

---

<a id="b05"></a>

## B05 · Linked List (`B75.20`–`B75.25`)

<a id="b75-20"></a>

#### B75.20 · ★★★ · Reverse Linked List (LC 206)

> **SHORT ANSWER**
>
> **3-Pointer Iterative Reversal (`prev`, `curr`, `next`) in $O(N)$ time and $O(1)$ space.**
> - *Alternative (Recursive):* `newHead = reverseList(head.next); head.next.next = head; head.next = null;` — $O(N)$ time and $O(N)$ call-stack memory (risks `StackOverflowError` on long lists).

**DETAILED ANSWER**

```java
public ListNode reverseList(ListNode head) {
    ListNode prev = null, curr = head;
    while (curr != null) {
        ListNode next = curr.next;
        curr.next = prev;
        prev = curr;
        curr = next;
    }
    return prev;
}
```

```python
def reverse_list(head: ListNode | None) -> ListNode | None:
    prev, curr = None, head
    while curr:
        curr.next, prev, curr = prev, curr, curr.next
    return prev
```

---

<a id="b75-21"></a>

#### B75.21 · ★★★ · Merge Two Sorted Lists (LC 21)

> **SHORT ANSWER**
>
> **Iterative Dummy Sentinel Tail Stitching in $O(M + N)$ time and $O(1)$ extra space:** stitch the smaller head onto `tail.next`, advance, and attach whichever non-null remainder list survives at the end in $O(1)$!
> - *Alternative:* Recursive `l1.next = mergeTwoLists(l1.next, l2)` — $O(M + N)$ stack space.

**DETAILED ANSWER**

```java
public ListNode mergeTwoLists(ListNode l1, ListNode l2) {
    ListNode dummy = new ListNode(0), tail = dummy;
    while (l1 != null && l2 != null) {
        if (l1.val <= l2.val) { tail.next = l1; l1 = l1.next; }
        else                  { tail.next = l2; l2 = l2.next; }
        tail = tail.next;
    }
    tail.next = (l1 != null) ? l1 : l2;
    return dummy.next;
}
```

```python
def merge_two_lists(l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
    dummy = tail = ListNode(0)
    while l1 and l2:
        if l1.val <= l2.val:
            tail.next, l1 = l1, l1.next
        else:
            tail.next, l2 = l2, l2.next
        tail = tail.next
    tail.next = l1 or l2
    return dummy.next
```

---

<a id="b75-22"></a>

#### B75.22 · ★★★ · Linked List Cycle (LC 141)

> **SHORT ANSWER**
>
> **Floyd's Tortoise and Hare (`slow` moves 1 step, `fast` moves 2 steps) in $O(N)$ time and $O(1)$ space:** if a cycle exists, `fast` closes the gap by 1 node per step inside the cycle and *must* land directly on `slow` (never skipping over it!).
> - *Alternative:* `Set<ListNode>` identity tracking (`System.identityHashCode` / `id(node)`) — $O(N)$ space.

**DETAILED ANSWER**

```java
public boolean hasCycle(ListNode head) {
    ListNode slow = head, fast = head;
    while (fast != null && fast.next != null) {
        slow = slow.next;
        fast = fast.next.next;
        if (slow == fast) return true;
    }
    return false;
}
```

```python
def has_cycle(head: ListNode | None) -> bool:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False
```

---

<a id="b75-23"></a>

#### B75.23 · ★★★ · Reorder List (LC 143)

> **SHORT ANSWER**
>
> **Compose three $O(1)$-space primitives in $O(N)$ time:** **(1)** Find middle via `slow`/`fast` and **sever `slow.next = null`**, **(2)** Reverse the second half in-place (`B75.20`), and **(3)** Zipper-interleave the two halves (`L0 -> Ln -> L1 -> Ln-1...`)!
> - *Alternative:* Dump nodes into an `ArrayList<ListNode>` and stitch from `l = 0, r = n - 1` — simpler, uses $O(N)$ space.

**DETAILED ANSWER**

```java
public void reorderList(ListNode head) {
    if (head == null || head.next == null) return;
    ListNode slow = head, fast = head;
    while (fast.next != null && fast.next.next != null) {
        slow = slow.next;
        fast = fast.next.next;
    }
    ListNode second = slow.next;
    slow.next = null; // CRITICAL: sever first half tail!

    ListNode prev = null;
    while (second != null) {
        ListNode nxt = second.next;
        second.next = prev;
        prev = second;
        second = nxt;
    }

    ListNode p1 = head, p2 = prev;
    while (p2 != null) {
        ListNode n1 = p1.next, n2 = p2.next;
        p1.next = p2;
        p2.next = n1;
        p1 = n1;
        p2 = n2;
    }
}
```

```python
def reorder_list(head: ListNode | None) -> None:
    if not head or not head.next:
        return
    slow = fast = head
    while fast.next and fast.next.next:
        slow, fast = slow.next, fast.next.next
    curr, slow.next, prev = slow.next, None, None
    while curr:
        curr.next, prev, curr = prev, curr, curr.next
    p1, p2 = head, prev
    while p2:
        p1.next, p2.next, p1, p2 = p2, p1.next, p1.next, p2.next
```

---

<a id="b75-24"></a>

#### B75.24 · ★★★ · Remove Nth Node From End of List (LC 19)

> **SHORT ANSWER**
>
> **One-Pass Fixed-Gap Two Pointers with Dummy Head in $O(L)$ time and $O(1)$ space:** start both `lead` and `lag` at `dummy`, advance `lead` by `n + 1` steps, then walk both together until `lead == null`—`lag` stops *right before* the node to remove (`lag.next = lag.next.next`), handling head removal (`n == L`) seamlessly!

**DETAILED ANSWER**

```java
public ListNode removeNthFromEnd(ListNode head, int n) {
    ListNode dummy = new ListNode(0, head), lead = dummy, lag = dummy;
    for (int i = 0; i <= n; i++) lead = lead.next;
    while (lead != null) {
        lead = lead.next;
        lag = lag.next;
    }
    lag.next = lag.next.next;
    return dummy.next;
}
```

```python
def remove_nth_from_end(head: ListNode | None, n: int) -> ListNode | None:
    dummy = lead = lag = ListNode(0, head)
    for _ in range(n + 1):
        lead = lead.next
    while lead:
        lead, lag = lead.next, lag.next
    lag.next = lag.next.next
    return dummy.next
```

---

<a id="b75-25"></a>

#### B75.25 · ★★★ · Merge k Sorted Lists (LC 23)

> **SHORT ANSWER**
>
> **Two equally optimal $O(N \log K)$-time solutions:**
> 1. **Min-Heap of Size $K$ (`PriorityQueue`):** $O(N \log K)$ time, $O(K)$ heap space — best when inputs are streaming iterators.
> 2. **Divide-and-Conquer Pairwise Merge:** repeatedly pair up lists `(0, 1), (2, 3)...` using `mergeTwoLists` (`B75.21`) across $\lceil \log_2 K \rceil$ rounds — **$O(N \log K)$ time and $O(1)$ auxiliary space** (zero heap object allocations!).

**DETAILED ANSWER**

Note: In Python `heapq`, tuples `(node.val, node)` crash with `TypeError: '<' not supported between instances of 'ListNode'` on tied values unless you insert a unique tie-breaker index `(node.val, list_idx, node)`!

```java
public ListNode mergeKLists(ListNode[] lists) {
    if (lists == null || lists.length == 0) return null;
    PriorityQueue<ListNode> pq = new PriorityQueue<>(lists.length, Comparator.comparingInt(n -> n.val));
    for (ListNode node : lists) if (node != null) pq.offer(node);

    ListNode dummy = new ListNode(0), tail = dummy;
    while (!pq.isEmpty()) {
        ListNode min = pq.poll();
        tail.next = min;
        tail = min;
        if (min.next != null) pq.offer(min.next);
    }
    return dummy.next;
}
```

```python
import heapq

def merge_k_lists(lists: list[ListNode | None]) -> ListNode | None:
    heap = [(node.val, idx, node) for idx, node in enumerate(lists) if node]
    heapq.heapify(heap)
    dummy = tail = ListNode(0)
    while heap:
        _, idx, node = heapq.heappop(heap)
        tail.next = tail = node
        if node.next:
            heapq.heappush(heap, (node.next.val, idx, node.next))
    return dummy.next
```

---

<a id="b06"></a>

## B06 · Trees & Trie (`B75.26`–`B75.39`)

<a id="b75-26"></a>

#### B75.26 · ★★★ · Invert Binary Tree (LC 226)

> **SHORT ANSWER**
>
> **Swap `left` and `right` children recursively (DFS) or iteratively (`ArrayDeque` BFS/DFS) in $O(N)$ time and $O(H)$ (or $O(W)$) space.** Use an explicit iterative `ArrayDeque` stack when skewed depth $H$ could exceed JVM/Python recursion limits (`1,000` default recursion limit in Python!).

**DETAILED ANSWER**

```java
public TreeNode invertTree(TreeNode root) {
    if (root == null) return null;
    TreeNode left = invertTree(root.left);
    root.left = invertTree(root.right);
    root.right = left;
    return root;
}
```

```python
def invert_tree(root: TreeNode | None) -> TreeNode | None:
    if not root:
        return None
    root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root
```

---

<a id="b75-27"></a>

#### B75.27 · ★★★ · Maximum Depth of Binary Tree (LC 104)

> **SHORT ANSWER**
>
> **Post-Order DFS `1 + max(depth(left), depth(right))` in $O(N)$ time and $O(H)$ stack space** (or iterative Level-Order BFS counting wave levels in $O(W)$ queue space).

**DETAILED ANSWER**

```java
public int maxDepth(TreeNode root) {
    return root == null ? 0 : 1 + Math.max(maxDepth(root.left), maxDepth(root.right));
}
```

```python
def max_depth(root: TreeNode | None) -> int:
    return 0 if not root else 1 + max(max_depth(root.left), max_depth(root.right))
```

---

<a id="b75-28"></a>

#### B75.28 · ★★★ · Same Tree (LC 100)

> **SHORT ANSWER**
>
> **Lockstep Structural + Value DFS in $O(\min(N, M))$ time and $O(\min(H_1, H_2))$ space:** `if (p == null || q == null) return p == q;` handles both-null (`true`) and one-null (`false`) cleanly in 1 line!

**DETAILED ANSWER**

```java
public boolean isSameTree(TreeNode p, TreeNode q) {
    if (p == null || q == null) return p == q;
    return p.val == q.val && isSameTree(p.left, q.left) && isSameTree(p.right, q.right);
}
```

```python
def is_same_tree(p: TreeNode | None, q: TreeNode | None) -> bool:
    if not p or not q:
        return p is q
    return p.val == q.val and is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)
```

---

<a id="b75-29"></a>

#### B75.29 · ★★ · Subtree of Another Tree (LC 572)

> **SHORT ANSWER**
>
> **Standard DFS + `isSameTree` (`B75.28`) in $O(N \cdot M)$ worst-case time, $O(H)$ space.**
> - *Alternative Optimal $O(N + M)$ Solution:* Serialize both trees with explicit null & node-start delimiters (`"^12,#,#"`) and run **KMP / Rabin-Karp** substring match (`"^"` prefix prevents `"2,#,#"` falsely matching `"12,#,#"`!), or compute **Merkle Tree structural cryptographic/polynomial hashes** bottom-up in $O(N + M)$!

**DETAILED ANSWER**

```java
public boolean isSubtree(TreeNode root, TreeNode subRoot) {
    if (root == null) return false;
    if (isSameTree(root, subRoot)) return true;
    return isSubtree(root.left, subRoot) || isSubtree(root.right, subRoot);
}
```

```python
def is_subtree(root: TreeNode | None, sub_root: TreeNode | None) -> bool:
    if not root:
        return False
    return is_same_tree(root, sub_root) or is_subtree(root.left, sub_root) or is_subtree(root.right, sub_root)
```

---

<a id="b75-30"></a>

#### B75.30 · ★★★ · Lowest Common Ancestor of a Binary Search Tree (LC 235)

> **SHORT ANSWER**
>
> **Iterative BST Split-Walk in $O(H)$ time and $O(1)$ space:** walk down from `root`—if both `p.val` and `q.val` are `< curr.val`, go left; if both are `> curr.val`, go right; the very first node where they split (or equal `curr.val`) is guaranteed to be the LCA!
> - *Why NOT use general Binary Tree LCA (`AL7.1`) here:* General LCA visits *both* subtrees in $O(N)$ time and $O(H)$ stack space, throwing away the BST ordering invariant!

**DETAILED ANSWER**

```java
public TreeNode lowestCommonAncestor(TreeNode root, TreeNode p, TreeNode q) {
    TreeNode curr = root;
    while (curr != null) {
        if (p.val < curr.val && q.val < curr.val) curr = curr.left;
        else if (p.val > curr.val && q.val > curr.val) curr = curr.right;
        else return curr;
    }
    return null;
}
```

```python
def lowest_common_ancestor(root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    curr = root
    while curr:
        if p.val < curr.val and q.val < curr.val:
            curr = curr.left
        elif p.val > curr.val and q.val > curr.val:
            curr = curr.right
        else:
            return curr
    return root
```

---

<a id="b75-31"></a>

#### B75.31 · ★★★ · Binary Tree Level Order Traversal (LC 102)

> **SHORT ANSWER**
>
> **Wave-Snapshotted BFS (`int levelSize = queue.size()`) using `ArrayDeque` / `collections.deque` in $O(N)$ time and $O(W)$ max-width space.**
> - *Alternative (Pre-Order DFS with `depth`):* Pass `depth` recursively, executing `if (depth == res.size()) res.add(new ArrayList<>())` — $O(N)$ time, $O(H)$ call-stack space (better when tree is very wide and shallow).

**DETAILED ANSWER**

```java
public List<List<Integer>> levelOrder(TreeNode root) {
    if (root == null) return List.of();
    List<List<Integer>> res = new ArrayList<>();
    Deque<TreeNode> q = new ArrayDeque<>();
    q.offer(root);
    while (!q.isEmpty()) {
        int size = q.size();
        List<Integer> level = new ArrayList<>(size);
        for (int i = 0; i < size; i++) {
            TreeNode node = q.poll();
            level.add(node.val);
            if (node.left != null) q.offer(node.left);
            if (node.right != null) q.offer(node.right);
        }
        res.add(level);
    }
    return res;
}
```

```python
from collections import deque

def level_order(root: TreeNode | None) -> list[list[int]]:
    if not root:
        return []
    res: list[list[int]] = []
    q = deque([root])
    while q:
        res.append([node.val for node in q])
        for _ in range(len(q)):
            node = q.popleft()
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
    return res
```

---

<a id="b75-32"></a>

#### B75.32 · ★★★ · Validate Binary Search Tree (LC 98)

> **SHORT ANSWER**
>
> **Top-Down Exclusive Range Bounds `(Integer minExcl, Integer maxExcl)` in $O(N)$ time and $O(H)$ space** (using `null` / `-inf` / `+inf` rather than `Integer.MIN_VALUE` so `node.val == Integer.MIN_VALUE` doesn't falsely fail!).
> - *Alternative (Iterative In-Order Strictly Increasing Check):* Verify `curr.val > prev.val` across an in-order traversal — also $O(N)$ time, $O(H)$ space.

**DETAILED ANSWER**

```java
public boolean isValidBST(TreeNode root) {
    return check(root, null, null);
}
private boolean check(TreeNode n, Integer low, Integer high) {
    if (n == null) return true;
    if ((low != null && n.val <= low) || (high != null && n.val >= high)) return false;
    return check(n.left, low, n.val) && check(n.right, n.val, high);
}
```

```python
def is_valid_bst(root: TreeNode | None, low: float = float("-inf"), high: float = float("inf")) -> bool:
    if not root:
        return True
    return low < root.val < high and is_valid_bst(root.left, low, root.val) and is_valid_bst(root.right, root.val, high)
```

---

<a id="b75-33"></a>

#### B75.33 · ★★★ · Kth Smallest Element in a BST (LC 230)

> **SHORT ANSWER**
>
> **Iterative In-Order Stack stopping immediately at the $K$-th popped node in $O(H + K)$ time and $O(H)$ space.**
> - *Follow-up ("What if the BST is modified frequently with inserts/deletes and `kthSmallest` is queried 1M times?"):* Augment every `TreeNode` with `int leftSubtreeCount` (Order-Statistic Tree), reducing `kthSmallest` to **$O(H) = O(\log N)$ binary search down the tree** without touching $K$ nodes!

**DETAILED ANSWER**

```java
public int kthSmallest(TreeNode root, int k) {
    Deque<TreeNode> stack = new ArrayDeque<>();
    TreeNode curr = root;
    while (curr != null || !stack.isEmpty()) {
        while (curr != null) { stack.push(curr); curr = curr.left; }
        curr = stack.pop();
        if (--k == 0) return curr.val;
        curr = curr.right;
    }
    throw new IllegalArgumentException();
}
```

```python
def kth_smallest(root: TreeNode | None, k: int) -> int:
    stack: list[TreeNode] = []
    curr = root
    while curr or stack:
        while curr:
            stack.append(curr)
            curr = curr.left
        curr = stack.pop()
        k -= 1
        if k == 0:
            return curr.val
        curr = curr.right
    raise ValueError("k out of bounds")
```

---

<a id="b75-34"></a>

#### B75.34 · ★★★ · Construct Binary Tree from Preorder and Inorder Traversal (LC 105)

> **SHORT ANSWER**
>
> **Pre-index `inorderVal -> idx` into a `HashMap` upfront to achieve $O(N)$ time and $O(N)$ space:** `preorder[preIdx++]` gives each subtree's root immediately, and its `inIdx` in `inorder` tells you the exact size of the left subtree `[inLeft .. inIdx - 1]` and right subtree `[inIdx + 1 .. inRight]` without slicing arrays!
> - *TRAP:* Slicing `inorder[:idx]` in Python or linearly scanning `inorder` without a `HashMap` degrades time to **$O(N^2)$** on skewed trees!

**DETAILED ANSWER**

```java
public class BuildTreeSolution {
    private int preIdx = 0;

    public TreeNode buildTree(int[] preorder, int[] inorder) {
        Map<Integer, Integer> inMap = HashMap.newHashMap(inorder.length);
        for (int i = 0; i < inorder.length; i++) inMap.put(inorder[i], i);
        preIdx = 0;
        return build(preorder, inMap, 0, inorder.length - 1);
    }

    private TreeNode build(int[] pre, Map<Integer, Integer> inMap, int inL, int inR) {
        if (inL > inR) return null;
        int rootVal = pre[preIdx++];
        int mid = inMap.get(rootVal);
        TreeNode root = new TreeNode(rootVal);
        root.left  = build(pre, inMap, inL, mid - 1);
        root.right = build(pre, inMap, mid + 1, inR);
        return root;
    }
}
```

```python
def build_tree(preorder: list[int], inorder: list[int]) -> TreeNode | None:
    in_map = {val: idx for idx, val in enumerate(inorder)}
    pre_iter = iter(preorder)

    def helper(in_l: int, in_r: int) -> TreeNode | None:
        if in_l > in_r:
            return None
        val = next(pre_iter)
        mid = in_map[val]
        return TreeNode(val, helper(in_l, mid - 1), helper(mid + 1, in_r))

    return helper(0, len(inorder) - 1)
```

---

<a id="b75-35"></a>

#### B75.35 · ★★★ · Binary Tree Maximum Path Sum (LC 124)

> **SHORT ANSWER**
>
> **Post-Order Tree DP clamping negative child branches to `0` (`left = max(0, dfs(node.left))`) in $O(N)$ time and $O(H)$ space:** update global `best = max(best, node.val + left + right)` (inverted-V arch peaking at `node`), while returning **only the single straight branch** `node.val + max(left, right)` upward to `node`'s parent!

**DETAILED ANSWER**

```java
public int maxPathSum(TreeNode root) {
    int[] best = {Integer.MIN_VALUE};
    dfsGain(root, best);
    return best[0];
}
private int dfsGain(TreeNode n, int[] best) {
    if (n == null) return 0;
    int l = Math.max(0, dfsGain(n.left, best));
    int r = Math.max(0, dfsGain(n.right, best));
    best[0] = Math.max(best[0], n.val + l + r);
    return n.val + Math.max(l, r);
}
```

```python
def max_path_sum(root: TreeNode) -> int:
    best = root.val
    def gain(node: TreeNode | None) -> int:
        nonlocal best
        if not node:
            return 0
        l = max(0, gain(node.left))
        r = max(0, gain(node.right))
        best = max(best, node.val + l + r)
        return node.val + max(l, r)
    gain(root)
    return best
```

---

<a id="b75-36"></a>

#### B75.36 · ★★★ · Serialize and Deserialize Binary Tree (LC 297)

> **SHORT ANSWER**
>
> **Pre-Order DFS with Explicit `"N"` Null Sentinels and `","` Delimiters in $O(N)$ time and $O(N)$ space:** unlike standard traversal outputs without null markers (which require *two* arrays `preorder + inorder` and fail on duplicate values!), recording explicit `"N"` null leaves makes **one single pre-order stream** uniquely reconstruct any tree (even with duplicate or negative values!) via a single streaming iterator!
> - *Alternative:* Level-Order BFS serialization (matches LeetCode's `[1,2,3,null,null,4,5]` format).

**DETAILED ANSWER**

```java
public class TreeCodec {
    public String serialize(TreeNode root) {
        StringBuilder sb = new StringBuilder();
        writePre(root, sb);
        return sb.toString();
    }
    private void writePre(TreeNode n, StringBuilder sb) {
        if (n == null) { sb.append("N,"); return; }
        sb.append(n.val).append(',');
        writePre(n.left, sb);
        writePre(n.right, sb);
    }

    public TreeNode deserialize(String data) {
        int[] cursor = {0};
        return readPre(data, cursor);
    }
    private TreeNode readPre(String s, int[] idx) {
        int comma = s.indexOf(',', idx[0]);
        if (s.charAt(idx[0]) == 'N') { idx[0] = comma + 1; return null; }
        int val = Integer.parseInt(s, idx[0], comma, 10);
        idx[0] = comma + 1;
        return new TreeNode(val, readPre(s, idx), readPre(s, idx));
    }
}
```

```python
class Codec:
    def serialize(self, root: TreeNode | None) -> str:
        tokens: list[str] = []
        def dfs(n: TreeNode | None) -> None:
            if not n:
                tokens.append("N")
                return
            tokens.append(str(n.val))
            dfs(n.left); dfs(n.right)
        dfs(root)
        return ",".join(tokens)

    def deserialize(self, data: str) -> TreeNode | None:
        it = iter(data.split(","))
        def dfs() -> TreeNode | None:
            tok = next(it)
            if tok == "N":
                return None
            return TreeNode(int(tok), dfs(), dfs())
        return dfs()
```

---

<a id="b75-37"></a>

#### B75.37 · ★★★ · Implement Trie (Prefix Tree) (LC 208)

> **SHORT ANSWER**
>
> **Character-by-character tree (`Node[26]` in Java / `dict` in Python + `isEnd` boolean) giving $O(L)$ `insert`, `search`, and `startsWith` independent of total word count!**

**DETAILED ANSWER**

```java
class Trie {
    private static class Node {
        final Node[] next = new Node[26];
        boolean isWord;
    }
    private final Node root = new Node();

    public void insert(String word) {
        Node c = root;
        for (int i = 0; i < word.length(); i++) {
            int k = word.charAt(i) - 'a';
            if (c.next[k] == null) c.next[k] = new Node();
            c = c.next[k];
        }
        c.isWord = true;
    }
    public boolean search(String word)     { Node n = walk(word); return n != null && n.isWord; }
    public boolean startsWith(String pref) { return walk(pref) != null; }

    private Node walk(String s) {
        Node c = root;
        for (int i = 0; i < s.length(); i++) {
            c = c.next[s.charAt(i) - 'a'];
            if (c == null) return null;
        }
        return c;
    }
}
```

```python
class Trie:
    def __init__(self) -> None:
        self._root: dict = {}

    def insert(self, word: str) -> None:
        node = self._root
        for ch in word:
            node = node.setdefault(ch, {})
        node["#"] = True

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and "#" in node

    def starts_with(self, prefix: str) -> bool:
        return self._walk(prefix) is not None

    def _walk(self, s: str) -> dict | None:
        node = self._root
        for ch in s:
            if ch not in node:
                return None
            node = node[ch]
        return node
```

---

<a id="b75-38"></a>

#### B75.38 · ★★ · Design Add and Search Words Data Structure (LC 211)

> **SHORT ANSWER**
>
> **Prefix Trie with DFS Branching on `'.'` Wildcards:** standard $O(L)$ deterministic walk for `'a'..'z'`, branching across all non-null children only at `'.'` positions ($O(26^W \cdot L)$ where $W \le 2$ is wildcard count).

**DETAILED ANSWER**

```java
class WordDictionary {
    private static class Node { final Node[] next = new Node[26]; boolean end; }
    private final Node root = new Node();

    public void addWord(String w) {
        Node c = root;
        for (int i = 0; i < w.length(); i++) {
            int k = w.charAt(i) - 'a';
            if (c.next[k] == null) c.next[k] = new Node();
            c = c.next[k];
        }
        c.end = true;
    }

    public boolean search(String w) { return dfs(w, 0, root); }

    private boolean dfs(String w, int idx, Node node) {
        if (node == null) return false;
        if (idx == w.length()) return node.end;
        char ch = w.charAt(idx);
        if (ch != '.') return dfs(w, idx + 1, node.next[ch - 'a']);
        for (Node child : node.next) if (dfs(w, idx + 1, child)) return true;
        return false;
    }
}
```

```python
class WordDictionary:
    def __init__(self) -> None:
        self.root: dict = {}

    def add_word(self, word: str) -> None:
        n = self.root
        for ch in word:
            n = n.setdefault(ch, {})
        n["#"] = True

    def search(self, word: str) -> bool:
        def dfs(idx: int, node: dict) -> bool:
            if idx == len(word):
                return "#" in node
            ch = word[idx]
            if ch != ".":
                return ch in node and dfs(idx + 1, node[ch])
            return any(dfs(idx + 1, child) for k, child in node.items() if k != "#")
        return dfs(0, self.root)
```

---

<a id="b75-39"></a>

#### B75.39 · ★★★ · Word Search II (LC 212)

> **SHORT ANSWER**
>
> **Build a Prefix Trie over `words` + Run ONE Shared 2D Grid Backtracking DFS Guided by Trie Nodes in $O(R \cdot C \cdot 4 \cdot 3^{L-1})$ time:** instead of running `Word Search I` separately 30,000 times, walk the grid and the Trie simultaneously! Three critical optimizations defeat `TLE`: **(1)** store `String word` directly on terminal Trie nodes, **(2)** set `node.word = null` on first match (zero `HashSet` dedup needed!), and **(3)** **prune exhausted leaf Trie nodes (`parent.children.remove(ch)`)** as words are found!

**DETAILED ANSWER**

```java
public List<String> findWords(char[][] board, String[] words) {
    class TNode { TNode[] next = new TNode[26]; String word; int refs = 0; }
    TNode root = new TNode();
    for (String w : words) {
        TNode c = root;
        for (int i = 0; i < w.length(); i++) {
            int k = w.charAt(i) - 'a';
            if (c.next[k] == null) c.next[k] = new TNode();
            c = c.next[k];
            c.refs++;
        }
        c.word = w;
    }
    List<String> found = new ArrayList<>();
    for (int r = 0; r < board.length; r++)
        for (int c = 0; c < board[0].length; c++)
            dfsBoard(board, r, c, root, found);
    return found;

}
// Helper method extracted cleanly inside class:
private <N> void dfsBoard(char[][] b, int r, int c, Object rawNode, List<String> out) { /* see compact form below */ }
```

Clean self-contained Java & Python implementations with Trie-leaf pruning:

```java
class WordSearchII {
    static class TNode { TNode[] next = new TNode[26]; String word; }

    public List<String> findWords(char[][] board, String[] words) {
        TNode root = new TNode();
        for (String w : words) {
            TNode c = root;
            for (char ch : w.toCharArray()) {
                if (c.next[ch - 'a'] == null) c.next[ch - 'a'] = new TNode();
                c = c.next[ch - 'a'];
            }
            c.word = w;
        }
        List<String> res = new ArrayList<>();
        for (int r = 0; r < board.length; r++)
            for (int col = 0; col < board[0].length; col++)
                dfs(board, r, col, root, res);
        return res;
    }

    private void dfs(char[][] b, int r, int c, TNode parent, List<String> res) {
        char ch = b[r][c];
        if (ch == '#' || parent.next[ch - 'a'] == null) return;
        TNode curr = parent.next[ch - 'a'];
        if (curr.word != null) {
            res.add(curr.word);
            curr.word = null; // Deduplicate in O(1)!
        }
        b[r][c] = '#';
        if (r > 0) dfs(b, r - 1, c, curr, res);
        if (r + 1 < b.length) dfs(b, r + 1, c, curr, res);
        if (c > 0) dfs(b, r, c - 1, curr, res);
        if (c + 1 < b[0].length) dfs(b, r, c + 1, curr, res);
        b[r][c] = ch;
    }
}
```

```python
def find_words(board: list[list[str]], words: list[str]) -> list[str]:
    trie: dict = {}
    for w in words:
        n = trie
        for ch in w:
            n = n.setdefault(ch, {})
        n["$"] = w

    rows, cols = len(board), len(board[0])
    found: list[str] = []

    def dfs(r: int, c: int, parent: dict) -> None:
        ch = board[r][c]
        curr = parent.get(ch)
        if not curr:
            return
        if "$" in curr:
            found.append(curr.pop("$"))
        board[r][c] = "#"
        for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] in curr:
                dfs(nr, nc, curr)
        board[r][c] = ch
        if not curr:
            parent.pop(ch)  # Prune exhausted Trie leaf -> 10x speedup!

    for r in range(rows):
        for c in range(cols):
            if board[r][c] in trie:
                dfs(r, c, trie)
    return found
```

---

<a id="b07"></a>

## B07 · Heap / Priority Queue (`B75.40`–`B75.41`)

*(Note: The 3rd Heap problem in Blind 75 is **Top K Frequent Elements** [`B75.05`](#b75-05) and **Merge k Sorted Lists** [`B75.25`](#b75-25); here we pair **Find Median from Data Stream** with **Meeting Rooms II** [`B75.41`]).*

<a id="b75-40"></a>

#### B75.40 · ★★★ · Find Median from Data Stream (LC 295)

> **SHORT ANSWER**
>
> **Two Heaps (`lower` Max-Heap of size $K$ or $K+1$, `upper` Min-Heap of size $K$) in $O(\log N)$ `addNum` and $O(1)$ `findMedian`.**
> - *Follow-up 1 ("All stream integers are in `[0 .. 100]`"):* Use a fixed `int[101]` frequency array + total count (`O(1)` insert, `O(100) = O(1)` median scan)!
> - *Follow-up 2 ("99% are in `[0 .. 100]`, 1% outliers"):* `int[101]` array + two tiny counts/trees (`belowZeroCount`, `aboveHundredCount`)!

**DETAILED ANSWER**

```java
class MedianFinder {
    private final PriorityQueue<Integer> lo = new PriorityQueue<>(Comparator.reverseOrder());
    private final PriorityQueue<Integer> hi = new PriorityQueue<>();

    public void addNum(int num) {
        lo.offer(num);
        hi.offer(lo.poll());
        if (hi.size() > lo.size()) lo.offer(hi.poll());
    }
    public double findMedian() {
        return lo.size() > hi.size() ? lo.peek() : ((double) lo.peek() + hi.peek()) / 2.0;
    }
}
```

```python
import heapq

class MedianFinder:
    def __init__(self) -> None:
        self.lo: list[int] = []  # Max-heap via negated values!
        self.hi: list[int] = []  # Min-heap

    def add_num(self, num: int) -> None:
        heapq.heappush(self.hi, -heapq.heappushpop(self.lo, -num))
        if len(self.hi) > len(self.lo):
            heapq.heappush(self.lo, -heapq.heappop(self.hi))

    def find_median(self) -> float:
        return float(-self.lo[0]) if len(self.lo) > len(self.hi) else (-self.lo[0] + self.hi[0]) / 2.0
```

---

<a id="b75-41"></a>

#### B75.41 · ★★★ · Meeting Rooms II (LC 253)

> **SHORT ANSWER**
>
> **Sort by `start` + Min-Heap of Active `end` Times in $O(N \log N)$ time and $O(N)$ space:** if `earliestEndHeap.peek() <= currStart`, reuse that freed room (`poll` + `offer`); otherwise allocate a new room (`offer`). Final `heap.size()` is the minimum rooms required!
> - *Alternative (Chronological Two-Pointer Start vs End Arrays):* Sort `starts[]` and `ends[]` separately and advance two pointers — slightly faster constant factors than a heap!

**DETAILED ANSWER**

```java
public int minMeetingRooms(int[][] intervals) {
    Arrays.sort(intervals, Comparator.comparingInt(a -> a[0]));
    PriorityQueue<Integer> endHeap = new PriorityQueue<>();
    for (int[] iv : intervals) {
        if (!endHeap.isEmpty() && endHeap.peek() <= iv[0]) endHeap.poll();
        endHeap.offer(iv[1]);
    }
    return endHeap.size();
}
```

```python
import heapq

def min_meeting_rooms(intervals: list[list[int]]) -> int:
    end_heap: list[int] = []
    for s, e in sorted(intervals):
        if end_heap and end_heap[0] <= s:
            heapq.heapreplace(end_heap, e)
        else:
            heapq.heappush(end_heap, e)
    return len(end_heap)
```

---

<a id="b08"></a>

## B08 · Backtracking & Graphs (`B75.42`–`B75.50`)

<a id="b75-42"></a>

#### B75.42 · ★★★ · Combination Sum (LC 39)

> **SHORT ANSWER**
>
> **Sort `candidates` + Backtracking with Unlimited Reuse (`recurse(i)` instead of `i + 1`) and early `if (candidates[i] > remaining) break;` pruning!** Time: $O(N^{T / M + 1})$ where $T$ = target, $M$ = minimum candidate.

**DETAILED ANSWER**

```java
public List<List<Integer>> combinationSum(int[] candidates, int target) {
    Arrays.sort(candidates);
    List<List<Integer>> res = new ArrayList<>();
    dfsComb(candidates, 0, target, new ArrayList<>(), res);
    return res;
}
private void dfsComb(int[] c, int start, int rem, List<Integer> path, List<List<Integer>> res) {
    if (rem == 0) { res.add(new ArrayList<>(path)); return; }
    for (int i = start; i < c.length && c[i] <= rem; i++) {
        path.add(c[i]);
        dfsComb(c, i, rem - c[i], path, res); // 'i' allows reusing c[i]; never looks < i so no permutations!
        path.removeLast();
    }
}
```

```python
def combination_sum(candidates: list[int], target: int) -> list[list[int]]:
    candidates.sort()
    res: list[list[int]] = []
    path: list[int] = []
    def dfs(start: int, rem: int) -> None:
        if rem == 0:
            res.append(path.copy())
            return
        for i in range(start, len(candidates)):
            if candidates[i] > rem:
                break
            path.append(candidates[i])
            dfs(i, rem - candidates[i])
            path.pop()
    dfs(0, target)
    return res
```

---

<a id="b75-43"></a>

#### B75.43 · ★★★ · Word Search (LC 79)

> **SHORT ANSWER**
>
> **In-Place Board Masking Backtracking (`board[r][c] = '#'`, restore on exit) in $O(R \cdot C \cdot 4 \cdot 3^{L-1})$ time and $O(L)$ call-stack space.**
> - *Pro Pruning Optimization:* If `freq(word.lastChar) < freq(word.firstChar)` on the board, **search `word` backwards**—fewer starting branches fail 10x faster!

**DETAILED ANSWER**

```java
public boolean exist(char[][] board, String word) {
    for (int r = 0; r < board.length; r++)
        for (int c = 0; c < board[0].length; c++)
            if (dfsWord(board, word, 0, r, c)) return true;
    return false;
}
private boolean dfsWord(char[][] b, String w, int idx, int r, int c) {
    if (idx == w.length()) return true;
    if (r < 0 || r >= b.length || c < 0 || c >= b[0].length || b[r][c] != w.charAt(idx)) return false;
    char saved = b[r][c];
    b[r][c] = '#';
    boolean ok = dfsWord(b, w, idx + 1, r + 1, c) || dfsWord(b, w, idx + 1, r - 1, c)
              || dfsWord(b, w, idx + 1, r, c + 1) || dfsWord(b, w, idx + 1, r, c - 1);
    b[r][c] = saved;
    return ok;
}
```

```python
def exist(board: list[list[str]], word: str) -> bool:
    rows, cols = len(board), len(board[0])
    def dfs(idx: int, r: int, c: int) -> bool:
        if idx == len(word):
            return True
        if not (0 <= r < rows and 0 <= c < cols) or board[r][c] != word[idx]:
            return False
        saved, board[r][c] = board[r][c], "#"
        ok = dfs(idx + 1, r + 1, c) or dfs(idx + 1, r - 1, c) or dfs(idx + 1, r, c + 1) or dfs(idx + 1, r, c - 1)
        board[r][c] = saved
        return ok
    return any(dfs(0, r, c) for r in range(rows) for c in range(cols))
```

---

<a id="b75-44"></a>

#### B75.44 · ★★★ · Number of Islands (LC 200)

> **SHORT ANSWER**
>
> **Flood-Fill Iterative BFS (or DFS) sinking visited `'1' -> '0'` on enqueue in $O(R \cdot C)$ time:** prefer **iterative BFS (`ArrayDeque`)** over recursive DFS in production interviews because a snake-shaped island across a $300 \times 300$ grid reaches recursion depth `90,000` (`RecursionError` in Python / `StackOverflowError` in Java)!
> - *Alternative:* Union-Find (DSU) — useful when islands are added dynamically (*Number of Islands II*).

**DETAILED ANSWER**

```java
public int numIslands(char[][] grid) {
    int rows = grid.length, cols = grid[0].length, islands = 0;
    int[][] dirs = {{1,0}, {-1,0}, {0,1}, {0,-1}};
    Deque<int[]> q = new ArrayDeque<>();

    for (int r = 0; r < rows; r++) {
        for (int c = 0; c < cols; c++) {
            if (grid[r][c] == '1') {
                islands++;
                grid[r][c] = '0';
                q.offer(new int[]{r, c});
                while (!q.isEmpty()) {
                    int[] cur = q.poll();
                    for (int[] d : dirs) {
                        int nr = cur[0] + d[0], nc = cur[1] + d[1];
                        if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && grid[nr][nc] == '1') {
                            grid[nr][nc] = '0'; // Mark BEFORE enqueue!
                            q.offer(new int[]{nr, nc});
                        }
                    }
                }
            }
        }
    }
    return islands;
}
```

```python
from collections import deque

def num_islands(grid: list[list[str]]) -> int:
    rows, cols, islands = len(grid), len(grid[0]), 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":
                islands += 1
                grid[r][c] = "0"
                q = deque([(r, c)])
                while q:
                    cr, cc = q.popleft()
                    for nr, nc in ((cr + 1, cc), (cr - 1, cc), (cr, cc + 1), (cr, cc - 1)):
                        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
                            grid[nr][nc] = "0"
                            q.append((nr, nc))
    return islands
```

---

<a id="b75-45"></a>

#### B75.45 · ★★★ · Clone Graph (LC 133)

> **SHORT ANSWER**
>
> **`HashMap<Node, Node> oldToClone` + BFS/DFS in $O(V + E)$ time and $O(V)$ space:** inserting `oldToClone.put(node, clone)` *before* traversing `node.neighbors` breaks arbitrary undirected cycles and self-loops automatically!

**DETAILED ANSWER**

```java
public Node cloneGraph(Node node) {
    if (node == null) return null;
    Map<Node, Node> clones = new HashMap<>();
    clones.put(node, new Node(node.val));
    Deque<Node> q = new ArrayDeque<>();
    q.offer(node);

    while (!q.isEmpty()) {
        Node curr = q.poll();
        for (Node nei : curr.neighbors) {
            if (!clones.containsKey(nei)) {
                clones.put(nei, new Node(nei.val));
                q.offer(nei);
            }
            clones.get(curr).neighbors.add(clones.get(nei));
        }
    }
    return clones.get(node);
}
```

```python
from collections import deque

def clone_graph(node: "Node | None") -> "Node | None":
    if not node:
        return None
    clones = {node: Node(node.val)}
    q = deque([node])
    while q:
        curr = q.popleft()
        for nei in curr.neighbors:
            if nei not in clones:
                clones[nei] = Node(nei.val)
                q.append(nei)
            clones[curr].neighbors.append(clones[nei])
    return clones[node]
```

---

<a id="b75-46"></a>

#### B75.46 · ★★ · Pacific Atlantic Water Flow (LC 417)

> **SHORT ANSWER**
>
> **Invert the Flow Direction (Climb UPWARD `heights[nr][nc] >= heights[r][c]` INWARD from Ocean Borders!) in $O(R \cdot C)$ time and space:** run 1 Multi-Source BFS/DFS starting from all Pacific border cells (`top + left`) and 1 from all Atlantic border cells (`bottom + right`), then intersect `pacVisited && atlVisited`! (Forward DFS from every cell would be $O((R \cdot C)^2)$).

**DETAILED ANSWER**

```java
public List<List<Integer>> pacificAtlantic(int[][] heights) {
    int R = heights.length, C = heights[0].length;
    boolean[][] pac = new boolean[R][C], atl = new boolean[R][C];
    for (int r = 0; r < R; r++) { climb(heights, r, 0, pac); climb(heights, r, C - 1, atl); }
    for (int c = 0; c < C; c++) { climb(heights, 0, c, pac); climb(heights, R - 1, c, atl); }

    List<List<Integer>> res = new ArrayList<>();
    for (int r = 0; r < R; r++)
        for (int c = 0; c < C; c++)
            if (pac[r][c] && atl[r][c]) res.add(List.of(r, c));
    return res;
}
private void climb(int[][] h, int r, int c, boolean[][] vis) {
    vis[r][c] = true;
    int[][] dirs = {{1,0}, {-1,0}, {0,1}, {0,-1}};
    for (int[] d : dirs) {
        int nr = r + d[0], nc = c + d[1];
        if (nr >= 0 && nr < h.length && nc >= 0 && nc < h[0].length
                && !vis[nr][nc] && h[nr][nc] >= h[r][c]) {
            climb(h, nr, nc, vis);
        }
    }
}
```

```python
def pacific_atlantic(heights: list[list[int]]) -> list[list[int]]:
    R, C = len(heights), len(heights[0])
    def bfs(starts: list[tuple[int, int]]) -> set[tuple[int, int]]:
        vis = set(starts)
        q = list(starts)
        for r, c in q:
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < R and 0 <= nc < C and (nr, nc) not in vis and heights[nr][nc] >= heights[r][c]:
                    vis.add((nr, nc))
                    q.append((nr, nc))
        return vis
    pac = bfs([(r, 0) for r in range(R)] + [(0, c) for c in range(C)])
    atl = bfs([(r, C - 1) for r in range(R)] + [(R - 1, c) for c in range(C)])
    return [[r, c] for r, c in (pac & atl)]
```

---

<a id="b75-47"></a>

#### B75.47 · ★★★ · Course Schedule (LC 207)

> **SHORT ANSWER**
>
> **Directed Cycle Detection via Kahn's Indegree BFS in $O(V + E)$ time and space:** enqueue all `0`-indegree courses, peel prerequisites, and check `completed == numCourses`!
> - *Alternative (3-Color DFS):* `state[u]` (`0 = unvisited, 1 = active_on_stack, 2 = verified_safe`) — seeing a neighbor in `state == 1` detects a back-edge cycle.

**DETAILED ANSWER**

```java
public boolean canFinish(int numCourses, int[][] prerequisites) {
    List<List<Integer>> adj = new ArrayList<>(numCourses);
    for (int i = 0; i < numCourses; i++) adj.add(new ArrayList<>());
    int[] indeg = new int[numCourses];
    for (int[] p : prerequisites) { adj.get(p[1]).add(p[0]); indeg[p[0]]++; }

    Deque<Integer> q = new ArrayDeque<>();
    for (int i = 0; i < numCourses; i++) if (indeg[i] == 0) q.offer(i);

    int done = 0;
    while (!q.isEmpty()) {
        int u = q.poll();
        done++;
        for (int v : adj.get(u)) if (--indeg[v] == 0) q.offer(v);
    }
    return done == numCourses;
}
```

```python
from collections import deque

def can_finish(num_courses: int, prerequisites: list[list[int]]) -> bool:
    adj: list[list[int]] = [[] for _ in range(num_courses)]
    indeg = [0] * num_courses
    for course, pre in prerequisites:
        adj[pre].append(course)
        indeg[course] += 1
    q = deque(i for i, d in enumerate(indeg) if d == 0)
    done = 0
    while q:
        u = q.popleft()
        done += 1
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    return done == num_courses
```

---

<a id="b75-48"></a>

#### B75.48 · ★★ · Number of Connected Components in an Undirected Graph (LC 323)

> **SHORT ANSWER**
>
> **Union-Find (DSU) starting `components = n` and decrementing `components--` on every successful cross-set `union(u, v)` — $O(V + E \cdot \alpha(V))$ time, $O(V)$ space.**
> - *Alternative:* Adjacency list + `visited[]` BFS/DFS counting outer connected traversals in $O(V + E)$. (DSU avoids building adjacency lists altogether!).

**DETAILED ANSWER**

```java
public int countComponents(int n, int[][] edges) {
    int[] parent = new int[n], size = new int[n];
    for (int i = 0; i < n; i++) { parent[i] = i; size[i] = 1; }
    int comps = n;
    for (int[] e : edges) {
        int r1 = find(parent, e[0]), r2 = find(parent, e[1]);
        if (r1 != r2) {
            if (size[r1] < size[r2]) { int t = r1; r1 = r2; r2 = t; }
            parent[r2] = r1;
            size[r1] += size[r2];
            comps--;
        }
    }
    return comps;
}
private int find(int[] p, int x) { return p[x] == x ? x : (p[x] = find(p, p[x])); }
```

```python
def count_components(n: int, edges: list[list[int]]) -> int:
    parent = list(range(n))
    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    comps = n
    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[rv] = ru
            comps -= 1
    return comps
```

---

<a id="b75-49"></a>

#### B75.49 · ★★ · Graph Valid Tree (LC 261)

> **SHORT ANSWER**
>
> **Graph Theory Theorem Shortcut in $O(V)$ time:** an undirected graph of $n$ vertices is a valid tree **if and only if**: **(1) `edges.length == n - 1`** (fast $O(1)$ check upfront!) AND **(2) Union-Find finds ZERO redundant cycle edges** across those $n - 1$ edges (because $n - 1$ cycle-free edges on $n$ vertices is mathematically *guaranteed* to be 1 single connected component!).

**DETAILED ANSWER**

Checking `edges.length != n - 1` upfront short-circuits disconnected graphs (`< n - 1`) and cyclic dense graphs (`>= n`) in $O(1)$ before touching a single node!

```java
public boolean validTree(int n, int[][] edges) {
    if (edges.length != n - 1) return false;
    int[] parent = new int[n];
    for (int i = 0; i < n; i++) parent[i] = i;
    for (int[] e : edges) {
        int r1 = find(parent, e[0]), r2 = find(parent, e[1]);
        if (r1 == r2) return false; // Cycle found!
        parent[r2] = r1;
    }
    return true;
}
private int find(int[] p, int x) { return p[x] == x ? x : (p[x] = find(p, p[x])); }
```

```python
def valid_tree(n: int, edges: list[list[int]]) -> bool:
    if len(edges) != n - 1:
        return False
    parent = list(range(n))
    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru == rv:
            return False
        parent[rv] = ru
    return True
```

---

<a id="b75-50"></a>

#### B75.50 · ★★★ · Alien Dictionary (LC 269)

> **SHORT ANSWER**
>
> **Extract First-Differing Character Edges Between Adjacent Words + Kahn's Topological Sort in $O(C)$ total characters time:** compare `words[i]` and `words[i+1]` to add **at most 1 directed edge `c1 -> c2`** at their first differing index—and **CRITICAL EDGE CASE: if `w1.length() > w2.length()` and `w1.startsWith(w2)` (like `["abc", "ab"]`), immediately return `""` invalid**!

**DETAILED ANSWER**

Forgetting the `"abc"` before `"ab"` prefix-invalidation rule fails the #1 hidden test case on Alien Dictionary!

```java
public String alienOrder(String[] words) {
    Map<Character, Set<Character>> adj = new HashMap<>();
    Map<Character, Integer> indeg = new HashMap<>();
    for (String w : words) for (char c : w.toCharArray()) {
        adj.putIfAbsent(c, new HashSet<>());
        indeg.putIfAbsent(c, 0);
    }

    for (int i = 0; i < words.length - 1; i++) {
        String w1 = words[i], w2 = words[i + 1];
        if (w1.length() > w2.length() && w1.startsWith(w2)) return ""; // Invalid prefix order!
        int len = Math.min(w1.length(), w2.length());
        for (int j = 0; j < len; j++) {
            char c1 = w1.charAt(j), c2 = w2.charAt(j);
            if (c1 != c2) {
                if (adj.get(c1).add(c2)) indeg.merge(c2, 1, Integer::sum);
                break; // ONLY the very first differing char gives ordering info!
            }
        }
    }

    Deque<Character> q = new ArrayDeque<>();
    for (var e : indeg.entrySet()) if (e.getValue() == 0) q.offer(e.getKey());
    StringBuilder sb = new StringBuilder();
    while (!q.isEmpty()) {
        char u = q.poll();
        sb.append(u);
        for (char v : adj.get(u)) if (indeg.merge(v, -1, Integer::sum) == 0) q.offer(v);
    }
    return sb.length() == indeg.size() ? sb.toString() : "";
}
```

```python
from collections import deque

def alien_order(words: list[str]) -> str:
    adj = {ch: set() for w in words for ch in w}
    indeg = {ch: 0 for ch in adj}

    for w1, w2 in zip(words, words[1:]):
        if len(w1) > len(w2) and w1.startswith(w2):
            return ""
        for c1, c2 in zip(w1, w2):
            if c1 != c2:
                if c2 not in adj[c1]:
                    adj[c1].add(c2)
                    indeg[c2] += 1
                break

    q = deque(ch for ch, d in indeg.items() if d == 0)
    out: list[str] = []
    while q:
        u = q.popleft()
        out.append(u)
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    return "".join(out) if len(out) == len(indeg) else ""
```

---

<a id="b09"></a>

## B09 · 1D & 2D Dynamic Programming (`B75.51`–`B75.62`)

<a id="b75-51"></a>

#### B75.51 · ★★ · Climbing Stairs (LC 70)

> **SHORT ANSWER**
>
> **Rolling 2-Variable Fibonacci DP (`ways(n) = ways(n-1) + ways(n-2)`) in $O(N)$ time and $O(1)$ space.** (*Alternative:* $2 \times 2$ Matrix Exponentiation in $O(\log N)$ time if $N = 10^{18}$!).

**DETAILED ANSWER**

```java
public int climbStairs(int n) {
    int a = 1, b = 1;
    for (int i = 2; i <= n; i++) { int c = a + b; a = b; b = c; }
    return b;
}
```

```python
def climb_stairs(n: int) -> int:
    a = b = 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b
```

---

<a id="b75-52"></a>

#### B75.52 · ★★ · House Robber (LC 198)

> **SHORT ANSWER**
>
> **Rolling 2-Variable Choice (`curr = max(prev1, prev2 + house)`) in $O(N)$ time and $O(1)$ space.**

**DETAILED ANSWER**

```java
public int rob(int[] nums) {
    int prev2 = 0, prev1 = 0;
    for (int x : nums) { int c = Math.max(prev1, prev2 + x); prev2 = prev1; prev1 = c; }
    return prev1;
}
```

```python
def rob(nums: list[int]) -> int:
    prev2 = prev1 = 0
    for x in nums:
        prev2, prev1 = prev1, max(prev1, prev2 + x)
    return prev1
```

---

<a id="b75-53"></a>

#### B75.53 · ★★ · House Robber II (LC 213)

> **SHORT ANSWER**
>
> **Circular Array Decomposition into Two Linear `House Robber I` Passes in $O(N)$ time and $O(1)$ space:** since House `0` and House `n - 1` are neighbors, you can never rob both—take `max(robLinear(0 .. n-2), robLinear(1 .. n-1))` (handling `n == 1` returning `nums[0]`)!

**DETAILED ANSWER**

```java
public int rob(int[] nums) {
    if (nums.length == 1) return nums[0];
    return Math.max(robRange(nums, 0, nums.length - 2), robRange(nums, 1, nums.length - 1));
}
private int robRange(int[] a, int lo, int hi) {
    int p2 = 0, p1 = 0;
    for (int i = lo; i <= hi; i++) { int c = Math.max(p1, p2 + a[i]); p2 = p1; p1 = c; }
    return p1;
}
```

```python
def rob_circle(nums: list[int]) -> int:
    if len(nums) == 1:
        return nums[0]
    def linear(lo: int, hi: int) -> int:
        p2 = p1 = 0
        for i in range(lo, hi + 1):
            p2, p1 = p1, max(p1, p2 + nums[i])
        return p1
    return max(linear(0, len(nums) - 2), linear(1, len(nums) - 1))
```

---

<a id="b75-54"></a>

#### B75.54 · ★★★ · Longest Palindromic Substring (LC 5)

> **SHORT ANSWER**
>
> **Expand Around All $2N - 1$ Centers (odd `(i, i)` + even `(i, i + 1)`) in $O(N^2)$ time and $O(1)$ space:** beats $O(N^2)$-space 2D DP table dramatically on memory and cache speed!
> - *Alternative:* **Manacher's Algorithm** in strict $O(N)$ time and $O(N)$ space (rarely expected to code from scratch; mention by name!).

**DETAILED ANSWER**

```java
public String longestPalindrome(String s) {
    int bestStart = 0, bestLen = 0;
    for (int i = 0; i < s.length(); i++) {
        int len = Math.max(expand(s, i, i), expand(s, i, i + 1));
        if (len > bestLen) {
            bestLen = len;
            bestStart = i - (len - 1) / 2;
        }
    }
    return s.substring(bestStart, bestStart + bestLen);
}
private int expand(String s, int l, int r) {
    while (l >= 0 && r < s.length() && s.charAt(l) == s.charAt(r)) { l--; r++; }
    return r - l - 1;
}
```

```python
def longest_palindrome(s: str) -> str:
    start = max_len = 0
    def expand(l: int, r: int) -> None:
        nonlocal start, max_len
        while l >= 0 and r < len(s) and s[l] == s[r]:
            l -= 1; r += 1
        if r - l - 1 > max_len:
            max_len = r - l - 1
            start = l + 1
    for i in range(len(s)):
        expand(i, i)
        expand(i, i + 1)
    return s[start : start + max_len]
```

---

<a id="b75-55"></a>

#### B75.55 · ★★ · Palindromic Substrings (LC 647)

> **SHORT ANSWER**
>
> **Count Valid Expansions Around All $2N - 1$ Centers in $O(N^2)$ time and $O(1)$ space.**

**DETAILED ANSWER**

```java
public int countSubstrings(String s) {
    int total = 0;
    for (int i = 0; i < s.length(); i++) {
        total += countExpand(s, i, i) + countExpand(s, i, i + 1);
    }
    return total;
}
private int countExpand(String s, int l, int r) {
    int c = 0;
    while (l >= 0 && r < s.length() && s.charAt(l--) == s.charAt(r++)) c++;
    return c;
}
```

```python
def count_substrings(s: str) -> int:
    def expand(l: int, r: int) -> int:
        c = 0
        while l >= 0 and r < len(s) and s[l] == s[r]:
            c += 1; l -= 1; r += 1
        return c
    return sum(expand(i, i) + expand(i, i + 1) for i in range(len(s)))
```

---

<a id="b75-56"></a>

#### B75.56 · ★★ · Decode Ways (LC 91)

> **SHORT ANSWER**
>
> **Right-to-Left (or Left-to-Right) 2-Variable Rolling DP in $O(N)$ time and $O(1)$ space:** `'0'` decodes to **0 ways** on its own (`'06'` is invalid!); `'1'..'9'` adds `dp[i + 1]` ways; and a valid two-digit `'10'..'26'` adds `dp[i + 2]` ways!

**DETAILED ANSWER**

```java
public int numDecodings(String s) {
    int next1 = 1, next2 = 0; // dp[i+1], dp[i+2]
    for (int i = s.length() - 1; i >= 0; i--) {
        int curr = 0;
        char c = s.charAt(i);
        if (c != '0') {
            curr = next1;
            if (i + 1 < s.length() && (c == '1' || (c == '2' && s.charAt(i + 1) <= '6'))) {
                curr += next2;
            }
        }
        next2 = next1;
        next1 = curr;
    }
    return next1;
}
```

```python
def num_decodings(s: str) -> int:
    next1, next2 = 1, 0
    for i in range(len(s) - 1, -1, -1):
        curr = 0
        if s[i] != "0":
            curr = next1
            if i + 1 < len(s) and (s[i] == "1" or (s[i] == "2" and s[i + 1] <= "6")):
                curr += next2
        next1, next2 = curr, next1
    return next1
```

---

<a id="b75-57"></a>

#### B75.57 · ★★★ · Coin Change (LC 322)

> **SHORT ANSWER**
>
> **Unbounded Knapsack 1D Bottom-Up DP (`dp[a] = min(dp[a], dp[a - coin] + 1)`) in $O(\text{amount} \cdot |C|)$ time and $O(\text{amount})$ space.**
> - *Alternative (BFS Shortest Path from `0 -> amount`):* Visits amounts level-by-level by coin count, often terminating *earlier* than full DP when large coins reach `amount` in 3 hops!

**DETAILED ANSWER**

```java
public int coinChange(int[] coins, int amount) {
    int INF = amount + 1;
    int[] dp = new int[amount + 1];
    Arrays.fill(dp, INF);
    dp[0] = 0;
    for (int coin : coins) {
        for (int a = coin; a <= amount; a++) {
            dp[a] = Math.min(dp[a], dp[a - coin] + 1);
        }
    }
    return dp[amount] > amount ? -1 : dp[amount];
}
```

```python
def coin_change(coins: list[int], amount: int) -> int:
    inf = amount + 1
    dp = [0] + [inf] * amount
    for coin in coins:
        for a in range(coin, amount + 1):
            if dp[a - coin] + 1 < dp[a]:
                dp[a] = dp[a - coin] + 1
    return -1 if dp[amount] > amount else dp[amount]
```

---

<a id="b75-58"></a>

#### B75.58 · ★★★ · Maximum Product Subarray (LC 152)

> **SHORT ANSWER**
>
> **Track BOTH `curMax` AND `curMin` at every element in $O(N)$ time and $O(1)$ space:** because multiplying by a negative number flips the most negative product (`-120 * -2 = +240`) into the largest positive product! Swap `curMax` and `curMin` whenever `nums[i] < 0`!
> - *Alternative:* Two-pass Prefix Product (left-to-right resetting to `1` on `0`) + Suffix Product (right-to-left resetting to `1` on `0`) — also $O(N)$ time, $O(1)$ space!

**DETAILED ANSWER**

```java
public int maxProduct(int[] nums) {
    int curMax = nums[0], curMin = nums[0], best = nums[0];
    for (int i = 1; i < nums.length; i++) {
        int x = nums[i];
        if (x < 0) { int tmp = curMax; curMax = curMin; curMin = tmp; }
        curMax = Math.max(x, curMax * x);
        curMin = Math.min(x, curMin * x);
        best = Math.max(best, curMax);
    }
    return best;
}
```

```python
def max_product(nums: list[int]) -> int:
    cur_max = cur_min = best = nums[0]
    for x in nums[1:]:
        if x < 0:
            cur_max, cur_min = cur_min, cur_max
        cur_max = max(x, cur_max * x)
        cur_min = min(x, cur_min * x)
        best = max(best, cur_max)
    return best
```

---

<a id="b75-59"></a>

#### B75.59 · ★★★ · Word Break (LC 139)

> **SHORT ANSWER**
>
> **1D Prefix DP bounded by `maxWordLen` (`boolean[] dp`) in $O(N \cdot M \cdot L)$ time and $O(N + \text{dict})$ space** (where $M \le 20$ is the longest dictionary word length—capping the inner lookback loop `j >= max(0, i - maxLen)` avoids scanning 300 characters when all dictionary words are $\le 20$ chars!).
> - *Alternative:* Prefix Trie walk starting at every index where `dp[start] == true` — eliminates substring allocations completely!

**DETAILED ANSWER**

```java
public boolean wordBreak(String s, List<String> wordDict) {
    Set<String> dict = new HashSet<>(wordDict);
    int maxLen = 0;
    for (String w : wordDict) maxLen = Math.max(maxLen, w.length());

    boolean[] dp = new boolean[s.length() + 1];
    dp[0] = true;
    for (int i = 1; i <= s.length(); i++) {
        for (int j = i - 1; j >= Math.max(0, i - maxLen); j--) {
            if (dp[j] && dict.contains(s.substring(j, i))) {
                dp[i] = true;
                break;
            }
        }
    }
    return dp[s.length()];
}
```

```python
def word_break(s: str, word_dict: list[str]) -> bool:
    words = set(word_dict)
    max_len = max((len(w) for w in words), default=0)
    dp = [True] + [False] * len(s)
    for i in range(1, len(s) + 1):
        dp[i] = any(dp[j] and s[j:i] in words for j in range(max(0, i - max_len), i))
    return dp[-1]
```

---

<a id="b75-60"></a>

#### B75.60 · ★★★ · Longest Increasing Subsequence (LC 300)

> **SHORT ANSWER**
>
> **Patience-Sorting `tails` Array + Binary Search in $O(N \log N)$ time and $O(N)$ space:** `tails[k]` maintains the smallest ending value of any increasing subsequence of length `k + 1`. Since `tails` stays strictly increasing, binary-search `lowerBound(tails, x)` to extend or tighten a tail!
> - *Alternative:* Classic $O(N^2)$ DP (`dp[i] = 1 + max(dp[j])` for `j < i, nums[j] < nums[i]`) — mention first, then optimize to $O(N \log N)$!

**DETAILED ANSWER**

```java
public int lengthOfLIS(int[] nums) {
    int[] tails = new int[nums.length];
    int size = 0;
    for (int x : nums) {
        int idx = Arrays.binarySearch(tails, 0, size, x);
        if (idx < 0) idx = -(idx + 1);
        tails[idx] = x;
        if (idx == size) size++;
    }
    return size;
}
```

```python
import bisect

def length_of_lis(nums: list[int]) -> int:
    tails: list[int] = []
    for x in nums:
        idx = bisect.bisect_left(tails, x)
        if idx == len(tails):
            tails.append(x)
        else:
            tails[idx] = x
    return len(tails)
```

---

<a id="b75-61"></a>

#### B75.61 · ★★ · Unique Paths (LC 62)

> **SHORT ANSWER**
>
> **1D Rolling-Row DP (`dp[c] += dp[c - 1]`) in $O(M \cdot N)$ time and $O(N)$ space** — OR **Exact Combinatorics $\binom{m + n - 2}{m - 1}$ in $O(\min(M, N))$ time and $O(1)$ space** (choosing which $m - 1$ of the $m + n - 2$ total steps move Down!).

**DETAILED ANSWER**

```java
public int uniquePaths(int m, int n) {
    int[] dp = new int[n];
    Arrays.fill(dp, 1);
    for (int r = 1; r < m; r++)
        for (int c = 1; c < n; c++)
            dp[c] += dp[c - 1];
    return dp[n - 1];
}
```

```python
import math

def unique_paths(m: int, n: int) -> int:
    return math.comb(m + n - 2, m - 1)  # O(min(m, n)) exact integer combinatorics!
```

---

<a id="b75-62"></a>

#### B75.62 · ★★★ · Longest Common Subsequence (LC 1143)

> **SHORT ANSWER**
>
> **Space-Optimized 2-Row 2D DP in $O(M \cdot N)$ time and $O(\min(M, N))$ space:** swap `text1`/`text2` so `text2` is shorter; if `c1 == c2`, `curr[j] = 1 + prev[j - 1]`, else `max(prev[j], curr[j - 1])`.

**DETAILED ANSWER**

```java
public int longestCommonSubsequence(String t1, String t2) {
    if (t1.length() < t2.length()) return longestCommonSubsequence(t2, t1);
    int m = t1.length(), n = t2.length();
    int[] prev = new int[n + 1], curr = new int[n + 1];
    for (int i = 1; i <= m; i++) {
        for (int j = 1; j <= n; j++) {
            curr[j] = (t1.charAt(i - 1) == t2.charAt(j - 1))
                    ? 1 + prev[j - 1]
                    : Math.max(prev[j], curr[j - 1]);
        }
        int[] tmp = prev; prev = curr; curr = tmp;
    }
    return prev[n];
}
```

```python
def longest_common_subsequence(t1: str, t2: str) -> int:
    if len(t1) < len(t2):
        t1, t2 = t2, t1
    prev = [0] * (len(t2) + 1)
    for c1 in t1:
        curr = [0] * (len(t2) + 1)
        for j, c2 in enumerate(t2, 1):
            curr[j] = 1 + prev[j - 1] if c1 == c2 else max(prev[j], curr[j - 1])
        prev = curr
    return prev[-1]
```

---

<a id="b10"></a>

## B10 · Greedy & Intervals (`B75.63`–`B75.68`)

<a id="b75-63"></a>

#### B75.63 · ★★★ · Maximum Subarray (LC 53 — Kadane's Algorithm)

> **SHORT ANSWER**
>
> **Kadane's Running Prefix Choice (`curr = max(x, curr + x)`) in $O(N)$ time and $O(1)$ space:** whenever the running prefix sum becomes negative, carrying it forward only hurts future elements, so start fresh at `x`!
> - *Follow-up (Divide & Conquer):* Split `[lo..mid]` and `[mid+1..hi]`, taking `max(leftBest, rightBest, crossMidBest)` in $O(N \log N)$ (useful for parallel MapReduce / Segment Tree range-max-subarray queries!).

**DETAILED ANSWER**

```java
public int maxSubArray(int[] nums) {
    int curr = nums[0], best = nums[0];
    for (int i = 1; i < nums.length; i++) {
        curr = Math.max(nums[i], curr + nums[i]);
        best = Math.max(best, curr);
    }
    return best;
}
```

```python
def max_sub_array(nums: list[int]) -> int:
    curr = best = nums[0]
    for x in nums[1:]:
        curr = x if curr < 0 else curr + x
        if curr > best:
            best = curr
    return best
```

---

<a id="b75-64"></a>

#### B75.64 · ★★ · Jump Game (LC 55)

> **SHORT ANSWER**
>
> **Greedy Reachable Horizon (`maxReach = max(maxReach, i + nums[i])`) in $O(N)$ time and $O(1)$ space:** if loop index `i` ever exceeds `maxReach`, return `false` immediately! (Alternative: work backwards shifting `goal = i` whenever `i + nums[i] >= goal`).

**DETAILED ANSWER**

```java
public boolean canJump(int[] nums) {
    int reach = 0;
    for (int i = 0; i < nums.length; i++) {
        if (i > reach) return false;
        reach = Math.max(reach, i + nums[i]);
        if (reach >= nums.length - 1) return true;
    }
    return true;
}
```

```python
def can_jump(nums: list[int]) -> bool:
    goal = len(nums) - 1
    for i in range(len(nums) - 2, -1, -1):
        if i + nums[i] >= goal:
            goal = i
    return goal == 0
```

---

<a id="b75-65"></a>

#### B75.65 · ★★★ · Insert Interval (LC 57)

> **SHORT ANSWER**
>
> **Three-Phase Single Linear Pass on Already-Sorted `intervals` in $O(N)$ time and $O(N)$ output space (NO sorting needed!):** **(1)** copy intervals ending strictly before `newInterval` (`iv[1] < newStart`), **(2)** merge all overlapping intervals (`iv[0] <= newEnd`) by expanding `[min(start), max(end)]`, then append merged `newInterval`, and **(3)** copy remaining intervals!

**DETAILED ANSWER**

```java
public int[][] insert(int[][] intervals, int[] newInterval) {
    List<int[]> out = new ArrayList<>(intervals.length + 1);
    int i = 0, n = intervals.length, ns = newInterval[0], ne = newInterval[1];

    while (i < n && intervals[i][1] < ns) out.add(intervals[i++]);
    while (i < n && intervals[i][0] <= ne) {
        ns = Math.min(ns, intervals[i][0]);
        ne = Math.max(ne, intervals[i][1]);
        i++;
    }
    out.add(new int[]{ns, ne});
    while (i < n) out.add(intervals[i++]);
    return out.toArray(int[][]::new);
}
```

```python
def insert_interval(intervals: list[list[int]], new_iv: list[int]) -> list[list[int]]:
    out: list[list[int]] = []
    i, n, ns, ne = 0, len(intervals), new_iv[0], new_iv[1]
    while i < n and intervals[i][1] < ns:
        out.append(intervals[i]); i += 1
    while i < n and intervals[i][0] <= ne:
        ns = min(ns, intervals[i][0])
        ne = max(ne, intervals[i][1])
        i += 1
    out.append([ns, ne])
    out.extend(intervals[i:])
    return out
```

---

<a id="b75-66"></a>

#### B75.66 · ★★★ · Merge Intervals (LC 56)

> **SHORT ANSWER**
>
> **Sort by `start` ascending (`Integer.compare`) + Coalesce Adjacent Overlaps (`curr.start <= prev.end`) in $O(N \log N)$ time and $O(N)$ output space.**

**DETAILED ANSWER**

```java
public int[][] merge(int[][] intervals) {
    Arrays.sort(intervals, Comparator.comparingInt(a -> a[0]));
    List<int[]> merged = new ArrayList<>();
    for (int[] iv : intervals) {
        if (merged.isEmpty() || merged.getLast()[1] < iv[0]) {
            merged.add(iv.clone());
        } else {
            merged.getLast()[1] = Math.max(merged.getLast()[1], iv[1]);
        }
    }
    return merged.toArray(int[][]::new);
}
```

```python
def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]
    for s, e in intervals[1:]:
        if s <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], e)
        else:
            merged.append([s, e])
    return merged
```

---

<a id="b75-67"></a>

#### B75.67 · ★★ · Non-overlapping Intervals (LC 435)

> **SHORT ANSWER**
>
> **Activity-Selection Greedy — Sort by `END` Ascending in $O(N \log N)$ time and $O(1)$ extra space:** always keep the interval that finishes earliest so maximum timeline capacity remains for subsequent intervals! Return `total - maxKept`.

**DETAILED ANSWER**

```java
public int eraseOverlapIntervals(int[][] intervals) {
    Arrays.sort(intervals, Comparator.comparingInt(a -> a[1])); // MUST sort by END!
    int kept = 1, prevEnd = intervals[0][1];
    for (int i = 1; i < intervals.length; i++) {
        if (intervals[i][0] >= prevEnd) {
            kept++;
            prevEnd = intervals[i][1];
        }
    }
    return intervals.length - kept;
}
```

```python
def erase_overlap_intervals(intervals: list[list[int]]) -> int:
    intervals.sort(key=lambda x: x[1])
    kept, prev_end = 1, intervals[0][1]
    for s, e in intervals[1:]:
        if s >= prev_end:
            kept += 1
            prev_end = e
    return len(intervals) - kept
```

---

<a id="b75-68"></a>

#### B75.68 · ★★ · Meeting Rooms (LC 252)

> **SHORT ANSWER**
>
> **Sort by `start` ascending and verify `intervals[i][0] >= intervals[i - 1][1]` for all adjacent pairs in $O(N \log N)$ time and $O(1)$ space.**

**DETAILED ANSWER**

```java
public boolean canAttendMeetings(int[][] intervals) {
    Arrays.sort(intervals, Comparator.comparingInt(a -> a[0]));
    for (int i = 1; i < intervals.length; i++) {
        if (intervals[i][0] < intervals[i - 1][1]) return false;
    }
    return true;
}
```

```python
def can_attend_meetings(intervals: list[list[int]]) -> bool:
    intervals.sort(key=lambda x: x[0])
    return all(b[0] >= a[1] for a, b in zip(intervals, intervals[1:]))
```

---

<a id="b11"></a>

## B11 · Matrix, Math & Bit Manipulation (`B75.69`–`B75.75`)

<a id="b75-69"></a>

#### B75.69 · ★★ · Rotate Image (LC 48)

> **SHORT ANSWER**
>
> **Two-Step Geometric Symmetry in $O(N^2)$ time and $O(1)$ in-place space:** `90° Clockwise Rotation` == **(1) Reverse Rows Top-to-Bottom (`matrix[r] <-> matrix[N-1-r]`)** + **(2) Transpose Across Main Diagonal (`matrix[r][c] <-> matrix[c][r]` for `c > r`)**! (Far less error-prone than 4-way cyclic index rotation `[r][c] -> [c][N-1-r]`!).

**DETAILED ANSWER**

*(Bonus: For `90° Counter-Clockwise`, simply Transpose first and Reverse Top-to-Bottom second!)*

```java
public void rotate(int[][] matrix) {
    int n = matrix.length;
    for (int lo = 0, hi = n - 1; lo < hi; lo++, hi--) {
        int[] tmp = matrix[lo]; matrix[lo] = matrix[hi]; matrix[hi] = tmp;
    }
    for (int r = 0; r < n; r++) {
        for (int c = r + 1; c < n; c++) {
            int tmp = matrix[r][c]; matrix[r][c] = matrix[c][r]; matrix[c][r] = tmp;
        }
    }
}
```

```python
def rotate(matrix: list[list[int]]) -> None:
    matrix.reverse()
    n = len(matrix)
    for r in range(n):
        for c in range(r + 1, n):
            matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
```

---

<a id="b75-70"></a>

#### B75.70 · ★★ · Spiral Matrix (LC 54)

> **SHORT ANSWER**
>
> **Four Shrinking Boundary Walls (`top`, `bottom`, `left`, `right`) in $O(R \cdot C)$ time and $O(1)$ extra space:** walk right along `top++`, down along `right--`, then **re-check `if (top <= bottom)`** before walking left along `bottom--` and **`if (left <= right)`** before walking up along `left++` (prevents double-reading single-row `1 x 5` or single-column `5 x 1` centers!).

**DETAILED ANSWER**

```java
public List<Integer> spiralOrder(int[][] m) {
    int top = 0, bot = m.length - 1, left = 0, right = m[0].length - 1;
    List<Integer> out = new ArrayList<>((bot + 1) * (right + 1));
    while (top <= bot && left <= right) {
        for (int c = left; c <= right; c++) out.add(m[top][c]);
        top++;
        for (int r = top; r <= bot; r++) out.add(m[r][right]);
        right--;
        if (top <= bot) {
            for (int c = right; c >= left; c--) out.add(m[bot][c]);
            bot--;
        }
        if (left <= right) {
            for (int r = bot; r >= top; r--) out.add(m[r][left]);
            left++;
        }
    }
    return out;
}
```

```python
def spiral_order(m: list[list[int]]) -> list[int]:
    top, bot, left, right = 0, len(m) - 1, 0, len(m[0]) - 1
    out: list[int] = []
    while top <= bot and left <= right:
        out.extend(m[top][left : right + 1]); top += 1
        for r in range(top, bot + 1): out.append(m[r][right])
        right -= 1
        if top <= bot:
            out.extend(m[bot][c] for c in range(right, left - 1, -1)); bot -= 1
        if left <= right:
            for r in range(bot, top - 1, -1): out.append(m[r][left])
            left += 1
    return out
```

---

<a id="b75-71"></a>

#### B75.71 · ★★ · Set Matrix Zeroes (LC 73)

> **SHORT ANSWER**
>
> **Use Row `0` and Column `0` of the Matrix Itself as Marker Bit-Flags + 1 Boolean `firstColZero` in $O(R \cdot C)$ time and true $O(1)$ space:** scan cells `(r, c >= 1)`, marking `matrix[r][0] = 0` and `matrix[0][c] = 0` on zeros; then zero cells **bottom-up (`r = R-1 .. 0`)** so Row `0`'s markers aren't overwritten prematurely before the lower rows read them!

**DETAILED ANSWER**

```java
public void setZeroes(int[][] m) {
    int R = m.length, C = m[0].length;
    boolean col0Zero = false;
    for (int r = 0; r < R; r++) {
        if (m[r][0] == 0) col0Zero = true;
        for (int c = 1; c < C; c++) {
            if (m[r][c] == 0) { m[r][0] = 0; m[0][c] = 0; }
        }
    }
    for (int r = R - 1; r >= 0; r--) { // Bottom-up preserves row 0 header flags until last!
        for (int c = C - 1; c >= 1; c--) {
            if (m[r][0] == 0 || m[0][c] == 0) m[r][c] = 0;
        }
        if (col0Zero) m[r][0] = 0;
    }
}
```

```python
def set_zeroes(m: list[list[int]]) -> None:
    R, C = len(m), len(m[0])
    col0_zero = False
    for r in range(R):
        if m[r][0] == 0:
            col0_zero = True
        for c in range(1, C):
            if m[r][c] == 0:
                m[r][0] = m[0][c] = 0
    for r in range(R - 1, -1, -1):
        for c in range(C - 1, 0, -1):
            if m[r][0] == 0 or m[0][c] == 0:
                m[r][c] = 0
        if col0_zero:
            m[r][0] = 0
```

---

<a id="b75-72"></a>

#### B75.72 · ★ · Number of 1 Bits (LC 191) & Counting Bits (LC 338)

> **SHORT ANSWER**
>
> - **Number of 1 Bits (`LC 191`):** Brian Kernighan's `n &= (n - 1)` loop clears `1`-bits in $O(k)$ set bits (or hardware intrinsic `Integer.bitCount(n)` / Python `n.bit_count()` in $O(1)$!).
> - **Counting Bits `0..n` (`LC 338`):** 1D Bit-DP `ans[i] = ans[i >>> 1] + (i & 1)` (or `ans[i & (i - 1)] + 1`) in strict **$O(N)$ time and $O(1)$ extra space**!

**DETAILED ANSWER**

```java
public int hammingWeight(int n) {
    int count = 0;
    while (n != 0) { n &= (n - 1); count++; }
    return count;
}

public int[] countBits(int n) {
    int[] dp = new int[n + 1];
    for (int i = 1; i <= n; i++) dp[i] = dp[i >>> 1] + (i & 1);
    return dp;
}
```

```python
def hamming_weight(n: int) -> int:
    return n.bit_count()

def count_bits(n: int) -> list[int]:
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        dp[i] = dp[i >> 1] + (i & 1)
    return dp
```

---

<a id="b75-73"></a>

#### B75.73 · ★ · Reverse Bits (LC 190)

> **SHORT ANSWER**
>
> **32-Step Shift-and-Mask (`res = (res << 1) | (n & 1); n >>>= 1;`) in $O(1)$ (`32` steps) time and $O(1)$ space.**
> - *Follow-up ("Called 1 billion times per second"):* Precompute a 256-entry **Byte Lookup Table (`byteRev[256]`)** or Divide-and-Conquer parallel bit-swap masks (`0x55555555`, `0x33333333`, `0x0f0f0f0f` — `Integer.reverse(n)` hardware/JIT intrinsic!).

**DETAILED ANSWER**

```java
public int reverseBits(int n) {
    int res = 0;
    for (int i = 0; i < 32; i++) {
        res = (res << 1) | (n & 1);
        n >>>= 1; // Logical unsigned shift!
    }
    return res;
}
```

```python
def reverse_bits(n: int) -> int:
    res = 0
    for _ in range(32):
        res = (res << 1) | (n & 1)
        n >>= 1
    return res
```

---

<a id="b75-74"></a>

#### B75.74 · ★★ · Missing Number (LC 268)

> **SHORT ANSWER**
>
> **XOR Cancellation `0..n` against `nums[0..n-1]` in $O(N)$ time and $O(1)$ space — 100% immune to integer overflow** (unlike Gauss sum `n * (n + 1) / 2 - sum(nums)`, which requires widening to `long` when $N$ approaches $2^{16}$!).

**DETAILED ANSWER**

```java
public int missingNumber(int[] nums) {
    int xor = nums.length;
    for (int i = 0; i < nums.length; i++) xor ^= i ^ nums[i];
    return xor;
}
```

```python
def missing_number(nums: list[int]) -> int:
    n = len(nums)
    return n * (n + 1) // 2 - sum(nums)  # Python int has arbitrary precision (zero overflow risk!)
```

---

<a id="b75-75"></a>

#### B75.75 · ★ · Sum of Two Integers Without `+` or `-` (LC 371)

> **SHORT ANSWER**
>
> **Half-Adder Bitwise Carry Loop (`sumWithoutCarry = a ^ b`, `carry = (a & b) << 1`) in $O(1)$ (`<= 32` steps) time and space!**
> - *CRITICAL PYTHON GOTCHA:* Because Python `int` has **infinite two's-complement width** (no 32-bit wrap!), negative carries like `-1` shift left infinitely (`1 << 32`, `1 << 64`...) unless you explicitly mask to 32 bits (`MASK = 0xFFFFFFFF`) and sign-extend back (`~(a ^ MASK)`) if bit 31 (`0x7FFFFFFF`) is set!

**DETAILED ANSWER**

Explaining *why* Java terminates automatically in $\le 32$ steps while Python loops infinitely without a `0xFFFFFFFF` 32-bit mask is an elite polyglot Java/Python interview flex!

```java
public int getSum(int a, int b) {
    while (b != 0) {
        int carry = (a & b) << 1;
        a = a ^ b;
        b = carry;
    }
    return a;
}
```

```python
def get_sum(a: int, b: int) -> int:
    MASK, MAX_INT = 0xFFFFFFFF, 0x7FFFFFFF
    while b != 0:
        a, b = (a ^ b) & MASK, ((a & b) << 1) & MASK
    return a if a <= MAX_INT else ~(a ^ MASK)
```