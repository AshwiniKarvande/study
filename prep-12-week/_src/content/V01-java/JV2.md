# JV2 · Collections and streams
RATING: 3
DEPTH: Asked in almost every Java interview, usually as HashMap internals plus a streams exercise. Know the cost of each collection, the HashMap details, the fail-fast rules and the main collectors without notes.

## Notes
The Java Collections Framework has four families: `List` (ordered, indexed), `Set` (no duplicates), `Map` (key to value) and `Queue`/`Deque` (processing order). Most interview questions are one decision: which implementation, and what does it cost? Name the access pattern first (random access, insert in the middle, lookup by key, sorted iteration, FIFO or LIFO), then pick.

### Choosing an implementation
| Need | Use | Cost to remember |
|---|---|---|
| Indexed list, append | `ArrayList` | get O(1), add at end O(1) amortised, insert in the middle O(n) |
| Stack or queue | `ArrayDeque` | O(1) at both ends, no nulls |
| Lookup by key | `HashMap` | O(1) on average, O(log n) worst case per bucket since Java 8 |
| Lookup plus insertion order or LRU | `LinkedHashMap` | like `HashMap`, plus a linked list |
| Sorted keys, range queries | `TreeMap` | O(log n) |
| Priority order | `PriorityQueue` | offer and poll O(log n), peek O(1) |
| Keys that are enum values | `EnumMap` | array lookup, very fast |
| Read-mostly list shared between threads | `CopyOnWriteArrayList` | every write copies the array |

### Equality is the contract
Every hash-based collection relies on `equals` and `hashCode` being consistent, and every sorted one on `compareTo` or a `Comparator` being consistent. Most strange bugs (an entry that cannot be found, a `TreeSet` that drops an element) come from breaking that contract.

### Streams in one paragraph
A stream is a lazy pipeline: a source, zero or more intermediate operations (`filter`, `map`, `flatMap`, `sorted`) and one terminal operation (`collect`, `count`, `forEach`). Nothing runs until the terminal operation. A stream can be used once. Use streams for transformations; use a loop when you need mutation, early exits with complex state, or checked exceptions.

### Traps to remember
- A mutable key in a `HashMap` or `HashSet` is lost after you change it.
- Removing from a collection inside a for-each loop throws `ConcurrentModificationException`.
- `List.of(...)` rejects `null`; `Collections.unmodifiableList` is only a view.
- `Collectors.toMap` throws on duplicate keys unless you give a merge function.
- `parallel()` is not free: small data, boxing and blocking calls make it slower.

WATCH: "HashMap is O(1)" is only the average. Say "O(1) on average, and O(log n) in the worst case since Java 8 because long buckets become trees".

CHEAT:
- `HashMap`: default capacity 16, load factor 0.75, capacity doubles when the size passes capacity times load factor.
- A bucket becomes a tree at 8 entries if the table has at least 64 buckets; with fewer it resizes instead.
- `equals` equal means `hashCode` equal. The reverse is not required.
- Never change a field used by `hashCode` while the object is a key.
- `ArrayList` beats `LinkedList` almost always: contiguous memory, no node objects.
- Use `ArrayDeque`, not `Stack` or `LinkedList`, for stacks and queues.
- Iterators of `ArrayList` and `HashMap` are fail-fast; `ConcurrentHashMap` iterators are weakly consistent.
- Remove while iterating with `Iterator.remove()` or `removeIf`.
- `Comparator.comparing(...).thenComparing(...)` replaces hand-written compare methods. Never compare with subtraction.
- `List.of`, `Set.of`, `Map.of` are immutable and null-hostile; `List.copyOf` takes a snapshot.
- Streams are lazy and single-use. Only the terminal operation starts work.
- `toMap` needs a merge function for duplicate keys; `groupingBy` takes a downstream collector.
- `Optional` is for return values, not for fields or parameters.
- Since Java 21, `List`, `Deque`, `LinkedHashSet` and `LinkedHashMap` have `getFirst`, `getLast` and `reversed()`.

## Questions
### 1. ★★★ When would you use `ArrayList` and when `LinkedList`?
KEYWORDS: arraylist, linkedlist, cache locality, random access, amortised, list
> **Use `ArrayList` almost always.** Indexed access is O(1), appending is amortised O(1), and one contiguous array is friendly to the CPU cache.
> **`LinkedList` is O(1) to insert only after you already hold the position;** finding the position is O(n), every element is a separate node object, and traversal misses the cache. For queues use `ArrayDeque`.

`ArrayList` keeps an `Object[]` and grows it by about 50% when it is full, so appends are amortised O(1). Inserting or removing in the middle shifts the elements after it: O(n), but with a very fast `System.arraycopy`. `LinkedList` links nodes with previous and next references. `list.add(i, x)` must first walk to index i, so the call is O(n) too, and each node costs an extra object (about 24 bytes) against about 4 bytes per slot in an array.

The one real use of `LinkedList` is an iterator that is already at the position and inserts or removes many times, and even then `ArrayDeque` or a different design usually wins in measurements.

| Operation | `ArrayList` | `LinkedList` |
|---|---|---|
| `get(i)` | O(1) | O(n) |
| add at the end | O(1) amortised | O(1) |
| add or remove at the front | O(n) | O(1) |
| insert in the middle by index | O(n) | O(n) to find, then O(1) |
| memory per element | small | node object plus two references |

**Follow-ups to expect**
- How does `ArrayList` grow? It allocates a bigger array (about 1.5 times) and copies. Pass an initial capacity if you know the size.
- What is the cost of `ArrayList.remove(0)`? O(n): every element shifts left.

WATCH: Saying "LinkedList is faster for insertion" without "once you hold the node" is the classic wrong answer.
SEE: JV2.14
READ: [ArrayList Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ArrayList.html) · [Collections Framework Overview](https://docs.oracle.com/en/java/javase/25/core/java-collections-framework.html)

### 2. ★★★ How does `HashMap` resize, what are load factor and initial capacity, and how do you presize it?
KEYWORDS: hashmap, resize, load factor, initial capacity, rehash, presizing, newHashMap
> **A `HashMap` starts with 16 buckets and doubles the table when the number of entries passes capacity × load factor (0.75 by default).** Doubling moves the entries into the new table, which costs O(n).
> **If you know the size, presize it:** `HashMap.newHashMap(expected)` (Java 19) or `new HashMap<>((int) (expected / 0.75f) + 1)`, to avoid repeated resizing.

How a key finds its bucket: `hash = key.hashCode()` is spread (`h ^ (h >>> 16)`) so that high bits also matter, then the index is `hash & (capacity - 1)`. That is why the capacity is always a power of two. On a resize every entry is placed again, and each bucket splits into two: entries stay at the same index or move by exactly the old capacity.

The load factor trades memory for speed. A lower value gives fewer collisions and more memory. 0.75 is a good default: do not change it without measuring. The initial capacity is rounded up to a power of two.

A common mistake is `new HashMap<>(1000)` for 1000 entries. The threshold is 0.75 × 1024 = 768, so the map still resizes once. Use `HashMap.newHashMap(1000)`, which does the division for you.

```java run
import java.util.HashMap;
import java.util.Map;

public class Main {
    public static void main(String[] args) {
        Map<Integer, String> presized = HashMap.newHashMap(1000);   // Java 19+: capacity computed from the expected size
        for (int i = 0; i < 1000; i++) {
            presized.put(i, "v" + i);
        }
        assert presized.size() == 1000 && presized.get(999).equals("v999");

        int expected = 1000;
        int capacity = (int) (expected / 0.75f) + 1;                  // the older formula
        assert capacity == 1334;                                      // the table will be 2048, so no resize happens
        System.out.println("ok");
    }
}
```

**Follow-ups to expect**
- Why a power of two? So the index is a cheap bit mask instead of a modulo.
- Does a `HashMap` ever shrink? No. Create a new map if memory matters.

WATCH: Rehashing can pause a request in a latency-sensitive path. Presize caches and lookup tables at start-up.
SEE: JV2.3, JV2.4
READ: [HashMap Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/HashMap.html)

### 3. ★★★ How does `HashMap` handle collisions?
KEYWORDS: hashmap, collision, chaining, treeification, bucket, hashcode, red-black tree
> **Entries whose keys land in the same bucket form a chain.** Lookup goes to the bucket, then compares keys with `hashCode` and `equals` along the chain.
> **Since Java 8 a bucket with 8 or more entries becomes a red-black tree** (if the table has at least 64 buckets; otherwise the table resizes), so the worst case is O(log n), not O(n). The tree shrinks back at 6 entries.

Different keys can share a bucket because the index uses only some bits of the hash, or because their hash codes are equal. The chain is a linked list of nodes. `get` computes the hash, finds the bucket and walks the chain: it first compares the stored hash, then uses `==` or `equals`.

A tree needs an order. If keys implement `Comparable` the tree uses it. Otherwise it falls back to class names and `System.identityHashCode`, and lookups in a big colliding bucket may have to scan. So a good `hashCode` still matters: with all hash codes equal, a map of n keys degrades to O(log n) per operation at best, and O(n) if the keys are not comparable.

The program uses a key class with a constant hash code. The map still works, only slowly.

```java run
import java.util.HashMap;
import java.util.Map;

public class Main {
    record BadKey(int id) {
        @Override
        public int hashCode() {
            return 42;                                              // every key collides
        }
    }

    public static void main(String[] args) {
        Map<BadKey, Integer> map = new HashMap<>();
        for (int i = 0; i < 2_000; i++) {
            map.put(new BadKey(i), i);
        }
        assert map.size() == 2_000;
        assert map.get(new BadKey(1_234)) == 1_234;                  // correct, just slower than with a good hash
        System.out.println("ok");
    }
}
```

**Follow-ups to expect**
- Can an attacker exploit collisions? Yes, hash-flooding; treeification limits the damage, and string hash codes are deterministic, so limit request sizes and parameter counts.
- Other approaches? Open addressing (linear probing) keeps entries in the table itself. `IdentityHashMap` uses it.

WATCH: Equal hash codes do not mean equal objects. `equals` decides.
SEE: JV2.2, JV2.4
READ: [HashMap source, treeification constants](https://github.com/openjdk/jdk/blob/jdk-25-ga/src/java.base/share/classes/java/util/HashMap.java)

### 4. ★★★ What breaks when a `HashMap` key is mutable?
KEYWORDS: mutable key, hashcode, hashmap, lost entry, immutability, equals contract
> **The entry becomes unreachable.** The map stored the key in the bucket for its old hash code. After a field used by `hashCode` changes, `get` looks in a different bucket and returns `null`, yet the entry is still there, still counted in `size()` and still shown when you iterate.
> Use immutable keys: `String`, boxed numbers, records of immutable parts.

`put` computes the bucket once. Nothing tells the map when the key changes afterwards. The same applies to a `HashSet` element and to a `TreeMap` key whose ordering fields change (the tree is then corrupted). Removing the entry later also fails, so it can leak memory.

Fix it by not mutating keys. If you must change it, remove the entry first, change the key, and put it again. For entities with a database id, base `equals` and `hashCode` on the id, and beware of ids that are assigned only on save.

```java run
import java.util.HashMap;
import java.util.Map;

public class Main {
    static final class Key {
        int id;

        Key(int id) {
            this.id = id;
        }

        @Override
        public boolean equals(Object o) {
            return o instanceof Key k && k.id == id;
        }

        @Override
        public int hashCode() {
            return Integer.hashCode(id);
        }
    }

    public static void main(String[] args) {
        Map<Key, String> map = new HashMap<>();
        Key key = new Key(1);
        map.put(key, "value");
        assert "value".equals(map.get(key));

        key.id = 2;                                                  // mutate the key after it is in the map
        assert map.get(key) == null;                                 // looked up in the wrong bucket
        assert map.get(new Key(1)) == null;                          // the old bucket holds a key that no longer equals
        assert map.size() == 1 && map.containsValue("value");        // the entry is still there, unreachable by key
        System.out.println("ok");
    }
}
```

**Follow-ups to expect**
- Is a `List` a good key? Only if nobody changes it; prefer an immutable copy (`List.copyOf`).
- What about records as keys? Safe when all components are immutable.

WATCH: A class that lets callers change fields used in `hashCode` while it sits in a hash collection is a latent bug.
SEE: JV2.3, JV2.8
READ: [Object.hashCode contract](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Object.html)

### 5. ★★ How do you build an LRU cache with `LinkedHashMap`?
KEYWORDS: lru cache, linkedhashmap, access order, removeeldestentry, eviction
> **Create the map with access order and override `removeEldestEntry`.** `new LinkedHashMap<>(16, 0.75f, true)` moves an entry to the end whenever it is read or written. When `removeEldestEntry` returns `true`, the oldest (least recently used) entry is dropped.
> It is not thread-safe: wrap it with `Collections.synchronizedMap` or use a library such as Caffeine.

`LinkedHashMap` is a `HashMap` whose entries are also linked in a doubly linked list, in insertion order by default or access order if you ask. After each `put`, the map calls `removeEldestEntry(eldest)`: returning `true` removes it. All operations stay O(1).

```java run
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

public class Main {
    static <K, V> Map<K, V> lru(int capacity) {
        return new LinkedHashMap<>(16, 0.75f, true) {
            @Override
            protected boolean removeEldestEntry(Map.Entry<K, V> eldest) {
                return size() > capacity;
            }
        };
    }

    public static void main(String[] args) {
        Map<String, Integer> cache = lru(2);
        cache.put("a", 1);
        cache.put("b", 2);
        cache.get("a");                                              // "a" is now the most recently used
        cache.put("c", 3);                                           // evicts "b"
        assert List.copyOf(cache.keySet()).equals(List.of("a", "c"));
        System.out.println("ok");
    }
}
```

**Follow-ups to expect**
- Why does `get` change the structure? In access-order mode, a read moves the entry, so concurrent reads are not safe.
- How would you write it from scratch? A `HashMap` from key to node plus a doubly linked list, moving a node to the head on access (an algorithms question).

WATCH: In an interview, ask whether thread safety, TTL or statistics are needed. A plain LRU is rarely enough in production.
SEE: JV2.6
READ: [LinkedHashMap Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/LinkedHashMap.html)

### 6. ★★ How do you choose between `HashMap`, `LinkedHashMap` and `TreeMap`?
KEYWORDS: hashmap, linkedhashmap, treemap, navigablemap, sorted map, iteration order
> **`HashMap` for plain lookup (fastest, no order). `LinkedHashMap` when you need insertion or access order. `TreeMap` when you need sorted keys or range queries** (`floorKey`, `ceilingKey`, `subMap`, `headMap`), at O(log n) per operation.
> The same split applies to sets: `HashSet`, `LinkedHashSet`, `TreeSet`.

`TreeMap` is a red-black tree. It orders keys by `Comparable` or by the `Comparator` you give it, and it uses that ordering, not `equals`, to decide whether two keys are the same. A comparator that returns 0 for different objects makes the second one overwrite the first. It does not accept `null` keys with natural ordering.

`NavigableMap` operations are the reason to pick it: the nearest key below or above a value, the first and last entry, and views of a key range. `EnumMap` is the choice when keys are enum constants.

**Follow-ups to expect**
- Which one iterates fastest? `LinkedHashMap` and `HashMap` are about the same; `TreeMap` is slower.
- Is `HashMap` order stable? It is not specified and can change after a resize or between Java versions.

WATCH: A `TreeSet` with a comparator that is not consistent with `equals` silently drops elements.
SEE: JV2.8
READ: [TreeMap Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/TreeMap.html) · [NavigableMap Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/NavigableMap.html)

### 7. ★★★ What are fail-fast and weakly consistent iterators, and why do you get `ConcurrentModificationException`?
KEYWORDS: concurrentmodificationexception, fail-fast, iterator remove, removeif, weakly consistent, modcount
> **Iterators of `ArrayList`, `HashMap` and most classic collections are fail-fast.** The collection counts its structural changes (`modCount`); if the count differs from what the iterator expects, the next call throws `ConcurrentModificationException`. It is a best-effort bug detector, also for single-threaded code.
> **Remove during iteration with `iterator.remove()` or `removeIf`.** Concurrent collections have weakly consistent iterators that never throw and may or may not show later changes.

The typical bug is `for (String s : list) { if (...) list.remove(s); }`. The enhanced for loop uses an iterator behind the scenes, and `list.remove` changes `modCount` behind its back. `Iterator.remove()` and `Collection.removeIf` update the expectation, so they are safe.

`ConcurrentHashMap`, `CopyOnWriteArrayList` and the other `java.util.concurrent` collections do not fail fast. `CopyOnWriteArrayList` iterates over a snapshot; `ConcurrentHashMap` iterators reflect the state at some point at or after their creation.

```java run
import java.util.ArrayList;
import java.util.ConcurrentModificationException;
import java.util.Iterator;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<Integer> list = new ArrayList<>(List.of(1, 2, 3, 4, 5, 6));
        try {
            for (Integer n : list) {
                if (n == 2) {
                    list.remove(n);                                  // structural change during iteration
                }
            }
            throw new AssertionError("expected an exception");
        } catch (ConcurrentModificationException expected) {
            // the next call to next() noticed the change
        }

        List<Integer> a = new ArrayList<>(List.of(1, 2, 3, 4, 5, 6));
        for (Iterator<Integer> it = a.iterator(); it.hasNext(); ) {
            if (it.next() % 2 == 0) {
                it.remove();                                         // the safe way
            }
        }
        assert a.equals(List.of(1, 3, 5));

        List<Integer> b = new ArrayList<>(List.of(1, 2, 3, 4, 5, 6));
        b.removeIf(n -> n % 2 == 0);                                 // the shortest safe way
        assert b.equals(List.of(1, 3, 5));
        System.out.println("ok");
    }
}
```

**Follow-ups to expect**
- Does removing the second-to-last element avoid the exception? Accidentally yes (the loop ends first), which is why such bugs hide in tests.
- Is fail-fast a thread-safety guarantee? No. It only helps detect misuse.

WATCH: Do not catch `ConcurrentModificationException` to "handle" it. Fix the iteration.
SEE: JV2.9
READ: [ConcurrentModificationException Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ConcurrentModificationException.html)

### 8. ★★★ What is the difference between `Comparable` and `Comparator`, and what is the contract?
KEYWORDS: comparable, comparator, compareto, comparing, thenComparing, nullsFirst, consistent with equals
> **`Comparable` is the natural order inside the class (`compareTo`). `Comparator` is an order you pass from outside,** so you can have many, and it works for classes you cannot change.
> **The contract:** antisymmetric, transitive, and ideally consistent with `equals` (`compare(a, b) == 0` iff `a.equals(b)`), because sorted collections use the order, not `equals`, to identify elements.

Build comparators with the factory methods: `Comparator.comparing(Person::lastName).thenComparing(Person::firstName).thenComparingInt(Person::age).reversed()`. For nulls use `Comparator.nullsFirst(...)` or `nullsLast(...)`.

Never compare integers by subtraction (`a.x - b.x`): it overflows for large values and breaks the contract. Use `Integer.compare`. A broken comparator can make `Collections.sort` throw "Comparison method violates its general contract!".

```java run
import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;
import java.util.TreeSet;

public class Main {
    record Person(String last, String first, Integer age) { }

    public static void main(String[] args) {
        List<Person> people = new ArrayList<>(List.of(
                new Person("Smith", "Ann", 30), new Person("Smith", "Ann", null),
                new Person("Jones", "Bob", 41), new Person("Smith", "Al", 25)));
        people.sort(Comparator.comparing(Person::last)
                .thenComparing(Person::first)
                .thenComparing(Person::age, Comparator.nullsLast(Comparator.reverseOrder())));   // oldest first, null last
        assert people.get(0).last().equals("Jones");
        assert people.get(1).first().equals("Al");
        assert people.get(2).age() == 30 && people.get(3).age() == null;

        int a = Integer.MAX_VALUE;
        int b = -1;
        assert a - b < 0;                                           // subtraction overflows: wrong sign
        assert Integer.compare(a, b) > 0;                           // correct

        TreeSet<String> set = new TreeSet<>(String.CASE_INSENSITIVE_ORDER);
        set.add("Java");
        set.add("JAVA");                                            // the comparator says equal: dropped
        assert set.size() == 1;
        System.out.println("ok");
    }
}
```

**Follow-ups to expect**
- Which sort does `List.sort` use? A stable merge-based TimSort for objects.
- Can a comparator be inconsistent with `equals`? Yes, `BigDecimal` is the famous case (1.0 and 1.00), but then sorted sets behave differently from hash sets.

WATCH: Return `Integer.compare`, never `a - b`.
SEE: JV2.4, JV2.6
READ: [Comparator Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Comparator.html) · [Comparable Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Comparable.html)

### 9. ★★ What is the difference between `List.of`, `Collections.unmodifiableList` and `List.copyOf`?
KEYWORDS: immutable collections, List.of, unmodifiableList, copyOf, view, null elements
> **`List.of(...)` is a truly immutable list; it rejects `null` and has no backing list.** **`Collections.unmodifiableList(list)` is only a read-only view:** if someone changes the original list, the view changes too. **`List.copyOf(list)` is an immutable snapshot** (and returns the same object if it is already immutable).
> The same family exists for `Set.of`, `Map.of`, `Set.copyOf`, `Map.copyOf`.

Use an immutable copy at a boundary: constructors and getters that hold or return a collection. A getter that returns `unmodifiableList(internal)` lets the caller see later changes, which is often a surprise. `Set.of` and `Map.of` also reject duplicate elements and keys, and their iteration order is deliberately unspecified. Streams offer `Stream.toList()` (Java 16) which returns an unmodifiable list that allows nulls.

```java run
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<String> source = new ArrayList<>(List.of("a", "b"));
        List<String> view = Collections.unmodifiableList(source);
        List<String> snapshot = List.copyOf(source);
        source.add("c");
        assert view.size() == 3;                                     // the view follows the source
        assert snapshot.size() == 2;                                 // the snapshot does not
        try {
            snapshot.add("x");
            throw new AssertionError("immutable");
        } catch (UnsupportedOperationException expected) {
            // good
        }
        try {
            List.of("a", null);
            throw new AssertionError("null is rejected");
        } catch (NullPointerException expected) {
            // good
        }
        System.out.println("ok");
    }
}
```

**Follow-ups to expect**
- Is an immutable list of mutable objects immutable? Only shallowly.
- Why reject `null`? It avoids ambiguity and lets the implementation be compact and safe.

WATCH: `contains(null)` on `List.of(...)` throws `NullPointerException`.
SEE: JV2.7
READ: [Immutable collections: List.of](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/List.html)

### 10. ★★★ How do streams work: lazy evaluation, intermediate and terminal operations, short-circuiting?
KEYWORDS: stream, lazy evaluation, intermediate operation, terminal operation, short-circuit, pipeline, single use
> **A stream is a lazy pipeline.** Intermediate operations (`filter`, `map`, `sorted`) only describe the work; nothing runs until a terminal operation (`collect`, `count`, `findFirst`, `forEach`) pulls the elements through, one at a time.
> **Short-circuit operations (`limit`, `findFirst`, `anyMatch`) stop early.** A stream can be consumed only once, and `sorted` or `distinct` are stateful: they need to see many elements.

Elements flow through the whole pipeline one by one (vertical processing), which is why `peek` shows interleaved output. Because of that, `filter(...).map(...).findFirst()` on a huge source may touch only a few elements. A stream built from a source does not copy it, and the source should not change while the stream runs.

The pipeline below shows laziness: the `peek` counter stays at 3 because `findFirst` stops as soon as it has a match.

```java run
import java.util.List;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.stream.Stream;

public class Main {
    public static void main(String[] args) {
        AtomicInteger touched = new AtomicInteger();
        Stream<Integer> pipeline = List.of(1, 2, 3, 4, 5, 6).stream()
                .peek(x -> touched.incrementAndGet())
                .filter(x -> x % 3 == 0)
                .map(x -> x * 10);
        assert touched.get() == 0;                                   // nothing has run yet
        assert pipeline.findFirst().orElseThrow() == 30;
        assert touched.get() == 3;                                   // stopped after the first match

        Stream<Integer> once = Stream.of(1, 2);
        once.count();
        try {
            once.count();
            throw new AssertionError("a stream is single use");
        } catch (IllegalStateException expected) {
            // stream has already been operated upon or closed
        }
        System.out.println("ok");
    }
}
```

**Follow-ups to expect**
- Stream or loop? Streams for transformation and aggregation, loops for complex control flow, mutation and checked exceptions.
- What does `forEach` on a parallel stream guarantee? No order. Use `forEachOrdered` if you need it.
- Can lambdas have side effects? Avoid them: they must be non-interfering and, in parallel streams, stateless.

WATCH: Do not modify the source collection from inside the pipeline.
SEE: JV2.11, JV2.12
READ: [java.util.stream package summary](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/package-summary.html)

### 11. ★★★ Which collectors do you use most: `groupingBy`, `partitioningBy`, `toMap`, `teeing`?
KEYWORDS: collectors, groupingby, partitioningby, tomap, teeing, downstream collector, duplicate key
> **`groupingBy(classifier, downstream)` builds a `Map<K, List<T>>` (or any downstream result, such as `counting()` or `averagingInt`). `partitioningBy(predicate)` makes a map with the keys `true` and `false`. `toMap(key, value, merge)` builds a map, and throws `IllegalStateException` on a duplicate key unless you pass a merge function.** `teeing` runs two collectors over the same stream and combines the results.

Downstream collectors are what make `groupingBy` powerful: `groupingBy(Order::customer, summingInt(Order::amount))`, or `groupingBy(Order::customer, mapping(Order::id, toList()))`. Pass a map factory to get a `TreeMap`: `groupingBy(f, TreeMap::new, counting())`. `toMap` produces a `HashMap` with no ordering guarantee; use the four-argument form for a `LinkedHashMap`. `Collectors.toList()` gives no promise about mutability; `stream.toList()` returns an unmodifiable list.

```java run
import java.util.List;
import java.util.Map;
import java.util.stream.Collectors;

public class Main {
    record Order(String customer, int amount) { }

    public static void main(String[] args) {
        List<Order> orders = List.of(new Order("acme", 10), new Order("acme", 5), new Order("zed", 7));

        Map<String, Integer> total = orders.stream()
                .collect(Collectors.groupingBy(Order::customer, Collectors.summingInt(Order::amount)));
        assert total.get("acme") == 15 && total.get("zed") == 7;

        Map<Boolean, Long> bigOrSmall = orders.stream()
                .collect(Collectors.partitioningBy(o -> o.amount() >= 7, Collectors.counting()));
        assert bigOrSmall.get(true) == 2 && bigOrSmall.get(false) == 1;

        try {
            orders.stream().collect(Collectors.toMap(Order::customer, Order::amount));   // "acme" twice
            throw new AssertionError("duplicate key");
        } catch (IllegalStateException expected) {
            // Duplicate key acme
        }
        Map<String, Integer> merged = orders.stream()
                .collect(Collectors.toMap(Order::customer, Order::amount, Integer::sum));
        assert merged.equals(total);

        double average = orders.stream().collect(Collectors.teeing(
                Collectors.summingInt(Order::amount), Collectors.counting(), (sum, n) -> (double) sum / n));
        assert Math.abs(average - 22.0 / 3) < 1e-9;
        System.out.println("ok");
    }
}
```

**Follow-ups to expect**
- How do you get the top item per group? `groupingBy(f, maxBy(comparator))` returns `Optional` values; `collectingAndThen` unwraps them.
- How do you count distinct values per group? `mapping(f, toSet())` then size, with `collectingAndThen`.
- `toMap` or `groupingBy`? `toMap` when each key is unique or you can merge; `groupingBy` when a key has several values.

WATCH: `toMap` also throws a `NullPointerException` on a null value.
SEE: JV2.10, JV2.12
READ: [Collectors Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### 12. ★★★ When do parallel streams hurt?
KEYWORDS: parallel stream, common pool, forkjoinpool, boxing, stateful lambda, ordering, blocking
> **Parallel streams hurt on small data, cheap operations, boxed types, ordered or stateful operations, shared mutable state and blocking calls.** Splitting and merging cost more than the work. They all share the common `ForkJoinPool`, so one slow or blocking task stalls every other parallel stream and `CompletableFuture` in the JVM.
> Measure first. Use `parallel()` for large, CPU-bound, independent work on a good-to-split source (arrays, `ArrayList`, ranges).

Reasons in detail. (1) *Overhead*: splitting, scheduling and combining outweigh a few microseconds of work per element. (2) *Source*: `ArrayList` and arrays split well; `LinkedList` and `Stream.iterate` do not. (3) *Boxing*: `Stream<Integer>` allocates; use `IntStream`. (4) *Ordering*: `limit`, `findFirst` and `sorted` on an ordered parallel stream need coordination; `unordered()` can help. (5) *Shared state*: adding to an `ArrayList` from `forEach` is a data race. Collect with `collect` instead, which merges per-thread containers safely. (6) *Blocking I/O* inside the pipeline occupies the shared common pool. (7) *Container CPU limits*: with one CPU there is nothing to parallelise.

```java run
import java.util.List;
import java.util.stream.Collectors;
import java.util.stream.IntStream;

public class Main {
    public static void main(String[] args) {
        List<Integer> sequential = IntStream.range(0, 10_000).boxed().collect(Collectors.toList());
        List<Integer> parallel = IntStream.range(0, 10_000).parallel().boxed().collect(Collectors.toList());
        assert sequential.equals(parallel);                          // collect keeps encounter order and is thread-safe

        long sum = IntStream.rangeClosed(1, 1_000_000).parallel().asLongStream().sum();
        assert sum == 500_000_500_000L;                              // reduction with no shared state is safe
        System.out.println("ok");
    }
}
```

**Follow-ups to expect**
- How do you give a parallel stream its own pool? Submit the whole pipeline to a custom `ForkJoinPool`; it works in practice but is not a documented guarantee.
- Parallel stream or `CompletableFuture`? Streams for CPU-bound data parallelism; futures and an I/O executor (or virtual threads) for blocking calls.

WATCH: "Just add `.parallel()`" is the wrong reflex. Benchmark with JMH on realistic data.
SEE: JV2.10, JV2.11
READ: [Parallelism (Java Tutorials)](https://docs.oracle.com/javase/tutorial/collections/streams/parallelism.html)

### 13. ★★ How should you use `Optional`, and what should you avoid?
KEYWORDS: optional, orElse, orElseGet, map, null, return type, orElseThrow
> **Use `Optional` as a return type for "there may be no result".** Chain with `map`, `flatMap`, `filter`, finish with `orElseThrow`, `orElseGet` or `ifPresentOrElse`.
> **Do not use it for fields, method parameters or collections** (return an empty collection), and do not call `get()` without checking. `orElse(x)` always evaluates `x`; use `orElseGet(() -> x)` for anything expensive.

`Optional` makes absence visible in the type. It is not serialisable, and it adds an object, so it does not belong in entities or DTOs. `Optional.of(null)` throws; use `ofNullable`. The short `orElseThrow()` (Java 10) replaces `get()`.

**Follow-ups to expect**
- `orElse` or `orElseGet`? `orElse` builds its argument even when the value is present; `orElseGet` calls the supplier only when needed.
- Should a repository return `Optional`? Yes for single-result lookups. Spring Data does.

WATCH: `Optional<Optional<T>>` or `Optional<List<T>>` signals a design problem.
SEE: JV2.10
READ: [Optional Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Optional.html)

### 14. ★★ Why use `ArrayDeque` instead of `Stack` or `LinkedList`, and how does `PriorityQueue` work?
KEYWORDS: arraydeque, stack, deque, priorityqueue, heap, queue, lifo, fifo
> **`ArrayDeque` is the default stack and queue:** O(1) at both ends, no per-element node, no synchronisation, but it forbids `null`. `Stack` and `Vector` are old synchronised classes. **`PriorityQueue` is a binary heap:** `offer` and `poll` are O(log n), `peek` is O(1), and iteration order is not sorted.
> Give `PriorityQueue` a comparator for custom order; it is not thread-safe (use `PriorityBlockingQueue`).

Use `push`, `pop` and `peek` for a stack (`Deque` methods) and `offer`, `poll` for a queue. For the "k largest" pattern keep a min-heap of size k. A `PriorityQueue` does not support fast removal of an arbitrary element (O(n)), and elements with equal priority leave in no guaranteed order.

```java run
import java.util.ArrayDeque;
import java.util.Comparator;
import java.util.Deque;
import java.util.PriorityQueue;

public class Main {
    public static void main(String[] args) {
        Deque<Integer> stack = new ArrayDeque<>();
        stack.push(1);
        stack.push(2);
        assert stack.pop() == 2;                                     // last in, first out

        PriorityQueue<Integer> minHeap = new PriorityQueue<>();
        PriorityQueue<Integer> maxHeap = new PriorityQueue<>(Comparator.reverseOrder());
        for (int x : new int[] {5, 1, 4, 2}) {
            minHeap.offer(x);
            maxHeap.offer(x);
        }
        assert minHeap.poll() == 1 && maxHeap.poll() == 5;
        System.out.println("ok");
    }
}
```

**Follow-ups to expect**
- How do you get the three largest of a million numbers? A min-heap of size 3: O(n log 3).
- Is `PriorityQueue.toString()` sorted? No, it prints the heap array.

WATCH: `ArrayDeque.push(null)` throws `NullPointerException`.
SEE: JV2.1
READ: [ArrayDeque Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ArrayDeque.html) · [PriorityQueue Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/PriorityQueue.html)

### 15. ★ What are sequenced collections (Java 21)?
KEYWORDS: sequenced collections, getFirst, getLast, reversed, SequencedCollection, jep 431, linkedhashset
> **Java 21 added `SequencedCollection`, `SequencedSet` and `SequencedMap`** for collections with a defined encounter order. They give one API for the first and last element (`getFirst`, `getLast`, `addFirst`, `removeLast`) and a `reversed()` view. `List`, `Deque`, `LinkedHashSet`, `LinkedHashMap` and `SortedSet` implement them.

Before Java 21 the "last element" of a list was `list.get(list.size() - 1)`, of a `LinkedHashSet` an iteration to the end, and of a `Deque` `getLast`. Now they share a method. `reversed()` is a view, not a copy. Unmodifiable lists throw on `addFirst` and similar calls.

```java run
import java.util.LinkedHashSet;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<Integer> list = List.of(1, 2, 3);
        assert list.getFirst() == 1 && list.getLast() == 3;
        assert list.reversed().equals(List.of(3, 2, 1));
        LinkedHashSet<String> set = new LinkedHashSet<>(List.of("x", "y", "z"));
        assert set.getLast().equals("z");
        assert List.copyOf(set.reversed()).equals(List.of("z", "y", "x"));
        System.out.println("ok");
    }
}
```

**Follow-ups to expect**
- Does `HashSet` implement it? No, it has no defined order.
- Compatibility? Existing code compiles; a custom class that already declares `reversed()` with a different return type can clash.

WATCH: `getFirst()` on an empty list throws `NoSuchElementException`.
SEE: JV2.1
READ: [JEP 431: Sequenced Collections](https://openjdk.org/jeps/431)

## Practice
**Exercise 1: break a HashMap on purpose (20 minutes).** Write a key class with a mutable field, put it in a `HashMap` and a `HashSet`, mutate it, and show what `get`, `contains`, `size` and iteration return. Then fix it with an immutable record. Done when you can explain each result from the bucket index.

**Exercise 2: top three per group (30 minutes).** Given a list of orders, print the three largest orders per customer using `groupingBy`, a downstream `collectingAndThen` and a size-3 `PriorityQueue`. Done when you can do it once with streams and once with plain loops and say which you prefer.

**Exercise 3: cost table from memory (15 minutes).** On paper, write the cost of get, add and remove for `ArrayList`, `LinkedList`, `ArrayDeque`, `HashMap`, `TreeMap`, `PriorityQueue`. Check with the Javadoc. Done when you have no mistakes twice in a row.

## Further reading
- [Collections Framework Overview](https://docs.oracle.com/en/java/javase/25/core/java-collections-framework.html) - the official map of interfaces and implementations
- [Lesson: Collections (Java Tutorials)](https://docs.oracle.com/javase/tutorial/collections/index.html) - interfaces, implementations, algorithms and streams
- [java.util.stream package summary](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/package-summary.html) - laziness, non-interference and reduction rules
- [HashMap Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/HashMap.html) - capacity, load factor and the performance contract
- [JEP 431: Sequenced Collections](https://openjdk.org/jeps/431) - the Java 21 additions
- [Collectors Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html) - every collector with examples
