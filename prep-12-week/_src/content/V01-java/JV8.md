# JV8 · Java coding katas
RATING: 1
DEPTH: Live-coding rounds test this API fluency in disguise, but katas are rarely asked by name. Do the three ★★★ katas until you can write them cold, and treat the rest as a reading and typing drill.

## Notes
A kata is a small exercise that you repeat until the code comes out without thinking. These katas are not clever puzzles. Each one trains a standard-library skill that a senior interviewer expects you to have in your fingers: collectors, comparators, `java.time`, `BigDecimal`, generics, iterators and sealed types. Algorithm and data-structure drills live in the algorithms volume. Here the goal is fluency with the JDK itself. The topic has 30 katas.

### How to use the katas
1. Read only the heading and the **Problem** paragraph. Do not look at the solution.
2. Start a timer for the `target` minutes in the `PROBLEM:` line. Write the solution in a scratch file, in a plain editor or with completion switched off.
3. Run it on the examples and fix it. When the timer rings, stop and note how far you got.
4. Read **Approach** and the **Java solution** and compare. Write down every API name you had to look up. That list is your real study list.
5. Say the **Follow-ups to expect** aloud, then repeat the kata two or three days later without looking.

The stars set the depth. Redo a ★★★ kata until you can write it inside the target time without notes. Do a ★★ kata once and re-read its approach a week later. For a ★ kata, read the solution, run it and remember the one trap.

### What API fluency means in an interview
Interviewers rarely ask for exotic classes. They watch whether you reach for the right tool without stopping: `Comparator.comparing` instead of a hand-written compare, `LocalDate` instead of `Date`, `BigDecimal` for money, a `record` for a value type. Three things are judged:
- **Speed.** You know the names and the argument order of the 40 or so calls you use every week, so the interview is about the problem and not about the Javadoc.
- **Judgement.** You can say why you chose a tool and what it costs, for example that `sorted()` has to buffer the whole stream.
- **Safety.** You name the edge case before the interviewer does: empty input, `null`, ties, overflow, a daylight saving change.

It is fine to say "I would check the exact method name in the Javadoc" for a rare class. It is not fine for `Map.merge` or `List.sort`. Say your assumptions aloud before you type, show the example you will test with, and state the complexity when you finish.

### The APIs behind katas 1 to 15
| Katas | APIs | The one thing to remember |
|---|---|---|
| 1 to 4 | `groupingBy`, `counting`, `teeing`, `partitioningBy`, `summarizingInt`, `flatMap` | A downstream collector runs once per group; `partitioningBy` always has both keys |
| 5 | `LinkedHashMap(cap, load, accessOrder)`, `removeEldestEntry` | In access order even `get` changes the structure |
| 6 and 14 | `record`, `Objects.equals`, `List.copyOf`, builder | A record is only shallowly immutable: copy mutable components |
| 7 | `Comparator.comparing`, `thenComparing`, `nullsLast`, `reversed` | `reversed()` also flips where the nulls go |
| 8 | `String.lines`, a char loop, `split` with a limit, `BigDecimal` | `split(",")` drops trailing empty fields |
| 9 and 10 | `LocalDate`, `datesUntil`, `ZonedDateTime`, `ZoneId` | Use region IDs; `plusDays` is not `plusHours(24)` |
| 11 | `BigDecimal`, `RoundingMode`, `Math.floorDiv` | Build from a `String`; compare with `compareTo` |
| 12 and 13 | bounded generics, `Iterable`, `Iterator` | Producers extend, consumers super; one new iterator per call |
| 15 | sealed interface, record patterns, `switch` expression | No `default` means the compiler checks every case |

### Running the solutions
Every solution is a complete program with asserts. Compile and run it with `javac Main.java` and `java -ea Main`. Java switches assertions off by default, so without `-ea` every `assert` is skipped and a broken solution looks fine. Production code throws exceptions instead of using `assert`; here the asserts are the test.

EXAMPLE: A fluent word count is one line with `merge`. A loop that calls `containsKey`, then `get`, then `put` also works, but it tells the interviewer that you do not know the API.

```java
Map<String, Integer> counts = new HashMap<>();
for (String word : words) counts.merge(word, 1, Integer::sum);
```

WATCH: A clever stream is not a better answer. If a pipeline needs a nested collector that you cannot explain in one sentence, write a loop. Interviewers prefer the version they can review in one pass, and they will ask you to explain every line.

CHEAT:
- `groupingBy(f, TreeMap::new, downstream)` picks the map type; `partitioningBy` always has both keys; `teeing(c1, c2, merger)` runs two collectors in one pass.
- `Map.Entry.comparingByValue(Comparator.reverseOrder())` compiles; `comparingByValue().reversed()` does not.
- `comparing(f).thenComparing(g)`; wrap a nullable key with `nullsLast(c)` and never call `reversed()` on the wrapper.
- `new LinkedHashMap<>(16, 0.75f, true)` plus `removeEldestEntry` is a ready-made LRU cache.
- A `record` writes `equals`, `hashCode` and `toString`; copy mutable components with `List.copyOf` in the compact constructor.
- `sealed interface` plus `record` cases plus a `switch` without `default`: the compiler checks every case (patterns in `switch`: Java 21).
- `start.datesUntil(end)` streams the days from `start` up to, but not including, `end`.
- `ZonedDateTime.plusDays` keeps the wall-clock time, `plusHours` keeps the elapsed time; use IDs like `Europe/Amsterdam`.
- `new BigDecimal("0.10")` or `BigDecimal.valueOf(d)`, never `new BigDecimal(0.1)`; compare with `compareTo`.
- `Math.floorDiv` and `Math.floorMod` split whole cents correctly, even for negative totals.
- `<T extends Comparable<? super T>> T max(Collection<? extends T> c)`: producers extend, consumers super.
- `iterator()` returns a fresh iterator on every call; `hasNext()` consumes nothing; `next()` throws `NoSuchElementException` at the end.

## Questions
### 1. ★★ Top 10 most frequent words with streams: count the words of a text and return the ten most frequent ones, ignoring case
KEYWORDS: groupingBy, counting, word frequency, Map.Entry comparator, top-k
PROBLEM: pattern=streams and collectors; level=easy; target=10 min; practice=LeetCode 692
> **Group the lower-cased words with `groupingBy(w -> w, counting())`, sort the entries by count descending and then by word, and keep ten.**
> Counting is O(n). Sorting the m distinct words is O(m log m), or O(m log k) with a heap of size k.
> The alphabetical tie-break makes the answer deterministic, because `HashMap` order is not.

**Problem.** Given a text, return the `k` most frequent words with their counts, highest count first. Ignore case. Treat every run of characters that are not letters or digits as a separator. If two words have the same count, put the alphabetically smaller word first, so the result is always the same.

**Example.** For `the cat and the dog and the bird` and `k = 3` the answer is `the=3, and=2, bird=1`. The words `bird`, `cat` and `dog` all appear once, and `bird` comes first alphabetically.

**Approach.** The loop version is a `HashMap` filled with `merge(word, 1, Integer::sum)`, followed by a sort of the entries. The stream version says the same in four steps:
- Split with `Pattern.splitAsStream` on `[^\p{L}\p{N}]+` and drop the empty strings. A text that starts with a separator gives an empty first element.
- Collect with `groupingBy(identity(), counting())`. The result is a `Map<String, Long>`.
- Stream the entries and sort them: count descending, then key ascending.
- Apply `limit(k)` and `toList()`.

**Complexity.** Splitting and counting are O(n) for n words. The sort is O(m log m) for m distinct words. A min-heap of size k brings this to O(m log k), which only matters when m is huge and k is small. Memory is O(m).

**Java solution**

```java run
import java.util.Comparator;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.function.Function;
import java.util.regex.Pattern;
import java.util.stream.Collectors;

public class Main {
    private static final Pattern SEPARATORS = Pattern.compile("[^\\p{L}\\p{N}]+");

    static List<Map.Entry<String, Long>> topWords(String text, int k) {
        return SEPARATORS.splitAsStream(text.toLowerCase(Locale.ROOT))
                .filter(w -> !w.isEmpty())                       // a leading separator gives ""
                .collect(Collectors.groupingBy(Function.identity(), Collectors.counting()))
                .entrySet().stream()
                .sorted(Map.Entry.<String, Long>comparingByValue(Comparator.reverseOrder())
                        .thenComparing(Map.Entry.comparingByKey()))     // ties: alphabetical
                .limit(k)
                .toList();
    }

    public static void main(String[] args) {
        String text = "The cat and the dog. The bird, and THE fish! Cat? Één één";
        assert topWords(text, 3).toString().equals("[the=4, and=2, cat=2]");
        assert topWords(text, 4).toString().equals("[the=4, and=2, cat=2, één=2]");
        assert topWords("the cat and the dog and the bird", 3).toString()
                .equals("[the=3, and=2, bird=1]");
        assert topWords("", 5).isEmpty() && topWords(" ,, ", 5).isEmpty();
        assert topWords("x y", 0).isEmpty();
        assert topWords("b a b a c", 10).toString().equals("[a=2, b=2, c=1]");   // k too big
        System.out.println("ok");
    }
}
```

**Pitfalls and edge cases**
- `Map.Entry.comparingByValue().reversed()` does not compile: Java has no target type for the generic call that you chain `.reversed()` onto, so it infers `Object` for the key. Pass the comparator into `comparingByValue`, as the solution does.
- `counting()` returns `Long`, not `Integer`. Assigning the value to an `int` needs `intValue()`.
- Use `toLowerCase(Locale.ROOT)`. With a Turkish default locale, "TITLE" becomes "tıtle".
- `\W+` looks like the obvious separator, but it is ASCII-only by default and cuts "één" into pieces. `\p{L}` covers accented letters.
- This version splits "don't" into two words at the apostrophe. Say so, and ask whether it matters.
- Without a tie-break, equal counts come out in `HashMap` order, which can differ between runs and JDK versions.
- A negative `k` makes `limit` throw `IllegalArgumentException`; `k = 0` returns an empty list.

**Follow-ups to expect**
- What if the text does not fit in memory? Read it with `Files.lines` inside try-with-resources and count with a `HashMap`. If even the distinct words do not fit, hash-partition the words into files, count each file, and merge the top k of each.
- Can you do better for a small k? Keep a `PriorityQueue` of size k with the weakest candidate on top, and remove the top whenever the size goes above k.
- Does a parallel stream help? Perhaps on a very large list that is already in memory, but merging the partial maps costs time too, so measure before you claim it.

SEE: JV8.2, JV8.7
READ: [Collectors](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html) · [Map.Entry](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Map.Entry.html) · [Pattern](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/regex/Pattern.html)

### 2. ★★ Group employees by department with the average salary and the top earner: for each department compute the average salary and the best-paid employee in one pass
KEYWORDS: groupingBy, downstream collector, teeing, averagingLong, maxBy
PROBLEM: pattern=streams and collectors; level=medium; target=15 min; practice=none
> **Use `groupingBy(dept, TreeMap::new, teeing(averagingLong(salary), maxBy(bySalary), merge))`.**
> `teeing` (Java 12) sends every element of a group to two collectors and combines their results, so one pass is enough.
> A group is never empty, so unwrapping the `Optional` from `maxBy` is safe. Cost: O(n log g) for g departments in a `TreeMap`.

**Problem.** You have employees with a name, a department and a yearly salary. Return, for each department, the average salary and the employee with the highest salary. Departments must come out in alphabetical order. When two people share the top salary, the one with the alphabetically smaller name wins.

**Example.** Department `dev` has Anna 5000, Bram 7000, Daan 7000 and Eva 5000. Department `ops` has Carla 4000 and Fenna 5000. The result is: `dev` with average 6000 and top earner Bram (tie on 7000, and `Bram` comes before `Daan`), and `ops` with average 4500 and top earner Fenna.

**Approach.** Think of `groupingBy` as a loop that sorts elements into buckets, plus a downstream collector that reduces each bucket. Here you need two reductions on the same bucket. You could group twice and join the results (two passes, clumsy), or collect a `List` per group and compute afterwards (simple, but it keeps every element in memory). `Collectors.teeing` does it in one pass: it feeds each element to two collectors and merges their results with a function.
- Average: `averagingLong(Employee::salary)` returns a `Double`.
- Top earner: `maxBy(comparator)` returns an `Optional`. Put the tie-break in the comparator, because the documentation does not say which of two equal elements `maxBy` returns.
- Merger: `(avg, top) -> new DeptStats(avg, top.orElseThrow())`. A group always has at least one element, so the `Optional` is never empty.
- Pass `TreeMap::new` as the map factory to get sorted departments.

**Complexity.** One pass over the data. Each element costs O(1) in the collectors and O(log g) for the `TreeMap` lookup, so O(n log g) in total; with a `HashMap` it is O(n). Memory is O(g).

**Java solution**

```java run
import java.util.Comparator;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;
import java.util.stream.Collectors;

public class Main {
    record Employee(String name, String dept, long salary) {}
    record DeptStats(double average, Employee top) {}

    static Map<String, DeptStats> byDepartment(List<Employee> staff) {
        Comparator<Employee> highestPaid = Comparator.comparingLong(Employee::salary)
                .thenComparing(Employee::name, Comparator.reverseOrder());  // tie: smaller name
        return staff.stream().collect(Collectors.groupingBy(
                Employee::dept,
                TreeMap::new,                                       // departments in sorted order
                Collectors.teeing(
                        Collectors.averagingLong(Employee::salary),
                        Collectors.maxBy(highestPaid),
                        (avg, top) -> new DeptStats(avg, top.orElseThrow()))));
    }

    public static void main(String[] args) {
        var staff = List.of(
                new Employee("Anna", "dev", 5000), new Employee("Daan", "dev", 7000),
                new Employee("Bram", "dev", 7000), new Employee("Eva", "dev", 5000),
                new Employee("Carla", "ops", 4000), new Employee("Fenna", "ops", 5000));
        var stats = byDepartment(staff);
        assert stats.keySet().toString().equals("[dev, ops]");
        assert stats.get("dev").average() == 6000.0;
        assert stats.get("dev").top().name().equals("Bram");       // tie on 7000: "Bram" < "Daan"
        assert stats.get("ops").average() == 4500.0;
        assert stats.get("ops").top().name().equals("Fenna");
        assert byDepartment(List.of()).isEmpty();
        System.out.println("ok");
    }
}
```

**Pitfalls and edge cases**
- `groupingBy` makes no promise about the map type; in practice it is a `HashMap`. Pass a factory such as `TreeMap::new` or `LinkedHashMap::new` when the order matters.
- Money in `double` hides rounding errors. Whole euros are fine for a kata; for cents use `long` or `BigDecimal`.
- An empty input gives an empty map, not groups with empty statistics.
- `summarizingLong` gives count, sum, min, max and average in one go, but it cannot tell you who earns the maximum.
- `maxBy` with a comparator that only looks at the salary leaves the winner of a tie unspecified. That is why the comparator has a second key.

**Follow-ups to expect**
- How would you compute the average with `BigDecimal`? Use `teeing` again: one collector sums with `reducing(BigDecimal.ZERO, mapper, BigDecimal::add)`, the other counts, and the merger divides with an explicit scale and `RoundingMode`.
- How do you get the top three earners per department? Use `collectingAndThen(toList(), list -> list.stream().sorted(...).limit(3).toList())`, or a bounded heap per group when the data is big.
- What if a salary can be missing? Filter those employees out before grouping, or map them to zero, and say which one you chose and why.

SEE: JV8.1, JV8.4
READ: [Collectors](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html) · [java.util.stream package](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/package-summary.html)

### 3. ★ Flatten nested lists, distinct, sorted, limited (flatMap): from a list of lists of integers return the k smallest distinct values in ascending order
KEYWORDS: flatMap, distinct, sorted, limit, nested lists
PROBLEM: pattern=streams and collectors; level=easy; target=8 min; practice=none
> **`nested.stream().flatMap(List::stream).distinct().sorted().limit(k).toList()`.**
> `flatMap` turns each inner list into a stream and joins them into one stream.
> `distinct` and `sorted` are stateful and buffer their input: O(n log n) time, O(n) memory. A bounded heap gives O(n log k).

**Problem.** A list contains lists of integers. Inner lists can be empty, and numbers can repeat across lists. Return the `k` smallest distinct numbers in ascending order. If there are fewer than `k` distinct numbers, return all of them.

**Example.** For `[[5, 3, 9], [], [3, 1, 7, 5], [8, 2]]` and `k = 4` the answer is `[1, 2, 3, 5]`.

**Approach.** `map` turns one element into one element. `flatMap` turns one element into a stream of zero or more elements and joins all those streams. Here each inner list becomes `list.stream()`.
- `flatMap(List::stream)` merges the lists into one stream.
- `distinct()` removes repeats using `equals` and keeps the first occurrence.
- `sorted()` orders the numbers naturally.
- `limit(k)` keeps the first k.
A stateful operation such as `sorted()` has to see every element before it can pass on the first one, so `limit` after it does not make the sort cheaper. Put `distinct()` before `sorted()`, so that fewer elements are sorted.

**Complexity.** Time O(n log n) in the worst case and memory O(n) for the distinct set and the sort buffer. For a huge input and a small k, a `PriorityQueue` of size k brings the time down to O(n log k).

**Java solution**

```java run
import java.util.List;
import java.util.stream.Stream;

public class Main {
    static List<Integer> smallestDistinct(List<List<Integer>> nested, int limit) {
        return nested.stream()
                .flatMap(List::stream)        // many lists become one stream of Integer
                .distinct()
                .sorted()
                .limit(limit)
                .toList();
    }

    /** Any depth: a List is expanded again, everything else is one element. */
    static Stream<Object> deepFlatten(Object item) {
        return item instanceof List<?> list
                ? list.stream().flatMap(Main::deepFlatten)
                : Stream.of(item);
    }

    public static void main(String[] args) {
        List<List<Integer>> nested = List.of(
                List.of(5, 3, 9), List.of(), List.of(3, 1, 7, 5), List.of(8, 2));
        assert smallestDistinct(nested, 4).equals(List.of(1, 2, 3, 5));
        assert smallestDistinct(nested, 50).equals(List.of(1, 2, 3, 5, 7, 8, 9));
        assert smallestDistinct(List.of(), 3).isEmpty();
        assert smallestDistinct(List.of(List.of(), List.of()), 3).isEmpty();
        Object tree = List.of(1, List.of(2, List.of(3, List.of(4))), 5);
        assert deepFlatten(tree).toList().equals(List.of(1, 2, 3, 4, 5));
        System.out.println("ok");
    }
}
```

**Pitfalls and edge cases**
- A `null` inner list makes `List::stream` throw `NullPointerException`. Add `.filter(Objects::nonNull)` before `flatMap` if the input can contain nulls.
- The function you give to `flatMap` must return a `Stream`. The Javadoc says a `null` result is treated as an empty stream, but return `Stream.empty()` instead of relying on that.
- `distinct()` uses `equals` and `hashCode`. For your own classes make sure both exist.
- For an `int[][]` use `Arrays.stream(rows).flatMapToInt(Arrays::stream)`. It stays on primitives and avoids boxing.
- `Stream.toList()` (Java 16) returns an unmodifiable list. If you need a mutable one, use `Collectors.toCollection(ArrayList::new)`.

**Follow-ups to expect**
- What if the nesting has any depth? Recurse, as `deepFlatten` does: it flat-maps itself when it meets a `List`. A very deep structure can overflow the stack, so for that case use an explicit `Deque`.
- When would you use `mapMulti` (Java 16) instead? When each element produces only a few results, because it avoids creating a small stream for each element. In an interview `flatMap` is the expected answer.
- Why not `sorted()` first? It would sort the duplicates too, which is more work.

SEE: JV8.1
READ: [Stream](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html) · [java.util.stream package](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/package-summary.html)

### 4. ★ Partition numbers into primes and non-primes with summary statistics: split the numbers 1 to N into primes and non-primes and report count, sum, minimum, maximum and average for each group
KEYWORDS: partitioningBy, summarizingInt, IntSummaryStatistics, prime numbers, trial division
PROBLEM: pattern=streams and collectors; level=easy; target=10 min; practice=none
> **`boxed().collect(partitioningBy(isPrime, summarizingInt(i -> i)))`.**
> The result is a `Map<Boolean, IntSummaryStatistics>` with count, sum, min, max and average per group, from one pass.
> Both keys always exist, even for an empty group. Trial division up to the square root costs O(√n) per number.

**Problem.** Take the integers of a stream, for example 1 to 20. Split them into primes and non-primes. For each group report the count, sum, minimum, maximum and average. Remember that 1 is not prime.

**Example.** For 1 to 20 the primes are 2, 3, 5, 7, 11, 13, 17 and 19: count 8, sum 77, min 2, max 19, average 9.625. The other 12 numbers, including 1, have sum 133, min 1 and max 20.

**Approach.** `Collectors.partitioningBy(predicate, downstream)` is `groupingBy` for a yes-or-no question. It returns a `Map<Boolean, D>`, and the downstream collector reduces each side. `summarizingInt` is a ready-made downstream collector that tracks five numbers in one pass. `IntStream` has no `collect(Collector)`, so call `boxed()` first.
For the predicate: a number `n` greater than 1 is prime if no `d` from 2 up to the square root of `n` divides it. If `n` had a divisor above its square root, it would also have a matching divisor below it, so you never need to look further.

**Complexity.** Each primality test costs O(√n), so all numbers up to N cost at most O(N√N). A sieve of Eratosthenes does the whole range in O(N log log N) time and O(N) memory. The statistics collector is O(1) per element.

**Java solution**

```java run
import java.util.IntSummaryStatistics;
import java.util.Map;
import java.util.stream.Collectors;
import java.util.stream.IntStream;

public class Main {
    static boolean isPrime(int n) {
        return n > 1 && IntStream.rangeClosed(2, (int) Math.sqrt(n)).noneMatch(d -> n % d == 0);
    }

    static Map<Boolean, IntSummaryStatistics> split(IntStream numbers) {
        return numbers.boxed().collect(Collectors.partitioningBy(
                Main::isPrime, Collectors.summarizingInt(Integer::intValue)));
    }

    public static void main(String[] args) {
        var stats = split(IntStream.rangeClosed(1, 20));
        IntSummaryStatistics primes = stats.get(true);
        IntSummaryStatistics others = stats.get(false);
        assert primes.getCount() == 8 && primes.getSum() == 77 && primes.getAverage() == 9.625;
        assert primes.getMin() == 2 && primes.getMax() == 19;
        assert others.getCount() == 12 && others.getSum() == 133;
        assert others.getMin() == 1 && others.getMax() == 20;      // 1 is not prime
        var onlyEven = split(IntStream.of(4, 6, 8));
        assert onlyEven.get(true).getCount() == 0;                  // key exists, group is empty
        assert onlyEven.get(true).getMin() == Integer.MAX_VALUE;    // the no-data marker
        assert isPrime(Integer.MAX_VALUE) && !isPrime(0) && !isPrime(-7) && !isPrime(1_000_000);
        System.out.println("ok");
    }
}
```

**Pitfalls and edge cases**
- An empty group still has a statistics object. Its count is 0, but `getMin()` is `Integer.MAX_VALUE` and `getMax()` is `Integer.MIN_VALUE`. Check the count before you print a minimum.
- `partitioningBy` always has both the `true` and the `false` key. `groupingBy` only has the keys that occurred.
- 0, 1 and negative numbers are not prime.
- Use `(int) Math.sqrt(n)` as the upper bound. A loop condition such as `d * d <= n` overflows `int` when `n` is close to `Integer.MAX_VALUE` and then runs far too long.
- Writing `isPrime` with a `for` loop is just as good. The point of the kata is the collector, not the test.

**Follow-ups to expect**
- How would you do it for the numbers up to 10 million? Use a sieve of Eratosthenes: a `boolean[]` where you cross out the multiples of each prime, then stream the indexes. (LeetCode 204, Count Primes, practises this.)
- How do you test a very large number, with hundreds of digits? `BigInteger.isProbablePrime(certainty)` is a probabilistic test and is the standard answer.
- What if you need three groups, such as small, medium and large? Use `groupingBy` with a classifier function instead of `partitioningBy`.

SEE: JV8.2
READ: [IntSummaryStatistics](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/IntSummaryStatistics.html) · [Collectors](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### 5. ★★★ LRU cache with LinkedHashMap: build a fixed-size cache whose get and put run in O(1) and that removes the least recently used entry when it is full
KEYWORDS: LRU cache, LinkedHashMap, removeEldestEntry, access order, cache eviction, doubly linked list
PROBLEM: pattern=hash map plus linked list; level=medium; target=20 min; practice=LeetCode 146
> **Use a `LinkedHashMap` created with `accessOrder = true` and override `removeEldestEntry` to return `size() > capacity`.**
> In access order every `get` and `put` moves the entry to the newest end, and the map drops the eldest entry after an insert.
> All operations are O(1) on average. The class is not thread-safe, not even for reads.

**Problem.** Build a cache with a fixed capacity. `get(key)` returns the value or `null`, and `put(key, value)` stores a value. Both count as a "use" of the key. When a `put` would make the cache larger than its capacity, remove the entry that was used longest ago. Both operations must run in constant time.

**Example.** Capacity 2. After `put(a)`, `put(b)`, `get(a)` and `put(c)`, the cache holds `a` and `c`: `b` was evicted, because `a` was used after `b`. Then `put(a, 10)` refreshes `a`, and `put(d)` evicts `c`.

**Approach.** The classic design is a hash map for O(1) lookup plus a doubly linked list that keeps the keys in order of use. On every use you move the entry to the front, and when the cache is full you remove from the back. `LinkedHashMap` is exactly this structure, ready-made.
- The constructor `LinkedHashMap(initialCapacity, loadFactor, accessOrder)` with `accessOrder = true` keeps the entries ordered from least to most recently accessed.
- The method `removeEldestEntry(eldest)` is called after `put` has inserted a new entry. If it returns `true`, the map removes the eldest entry. `size() > capacity` is the LRU rule.
- Wrap the map in a small class instead of extending it. Then the public API is only `get`, `put` and whatever you add, and nobody can call `remove` or `putAll` by accident.
Which calls count as an access in access order? The Javadoc lists `put`, `putIfAbsent`, `get`, `getOrDefault`, `compute`, `computeIfAbsent`, `computeIfPresent` and `merge`. `containsKey` and the `keySet`, `values` and `entrySet` views do not, so you can look inside the cache without changing the order. Since Java 21 `LinkedHashMap` is also a `SequencedMap`, so `firstEntry()` shows the eldest entry directly.

**Complexity.** `get` and `put` are O(1) on average. Memory is O(capacity).

**Java solution (LinkedHashMap)**

```java run
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

public class Main {
    static final class LruCache<K, V> {
        private final Map<K, V> map;

        LruCache(int capacity) {
            if (capacity < 1) throw new IllegalArgumentException("capacity must be at least 1");
            this.map = new LinkedHashMap<>(16, 0.75f, true) {     // true = access order
                @Override
                protected boolean removeEldestEntry(Map.Entry<K, V> eldest) {
                    return size() > capacity;                    // called after a new key was added
                }
            };
        }

        V get(K key) { return map.get(key); }                    // also marks the key as newest
        void put(K key, V value) { map.put(key, value); }
        List<K> keysOldestFirst() { return List.copyOf(map.keySet()); }
    }

    public static void main(String[] args) {
        var cache = new LruCache<String, Integer>(2);
        cache.put("a", 1);
        cache.put("b", 2);
        assert cache.get("a") == 1;                               // "a" is now the newest
        cache.put("c", 3);                                        // over capacity: "b" goes
        assert cache.get("b") == null;
        assert cache.keysOldestFirst().equals(List.of("a", "c"));
        cache.put("a", 10);                                       // updating also refreshes
        cache.put("d", 4);                                        // evicts "c", not "a"
        assert cache.keysOldestFirst().equals(List.of("a", "d")) && cache.get("a") == 10;
        try {
            new LruCache<String, String>(0);
            assert false : "capacity 0 must be rejected";
        } catch (IllegalArgumentException expected) {
            // ok
        }
        System.out.println("ok");
    }
}
```

**Java solution (by hand, for when LinkedHashMap is not allowed)**

Interviewers often ask for the structure underneath. Keep a `HashMap<K, Node>` and a doubly linked list with two sentinel nodes, so you never test for null at the ends. A doubly linked list is needed because unlinking a node in O(1) requires its predecessor.

```java run
import java.util.HashMap;
import java.util.Map;

public class Main {
    static final class LruCache<K, V> {
        private final class Node {
            final K key;
            V value;
            Node prev, next;
            Node(K key, V value) { this.key = key; this.value = value; }
        }

        private final int capacity;
        private final Map<K, Node> index = new HashMap<>();
        private final Node head = new Node(null, null);   // sentinel before the newest entry
        private final Node tail = new Node(null, null);   // sentinel after the oldest entry

        LruCache(int capacity) {
            this.capacity = capacity;
            head.next = tail;                             // empty list: head <-> tail
            tail.prev = head;
        }

        V get(K key) {
            Node n = index.get(key);
            if (n == null) return null;
            touch(n);
            return n.value;
        }

        void put(K key, V value) {
            Node n = index.get(key);
            if (n == null) {
                if (index.size() == capacity) {           // full: drop the oldest entry
                    Node eldest = tail.prev;
                    unlink(eldest);
                    index.remove(eldest.key);
                }
                n = new Node(key, value);
                index.put(key, n);
            }
            n.value = value;
            touch(n);
        }

        private void touch(Node n) {                      // move to the front
            if (n.prev != null) unlink(n);
            n.prev = head;
            n.next = head.next;
            head.next.prev = n;
            head.next = n;
        }

        private void unlink(Node n) { n.prev.next = n.next; n.next.prev = n.prev; }
    }

    public static void main(String[] args) {
        var cache = new LruCache<String, Integer>(2);
        cache.put("a", 1);
        cache.put("b", 2);
        assert cache.get("a") == 1;
        cache.put("c", 3);                                // evicts "b"
        assert cache.get("b") == null && cache.get("c") == 3;
        cache.put("a", 10);
        cache.put("d", 4);                                // evicts "c"
        assert cache.get("c") == null && cache.get("a") == 10 && cache.get("d") == 4;
        System.out.println("ok");
    }
}
```

**Pitfalls and edge cases**
- Forgetting the `true` in the constructor gives insertion order, which means first-in-first-out eviction, not LRU. A test that reads an old key and then overflows the cache catches this.
- In access order, `get` is a structural modification. Calling `get` while you iterate over the map throws `ConcurrentModificationException`.
- `get` returning `null` can mean "missing" or "stored null". Reject null values, or return `Optional`.
- The class is not thread-safe: even `get` rewrites the links. Guard every method with one lock. For heavy concurrent use pick a library.
- Reject a capacity below 1 in the constructor.

**Follow-ups to expect**
- How do you make it thread-safe? Put `synchronized` on `get` and `put`, or wrap the map with `Collections.synchronizedMap`. One lock is fine for a small cache. For high contention use a library such as Caffeine, which uses a Window TinyLfu policy that beats plain LRU on many workloads.
- How do you add a time to live? Store an expiry time next to each value, and treat an expired entry as missing in `get`. Evict lazily on access, and add a scheduled clean-up only if memory matters.
- Why is the hand-made list doubly linked? To unlink a node in O(1) you must reach its predecessor. A singly linked list would need a scan.

WATCH: Say "access order" out loud when you present the `LinkedHashMap` version. The most common bug is a cache that evicts in insertion order because the third constructor argument is `false`.
SAY: I would start with a LinkedHashMap in access order and override removeEldestEntry. If you want the structure underneath, it is a hash map plus a doubly linked list with two sentinel nodes.
SEE: JV8.13
READ: [LinkedHashMap](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/LinkedHashMap.html) · [Caffeine: cache efficiency and eviction policies](https://github.com/ben-manes/caffeine/wiki/Efficiency)

### 6. ★★ Immutable value class with equals, hashCode and toString, then the record version: write a class whose instances never change, then replace most of the code with a record
KEYWORDS: immutability, equals, hashCode, toString, record, defensive copy, compact constructor
PROBLEM: pattern=immutable value types; level=easy; target=15 min; practice=none
> **Make the class `final`, all fields `final`, copy mutable inputs in the constructor, and base `equals`, `hashCode` and `toString` on all fields.**
> A `record` generates all three methods from its components, but it is only shallowly immutable.
> So copy a mutable component, such as a list, in the compact constructor.

**Problem.** Model an order with an `id` and a list of `items`. Instances must be immutable and safe to use as keys in a `HashMap`. Write it as a plain class first, then as a `record`. Show that a list passed in by the caller cannot change the order afterwards.

**Example.** After `new Order("A1", source)`, a call to `source.add("sneaky")` must not change the order. Two orders with the same id and the same items must be equal, and they must have the same hash code.

**Approach.** An immutable class needs five things:
- A `final` class, so that a subclass cannot add mutable state or break `equals`.
- `private final` fields and no setters.
- A defensive copy of every mutable input in the constructor. `List.copyOf` returns an unmodifiable copy and rejects null elements.
- No getter that hands out a mutable field. Here the copy is already unmodifiable, so the getter can return it as it is.
- `equals`, `hashCode` and `toString` over the same fields. In `equals`, check the same-reference shortcut, then `instanceof`, then compare the fields. In a `final` class `instanceof` is safe. `hashCode` uses `Objects.hash` over the same fields, so equal objects always have equal hash codes.

The record version declares only the components, `(String id, List<String> items)`. The compiler writes the constructor, the accessors `id()` and `items()`, `equals`, `hashCode` and `toString`. A compact constructor has no parameter list. It runs first, and then the fields are assigned, so you can validate the parameters and reassign them: `items = List.copyOf(items)`.

**Complexity.** Construction copies the list, which is O(n). `equals` and `hashCode` are O(n) in the number of items. An immutable object can cache its hash code, as `String` does, when it is used as a key very often.

**Java solution**

```java run
import java.util.ArrayList;
import java.util.List;
import java.util.Objects;

public class Main {
    /** The classic version: everything is written by hand. */
    static final class OrderClass {
        private final String id;
        private final List<String> items;

        OrderClass(String id, List<String> items) {
            this.id = Objects.requireNonNull(id, "id");
            this.items = List.copyOf(items);             // defensive copy, unmodifiable
        }

        String id() { return id; }
        List<String> items() { return items; }

        @Override
        public boolean equals(Object o) {
            if (this == o) return true;
            if (!(o instanceof OrderClass other)) return false;
            return id.equals(other.id) && items.equals(other.items);
        }

        @Override
        public int hashCode() { return Objects.hash(id, items); }

        @Override
        public String toString() { return "Order[id=" + id + ", items=" + items + "]"; }
    }

    /** The same value type as a record: equals, hashCode and toString are generated. */
    record Order(String id, List<String> items) {
        Order {                                          // compact constructor
            Objects.requireNonNull(id, "id");
            items = List.copyOf(items);
        }
    }

    public static void main(String[] args) {
        List<String> source = new ArrayList<>(List.of("book", "pen"));
        var a = new OrderClass("A1", source);
        var b = new Order("A1", source);
        source.add("sneaky");                            // must not leak into either object
        assert a.items().size() == 2 && b.items().size() == 2;
        var a2 = new OrderClass("A1", List.of("book", "pen"));
        assert a.equals(a2) && a.hashCode() == a2.hashCode();
        var b2 = new Order("A1", List.of("book", "pen"));
        assert b.equals(b2) && b.hashCode() == b2.hashCode();
        assert !b.equals(new Order("A2", List.of("book", "pen")));
        assert a.toString().equals("Order[id=A1, items=[book, pen]]");
        assert b.toString().contains("id=A1");           // the record format is not specified
        try {
            b.items().add("x");
            assert false : "items must be unmodifiable";
        } catch (UnsupportedOperationException expected) {
            // ok
        }
        System.out.println("ok");
    }
}
```

**Pitfalls and edge cases**
- A record is shallowly immutable. A `List` component is still mutable, and a caller who keeps the reference can change it, unless you copy it in the compact constructor.
- `Collections.unmodifiableList(list)` is a view: later changes to the original list show through. `List.copyOf` is a snapshot.
- Overriding `equals` without `hashCode` breaks `HashMap` and `HashSet`.
- Never include a mutable field in `hashCode`. An object in a `HashSet` whose hash code changes can no longer be found.
- The exact text of a record's `toString` and its hash code values are not specified, so do not assert on them and do not store them.
- A record is final, cannot extend a class and has no no-argument constructor, so it does not fit the JPA entity rules. Use records for DTOs and value objects.

**Follow-ups to expect**
- Why make the class `final`? A subclass could add mutable state, or add a field to `equals` and break its symmetry.
- Why are immutable objects good map keys, and good in concurrent code? Their hash code never changes. Other threads also see the `final` fields as the constructor set them, provided `this` does not escape during construction, so no lock is needed.
- What does a record not give you? Defensive copies and validation (you write them), inheritance, and any `with`-style copy method.

SEE: JV8.14, JV8.15
READ: [Record classes (Java Language Updates)](https://docs.oracle.com/en/java/javase/25/language/records.html) · [java.lang.Record](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Record.html) · [List](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/List.html)

### 7. ★★★ Multi-field Comparator with nulls and ties: sort people by last name, then first name, then age (oldest first), with missing values last and a fully deterministic order
KEYWORDS: Comparator, thenComparing, nullsLast, reversed, stable sort, tie-break
PROBLEM: pattern=sorting with comparators; level=medium; target=15 min; practice=none
> **Chain `Comparator.comparing(key, keyComparator).thenComparing(...)` and wrap nullable keys in `nullsLast`.**
> Reverse a single key with `Comparator.reverseOrder()` for that key. Calling `reversed()` on the whole chain also moves the nulls.
> End with a unique key, so the order is total. `List.sort` is stable. Cost: O(n log n).

**Problem.** Sort a list of people by last name, then first name (both ignoring case), then age with the oldest first. A missing last name, first name or age sorts after all present values. If two people are equal on all three keys, the result must still be the same for any input order.

**Example.** Take these people as (id, last name, first name, age): (1, de Vries, Anna, 30), (2, Bakker, Bram, 41), (3, bakker, Anna, no age), (4, Bakker, bram, 50), (5, no last name, Zed, 20), (6, Bakker, Bram, 41). The ids come out as 3, 4, 2, 6, 1, 5. Anna comes before the Brams, the 50-year-old comes before the two 41-year-olds, those two are ordered by id, and the person without a last name is last.

**Approach.** Build the comparator from small pieces, one per rule.
- `Comparator.comparing(Person::last, TEXT)` takes a key extractor and a comparator for the keys. `TEXT` is `nullsLast(String.CASE_INSENSITIVE_ORDER)`.
- `thenComparing(...)` is used only when all earlier keys are equal.
- For "oldest first, missing last" pass `Comparator.nullsLast(Comparator.reverseOrder())` as the key comparator. The nulls stay last, because `nullsLast` is the outer wrapper.
- A final unique key, here the id, breaks the remaining ties. Without it, equal elements keep their input order, because `List.sort` is stable, so the result would still depend on the input order.

A comparator must obey a contract: `compare(a, b)` and `compare(b, a)` have opposite signs, and the order is transitive. Never write `a.age - b.age`, because the subtraction can overflow. Use `Integer.compare` or `comparingInt`.

**Complexity.** The sort does O(n log n) comparisons, and each comparison looks at up to four keys. `List.sort` is a stable merge sort.

**Java solution**

```java run
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.Comparator;
import java.util.List;
import java.util.TreeSet;

public class Main {
    record Person(int id, String last, String first, Integer age) {}

    static final Comparator<String> TEXT = Comparator.nullsLast(String.CASE_INSENSITIVE_ORDER);
    static final Comparator<Integer> OLDEST_FIRST = Comparator.nullsLast(Comparator.reverseOrder());

    static final Comparator<Person> ORDER = Comparator
            .comparing(Person::last, TEXT)                 // 1. last name, missing last
            .thenComparing(Person::first, TEXT)            // 2. first name
            .thenComparing(Person::age, OLDEST_FIRST)      // 3. oldest first, missing last
            .thenComparingInt(Person::id);                 // 4. unique key: the order is total

    static List<Integer> ids(List<Person> people) {
        List<Person> sorted = new ArrayList<>(people);
        sorted.sort(ORDER);
        return sorted.stream().map(Person::id).toList();
    }

    public static void main(String[] args) {
        List<Person> people = List.of(
                new Person(1, "de Vries", "Anna", 30), new Person(2, "Bakker", "Bram", 41),
                new Person(3, "bakker", "Anna", null), new Person(4, "Bakker", "bram", 50),
                new Person(5, null, "Zed", 20), new Person(6, "Bakker", "Bram", 41));
        assert ids(people).equals(List.of(3, 4, 2, 6, 1, 5)) : ids(people);
        List<Person> reversed = new ArrayList<>(people);
        Collections.reverse(reversed);
        assert ids(reversed).equals(ids(people));            // the same result for any input order

        // Trap 1: reversing a nullsLast comparator moves the nulls to the front.
        Comparator<Integer> wrong =
                Comparator.nullsLast(Comparator.<Integer>naturalOrder()).reversed();
        List<Integer> a = new ArrayList<>(Arrays.asList(2, null, 3));
        List<Integer> b = new ArrayList<>(a);
        a.sort(wrong);
        b.sort(OLDEST_FIRST);
        assert a.equals(Arrays.asList(null, 3, 2)) && b.equals(Arrays.asList(3, 2, null));

        // Trap 2: a TreeSet treats compare() == 0 as "same element" and drops the other one.
        var byLast = new TreeSet<>(Comparator.comparing(Person::last, TEXT));
        byLast.addAll(people);
        assert byLast.size() == 3;                           // Bakker, de Vries, null
        System.out.println("ok");
    }
}
```

**Pitfalls and edge cases**
- `Comparator.nullsLast(Comparator.naturalOrder()).reversed()` puts the nulls first, because `reversed()` flips the whole result. Put `reverseOrder()` inside `nullsLast`. The program checks both versions.
- `Comparator.comparing(p -> p.last()).reversed()` does not compile when you use a lambda, because `p` is typed as `Object`. A method reference (`Person::last`) or an explicit parameter type (`(Person p) -> p.last()`) fixes it.
- `String.CASE_INSENSITIVE_ORDER` ignores the locale. For names shown to Dutch users use `java.text.Collator.getInstance(...)`. It is a `Comparator<Object>`, so it also fits inside `nullsLast`. Prefixes such as "van" and "de" need their own rules.
- A `TreeSet` or `TreeMap` treats `compare == 0` as "same element". A comparator that ignores a field silently drops entries: the program shows a `TreeSet` that keeps 3 of the 6 people.
- Use `comparingInt`, `comparingLong` and `comparingDouble` for primitive keys, because they avoid boxing. Compare doubles with `Double.compare`: it puts `NaN` after all other values and `-0.0` before `0.0`, so it gives a consistent order.
- A comparator that is inconsistent with `equals` is allowed, but the `Comparator` Javadoc warns that sorted sets and maps then behave "strangely". Document it when you use such a comparator in a sorted collection.

**Follow-ups to expect**
- How do you sort a map's entries by value descending and then by key? `Map.Entry.<K, V>comparingByValue(Comparator.reverseOrder()).thenComparing(Map.Entry.comparingByKey())`, as in kata 1.
- What does "stable" give you? Equal elements keep their input order, so you can sort by the secondary key first and the primary key second. `List.sort` is stable, and so is `Stream.sorted()` on an ordered stream.
- What if computing the sort key is expensive? Compute it once per element, for example into a record, and sort on that. Do not recompute it in every comparison.

WATCH: `reversed()` applies to everything built before it. Reverse one key by giving that key a reversed comparator, and keep `nullsLast` on the outside.
SAY: I chain comparing and thenComparing, wrap the nullable keys in nullsLast, finish with a unique id so the order is total, and I never use subtraction in a comparator.
SEE: JV8.1, JV8.12
READ: [Comparator](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Comparator.html) · [Object Ordering (Java Tutorials)](https://docs.oracle.com/javase/tutorial/collections/interfaces/order.html) · [Collator](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/text/Collator.html)

### 8. ★★ Parse and aggregate CSV lines without a library (handle quoted commas simply): sum an amount column per category when fields may be quoted and may contain commas
KEYWORDS: CSV, parsing, state machine, quoted fields, split, RFC 4180, BigDecimal
PROBLEM: pattern=string parsing; level=medium; target=25 min; practice=none
> **Walk each line character by character with an `inQuotes` flag.**
> A comma outside quotes ends a field, and `""` inside quotes is one literal quote. `split(",")` fails on quoted commas and drops trailing empty fields.
> Then group the rows by category and add the amounts with `BigDecimal`. Cost: O(n) in the number of characters.

**Problem.** Each line has the form `name,category,amount`. A field may be wrapped in double quotes, and then it may contain commas. A doubled quote (`""`) inside a quoted field stands for one quote character. The first line is a header. Return the total amount per category, sorted by category name. Reject malformed lines with a clear exception.

**Example.** The lines `"Smith, Anna",food,12.50`, `Bob,food,7.25`, `"The ""Big"" Shop",tools,100` and `Eve,food,0.25` give `food=20.00` and `tools=100`. The first line has three fields: `Smith, Anna`, `food` and `12.50`. The name of the third line is `The "Big" Shop`.

**Approach.** A regular expression or `split` is enough for files without quotes. Quotes need memory of "am I inside quotes?", which makes the parser a small state machine.
- Loop over the characters, with a `StringBuilder` for the current field and a boolean `quoted`.
- A quote followed by another quote, while `quoted` is true, appends one literal quote and skips the second one.
- Any other quote toggles `quoted`.
- A comma while `quoted` is false ends the field.
- At the end of the line add the last field. A line that ends while `quoted` is still true is malformed.

After parsing, check that the row has three fields, then use `groupingBy(category, TreeMap::new, reducing(ZERO, amount, add))`. `String.lines()` (Java 11) splits on `\n`, `\r` and `\r\n`, so files from Windows work too, and `skip(1)` drops the header.

**Complexity.** One pass over all characters: O(n). Memory is O(longest line) for the parser, plus the aggregated map.

**Java solution**

```java run
import java.math.BigDecimal;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;
import java.util.stream.Collectors;

public class Main {
    static List<String> parseLine(String line) {
        List<String> fields = new ArrayList<>();
        StringBuilder field = new StringBuilder();
        boolean quoted = false;
        for (int i = 0; i < line.length(); i++) {
            char c = line.charAt(i);
            if (quoted && c == '"' && i + 1 < line.length() && line.charAt(i + 1) == '"') {
                field.append('"');                        // "" inside quotes: one literal quote
                i++;
            } else if (c == '"') {
                quoted = !quoted;                         // opening or closing quote
            } else if (c == ',' && !quoted) {
                fields.add(field.toString());             // a comma outside quotes ends the field
                field.setLength(0);
            } else {
                field.append(c);
            }
        }
        if (quoted) throw new IllegalArgumentException("unterminated quote: " + line);
        fields.add(field.toString());                     // the last field has no comma after it
        return fields;
    }

    static List<String> parseRow(String line) {
        List<String> f = parseLine(line);
        if (f.size() != 3) throw new IllegalArgumentException("expected 3 fields: " + line);
        return f;
    }

    static Map<String, BigDecimal> totals(String csv) {
        return csv.lines().skip(1)                        // skip the header; handles \n and \r\n
                .filter(line -> !line.isBlank())
                .map(Main::parseRow)
                .collect(Collectors.groupingBy(f -> f.get(1).trim(), TreeMap::new,
                        Collectors.reducing(BigDecimal.ZERO, f -> new BigDecimal(f.get(2).trim()),
                                BigDecimal::add)));
    }

    public static void main(String[] args) {
        String csv = String.join("\r\n", "name,category,amount",
                "\"Smith, Anna\",food,12.50", "Bob,food,7.25",
                "\"The \"\"Big\"\" Shop\",tools,100", "", "Eve,food,0.25");
        assert totals(csv).toString().equals("{food=20.00, tools=100}") : totals(csv);
        assert parseLine("a,,\"b,c\",").equals(List.of("a", "", "b,c", ""));
        assert parseLine("\"The \"\"Big\"\" Shop\"").equals(List.of("The \"Big\" Shop"));
        assert parseLine("").equals(List.of(""));
        assert "a,b,,".split(",").length == 2 && "a,b,,".split(",", -1).length == 4;
        for (String bad : List.of("\"open,x,1", "only,two")) {
            try { parseRow(bad); assert false : bad; } catch (IllegalArgumentException expected) { }
        }
        System.out.println("ok");
    }
}
```

**Pitfalls and edge cases**
- `"a,b,,".split(",")` returns two elements, because trailing empty strings are removed. `split(",", -1)` keeps all four. A hand-written parser does not have this problem.
- Excel uses a semicolon as the list separator when the decimal mark is a comma, as in the Netherlands. Then `12,50` is one decimal number and not two fields. Make the delimiter a parameter and agree on the number format.
- Some exports (for example Excel's "CSV UTF-8") start with a byte order mark, `\uFEFF`, which sticks to the first header name. Strip it.
- RFC 4180 allows a line break inside a quoted field. A line-by-line parser cannot read that. You need a reader that continues the field on the next line while `quoted` is true.
- This parser is lenient: a stray quote in the middle of an unquoted field toggles the quote mode. Say so, or reject it.
- Parse money with `new BigDecimal(String)`, never through `double`.
- Put the line number in error messages. It saves the next person an hour.

**Follow-ups to expect**
- When would you use a library? Almost always in production, for example Apache Commons CSV or the CSV module of Jackson. They handle line breaks inside fields, escapes, headers and encodings. In an interview you show that you understand what they do.
- How do you process a 10 GB file? Stream it with `Files.lines` or a `BufferedReader` and aggregate while reading. The map of totals stays small.
- How do you report all bad lines instead of only the first? Collect each error with its line number in a list, and throw once at the end.

SEE: JV8.11
READ: [RFC 4180: Common Format and MIME Type for CSV Files](https://www.rfc-editor.org/rfc/rfc4180) · [String](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/String.html) · [Microsoft: Import or export text and CSV files](https://support.microsoft.com/en-us/office/import-or-export-text-txt-or-csv-files-5250ac4c-663c-47ce-937b-339e391393ba)

### 9. ★ Business days between two dates with java.time: count the Monday-to-Friday days in a date range, optionally skipping public holidays
KEYWORDS: java.time, LocalDate, DayOfWeek, datesUntil, ChronoUnit, business days, holidays
PROBLEM: pattern=date arithmetic; level=easy; target=12 min; practice=none
> **Stream `start.datesUntil(end)` and keep the days that are not Saturday, Sunday or a holiday.**
> The start day counts and the end day does not. That is O(days).
> For O(1), count 5 days per full week, walk the remaining 0 to 6 days, and subtract the holidays that fall on weekdays in the range.

**Problem.** Count the working days in the half-open range from `start` (included) to `end` (excluded). Working days are Monday to Friday, except the days in a given set of holidays. Reject a range where `end` is before `start`.

**Example.** From Monday 21 December 2026 up to Monday 28 December 2026 there are 5 weekdays. If Friday 25 and Saturday 26 December are holidays, the answer is 4, because Saturday was already a weekend day.

**Approach.** Ask first whether the end date is included. `datesUntil(end)` and `ChronoUnit.DAYS.between(start, end)` both exclude it, which fits the half-open convention of most date APIs.
- Simple version: `start.datesUntil(end)`, keep the weekdays that are not holidays, then `count()`. It reads like the requirement and is fast enough for many years of dates.
- Fast version: `days = DAYS.between(start, end)`. Every block of 7 days has exactly 5 weekdays, so start with `days / 7 * 5`. Then walk the last `days % 7` days one by one. Finally subtract the holidays that fall on a weekday inside the range.
- Test the fast version against the simple one over many ranges, as the program does. This is a cheap way to trust clever code.

**Complexity.** Simple version: O(days). Fast version: O(1) for the arithmetic plus O(h) to filter h holidays.

**Java solution**

```java run
import java.time.DayOfWeek;
import java.time.LocalDate;
import java.time.temporal.ChronoUnit;
import java.util.Set;

public class Main {
    static boolean isWeekday(LocalDate d) {
        DayOfWeek day = d.getDayOfWeek();
        return day != DayOfWeek.SATURDAY && day != DayOfWeek.SUNDAY;
    }

    /** Working days in [start, end): the start day counts, the end day does not. */
    static long businessDays(LocalDate start, LocalDate end, Set<LocalDate> holidays) {
        return start.datesUntil(end)                      // throws if end is before start
                .filter(d -> isWeekday(d) && !holidays.contains(d))
                .count();
    }

    /** Same answer without a loop over every day: 5 per full week, then at most 6 days. */
    static long businessDaysFast(LocalDate start, LocalDate end, Set<LocalDate> holidays) {
        long days = ChronoUnit.DAYS.between(start, end);
        if (days < 0) throw new IllegalArgumentException("end is before start");
        long count = days / 7 * 5;
        for (LocalDate d = start.plusDays(days / 7 * 7); d.isBefore(end); d = d.plusDays(1)) {
            if (isWeekday(d)) count++;
        }
        long free = holidays.stream()                     // a weekend holiday must not count twice
                .filter(h -> isWeekday(h) && !h.isBefore(start) && h.isBefore(end))
                .count();
        return count - free;
    }

    public static void main(String[] args) {
        LocalDate monday = LocalDate.of(2026, 12, 21);
        Set<LocalDate> holidays = Set.of(LocalDate.of(2026, 12, 25), LocalDate.of(2026, 12, 26));
        assert businessDays(monday, monday.plusDays(7), Set.of()) == 5;
        assert businessDays(monday, monday.plusDays(7), holidays) == 4;   // Fri 25 is free
        assert businessDays(monday, monday, Set.of()) == 0;
        LocalDate saturday = LocalDate.of(2026, 12, 26);
        assert businessDays(saturday, saturday.plusDays(2), Set.of()) == 0;   // Sat and Sun
        assert businessDays(LocalDate.of(2026, 1, 1), LocalDate.of(2027, 1, 1), Set.of()) == 261;
        LocalDate first = LocalDate.of(2026, 12, 1);      // compare both versions on many ranges
        for (int i = 0; i < 70; i++) {
            for (int j = i; j < 70; j++) {
                LocalDate a = first.plusDays(i), b = first.plusDays(j);
                long simple = businessDays(a, b, holidays);
                assert simple == businessDaysFast(a, b, holidays) : a + " " + b;
            }
        }
        try {
            businessDays(monday.plusDays(1), monday, Set.of());
            assert false : "end before start must be rejected";
        } catch (IllegalArgumentException expected) {
            // ok
        }
        System.out.println("ok");
    }
}
```

**Pitfalls and edge cases**
- `Period.between(a, b).getDays()` returns only the days part of "x months and y days", not the total. Use `ChronoUnit.DAYS.between`.
- A holiday on a weekend must not be subtracted, or you count it twice. The program only counts holidays that fall on weekdays.
- `datesUntil` throws `IllegalArgumentException` when the end is before the start. Decide what your method does and say it.
- `LocalDate` has no time zone, but "today" does. Pass in a `Clock` or the date itself instead of calling `LocalDate.now()` inside the method, so that you can test it.
- Public holidays depend on the country and the year, and some move with Easter. Take them as input from a calendar or a file. Do not hard-code them.
- Not every country has a Saturday and Sunday weekend. If the requirement says so, make the weekend a parameter, for example a `Set<DayOfWeek>`.

**Follow-ups to expect**
- How do you add N business days to a date? Step forward one day at a time and count only business days. That is O(N), and you can use the weekly arithmetic when N is large.
- How do you find the next business day after a given date? Add one day until the day is a weekday and not a holiday. A custom `TemporalAdjuster` can package this logic.
- What about time zones? Convert the instant to the zone of the business first, with `atZone(zone).toLocalDate()`, and then count.

SEE: JV8.10
READ: [LocalDate](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/LocalDate.html) · [Period and Duration (Java Tutorials)](https://docs.oracle.com/javase/tutorial/datetime/iso/period.html)

### 10. ★ Convert a meeting time across time zones including a DST edge: show a meeting scheduled in Amsterdam in other time zones and handle the nights when the clocks change
KEYWORDS: ZonedDateTime, ZoneId, daylight saving, DST gap, DST overlap, Instant, time zone
PROBLEM: pattern=date and time arithmetic; level=medium; target=15 min; practice=none
> **Build a `ZonedDateTime` from the local date-time and a region ID such as `Europe/Amsterdam`, then call `withZoneSameInstant(target)`.**
> Never use fixed offsets or abbreviations. The gap between two cities changes when only one of them switches clocks.
> A time that falls in a gap moves forward, and a time in an overlap gets the earlier offset by default.

**Problem.** A meeting is planned at 09:30 local time in Amsterdam, every Monday. Show the time in New York for three consecutive Mondays around the clock change of March 2026. Also show what the API does with a local time that does not exist (spring) and with a local time that happens twice (autumn).

**Example.** The United States changed its clocks on 8 March 2026 and the EU on 29 March 2026. So the meetings on 16 and 23 March are at 04:30 in New York (5 hours apart), and the meeting on 30 March is at 03:30 (6 hours apart). On 29 March the Amsterdam clocks jump from 02:00 to 03:00, so 02:30 does not exist. On 25 October they go back from 03:00 to 02:00, so 02:30 happens twice.

**Approach.** Keep three types apart. An `Instant` is one moment on the time line. A `LocalDateTime` is a wall-clock reading with no meaning until you add a zone. A `ZonedDateTime` is a local date-time plus a zone with its rules.
- Convert with `ZonedDateTime.of(local, fromZone).withZoneSameInstant(toZone)`.
- The zone rules, from the tz database that the JDK carries, tell the offset on each date.
- Gap: `ZonedDateTime.of` moves the time later by the length of the gap, so 02:30 becomes 03:30.
- Overlap: `of` picks the earlier offset (summer time). `withLaterOffsetAtOverlap()` picks the other one.
- `plusDays(1)` works on the local time line, so it keeps 09:30 even when that day has only 23 hours. `plusHours(24)` works on the instant time line.

For storage, keep past events as an `Instant`. For a future meeting keep the intended local date-time and the zone ID, because governments change zone rules, and compute the instant late.

**Complexity.** Constant work per conversion. The difficulty is correctness, not speed.

**Java solution**

```java run
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.ZoneId;
import java.time.ZonedDateTime;
import java.util.List;
import java.util.stream.Stream;

public class Main {
    static final ZoneId AMSTERDAM = ZoneId.of("Europe/Amsterdam");
    static final ZoneId NEW_YORK = ZoneId.of("America/New_York");

    static ZonedDateTime convert(LocalDateTime local, ZoneId from, ZoneId to) {
        return ZonedDateTime.of(local, from).withZoneSameInstant(to);
    }

    public static void main(String[] args) {
        // Weekly 09:30 meeting in Amsterdam. The US changed its clocks on 8 March 2026,
        // the EU on 29 March, so New York is 5 hours behind and then 6 hours behind.
        List<String> inNewYork = Stream.iterate(LocalDate.of(2026, 3, 16), d -> d.plusWeeks(1))
                .limit(3)
                .map(d -> convert(d.atTime(9, 30), AMSTERDAM, NEW_YORK).toLocalTime().toString())
                .toList();
        assert inNewYork.equals(List.of("04:30", "04:30", "03:30")) : inNewYork;

        // Gap: at 02:00 on 29 March 2026 the clocks jump to 03:00, so 02:30 does not exist.
        var gap = ZonedDateTime.of(LocalDateTime.of(2026, 3, 29, 2, 30), AMSTERDAM);
        assert gap.toString().equals("2026-03-29T03:30+02:00[Europe/Amsterdam]");

        // Overlap: at 03:00 on 25 October 2026 the clocks go back, so 02:30 happens twice.
        var overlap = ZonedDateTime.of(LocalDateTime.of(2026, 10, 25, 2, 30), AMSTERDAM);
        assert overlap.getOffset().getTotalSeconds() == 7200;                   // earlier: summer
        assert overlap.withLaterOffsetAtOverlap().getOffset().getTotalSeconds() == 3600;

        // plusDays keeps the wall-clock time, plusHours keeps the elapsed time.
        var saturday = ZonedDateTime.of(LocalDateTime.of(2026, 3, 28, 9, 30), AMSTERDAM);
        assert saturday.plusDays(1).toLocalTime().toString().equals("09:30");   // 23 hours later
        assert saturday.plusHours(24).toLocalTime().toString().equals("10:30"); // 24 hours later
        System.out.println("ok");
    }
}
```

**Pitfalls and edge cases**
- Use region IDs such as `Europe/Amsterdam`. A fixed offset like `+01:00` has no daylight saving rules, and an abbreviation such as CST means different zones in different countries.
- The offset between two cities is not constant. Never hard-code "New York is 6 hours behind".
- A recurring meeting means "09:30 on Mondays in this zone", not "every 168 hours".
- Zone rules are data, and governments change them. The JDK carries its own copy of the tz database, so keep the JDK patched.
- Format dates for people with `DateTimeFormatter` and the user's locale, and show the zone or the offset in the text.
- Inject a `Clock` for "now". Then a test can pin the date to a DST night.

**Follow-ups to expect**
- How do you store a future meeting? Store the local date-time and the zone ID, which is what the user meant, and compute the instant when you need it. If the rules change, the instant moves with them.
- What do you do with a user input of 02:30 on the gap night? Accept the adjustment from the API but show it to the user, or reject it with a clear message. A scheduler should ask.
- How do you model "last Sunday of the month" meetings? Use `TemporalAdjusters.lastInMonth(DayOfWeek.SUNDAY)`.

SEE: JV8.9
READ: [ZonedDateTime](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/ZonedDateTime.html) · [Time Zone and Offset Classes (Java Tutorials)](https://docs.oracle.com/javase/tutorial/datetime/iso/timezones.html) · [Theory and pragmatics of the tz code and data (IANA)](https://data.iana.org/time-zones/theory.html)

### 11. ★★ Split a bill without losing cents (BigDecimal): divide an amount among n people so that the shares add up exactly to the total
KEYWORDS: BigDecimal, money, rounding, RoundingMode, scale, remainder, cents
PROBLEM: pattern=money arithmetic; level=easy; target=15 min; practice=none
> **Round every share down to the cent, then give the leftover cents one by one to the first shares.** The shares then add up to the total exactly, and no two differ by more than one cent.
> Use `BigDecimal` built from a `String`, never from a `double`.

**Problem.** Split 100.00 euros among 3 people. A plain division gives 33.33 each, and 0.01 disappears. Return a list of n amounts with two decimals that sum to the total and differ by at most one cent.

**Example.** `100.00` among 3 gives `[33.34, 33.33, 33.33]`. `0.01` among 3 gives `[0.01, 0.00, 0.00]`.

**Approach.** Divide with scale 2 and `RoundingMode.DOWN` to get the base share. The remainder is `total - base * n`, which is a whole number of cents. Add one cent to that many shares. Check the input with `setScale(2, UNNECESSARY)`, which throws if the amount has fractions of a cent.

**Cost.** O(n) time and space.

```java run
import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.ArrayList;
import java.util.List;

public class Main {
    static List<BigDecimal> split(BigDecimal total, int people) {
        BigDecimal exact = total.setScale(2, RoundingMode.UNNECESSARY);      // no fractions of a cent allowed
        BigDecimal count = BigDecimal.valueOf(people);
        BigDecimal base = exact.divide(count, 2, RoundingMode.DOWN);
        int extraCents = exact.subtract(base.multiply(count)).movePointRight(2).intValueExact();
        BigDecimal cent = new BigDecimal("0.01");
        List<BigDecimal> shares = new ArrayList<>();
        for (int i = 0; i < people; i++) {
            shares.add(i < extraCents ? base.add(cent) : base);
        }
        return shares;
    }

    public static void main(String[] args) {
        List<BigDecimal> shares = split(new BigDecimal("100.00"), 3);
        assert shares.toString().equals("[33.34, 33.33, 33.33]") : shares;
        assert shares.stream().reduce(BigDecimal.ZERO, BigDecimal::add).equals(new BigDecimal("100.00"));
        assert split(new BigDecimal("0.01"), 3).toString().equals("[0.01, 0.00, 0.00]");
        assert new BigDecimal("1.10").compareTo(new BigDecimal("1.1")) == 0;
        assert !new BigDecimal("1.10").equals(new BigDecimal("1.1"));        // equals compares the scale too
        assert !new BigDecimal(0.1).equals(new BigDecimal("0.1"));            // never build money from a double
        System.out.println("ok");
    }
}
```

**Pitfalls.** `equals` on `BigDecimal` compares value and scale, so use `compareTo` for numeric equality, and never use a `BigDecimal` as a `HashMap` key without normalising the scale. `divide` without a scale and rounding mode throws for non-terminating results such as 1 / 3. Different currencies have a different number of decimals (JPY has none): take the scale from the currency.

**Follow-up.** Weighted shares (60/40): compute each share with `DOWN`, then hand out the remaining cents by the largest fractional remainder. Storing money as `long` cents is a common alternative.
READ: [BigDecimal Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/math/BigDecimal.html)

### 12. ★★ Generic max with bounded types: write one method that returns the largest element of any collection of comparable items
KEYWORDS: generics, bounded type, wildcard, Comparable, PECS, super, Comparator
PROBLEM: pattern=generics; level=medium; target=15 min; practice=none
> **Use `<T extends Comparable<? super T>> T max(Collection<? extends T> items)`.** `? extends T` lets the method read from a collection of subtypes. `? super T` accepts a type that inherits its `compareTo` from a parent class.
> A simpler `T extends Comparable<T>` rejects a `Dog` that only implements `Comparable<Animal>`.

**Problem.** Write `max` so that it works for `Integer`, `String` and a class `Dog extends Animal` where only `Animal` implements `Comparable<Animal>`. Add an overload that takes a `Comparator`. An empty collection must throw `NoSuchElementException`.

**Example.** `max(List.of(3, 9, 4))` is 9; `max(List.of("pear", "zebra"))` is `"zebra"`; `max(dogs)` compiles and returns the heaviest dog.

**Approach.** Take the first element as the best, then compare the rest with `compareTo` (or the comparator). The bound is the point of the kata: `Comparable<? super T>` is "producer extends, consumer super" (PECS) applied to the comparison, because `compareTo` consumes a `T`.

**Cost.** O(n) time, O(1) space.

```java run
import java.util.Collection;
import java.util.Comparator;
import java.util.Iterator;
import java.util.List;
import java.util.NoSuchElementException;

public class Main {
    static <T extends Comparable<? super T>> T max(Collection<? extends T> items) {
        Iterator<? extends T> it = items.iterator();
        T best = it.next();                                          // NoSuchElementException when empty
        while (it.hasNext()) {
            T x = it.next();
            if (x.compareTo(best) > 0) {
                best = x;
            }
        }
        return best;
    }

    static <T> T max(Collection<? extends T> items, Comparator<? super T> cmp) {
        Iterator<? extends T> it = items.iterator();
        T best = it.next();
        while (it.hasNext()) {
            T x = it.next();
            if (cmp.compare(x, best) > 0) {
                best = x;
            }
        }
        return best;
    }

    static class Animal implements Comparable<Animal> {
        final int weight;

        Animal(int weight) {
            this.weight = weight;
        }

        public int compareTo(Animal o) {
            return Integer.compare(weight, o.weight);
        }
    }

    static class Dog extends Animal {
        Dog(int weight) {
            super(weight);
        }
    }

    public static void main(String[] args) {
        assert max(List.of(3, 9, 4)) == 9;
        assert max(List.of("pear", "apple", "zebra")).equals("zebra");
        Dog heaviest = max(List.of(new Dog(10), new Dog(30), new Dog(20)));   // needs "? super T"
        assert heaviest.weight == 30;
        assert max(List.of("aaa", "b", "cc"), Comparator.comparingInt(String::length)).equals("aaa");
        try {
            max(List.<Integer>of());
            throw new AssertionError("expected an exception");
        } catch (NoSuchElementException expected) {
            // an empty collection has no maximum
        }
        System.out.println("ok");
    }
}
```

**Pitfalls.** With `T extends Comparable<T>`, the `Dog` call does not compile. Returning `Optional<T>` is friendlier than throwing for an empty input. Do not subtract to compare (`a - b` overflows): use `Integer.compare`. `Collections.max` already does this, so know it exists.

**Follow-up.** Why `? extends T` on the parameter? So that a `List<Dog>` can be passed where `T` is `Animal`. Write a `min` and a `maxBy(Function<T, K>)` version.
READ: [Lesson: Generics (Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/generics/index.html)

### 13. ★ A custom Iterable and Iterator used in a for-each: make a `Range` class you can loop over, with a step
KEYWORDS: Iterable, Iterator, for-each, hasNext, next, NoSuchElementException, spliterator
PROBLEM: pattern=iterator protocol; level=easy; target=15 min; practice=none
> **Implement `Iterable<Integer>` with an `iterator()` method that returns a new cursor each time.** The cursor needs `hasNext()` and `next()`. `next()` must throw `NoSuchElementException` when there is nothing left.
> A for-each loop is just a call to `iterator()` plus `hasNext()` and `next()`.

**Problem.** Write `Range(from, to, step)` for the half-open interval `[from, to)`. `for (int i : new Range(0, 10, 3))` visits 0, 3, 6, 9. Two loops over the same `Range` must not disturb each other.

**Example.** `new Range(0, 10, 3)` sums to 18. A second iterator created from the same range starts from `from` again.

**Approach.** Keep the state in the iterator, not in the `Range`. The `Range` is an immutable description and the iterator is the cursor. Validate `step > 0` in the constructor. `Iterable` gives you `forEach` and `spliterator()` for free, so a stream view costs one line with `StreamSupport`.

**Cost.** O(1) memory, O(1) per element.

```java run
import java.util.Iterator;
import java.util.NoSuchElementException;
import java.util.stream.StreamSupport;

public class Main {
    static final class Range implements Iterable<Integer> {
        private final int from;
        private final int to;
        private final int step;

        Range(int from, int to, int step) {
            if (step <= 0) {
                throw new IllegalArgumentException("step must be positive");
            }
            this.from = from;
            this.to = to;
            this.step = step;
        }

        @Override
        public Iterator<Integer> iterator() {
            return new Iterator<>() {
                private int next = from;                        // the cursor lives in the iterator

                @Override
                public boolean hasNext() {
                    return next < to;
                }

                @Override
                public Integer next() {
                    if (!hasNext()) {
                        throw new NoSuchElementException();
                    }
                    int value = next;
                    next += step;
                    return value;
                }
            };
        }
    }

    public static void main(String[] args) {
        int sum = 0;
        for (int i : new Range(0, 10, 3)) {
            sum += i;                                           // 0 + 3 + 6 + 9
        }
        assert sum == 18;

        Iterator<Integer> one = new Range(0, 1, 1).iterator();
        assert one.next() == 0 && !one.hasNext();
        try {
            one.next();
            throw new AssertionError("expected an exception");
        } catch (NoSuchElementException expected) {
            // the iterator is exhausted
        }

        Range r = new Range(0, 3, 1);
        Iterator<Integer> a = r.iterator();
        Iterator<Integer> b = r.iterator();
        a.next();
        a.next();
        assert b.next() == 0;                                   // independent cursors
        assert StreamSupport.stream(r.spliterator(), false).mapToInt(Integer::intValue).sum() == 3;
        System.out.println("ok");
    }
}
```

**Pitfalls.** `next += step` can overflow near `Integer.MAX_VALUE` and loop forever: use `long` for the cursor if the bounds can be that large. `remove()` is a default method that throws `UnsupportedOperationException`, which is right for a read-only range. A fail-fast iterator over a mutable collection also checks a modification counter.

**Follow-up.** Make an infinite Fibonacci `Iterator` and take the first 10 values with `Stream.generate` or a `limit`. Why is `Iterable` better than returning an `Iterator` directly? Only an `Iterable` works in a for-each loop and can be traversed again.
READ: [Iterator Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Iterator.html)

### 14. ★★ Builder with validation producing an immutable object: build an `Order` that cannot be changed and cannot exist in an invalid state
KEYWORDS: builder pattern, immutability, validation, defensive copy, List.copyOf, fluent API
PROBLEM: pattern=builder and immutability; level=medium; target=20 min; practice=none
> **Collect the values in a mutable builder, validate everything in `build()`, and copy them into an object with only `final` fields.** Copy the collections with `List.copyOf`, so the builder can be reused without changing orders that were built earlier.
> The constructor is private, so the only way to get an `Order` is through a valid build.

**Problem.** An order has an id, a customer, one or more items and a priority from 1 to 5 (default 3). Missing or invalid values must fail at `build()` with a clear message. Changing the builder afterwards, or the list the order returns, must not change the order.

**Example.** `Order.builder().id("o-1").customer("acme").item("pen").build()` works. A builder without an id throws `IllegalStateException("id is required")`.

**Approach.** Builder methods return `this`. `build()` checks all rules and reports the first problem (or all of them). The `Order` copies the list with `List.copyOf`, which is unmodifiable and rejects nulls. A `record` can replace the class when you want the same with less code, with the validation in a compact constructor.

**Cost.** O(n) to copy the items.

```java run
import java.util.ArrayList;
import java.util.List;
import java.util.Objects;

public class Main {
    static final class Order {
        private final String id;
        private final String customer;
        private final List<String> items;
        private final int priority;

        private Order(Builder b) {
            this.id = b.id;
            this.customer = b.customer;
            this.items = List.copyOf(b.items);                       // defensive copy, unmodifiable
            this.priority = b.priority;
        }

        List<String> items() {
            return items;
        }

        int priority() {
            return priority;
        }

        static Builder builder() {
            return new Builder();
        }

        static final class Builder {
            private String id;
            private String customer;
            private final List<String> items = new ArrayList<>();
            private int priority = 3;

            Builder id(String v) {
                this.id = v;
                return this;
            }

            Builder customer(String v) {
                this.customer = v;
                return this;
            }

            Builder item(String v) {
                items.add(Objects.requireNonNull(v, "item"));
                return this;
            }

            Builder priority(int v) {
                this.priority = v;
                return this;
            }

            Order build() {
                if (id == null || id.isBlank()) {
                    throw new IllegalStateException("id is required");
                }
                if (customer == null || customer.isBlank()) {
                    throw new IllegalStateException("customer is required");
                }
                if (items.isEmpty()) {
                    throw new IllegalStateException("at least one item is required");
                }
                if (priority < 1 || priority > 5) {
                    throw new IllegalStateException("priority must be between 1 and 5");
                }
                return new Order(this);
            }
        }
    }

    public static void main(String[] args) {
        Order.Builder b = Order.builder().id("o-1").customer("acme").item("pen");
        Order o = b.build();
        b.item("pencil");                                            // the builder is reused ...
        assert o.items().equals(List.of("pen")) && o.priority() == 3; // ... the order does not change
        try {
            o.items().add("x");
            throw new AssertionError("the list must be unmodifiable");
        } catch (UnsupportedOperationException expected) {
            // good
        }
        try {
            Order.builder().customer("acme").item("pen").build();
            throw new AssertionError("id is required");
        } catch (IllegalStateException e) {
            assert e.getMessage().contains("id");
        }
        try {
            Order.builder().id("o").customer("c").item("i").priority(9).build();
            throw new AssertionError("priority must be checked");
        } catch (IllegalStateException e) {
            assert e.getMessage().contains("priority");
        }
        System.out.println("ok");
    }
}
```

**Pitfalls.** Validate in `build()`, not in the setters, because rules often involve several fields. Do not store the builder's list directly. Make the class `final`. Use `IllegalStateException` for "the builder is not complete", and `IllegalArgumentException` for a bad single argument. A builder is not thread-safe.

**Follow-up.** When is a builder overkill? For three or four required fields, a record with a static factory is simpler. How would Lombok's `@Builder` differ? It generates the same shape, with no validation unless you add it.
READ: [Records (Java Language Updates)](https://docs.oracle.com/en/java/javase/25/language/records.html)

### 15. ★★★ Expression evaluator with a sealed interface, records and a switch expression: model arithmetic as a closed type and evaluate it without a default branch
KEYWORDS: sealed interface, record, pattern matching, switch expression, record patterns, algebraic data type, visitor
PROBLEM: pattern=sealed types and pattern matching; level=medium; target=20 min; practice=none
> **Model the expression as a sealed interface with one record per kind of node, and evaluate it with a `switch` over the interface.** Because the interface is sealed, the compiler knows every case, so the switch needs no `default` and a new node type becomes a compile error until you handle it.
> Record patterns take the node apart in the `case` label.

**Problem.** Support numbers, addition, multiplication, negation and division. Write `eval(Expr)` returning a `double` and `show(Expr)` returning a string such as `(2 + (3 * -4))`. Division by zero must throw `ArithmeticException`.

**Example.** `Add(Num(2), Mul(Num(3), Neg(Num(4))))` evaluates to -10 and prints as `(2 + (3 * -4))`.

**Approach.** A `sealed interface Expr permits ...` and records for the nodes give an algebraic data type. In `eval`, a `switch` expression with record patterns (`case Add(Expr l, Expr r) -> ...`) both checks the type and extracts the parts. Recursion walks the tree. This replaces the Visitor pattern: new operations are new functions, and the compiler checks completeness.

**Cost.** O(n) for n nodes; the stack depth is the height of the tree.

```java run
public class Main {
    sealed interface Expr permits Num, Add, Mul, Neg, Div { }

    record Num(double value) implements Expr { }

    record Add(Expr left, Expr right) implements Expr { }

    record Mul(Expr left, Expr right) implements Expr { }

    record Neg(Expr operand) implements Expr { }

    record Div(Expr left, Expr right) implements Expr { }

    static double eval(Expr e) {
        return switch (e) {                                          // exhaustive: no default needed
            case Num n -> n.value();
            case Add(Expr l, Expr r) -> eval(l) + eval(r);
            case Mul(Expr l, Expr r) -> eval(l) * eval(r);
            case Neg(Expr o) -> -eval(o);
            case Div(Expr l, Expr r) -> {
                double divisor = eval(r);
                if (divisor == 0.0) {
                    throw new ArithmeticException("division by zero");
                }
                yield eval(l) / divisor;
            }
        };
    }

    static String show(Expr e) {
        return switch (e) {
            case Num n -> n.value() == Math.rint(n.value()) ? String.valueOf((long) n.value()) : String.valueOf(n.value());
            case Add a -> "(" + show(a.left()) + " + " + show(a.right()) + ")";
            case Mul m -> "(" + show(m.left()) + " * " + show(m.right()) + ")";
            case Neg n -> "-" + show(n.operand());
            case Div d -> "(" + show(d.left()) + " / " + show(d.right()) + ")";
        };
    }

    public static void main(String[] args) {
        Expr e = new Add(new Num(2), new Mul(new Num(3), new Neg(new Num(4))));
        assert eval(e) == -10.0;
        assert show(e).equals("(2 + (3 * -4))");
        try {
            eval(new Div(new Num(1), new Num(0)));
            throw new AssertionError("expected an exception");
        } catch (ArithmeticException expected) {
            // division by zero is reported, not hidden as Infinity
        }
        System.out.println("ok");
    }
}
```

**Pitfalls.** Adding a `default` branch to a switch over a sealed type switches off the completeness check, so leave it out. Records are shallowly immutable. A very deep tree can overflow the stack, so mention an explicit stack if the input is untrusted. The order of `case` labels matters when one pattern is more general than another.

**Follow-up.** Add a `Var(String name)` node and an `Environment` parameter. Add a `simplify` function that folds constants (`Add(Num, Num)`). Compare with the Visitor pattern: the visitor needs an `accept` method in every node, and a switch does not.
READ: [Sealed Classes (Java Language Updates)](https://docs.oracle.com/en/java/javase/25/language/sealed-classes-and-interfaces.html) · [Pattern Matching (Java Language Updates)](https://docs.oracle.com/en/java/javase/25/language/pattern-matching.html)

### 16. ★★ Thread-safe counter three ways: make a counter correct under eight threads with `synchronized`, `AtomicLong` and `LongAdder`
KEYWORDS: thread safety, synchronized, AtomicLong, LongAdder, lost update, contention, race condition
PROBLEM: pattern=concurrency basics; level=easy; target=15 min; practice=none
> **`count++` is read, add, write, so two threads can lose an update.** Fix it with a lock (`synchronized`), with a CAS loop (`AtomicLong`), or with striped cells (`LongAdder`, best for many threads that rarely read).
> `volatile` alone does not fix it.

**Problem.** Write a `Counter` interface and three implementations. Eight threads increment 50,000 times each. The result must be exactly 400,000 for all three.

**Example.** An unsynchronised `long` usually ends below 400,000, but not always, so a test cannot prove it is broken. The test therefore checks only the correct versions.

**Approach.** `synchronized` on both `increment` and `get` gives atomicity and visibility. `AtomicLong.incrementAndGet` is lock-free. `LongAdder.increment` spreads contention over cells and `sum()` adds them up. A start gate (`CountDownLatch`) makes the threads begin together, which makes a race likely if there is one.

**Cost.** All three are O(1) per increment; the difference is how they behave under contention.

```java run
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.atomic.AtomicLong;
import java.util.concurrent.atomic.LongAdder;

public class Main {
    interface Counter {
        void increment();

        long get();
    }

    static final class Synchronized implements Counter {
        private long n;

        public synchronized void increment() {
            n++;
        }

        public synchronized long get() {
            return n;
        }
    }

    static final class Atomic implements Counter {
        private final AtomicLong n = new AtomicLong();

        public void increment() {
            n.incrementAndGet();
        }

        public long get() {
            return n.get();
        }
    }

    static final class Adder implements Counter {
        private final LongAdder n = new LongAdder();

        public void increment() {
            n.increment();
        }

        public long get() {
            return n.sum();
        }
    }

    static long hammer(Counter c, int threads, int each) throws Exception {
        ExecutorService ex = Executors.newFixedThreadPool(threads);
        CountDownLatch go = new CountDownLatch(1);
        try {
            Future<?>[] fs = new Future<?>[threads];
            for (int t = 0; t < threads; t++) {
                fs[t] = ex.submit(() -> {
                    go.await();
                    for (int i = 0; i < each; i++) {
                        c.increment();
                    }
                    return null;
                });
            }
            go.countDown();
            for (Future<?> f : fs) {
                f.get(30, TimeUnit.SECONDS);
            }
        } finally {
            ex.shutdownNow();
        }
        return c.get();
    }

    public static void main(String[] args) throws Exception {
        assert hammer(new Synchronized(), 8, 50_000) == 400_000L;
        assert hammer(new Atomic(), 8, 50_000) == 400_000L;
        assert hammer(new Adder(), 8, 50_000) == 400_000L;
        System.out.println("ok");
    }
}
```

**Pitfalls.** A `get()` that is not synchronised in the first class would be a visibility bug. `LongAdder.sum()` is not an atomic snapshot. Making the field `volatile` does not make `n++` atomic.

**Follow-up.** Which one is fastest under heavy contention, and why? Measure with JMH, not with a loop and `System.nanoTime`.
SEE: JV8.17
READ: [java.util.concurrent.atomic package](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/atomic/package-summary.html)

### 17. ★★ Two-stage pipeline with `BlockingQueue` and a stop signal: parse strings in one thread and square the numbers in another
KEYWORDS: BlockingQueue, producer consumer, pipeline, poison pill, back-pressure, ArrayBlockingQueue
PROBLEM: pattern=producer consumer; level=medium; target=20 min; practice=none
> **Connect the stages with bounded queues and send a stop marker through the pipeline.** Each stage takes from its input queue, does its work, and puts to its output queue. When a stage sees the stop marker, it passes it on and ends.
> The bounded queues give back-pressure for free: a slow stage slows the stages before it.

**Problem.** Strings such as `" 2"` go into stage 1, which trims and parses them. Stage 2 squares the numbers and collects them. The order of the results must match the input order, and both stages must end by themselves.

**Example.** Input `"1"`, `" 2"`, `"3 "`, `"4"` gives `[1, 4, 9, 16]`.

**Approach.** One thread per stage keeps the order. A special value ends the stream: a stop string for stage 1, and a sentinel number for stage 2. Each stage forwards the signal downstream. Use `put` and `take`, which block, and wait for the stages with `Future.get(timeout)`.

**Cost.** O(n) total; memory is bounded by the queue capacities.

```java run
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.concurrent.ArrayBlockingQueue;
import java.util.concurrent.BlockingQueue;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;
import java.util.concurrent.TimeUnit;

public class Main {
    static final String STOP = "<stop>";

    public static void main(String[] args) throws Exception {
        BlockingQueue<String> raw = new ArrayBlockingQueue<>(8);
        BlockingQueue<Integer> parsed = new ArrayBlockingQueue<>(8);
        List<Integer> squares = Collections.synchronizedList(new ArrayList<>());
        ExecutorService ex = Executors.newFixedThreadPool(2);
        try {
            Future<?> parser = ex.submit(() -> {
                for (String s; !(s = raw.take()).equals(STOP); ) {
                    parsed.put(Integer.parseInt(s.trim()));
                }
                parsed.put(Integer.MIN_VALUE);                       // pass the stop signal to the next stage
                return null;
            });
            Future<?> squarer = ex.submit(() -> {
                for (int v; (v = parsed.take()) != Integer.MIN_VALUE; ) {
                    squares.add(v * v);
                }
                return null;
            });
            for (String s : List.of("1", " 2", "3 ", "4")) {
                raw.put(s);
            }
            raw.put(STOP);
            parser.get(10, TimeUnit.SECONDS);
            squarer.get(10, TimeUnit.SECONDS);
        } finally {
            ex.shutdownNow();
        }
        assert squares.equals(List.of(1, 4, 9, 16));                 // one thread per stage keeps the order
        System.out.println("ok");
    }
}
```

**Pitfalls.** With several consumers in a stage, send one stop marker per consumer, and the order is no longer guaranteed. A sentinel that can also be real data (here `Integer.MIN_VALUE`) is a bug waiting to happen: wrap items in a type with an explicit `Stop` variant. If a stage throws, the stages after it wait forever, so catch the exception and still forward the stop marker.

**Follow-up.** How would you scale the slow stage? Add consumers, accept unordered output or tag items with a sequence number and re-order at the end.
SEE: JV8.16
READ: [BlockingQueue Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/BlockingQueue.html)

### 18. ★★ Parallel sum with a ForkJoin `RecursiveTask` and with a parallel stream: add up two million numbers and compare the three ways
KEYWORDS: ForkJoinPool, RecursiveTask, parallel stream, divide and conquer, threshold, work stealing
PROBLEM: pattern=fork join; level=medium; target=20 min; practice=none
> **Split the range until a piece is small (a threshold), compute the pieces in parallel, and add the results.** Fork one half, compute the other in the current thread, then join. Use a `LongStream` with `.parallel()` when you do not need control over the splitting.
> Parallelism pays only when the work per element is large enough and the data splits cheaply.

**Problem.** Sum a `long[]` of the numbers 1 to 2,000,000 with a `RecursiveTask`, with a parallel stream and with a plain stream. All three must match the formula n(n+1)/2.

**Example.** For n = 2,000,000 the sum is 2,000,001,000,000.

**Approach.** `compute()` returns the sum directly when `to - from` is at most the threshold. Otherwise it splits in the middle, forks the left half, computes the right half itself and joins the left. Forking both halves and joining both wastes the current thread.

**Cost.** O(n) work, O(log n) depth with enough cores. For a plain addition the sequential loop is so cheap that parallelism rarely helps; the kata is about the mechanics.

```java run
import java.util.concurrent.ForkJoinPool;
import java.util.concurrent.RecursiveTask;
import java.util.stream.LongStream;

public class Main {
    static final class SumTask extends RecursiveTask<Long> {
        private final long[] data;
        private final int from;
        private final int to;                                        // exclusive

        SumTask(long[] data, int from, int to) {
            this.data = data;
            this.from = from;
            this.to = to;
        }

        @Override
        protected Long compute() {
            if (to - from <= 50_000) {                               // small enough: do it here
                long s = 0;
                for (int i = from; i < to; i++) {
                    s += data[i];
                }
                return s;
            }
            int mid = (from + to) >>> 1;
            SumTask left = new SumTask(data, from, mid);
            left.fork();                                             // the left half runs elsewhere
            return new SumTask(data, mid, to).compute() + left.join();
        }
    }

    public static void main(String[] args) {
        int n = 2_000_000;
        long[] data = LongStream.rangeClosed(1, n).toArray();
        long expected = (long) n * (n + 1) / 2;
        assert ForkJoinPool.commonPool().invoke(new SumTask(data, 0, n)) == expected;
        assert LongStream.of(data).parallel().sum() == expected;
        assert LongStream.of(data).sum() == expected;
        System.out.println("ok");
    }
}
```

**Pitfalls.** A threshold that is too small makes the task overhead larger than the work. Blocking inside a `ForkJoinTask` starves the pool. Parallel streams use the common pool, which the rest of the JVM shares. Use `long` for the sum: an `int` overflows for this input.

**Follow-up.** Why `(from + to) >>> 1` and not `(from + to) / 2`? The sum can overflow `int`, and the unsigned shift is safe. How would you measure the real speed-up? With JMH, and by checking how many cores the container has.
READ: [Fork/Join (Java Tutorials)](https://docs.oracle.com/javase/tutorial/essential/concurrency/forkjoin.html)

### 19. ★★★ CompletableFuture fan-out and fan-in with a timeout and a fallback: call three services in parallel and still answer when one hangs
KEYWORDS: CompletableFuture, fan-out, fan-in, allOf, completeOnTimeout, exceptionally, fallback, timeout
PROBLEM: pattern=asynchronous composition; level=medium; target=20 min; practice=none
> **Start all calls at once, give each its own timeout with a fallback value, and wait for all with `allOf`.** `completeOnTimeout(value, time, unit)` turns a hung call into a default answer, and `exceptionally` turns an error into one.
> The total time is the slowest timeout, not the sum of the calls.

**Problem.** Call services a, b and c in parallel. Service b never answers. The combined result must be `[a:ok, b:fallback, c:ok]` after about 50 ms. A service that throws must give a default value.

**Example.** Results in the order of the calls, with `b:fallback` in place of the hung service.

**Approach.** Each call is a `CompletableFuture`. Wrap it with `completeOnTimeout` (the fallback after the timeout). `CompletableFuture.allOf(...)` completes when every future is done, then `join()` each one to collect the values in order. Pass your own executor so the work does not run in the common pool.

**Cost.** Time is the maximum over the calls; memory is O(number of calls).

```java run
import java.util.List;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.TimeUnit;
import java.util.stream.Collectors;

public class Main {
    static CompletableFuture<String> fast(String name, ExecutorService ex) {
        return CompletableFuture.supplyAsync(() -> name + ":ok", ex);
    }

    public static void main(String[] args) throws Exception {
        ExecutorService ex = Executors.newFixedThreadPool(4);
        try {
            CompletableFuture<String> neverAnswers = new CompletableFuture<>();     // a hung dependency
            List<CompletableFuture<String>> calls = List.of(
                    fast("a", ex).completeOnTimeout("a:fallback", 2, TimeUnit.SECONDS),
                    neverAnswers.completeOnTimeout("b:fallback", 50, TimeUnit.MILLISECONDS),
                    fast("c", ex).completeOnTimeout("c:fallback", 2, TimeUnit.SECONDS));
            CompletableFuture.allOf(calls.toArray(new CompletableFuture<?>[0])).get(5, TimeUnit.SECONDS);
            List<String> results = calls.stream().map(CompletableFuture::join).collect(Collectors.toList());
            assert results.equals(List.of("a:ok", "b:fallback", "c:ok")) : results;

            CompletableFuture<String> failing = CompletableFuture.supplyAsync(() -> {
                throw new IllegalStateException("down");
            }, ex);
            assert failing.exceptionally(t -> "default").get(5, TimeUnit.SECONDS).equals("default");
        } finally {
            ex.shutdownNow();
        }
        System.out.println("ok");
    }
}
```

**Pitfalls.** A timeout does not cancel the work behind it: the hung call still holds a thread. Without `exceptionally`, one failed call makes `allOf` fail and you lose the other results. Never call `join()` inside a pool task that the same pool must run. Timeouts belong on the call itself (HTTP client timeouts), not only on the future.

**Follow-up.** How do you return as soon as the first answer arrives? `anyOf`, or `applyToEither`. How would you limit the number of calls in flight? A `Semaphore`, or a bounded executor.
READ: [CompletableFuture Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/CompletableFuture.html)

### 20. ★★★ Retry with exponential backoff and jitter as a reusable wrapper: retry a flaky call, wait longer each time, and test it without sleeping
KEYWORDS: retry, exponential backoff, jitter, resilience, dependency injection, testability, thundering herd
PROBLEM: pattern=resilience; level=medium; target=25 min; practice=none
> **Wait `random(0, min(cap, base * 2^attempt))` between attempts ("full jitter"), give up after a maximum number of attempts, and rethrow the last error.** Backoff avoids hammering a struggling service, and jitter stops many clients from retrying at the same moment.
> Inject the sleeper and the random source, so the test runs instantly and deterministically.

**Problem.** Write `retry(task, maxAttempts, base, cap, random, sleeper)`. It calls the task, returns its result if it works, and otherwise sleeps and tries again. After the last failure it throws the last exception.

**Example.** With base 100 ms and cap 250 ms, the delays before attempts 2, 3 and 4 are random values below 100, 200 and 250 ms.

**Approach.** Loop over the attempts. On an exception remember it; if attempts are left, compute the ceiling `min(cap, base << (attempt - 1))` and sleep a random time below it. The `Sleeper` interface is the seam: production passes `Thread::sleep`, the test passes a lambda that records the delay.

**Cost.** O(maxAttempts) calls; the waiting time is bounded by the sum of the ceilings.

```java run
import java.time.Duration;
import java.util.ArrayList;
import java.util.List;
import java.util.Random;
import java.util.concurrent.Callable;

public class Main {
    interface Sleeper {
        void sleep(Duration d) throws InterruptedException;
    }

    static <T> T retry(Callable<T> task, int maxAttempts, Duration base, Duration cap,
                       Random random, Sleeper sleeper) throws Exception {
        Exception last = null;
        for (int attempt = 1; attempt <= maxAttempts; attempt++) {
            try {
                return task.call();
            } catch (Exception e) {
                last = e;
                if (attempt == maxAttempts) {
                    break;
                }
                long ceiling = Math.min(cap.toMillis(), base.toMillis() << (attempt - 1));   // exponential, capped
                sleeper.sleep(Duration.ofMillis((long) (random.nextDouble() * ceiling)));    // full jitter
            }
        }
        throw last;
    }

    public static void main(String[] args) throws Exception {
        List<Duration> slept = new ArrayList<>();
        int[] calls = {0};
        Callable<String> flaky = () -> {
            if (++calls[0] < 4) {
                throw new IllegalStateException("try " + calls[0]);
            }
            return "done";
        };
        String result = retry(flaky, 5, Duration.ofMillis(100), Duration.ofMillis(250), new Random(42), slept::add);
        assert result.equals("done") && calls[0] == 4 && slept.size() == 3;
        assert slept.get(0).toMillis() < 100 && slept.get(1).toMillis() < 200 && slept.get(2).toMillis() < 250;

        calls[0] = 0;
        try {
            retry(() -> {
                calls[0]++;
                throw new java.io.IOException("always");
            }, 3, Duration.ofMillis(10), Duration.ofMillis(50), new Random(1), d -> { });
            throw new AssertionError("expected the last exception");
        } catch (java.io.IOException expected) {
            assert calls[0] == 3;
        }
        System.out.println("ok");
    }
}
```

**Pitfalls.** Retry only errors that can succeed later (timeouts, 503, connection reset), never validation errors (400), and only for idempotent operations, or add an idempotency key. Without a cap, `base << attempt` overflows. Retries multiply load: a limit of three attempts at three layers is 27 calls. A circuit breaker stops retrying when the dependency is clearly down. Respect `InterruptedException`.

**Follow-up.** What are the other jitter styles? "Equal jitter" (half fixed, half random) and "decorrelated jitter". How does a retry budget differ from a retry count? A budget limits retries as a share of all traffic.
READ: [Exponential Backoff and Jitter (AWS Architecture Blog)](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/)

### 21. ★★ Money transfer without deadlock: move money between two accounts from two threads in opposite directions using a global lock order
KEYWORDS: deadlock, lock ordering, ReentrantLock, transfer, invariant, atomicity
PROBLEM: pattern=lock ordering; level=medium; target=20 min; practice=none
> **Always lock the two accounts in the same order, for example the lower id first.** Then no cycle of waiting threads can form, whatever the direction of the transfer. Check the invariant afterwards: the total amount of money has not changed.
> A test that runs both directions many times and has a timeout on `get` would hang or fail if the order were wrong.

**Problem.** `transfer(from, to, amount)` must be atomic for both accounts. Thread 1 moves money from A to B 20,000 times while thread 2 moves from B to A 20,000 times. The program must not deadlock and the total must stay 20,000.

**Example.** Two accounts with 10,000 each; the total is 20,000 at the end.

**Approach.** Decide the order from a stable key (the id), not from the argument order. Lock the first account, then the second, then change both balances, and unlock in reverse order in `finally` blocks. Reading the balances after the futures complete is safe because `Future.get` gives a happens-before edge.

**Cost.** O(1) per transfer; the two locks are held for a very short time.

```java run
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.locks.ReentrantLock;

public class Main {
    static final class Account {
        final int id;
        long balance;
        final ReentrantLock lock = new ReentrantLock();

        Account(int id, long balance) {
            this.id = id;
            this.balance = balance;
        }
    }

    static void transfer(Account from, Account to, long amount) {
        Account first = from.id < to.id ? from : to;                // one global order: lower id first
        Account second = first == from ? to : from;
        first.lock.lock();
        try {
            second.lock.lock();
            try {
                if (from.balance >= amount) {
                    from.balance -= amount;
                    to.balance += amount;
                }
            } finally {
                second.lock.unlock();
            }
        } finally {
            first.lock.unlock();
        }
    }

    public static void main(String[] args) throws Exception {
        Account a = new Account(1, 10_000);
        Account b = new Account(2, 10_000);
        ExecutorService ex = Executors.newFixedThreadPool(2);
        try {
            Future<?> f1 = ex.submit(() -> {
                for (int i = 0; i < 20_000; i++) {
                    transfer(a, b, 1);
                }
            });
            Future<?> f2 = ex.submit(() -> {
                for (int i = 0; i < 20_000; i++) {
                    transfer(b, a, 1);
                }
            });
            f1.get(30, TimeUnit.SECONDS);                            // a deadlock would time out here
            f2.get(30, TimeUnit.SECONDS);
        } finally {
            ex.shutdownNow();
        }
        assert a.balance + b.balance == 20_000L;                     // money is conserved
        System.out.println("ok");
    }
}
```

**Pitfalls.** Locking in argument order (`from` then `to`) is the classic bug. If two accounts can have the same id, add a tie-breaker. A transfer to the same account would lock the same lock twice, which is fine for a reentrant lock. Do not call outside code while holding the locks.

**Follow-up.** How would you do it with `tryLock(timeout)` instead of an order? Try both, back off and retry. How does a database handle the same problem? It detects the cycle and aborts one transaction.
SEE: JV8.16
READ: [Deadlock (Java Tutorials)](https://docs.oracle.com/javase/tutorial/essential/concurrency/deadlock.html)

### 22. ★★ Ten thousand blocking tasks on virtual threads and on a fixed pool: run the same work both ways and check the results
KEYWORDS: virtual threads, newVirtualThreadPerTaskExecutor, fixed thread pool, blocking I/O, try-with-resources, Executor
PROBLEM: pattern=virtual threads; level=easy; target=15 min; practice=none
> **For blocking work, give every task its own virtual thread** with `Executors.newVirtualThreadPerTaskExecutor()`. A fixed pool of 200 platform threads handles at most 200 waiting tasks at a time. Virtual threads wait cheaply, so ten thousand of them is fine.
> Assert on the results, never on timing.

**Problem.** Submit 10,000 tasks that each sleep for 1 ms (a stand-in for a blocking call) and return `n % 7`. Add up the results with a pool of 200 threads and with virtual threads. Both sums must be equal to the expected value.

**Example.** The expected sum is computed with a plain loop, so the check does not depend on any executor.

**Approach.** Write one function `runAll(ExecutorService, int)` and call it with both executors. `ExecutorService` is `AutoCloseable` since Java 19, so `try-with-resources` waits for the tasks and shuts the executor down. Collect the futures first and read them afterwards, so that the tasks overlap.

**Cost.** O(n) tasks. The wall time is about n × 1 ms ÷ 200 for the pool and close to the longest single task for virtual threads (not asserted).

```java run
import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;
import java.util.concurrent.TimeUnit;

public class Main {
    static long runAll(ExecutorService ex, int tasks) throws Exception {
        List<Future<Integer>> futures = new ArrayList<>();
        for (int i = 0; i < tasks; i++) {
            int n = i;
            futures.add(ex.submit(() -> {
                Thread.sleep(1);                                    // blocking work
                return n % 7;
            }));
        }
        long sum = 0;
        for (Future<Integer> f : futures) {
            sum += f.get(60, TimeUnit.SECONDS);
        }
        return sum;
    }

    public static void main(String[] args) throws Exception {
        int tasks = 10_000;
        long expected = 0;
        for (int i = 0; i < tasks; i++) {
            expected += i % 7;
        }
        try (ExecutorService platform = Executors.newFixedThreadPool(200)) {
            assert runAll(platform, tasks) == expected;
        }
        try (ExecutorService virtual = Executors.newVirtualThreadPerTaskExecutor()) {
            assert runAll(virtual, tasks) == expected;
        }
        System.out.println("ok");
    }
}
```

**Pitfalls.** Virtual threads do not make CPU-bound work faster. Do not pool them. They can overload a downstream system, so limit the concurrency with a `Semaphore`. Code that holds a native frame while it blocks can still pin the carrier thread.

**Follow-up.** How do you limit the in-flight calls to 100 with virtual threads? Acquire a `Semaphore` before the call and release it in `finally`. How do you see virtual threads in a thread dump? With `jcmd <pid> Thread.dump_to_file`.
READ: [JEP 444: Virtual Threads](https://openjdk.org/jeps/444)

### 23. ★★★ A memoizer with `ConcurrentHashMap` that computes each value once: cache an expensive function safely under many threads
KEYWORDS: memoizer, cache, ConcurrentHashMap, putIfAbsent, FutureTask, computeIfAbsent, recursive update
PROBLEM: pattern=concurrent cache; level=medium; target=25 min; practice=none
> **Store a `FutureTask` in the map with `putIfAbsent`, and let only the thread that won the race run it, outside the map.** Every other thread waits on the same future. The function runs once per key, and no user code runs under the map's internal lock.
> Calling an expensive or recursive function inside `computeIfAbsent` holds up other writers and can fail with "Recursive update".

**Problem.** `Memoizer<K, V>` wraps a function. Sixteen concurrent calls for four different keys must run the function exactly four times, and every caller gets the right value.

**Example.** `squares.get(3)` called by four threads at once computes 9 once.

**Approach.** Create a `FutureTask` for the key, try `putIfAbsent`. If it returns `null`, you won the race: run the task. Either way call `get()` on the task that is in the map. This is the pattern from *Java Concurrency in Practice*. Remove the entry if the computation fails, or the failure is cached forever.

**Cost.** One map operation per call plus one computation per key.

```java run
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;
import java.util.concurrent.FutureTask;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.function.Function;

public class Main {
    static final class Memoizer<K, V> {
        private final ConcurrentHashMap<K, FutureTask<V>> cache = new ConcurrentHashMap<>();
        private final Function<K, V> compute;

        Memoizer(Function<K, V> compute) {
            this.compute = compute;
        }

        V get(K key) throws Exception {
            FutureTask<V> task = new FutureTask<>(() -> compute.apply(key));
            FutureTask<V> existing = cache.putIfAbsent(key, task);  // cheap: no user code under the bin lock
            if (existing == null) {
                existing = task;
                task.run();                                         // only the winner computes, outside the map
            }
            return existing.get();
        }
    }

    public static void main(String[] args) throws Exception {
        AtomicInteger calls = new AtomicInteger();
        Memoizer<Integer, Integer> squares = new Memoizer<>(k -> {
            calls.incrementAndGet();
            return k * k;
        });
        ExecutorService ex = Executors.newFixedThreadPool(8);
        try {
            CountDownLatch go = new CountDownLatch(1);
            Future<?>[] fs = new Future<?>[16];
            for (int i = 0; i < 16; i++) {
                int key = i % 4;
                fs[i] = ex.submit(() -> {
                    go.await();
                    return squares.get(key);
                });
            }
            go.countDown();
            int total = 0;
            for (Future<?> f : fs) {
                total += (Integer) f.get(10, TimeUnit.SECONDS);
            }
            assert total == 4 * (0 + 1 + 4 + 9);
            assert calls.get() == 4;                                // each key was computed exactly once
        } finally {
            ex.shutdownNow();
        }
        System.out.println("ok");
    }
}
```

**Pitfalls.** If the function throws, the failed `FutureTask` stays in the cache and every later call fails: remove it (`cache.remove(key, task)`) before you rethrow. An unbounded cache is a memory leak: use a size limit or a library such as Caffeine for real work. `computeIfAbsent` is fine when the function is quick and does not touch the map.

**Follow-up.** What is wrong with a recursive Fibonacci memoizer written with `computeIfAbsent`? The function updates the same map while the map is computing, which can throw `IllegalStateException` or loop. How would you add expiry? Store a timestamp and recompute when it is old, or use a cache library.
READ: [ConcurrentHashMap Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ConcurrentHashMap.html)

### 24. ★★ A thread-safe event bus with listener failure isolation: publish events to listeners and let one broken listener not stop the others
KEYWORDS: observer pattern, event bus, CopyOnWriteArrayList, ConcurrentHashMap, exception isolation, listener
PROBLEM: pattern=observer pattern; level=medium; target=20 min; practice=none
> **Keep the listeners of each topic in a `CopyOnWriteArrayList` inside a `ConcurrentHashMap`, and call each listener in its own `try/catch`.** Iterating a copy-on-write list never throws `ConcurrentModificationException`, even if another thread subscribes meanwhile. Catching per listener means one bug does not silence the rest.
> Return or log the failures, do not swallow them.

**Problem.** `subscribe(topic, listener)` and `publish(topic, event)`. A listener that throws must not stop the later listeners. Subscribing from several threads must not lose subscriptions.

**Example.** Three listeners on `orders`, the second one throws. After `publish("orders", "o-1")` the first and third have seen the event and one failure is reported.

**Approach.** `computeIfAbsent(topic, t -> new CopyOnWriteArrayList<>())` creates the list once. Publishing iterates a snapshot of the list. Writes are rare and reads are frequent, which is exactly the case where copy-on-write wins. Run the listeners on the publisher's thread for simplicity, or hand them to an executor for isolation from slow listeners.

**Cost.** Subscribe is O(n) (it copies the array). Publish is O(listeners).

```java run
import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.CopyOnWriteArrayList;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;
import java.util.concurrent.TimeUnit;
import java.util.function.Consumer;

public class Main {
    static final class EventBus {
        final ConcurrentHashMap<String, CopyOnWriteArrayList<Consumer<String>>> listeners = new ConcurrentHashMap<>();

        void subscribe(String topic, Consumer<String> listener) {
            listeners.computeIfAbsent(topic, t -> new CopyOnWriteArrayList<>()).add(listener);
        }

        List<Throwable> publish(String topic, String event) {
            List<Throwable> failures = new ArrayList<>();
            CopyOnWriteArrayList<Consumer<String>> list = listeners.get(topic);
            if (list == null) {
                return failures;
            }
            for (Consumer<String> listener : list) {                // iterates a snapshot
                try {
                    listener.accept(event);
                } catch (RuntimeException e) {
                    failures.add(e);                                // isolate the failure, keep going
                }
            }
            return failures;
        }
    }

    public static void main(String[] args) throws Exception {
        EventBus bus = new EventBus();
        List<String> seen = new CopyOnWriteArrayList<>();
        bus.subscribe("orders", e -> seen.add("A:" + e));
        bus.subscribe("orders", e -> {
            throw new IllegalStateException("listener bug");
        });
        bus.subscribe("orders", e -> seen.add("C:" + e));
        List<Throwable> failures = bus.publish("orders", "o-1");
        assert seen.equals(List.of("A:o-1", "C:o-1")) && failures.size() == 1;
        assert bus.publish("unknown", "x").isEmpty();

        ExecutorService ex = Executors.newFixedThreadPool(4);
        try {
            CountDownLatch go = new CountDownLatch(1);
            Future<?>[] fs = new Future<?>[4];
            for (int t = 0; t < 4; t++) {
                fs[t] = ex.submit(() -> {
                    go.await();
                    for (int i = 0; i < 100; i++) {
                        bus.subscribe("load", e -> { });
                    }
                    return null;
                });
            }
            go.countDown();
            for (Future<?> f : fs) {
                f.get(10, TimeUnit.SECONDS);
            }
        } finally {
            ex.shutdownNow();
        }
        assert bus.listeners.get("load").size() == 400;              // no lost subscriptions
        System.out.println("ok");
    }
}
```

**Pitfalls.** Catching `Exception` per listener hides programming errors unless you log them. A slow listener delays all later ones: use an executor if that matters. Listeners that unsubscribe themselves are safe with copy-on-write. Strong references to listeners are a memory leak when owners forget to unsubscribe.

**Follow-up.** How would you guarantee the order of events per topic across threads? Use a single-thread executor per topic. How is this different from `Flow` or a message broker? There is no persistence, no back-pressure and no delivery guarantee across processes.
READ: [CopyOnWriteArrayList Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/CopyOnWriteArrayList.html)

### 25. ★ A simple object pool with `Semaphore`: lend at most N reusable objects to many threads
KEYWORDS: object pool, Semaphore, ConcurrentLinkedQueue, resource limit, borrow, release
PROBLEM: pattern=resource pool; level=medium; target=20 min; practice=none
> **A `Semaphore` with N permits counts the free objects, and a `ConcurrentLinkedQueue` holds the idle ones.** `borrow()` acquires a permit (it blocks when all objects are lent), then takes an idle object or creates one. `giveBack()` puts the object into the queue before it releases the permit.
> The order in `giveBack` matters: queue first, permit second.

**Problem.** Build `Pool<T>(size, factory)`. Fifty tasks on ten threads borrow a `StringBuilder`, use it and return it. No more than three may be lent at once and no more than three objects may ever be created.

**Example.** With a size of 3, the highest number of objects in use at the same time is at most 3, and the factory was called at most 3 times.

**Approach.** Because the permit is released after the object is back in the queue, a thread that gets the next permit always finds an idle object, or may create one only when fewer than N objects exist. Use `try/finally` around the use of the object. The semaphore is fair here, so waiting threads are served in order.

**Cost.** O(1) per borrow and return.

```java run
import java.util.concurrent.ConcurrentLinkedQueue;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Semaphore;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.function.Supplier;

public class Main {
    static final class Pool<T> {
        private final Semaphore permits;
        private final ConcurrentLinkedQueue<T> idle = new ConcurrentLinkedQueue<>();
        private final Supplier<T> factory;

        Pool(int size, Supplier<T> factory) {
            this.permits = new Semaphore(size, true);
            this.factory = factory;
        }

        T borrow() throws InterruptedException {
            permits.acquire();                                       // blocks while all objects are lent
            T item = idle.poll();
            return item != null ? item : factory.get();
        }

        void giveBack(T item) {
            idle.add(item);                                          // first back into the queue ...
            permits.release();                                       // ... then let the next borrower in
        }
    }

    public static void main(String[] args) throws Exception {
        AtomicInteger created = new AtomicInteger();
        AtomicInteger inUse = new AtomicInteger();
        AtomicInteger peak = new AtomicInteger();
        Pool<StringBuilder> pool = new Pool<>(3, () -> {
            created.incrementAndGet();
            return new StringBuilder();
        });
        ExecutorService ex = Executors.newFixedThreadPool(10);
        try {
            CountDownLatch done = new CountDownLatch(50);
            for (int i = 0; i < 50; i++) {
                ex.execute(() -> {
                    try {
                        StringBuilder sb = pool.borrow();
                        try {
                            peak.accumulateAndGet(inUse.incrementAndGet(), Math::max);
                            sb.setLength(0);
                            sb.append("x");
                            Thread.sleep(1);
                            inUse.decrementAndGet();
                        } finally {
                            pool.giveBack(sb);
                        }
                    } catch (InterruptedException e) {
                        Thread.currentThread().interrupt();
                    } finally {
                        done.countDown();
                    }
                });
            }
            assert done.await(20, TimeUnit.SECONDS);
        } finally {
            ex.shutdownNow();
        }
        assert peak.get() <= 3 && created.get() <= 3;
        System.out.println("ok");
    }
}
```

**Pitfalls.** Returning an object twice, or one that never came from the pool, breaks the count: real pools track ownership. A borrowed object must be reset before reuse. Pooling cheap objects is usually slower than allocating them. Pools for scarce resources (connections) also need validation, timeouts on `borrow`, and eviction of broken objects: use HikariCP rather than your own.

**Follow-up.** How do you add `borrow(timeout)`? Use `tryAcquire(timeout, unit)`. What does a connection pool do in addition? It validates and replaces dead connections and exposes metrics.
SEE: JV8.16
READ: [Semaphore Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/Semaphore.html)

### 26. ★★ A delayed-task scheduler with `DelayQueue`: run tasks in the order of their due time, not of insertion
KEYWORDS: DelayQueue, Delayed, scheduler, compareTo, getDelay, timer, priority queue
PROBLEM: pattern=delayed queue; level=medium; target=20 min; practice=none
> **Make the task implement `Delayed` and put it into a `DelayQueue`.** `take()` blocks until the head's delay has expired and then returns it, so a worker thread simply loops on `take()`. `compareTo` orders the queue by due time, so the earliest task is always at the head.
> `poll()` returns `null` while nothing is due, and `peek()` shows the head even if it is not due.

**Problem.** Add three jobs with delays of 150, 30 and 90 ms in that order. A worker must run them in the order fast, middle, slow, and each must run only after its delay.

**Example.** The order of execution is `["fast", "middle", "slow"]`, not the insertion order.

**Approach.** Store the absolute due time in nanoseconds (`System.nanoTime() + delay`), which is immune to wall-clock changes. `getDelay` returns the time that is left, converted to the requested unit. `compareTo` compares due times. The test asserts the order and never the exact timing.

**Cost.** O(log n) to add and to take; the queue is a heap.

```java run
import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.DelayQueue;
import java.util.concurrent.Delayed;
import java.util.concurrent.TimeUnit;

public class Main {
    static final class Job implements Delayed {
        final String name;
        final long dueNanos;

        Job(String name, long delayMs) {
            this.name = name;
            this.dueNanos = System.nanoTime() + TimeUnit.MILLISECONDS.toNanos(delayMs);
        }

        @Override
        public long getDelay(TimeUnit unit) {
            return unit.convert(dueNanos - System.nanoTime(), TimeUnit.NANOSECONDS);
        }

        @Override
        public int compareTo(Delayed other) {
            return Long.compare(dueNanos, ((Job) other).dueNanos);
        }
    }

    public static void main(String[] args) throws Exception {
        DelayQueue<Job> queue = new DelayQueue<>();
        queue.add(new Job("slow", 150));
        queue.add(new Job("fast", 30));
        queue.add(new Job("middle", 90));
        assert queue.peek().name.equals("fast");                     // the head is the earliest due time

        List<String> order = new ArrayList<>();
        Thread worker = new Thread(() -> {
            try {
                for (int i = 0; i < 3; i++) {
                    order.add(queue.take().name);                    // waits until the head is due
                }
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
            }
        });
        worker.start();
        worker.join(5_000);
        assert !worker.isAlive();
        assert order.equals(List.of("fast", "middle", "slow"));      // by due time, not by insertion order
        System.out.println("ok");
    }
}
```

**Pitfalls.** Use `System.nanoTime()` for due times, not `currentTimeMillis`, which can jump. `compareTo` must be consistent with `getDelay`. A worker that dies on an exception stops the scheduler, so catch exceptions around each task. For real scheduling use `ScheduledExecutorService`, which has threads, cancellation and fixed-rate schedules.

**Follow-up.** How do you cancel a job? `queue.remove(job)`. What is the difference between `scheduleAtFixedRate` and `scheduleWithFixedDelay`? The first keeps a constant start-to-start period, the second waits between the end of one run and the start of the next.
READ: [DelayQueue Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/DelayQueue.html)

### 27. ★★ Read a large file lazily with `Files.lines` and try-with-resources: count the error lines of a 100,000-line log without loading it
KEYWORDS: Files.lines, Stream, try-with-resources, lazy, NIO.2, temporary file, resource leak
PROBLEM: pattern=lazy file processing; level=easy; target=15 min; practice=none
> **`Files.lines(path)` returns a lazy `Stream<String>` that reads one line at a time, so memory use stays flat.** The stream holds an open file, so you must close it: put it in a try-with-resources block.
> `Files.readAllLines` loads every line into memory and suits only small files.

**Problem.** Write a log file with 100,000 lines, where every hundredth line starts with `ERROR`. Count the error lines with a stream. Read the first two lines as well.

**Example.** The count is 1,000, and the first two lines are `ERROR line 0` and `INFO line 1`.

**Approach.** Create the file with `Files.createTempFile` and write the lines from a stream. Read it with `try (Stream<String> lines = Files.lines(file))`. `filter(...).count()` is a terminal operation that pulls the lines through. Delete the temporary file in `finally`.

**Cost.** O(n) time, O(1) memory for the count.

```java run
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.stream.Collectors;
import java.util.stream.IntStream;
import java.util.stream.Stream;

public class Main {
    public static void main(String[] args) throws IOException {
        Path file = Files.createTempFile("kata", ".log");
        try {
            try (Stream<String> generated = IntStream.range(0, 100_000)
                    .mapToObj(i -> (i % 100 == 0 ? "ERROR " : "INFO ") + "line " + i)) {
                Files.write(file, (Iterable<String>) generated::iterator);
            }
            long errors;
            try (Stream<String> lines = Files.lines(file)) {          // lazy, and it must be closed
                errors = lines.filter(l -> l.startsWith("ERROR")).count();
            }
            assert errors == 1_000;
            try (Stream<String> lines = Files.lines(file)) {
                assert lines.limit(2).collect(Collectors.toList()).equals(List.of("ERROR line 0", "INFO line 1"));
            }
        } finally {
            Files.deleteIfExists(file);
        }
        System.out.println("ok");
    }
}
```

**Pitfalls.** A stream that is not closed leaks a file handle. `Files.lines` throws `UncheckedIOException` from inside the stream if reading fails midway. The default charset for `Files.lines` is UTF-8, and malformed input throws `MalformedInputException`. For very large files with custom parsing use a `BufferedReader` loop, or a memory-mapped file.

**Follow-up.** How do you process the file in parallel? `lines.parallel()` works for the splitting that the file spliterator supports, but the gain is small for I/O-bound reading. How do you follow a growing log (`tail -f`)? Poll with a `WatchService` or keep reading with a `BufferedReader` and sleep.
READ: [Files Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### 28. ★ Text wrap and justify with `StringBuilder`: break text into lines of a given width and spread the spaces
KEYWORDS: text wrapping, justify, StringBuilder, greedy algorithm, String.repeat, formatting
PROBLEM: pattern=string building; level=medium; target=25 min; practice=none
> **Fill each line greedily: add the next word while it still fits, otherwise start a new line.** To justify a line, divide the missing spaces evenly over the gaps and give the leftover spaces to the first gaps.
> Build the lines with `StringBuilder`, not with repeated string concatenation.

**Problem.** `wrap(text, width)` returns lines of at most `width` characters, splitting only at spaces. `justify(line, width)` pads the line to exactly `width` by widening the gaps. A line with one word is left alone.

**Example.** `wrap("the quick brown fox jumps over the lazy dog", 15)` gives `["the quick brown", "fox jumps over", "the lazy dog"]`. `justify("fox jumps over", 15)` is `"fox  jumps over"`.

**Approach.** Split on `\s+`. For each word, if the line is not empty and adding a space and the word would exceed the width, finish the line. A word longer than the width cannot be placed: reject it with an exception (or split it, if the requirement says so). In `justify`, with `g` gaps and `s` spaces to place, every gap gets `s / g`, and the first `s % g` gaps get one extra.

**Cost.** O(length of the text).

```java run
import java.util.ArrayList;
import java.util.List;

public class Main {
    static List<String> wrap(String text, int width) {
        List<String> lines = new ArrayList<>();
        StringBuilder line = new StringBuilder();
        for (String word : text.trim().split("\\s+")) {
            if (word.length() > width) {
                throw new IllegalArgumentException("word longer than the width: " + word);
            }
            if (line.length() > 0 && line.length() + 1 + word.length() > width) {
                lines.add(line.toString());
                line.setLength(0);
            }
            if (line.length() > 0) {
                line.append(' ');
            }
            line.append(word);
        }
        if (line.length() > 0) {
            lines.add(line.toString());
        }
        return lines;
    }

    static String justify(String line, int width) {
        String[] words = line.split(" ");
        if (words.length == 1) {
            return line;
        }
        int letters = 0;
        for (String w : words) {
            letters += w.length();
        }
        int gaps = words.length - 1;
        int spaces = width - letters;
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < words.length; i++) {
            sb.append(words[i]);
            if (i < gaps) {
                sb.append(" ".repeat(spaces / gaps + (i < spaces % gaps ? 1 : 0)));
            }
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        List<String> lines = wrap("the quick brown fox jumps over the lazy dog", 15);
        assert lines.equals(List.of("the quick brown", "fox jumps over", "the lazy dog"));
        assert lines.stream().allMatch(l -> l.length() <= 15);
        assert justify("fox jumps over", 15).equals("fox  jumps over");
        assert justify("the quick brown", 17).equals("the  quick  brown");
        assert justify("single", 10).equals("single");
        System.out.println("ok");
    }
}
```

**Pitfalls.** The last line of a paragraph is normally not justified. Tabs, several spaces and non-breaking spaces need a clear rule. Counting `length()` is wrong for characters outside the Basic Multilingual Plane and for wide characters: the width in code points or in display columns is a different question.

**Follow-up.** How would you do "optimal" wrapping that minimises the raggedness (the Knuth-Plass idea)? With dynamic programming over the break points. How would you handle hyphenation? With a dictionary or a library.
READ: [StringBuilder Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/StringBuilder.html)

### 29. ★ Base64 and hex encoding with a round trip: encode bytes as text, decode them back, and know the URL-safe variant
KEYWORDS: Base64, HexFormat, encoding, URL-safe, padding, round trip, bytes
PROBLEM: pattern=encoding; level=easy; target=10 min; practice=none
> **Use `Base64.getEncoder()` for the standard alphabet and `Base64.getUrlEncoder()` for URLs and file names**, which use `-` and `_` instead of `+` and `/`. `HexFormat.of()` (Java 17) converts bytes to hex and back. Always convert text to bytes with an explicit charset.
> Base64 and hex are encodings, not encryption.

**Problem.** Encode `"hello"` to Base64 and decode it back. Show a byte sequence where the standard and URL-safe alphabets differ. Turn `"hi"` into hex and back. An invalid Base64 string must throw.

**Example.** `"hello"` becomes `aGVsbG8=`. The bytes `fb ff fe` become `+//+` in the standard alphabet and `-__-` in the URL-safe one. `"hi"` becomes `6869`.

**Approach.** Base64 maps three bytes to four characters, padding with `=` when the length is not a multiple of three. `withoutPadding()` drops the `=`. The decoder throws `IllegalArgumentException` for characters outside the alphabet. `HexFormat` has `formatHex`, `parseHex` and options such as `withUpperCase()`.

**Cost.** O(n) time and space.

```java run
import java.nio.charset.StandardCharsets;
import java.util.Arrays;
import java.util.Base64;
import java.util.HexFormat;

public class Main {
    public static void main(String[] args) {
        byte[] data = "hello".getBytes(StandardCharsets.UTF_8);
        String b64 = Base64.getEncoder().encodeToString(data);
        assert b64.equals("aGVsbG8=");
        assert Arrays.equals(Base64.getDecoder().decode(b64), data);

        byte[] binary = {(byte) 0xfb, (byte) 0xff, (byte) 0xfe};
        assert Base64.getEncoder().encodeToString(binary).equals("+//+");              // standard: + and /
        assert Base64.getUrlEncoder().encodeToString(binary).equals("-__-");           // URL-safe: - and _
        assert Base64.getUrlEncoder().withoutPadding().encodeToString(data).equals("aGVsbG8");

        HexFormat hex = HexFormat.of();
        assert hex.formatHex("hi".getBytes(StandardCharsets.UTF_8)).equals("6869");
        assert Arrays.equals(hex.parseHex("6869"), "hi".getBytes(StandardCharsets.UTF_8));
        assert HexFormat.of().withUpperCase().formatHex(new byte[] {(byte) 0xca, (byte) 0xfe}).equals("CAFE");

        try {
            Base64.getDecoder().decode("not base64!");
            throw new AssertionError("expected an exception");
        } catch (IllegalArgumentException expected) {
            // characters outside the alphabet are rejected
        }
        System.out.println("ok");
    }
}
```

**Pitfalls.** Using the platform default charset in `getBytes()` makes the result depend on the machine. Base64 grows the data by about a third. A JWT uses the URL-safe alphabet without padding. `Base64.getMimeEncoder()` adds line breaks every 76 characters. Do not log secrets "protected" by Base64: anyone can decode them.

**Follow-up.** How do you encode a large stream? `Base64.getEncoder().wrap(outputStream)`. How do you compare two hex strings safely when they are secrets? With a constant-time comparison such as `MessageDigest.isEqual` on the bytes.
READ: [HexFormat Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/HexFormat.html)

### 30. ★★ A tiny dependency-injection container with reflection and an annotation: create objects through constructor injection, as singletons
KEYWORDS: dependency injection, reflection, annotation, constructor injection, singleton, circular dependency, IoC container
PROBLEM: pattern=reflection and recursion; level=hard; target=35 min; practice=none
> **Look up the constructor marked `@Inject`, create each parameter recursively through the container, and cache the instances.** Reflection reads the parameter types with `getParameterTypes()` and creates the object with `newInstance`. An interface is mapped to an implementation with `bind`.
> Keep a stack of the types being created: if a type appears twice, report a circular dependency instead of overflowing the stack.

**Problem.** `Container.get(Service.class)` must build a `Service` whose constructor needs a `Repo`. `Repo` is an interface bound to `SqlRepo`. Each type is created once. Classes `A` and `B` that need each other must fail with a clear message.

**Example.** `c.get(Service.class)` returns the same instance on every call, and `service.repo` is the same instance as `c.get(Repo.class)`.

**Approach.** Define a runtime annotation `@Inject` for constructors. In `get`, return the cached instance if there is one. Otherwise resolve the implementation class (`bindings.getOrDefault`), check the "being created" stack, pick the `@Inject` constructor (or the no-argument one), resolve its parameters with `get`, call `newInstance`, cache the result, and pop the stack in `finally`.

**Cost.** One reflective construction per type; a lookup per call afterwards.

```java run
import java.lang.annotation.ElementType;
import java.lang.annotation.Retention;
import java.lang.annotation.RetentionPolicy;
import java.lang.annotation.Target;
import java.lang.reflect.Constructor;
import java.util.ArrayDeque;
import java.util.Arrays;
import java.util.Deque;
import java.util.HashMap;
import java.util.Map;

public class Main {
    @Retention(RetentionPolicy.RUNTIME)
    @Target(ElementType.CONSTRUCTOR)
    @interface Inject { }

    static final class Container {
        private final Map<Class<?>, Class<?>> bindings = new HashMap<>();
        private final Map<Class<?>, Object> singletons = new HashMap<>();
        private final Deque<Class<?>> creating = new ArrayDeque<>();

        <T> void bind(Class<T> type, Class<? extends T> impl) {
            bindings.put(type, impl);
        }

        @SuppressWarnings("unchecked")
        <T> T get(Class<T> type) {
            Object existing = singletons.get(type);
            if (existing != null) {
                return (T) existing;
            }
            Class<?> impl = bindings.getOrDefault(type, type);
            if (creating.contains(impl)) {
                throw new IllegalStateException("circular dependency: " + creating + " -> " + impl.getSimpleName());
            }
            creating.push(impl);
            try {
                Constructor<?> ctor = pickConstructor(impl);
                Object[] args = Arrays.stream(ctor.getParameterTypes()).map(this::get).toArray();
                ctor.setAccessible(true);
                Object created = ctor.newInstance(args);
                singletons.put(type, created);
                return (T) created;
            } catch (ReflectiveOperationException e) {
                throw new IllegalStateException("cannot create " + impl.getName(), e);
            } finally {
                creating.pop();
            }
        }

        private static Constructor<?> pickConstructor(Class<?> impl) {
            for (Constructor<?> c : impl.getDeclaredConstructors()) {
                if (c.isAnnotationPresent(Inject.class)) {
                    return c;
                }
            }
            try {
                return impl.getDeclaredConstructor();
            } catch (NoSuchMethodException e) {
                throw new IllegalStateException(impl.getName() + " needs a no-arg or an @Inject constructor");
            }
        }
    }

    interface Repo {
        String find();
    }

    static class SqlRepo implements Repo {
        public String find() {
            return "row";
        }
    }

    static class Service {
        final Repo repo;

        @Inject
        Service(Repo repo) {
            this.repo = repo;
        }
    }

    static class A {
        @Inject
        A(B b) { }
    }

    static class B {
        @Inject
        B(A a) { }
    }

    public static void main(String[] args) {
        Container c = new Container();
        c.bind(Repo.class, SqlRepo.class);
        Service s = c.get(Service.class);
        assert s.repo.find().equals("row");
        assert c.get(Service.class) == s;                            // singleton scope
        assert c.get(Repo.class) == s.repo;
        try {
            c.get(A.class);
            throw new AssertionError("expected a circular dependency error");
        } catch (IllegalStateException e) {
            assert e.getMessage().contains("circular");
        }
        System.out.println("ok");
    }
}
```

**Pitfalls.** This container is not thread-safe and has no scopes except singleton. Field and setter injection need more reflection. `setAccessible(true)` fails across named modules unless the package is opened. Frameworks avoid runtime reflection cost and failures with annotation processing or generated code (compile-time DI). Constructor injection makes circular dependencies visible at start-up, which is a reason to prefer it.

**Follow-up.** How do Spring and Guice solve circularity? Spring can inject a half-built singleton through setters or fields (and warns against it); constructor cycles fail at start-up. How would you add prototype scope? Skip the cache for types marked as prototypes.
READ: [Reflection (Java Tutorials)](https://docs.oracle.com/javase/tutorial/reflect/index.html) · [Annotations (Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/annotations/index.html)

## Practice
**Exercise 1: the timed round (60 minutes).** Pick five katas you have not seen: two from collections or streams, one from `java.time` or `BigDecimal`, one concurrency kata and one design kata. Give each its target time on a clock, with no notes and no IDE hints. Compare with the book. Done when you can name, for each miss, the API you did not remember.

**Exercise 2: extend a kata (30 minutes).** Take the LRU cache and make it thread-safe in two ways (a lock around the `LinkedHashMap`, and a `ConcurrentHashMap` with a separate order structure). Explain the trade-off. Then take the retry wrapper and add a circuit breaker. Done when both have tests that run in milliseconds.

**Exercise 3: repeat and speed up (20 minutes a week).** Redo every kata that you needed more than the target time for, one week later, from a blank file. Done when you finish each one within its target.

## Further reading
- [Java SE 25 API documentation](https://docs.oracle.com/en/java/javase/25/docs/api/index.html) - the reference for every class used in these katas
- [Java Tutorials: Collections](https://docs.oracle.com/javase/tutorial/collections/index.html) - the framework, with the streams chapter
- [Java Tutorials: Date Time](https://docs.oracle.com/javase/tutorial/datetime/index.html) - `java.time` explained by topic
- [Java Tutorials: Concurrency](https://docs.oracle.com/javase/tutorial/essential/concurrency/) - threads, locks, executors and the fork/join framework
- [java.util.concurrent package summary](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/package-summary.html) - the building blocks used in the concurrency katas
- [Java Language Updates](https://docs.oracle.com/en/java/javase/25/language/) - records, sealed classes and pattern matching, as used in kata 15
