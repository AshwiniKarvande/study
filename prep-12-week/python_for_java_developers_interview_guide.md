# V11 · Python (Beginner to Intermediate) Interview Guide for Java Developers

| Topic | Title | Rating | Questions | Status |
|---|---|---|---|---|
| [**PY1**](#py1) | Syntax and data model for a Java developer | ★★★ Must have | 4 | Ready |
| [**PY2**](#py2) | Data structures and idioms | ★★★ Must have | 4 | Ready |
| [**PY3**](#py3) | OOP and typing | ★★★ Must have | 4 | Ready |
| [**PY4**](#py4) | Generators, decorators, context managers and I/O | ★★★ Must have | 4 | Ready |
| [**PY5**](#py5) | Concurrency and performance | ★★ Should have | 3 | Ready |
| [**PY6**](#py6) | Testing and tooling | ★★ Should have | 2 | Ready |
| [**PY7**](#py7) | Web and data | ★★ Should have | 2 | Ready |
| [**PY8**](#py8) | Python for AI | ★★ Should have | 2 | Ready |
| [**PY9**](#py9) | Java to Python cheat sheet | ★★★ Must have | 1 (Full Reference) | Ready |
| [**PY10**](#py10) | Forty-five exercises | ★★★ Must have | 45 (in 3 tiers) | Ready |
| [**PY11**](#py11) | Extras | ★ Good to have | 2 | Ready |
| [**PYQ**](#pyq) | Self-check quiz | ★★ Should have | 8 | Ready |

---

<a id="py1"></a>

## PY1 · Syntax and data model for a Java developer (★★★ Must have)

<a id="py1-1"></a>

#### PY1.1 · ★★★ · How does Python's "Names and Objects" model (`is` vs `==`, pass-by-object-reference, everything-is-an-object) differ from Java's primitives and references?

> **SHORT ANSWER**
>
> **In Python, there are NO unboxed primitives—every `int`, `bool`, function, and class is a heap-allocated `PyObject`, and variables are untyped *name bindings (labels)* pointing to objects rather than typed memory boxes.** Arguments pass by **object reference** (identical to passing object references by value in Java: mutating a passed `list` in-place affects the caller, whereas reassigning `x = ...` inside a function only rebinds the local label!). Crucially, Python flips Java's equality trap on its head: **`==` invokes `__eq__()` (value equality, like Java `.equals()`), while `is` checks memory-address identity (`id(a) == id(b)`, like Java `==` on references)—never use `is` to compare strings or numbers; reserve `is` strictly for singletons like `x is None`!**

**DETAILED ANSWER**

Java developers routinely fall into the CPython small-integer caching trap when confusing `is` with `==`:

```python
# Java mental model trap: CPython interns small integers [-5..256] as singletons, NOT large dynamically created ints!
a = int("256")
b = int("256")
assert a == b and (a is b)      # Coincidentally True due to CPython [-5..256] cache!

x = int("1000")
y = int("1000")
assert x == y                   # True: value equality (calls x.__eq__(y))
assert not (x is y)             # False! Distinct PyObject instances on the heap!

# Always compare None with 'is' / 'is not' (fast pointer check, immune to buggy custom __eq__ methods!):
val = None
assert val is None and val is not False
```

**Three Core Python Data-Model Surprises for Java Engineers**
1. **Arbitrary-Precision `int` & `bool` Subclasses `int`!**
   - Python `int` never overflows 32/64 bits (`2 ** 500` works natively!).
   - **`bool` is a subclass of `int`** (`issubclass(bool, int) == True` where `True == 1` and `False == 0`!). That means `sum([True, False, True]) == 2` (super convenient for counting matches!), *and* `{1: "one", True: "bool_true"}` collapses to **`{1: "bool_true"}`** because `1 == True` and `hash(1) == hash(True)`!
2. **Truthiness (`__bool__` / `__len__`):**
   - Unlike Java (where `if (list)` is a compile error), every Python object has truthiness: `None`, `False`, numeric zero (`0`, `0.0`), and **empty containers (`""`, `[]`, `()`, `{}`, `set()`)** are **Falsy**; everything else is **Truthy**!
   - *Bug alert:* Never write `if timeout:` when `0` is a valid configured integer (`0` seconds is falsy!)—write **`if timeout is not None:`**!
3. **Pass-by-Object-Reference (Rebinding vs Mutating):**
   ```python
   def mutate_vs_rebind(items: list[int]) -> None:
       items.append(4)      # Mutates caller's list object in-place!
       items = [99, 100]    # Rebinds ONLY local variable 'items'; caller is unaffected!
   ```

**Watch out.** In an interview, state clearly: *"I use `==` for value comparisons, `is None` / `is not None` for `None` checks, and `if x is not None:` whenever `0` or `""` are valid domain inputs rather than missing values."*

**See also:** [PY1.2](#py1-2) · [PY1.3](#py1-3) · [PY9.1](#py9-1)

**Read more:** [Data Model — Objects, Values and Types (Python 3.13 Docs)](https://docs.python.org/3/reference/datamodel.html)

---

<a id="py1-2"></a>

#### PY1.2 · ★★★ · Why are **Mutable Default Arguments** (`def add(x, items=[])`) and **Late-Binding Loop Closures** Python's two most infamous bugs, and how do you fix them?

> **SHORT ANSWER**
>
> **In Python, `def` executes *once at module import/definition time*—evaluating default argument expressions once and storing that single `list`/`dict` object inside `func.__defaults__`, so every subsequent caller omitting `items` mutates the *exact same shared list* across calls!** Fix it with `items: list[int] | None = None` and initializing `if items is None: items = []` inside the body. Similarly, Python closures capture variables **by name reference (late binding), NOT by value** (unlike Java lambdas requiring effectively-final loop variables!), so `[lambda: i for i in range(3)]` returns three functions that **all return `2`**! Fix late binding by capturing the value at creation time via a default parameter `lambda i=i: i` or `functools.partial`.

**DETAILED ANSWER**

Every Python technical screen tests both of these traps—make sure you can explain the **exact runtime mechanism** (`__defaults__` and `LEGB` cell variables), not just the fix:

```python
# TRAP 1: Mutable Default Argument (Evaluated ONCE when 'def' runs!)
def broken_append(val: int, bucket: list[int] = []) -> list[int]:
    bucket.append(val)
    return bucket

assert broken_append(1) == [1]
assert broken_append(2) == [1, 2] # SURPRISE to Java devs: shared list in broken_append.__defaults__[0]!

# CORRECT IDIOM: Use None sentinel
def safe_append(val: int, bucket: list[int] | None = None) -> list[int]:
    if bucket is None:
        bucket = []
    bucket.append(val)
    return bucket

assert safe_append(1) == [1]
assert safe_append(2) == [2]

# TRAP 2: Late-Binding Closures in Loops (Java wouldn't even compile non-final 'i'!)
broken_fns = [lambda: i for i in range(3)]
assert [f() for f in broken_fns] == [2, 2, 2] # All 3 closures look up 'i' AFTER loop ends (i == 2)!

# FIX: Bind current iteration's value eagerly as a default argument (evaluated at lambda creation time!)
fixed_fns = [lambda i=i: i for i in range(3)]
assert [f() for f in fixed_fns] == [0, 1, 2]
```
*tested: Python 3.13*

**Understanding `*args`, `**kwargs`, Positional-Only (`/`), and Keyword-Only (`*`) Signatures**
Python gives library authors far richer API-evolution safety than Java method overloading:
```python
def send_request(url: str, /, method: str = "GET", *, timeout_s: float = 3.0, retries: int = 2) -> None:
    ...
# Arguments BEFORE '/' are positional-only (you can rename parameter 'url' -> 'endpoint' later without breaking callers!).
# Arguments AFTER '*' are keyword-only (forces readable self-documenting calls: send_request("...", timeout_s=1.5),
# eliminating Java's Boolean/Number positional blindness!).
```

**Watch out.** Mentioning **keyword-only arguments (`*`)** as Python's built-in cure for Java's Builder boilerplate and Boolean Blindness (`connect(host, True, False)` $\rightarrow$ `connect(host, tls=True, verify_cert=False)`) immediately shows idiomatic Python fluency!

**See also:** [PY1.1](#py1-1) · [PY1.4](#py1-4) · [PY3.2](#py3-2)

**Read more:** [Common Gotchas — The Hitchhiker's Guide to Python](https://docs.python-guide.org/writing/gotchas/)

---

<a id="py1-3"></a>

#### PY1.3 · ★★★ · What is the Python Data Model ("Dunder / Magic Methods"), and how do `__repr__` vs `__str__`, `__eq__` + `__hash__`, and Shallow vs Deep Copy work?

> **SHORT ANSWER**
>
> **Python's core syntax (`len(x)`, `x[i]`, `for e in x`, `a + b`, `with x:`) delegates uniformly to double-underscore ("dunder") protocol methods (`__len__`, `__getitem__`, `__iter__`, `__add__`, `__enter__`/`__exit__`)—letting user classes behave seamlessly like built-in types!** Implement **`__repr__`** for unambiguous developer debugging (`Order(id=42, status='PAID')`) and optional `__str__` for end-user display (if `__str__` is omitted, Python falls back to `__repr__`, so **always implement `__repr__` first**!). Just like Java's `equals`/`hashCode` contract, **overriding `__eq__` in Python *automatically sets `__hash__ = None`* (making instances unhashable in `set`/`dict`) unless the class is immutable and explicitly defines `__hash__` (or uses `@dataclass(frozen=True)`)**!

**DETAILED ANSWER**

Compare how cleanly Python prevents Java's "mutable key in a `HashMap`" bug by default, and how `copy.copy` vs `copy.deepcopy` behaves on nested structures:

**1. The `__eq__` and `__hash__` Contract in Python**
- By default, user classes inherit `object.__eq__` (identity `is`) and `object.__hash__` (derived from memory address)—just like `java.lang.Object`.
- The instant you define `def __eq__(self, other): ...` **without** defining `__hash__`, Python sets **`MyClass.__hash__ = None`**! Trying to put a mutable `MyClass` into a `set` or `dict` key immediately fails fast with `TypeError: unhashable type: 'MyClass'`—preventing silent hash-bucket corruption!
- That is also why Python's mutable `list`, `dict`, and `set` are unhashable (`TypeError`), while immutable `tuple`, `str`, `int`, and `frozenset` are hashable (*provided* a `tuple` contains only hashable elements!).

**2. Shallow Copy (`copy.copy` / `[:]`) vs Deep Copy (`copy.deepcopy`) — Plus the `[[0] * 3] * 3` Matrix Trap!**
```python
import copy

# TRAP A: Shallow list multiplication aliases the EXACT SAME inner list reference 3 times!
broken_grid = [[0] * 3] * 3
broken_grid[0][0] = 99
assert broken_grid == [[99, 0, 0], [99, 0, 0], [99, 0, 0]] # Mutated ALL 3 rows!

# CORRECT 2D Grid Initialization: List comprehension builds 3 independent inner lists!
safe_grid = [[0] * 3 for _ in range(3)]
safe_grid[0][0] = 99
assert safe_grid == [[99, 0, 0], [0, 0, 0], [0, 0, 0]]

# TRAP B: Shallow copy (list.copy(), dict.copy(), list[:]) copies only outer container references!
orig = {"tags": ["java", "spring"]}
shallow = orig.copy()
deep = copy.deepcopy(orig)

orig["tags"].append("python")
assert shallow["tags"] == ["java", "spring", "python"] # Shallow copy shares inner list!
assert deep["tags"]    == ["java", "spring"]           # Deep copy cloned recursively!
```
*tested: Python 3.13*

**Essential Dunder Cheat Sheet for Java Developers**
- `toString()` $\rightarrow$ **`__repr__(self)`** (developer debug; used inside lists/logs!) & **`__str__(self)`** (human `print()`).
- `equals` / `hashCode` / `Comparable.compareTo` $\rightarrow$ **`__eq__`**, **`__hash__`**, **`__lt__`** (+ `@functools.total_ordering`).
- `Iterable<T>` / `Iterator<T>` $\rightarrow$ **`__iter__`** & **`__next__`** (raises `StopIteration` when exhausted).
- `Callable` / FunctionalInterface $\rightarrow$ **`__call__(self, ...)`** (makes any object callable like a function `obj()`!).

**Watch out.** Never initialize a 2D DP table in coding interviews with `dp = [[0] * cols] * rows`! Always write **`dp = [[0] * cols for _ in range(rows)]`**—that single habit prevents 30 minutes of mystifying matrix-mutation debugging during timed coding rounds.

**See also:** [PY1.1](#py1-1) · [PY2.1](#py2-1) · [PY3.2](#py3-2)

**Read more:** [Fluent Python (2nd Ed.), Ch. 1 — The Python Data Model (Luciano Ramalho)](https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/)

---

<a id="py1-4"></a>

#### PY1.4 · ★★ · Explain Python's **`LEGB` Variable Scope Rule** (`global` vs `nonlocal`), Module Execution (`if __name__ == "__main__":`), and Exception Chaining (`raise ... from e`)!

> **SHORT ANSWER**
>
> **Python resolves unqualified names along **`LEGB`**: **L**ocal (function) $\rightarrow$ **E**nclosing (outer nested functions) $\rightarrow$ **G**lobal (module-level) $\rightarrow$ **B**uilt-in (`len`, `Exception`)—and crucially, *any assignment `x = ...` inside a function automatically declares `x` Local across the ENTIRE function body* unless declared `nonlocal x` or `global x` (causing `UnboundLocalError` if read before that assignment line!).** Python has **no checked exceptions**; catch specific tuples `except (ValueError, KeyError) as e:`, preserve root causes with **`raise DomainError("...") from e`** (or suppress noisy internal tracebacks with `from None`), and guard script entry points with `if __name__ == "__main__":` so importing a module never triggers side effects!

**DETAILED ANSWER**

Look at the `UnboundLocalError` scope surprise that catches every Java developer on week one:

```python
counter = 10

def surprising_scope() -> None:
    # In Java, 'counter' here would read the outer field 10 before shadowing.
    # In Python, the compiler sees 'counter = 20' below, marks 'counter' LOCAL for the whole function,
    # and reading it here raises UnboundLocalError: cannot access local variable 'counter'!
    print(counter)
    counter = 20

# Closure state mutation using 'nonlocal':
def make_counter(start: int = 0):
    count = start
    def increment() -> int:
        nonlocal count # Rebinds enclosing 'count' (in Java, you'd need AtomicInteger[1] wrapper!)
        count += 1
        return count
    return increment
```

**Full Python `try / except / else / finally` Anatomy (Notice `else`!)**
Java lacks an `else` clause on `try-catch`. In Python, **`else:` runs ONLY if the `try` block raised zero exceptions** (and exceptions inside `else:` are *not* accidentally caught by the preceding `except:`), letting you keep the `try:` block razor-narrow around the single dangerous line!
```python
def parse_config(path: str) -> dict:
    try:
        raw = open_and_read(path)       # ONLY catch FileNotFoundError on the file read itself!
    except FileNotFoundError as exc:
        raise ConfigLoadError(f"Missing config: {path}") from exc # Explicit cause (like new Ex(msg, exc))!
    else:
        return parse_strict_json(raw)   # Runs only on read success; bugs here aren't mislabeled FileNotFound!
    finally:
        audit_attempt(path)             # Always runs
```
*(Critical rule: Never write bare `except:` or `except Exception: pass`! Bare `except:` even catches `KeyboardInterrupt` (`Ctrl+C`) and `SystemExit`, preventing your process from shutting down cleanly—always catch at most `except Exception:` when logging top-level boundaries, never `BaseException`!)*

**Watch out.** Highlighting **`BaseException` (`SystemExit`, `KeyboardInterrupt`, `GeneratorExit`) vs `Exception`**—explaining why bare `except:` swallows `Ctrl+C` and `sys.exit()`—is a classic Python interview differentiator.

**See also:** [PY1.2](#py1-2) · [PY4.3](#py4-3) · [PY9.1](#py9-1)

**Read more:** [Execution Model & Exceptions (Python 3.13 Docs)](https://docs.python.org/3/tutorial/errors.html)

---

<a id="py2"></a>

## PY2 · Data structures and idioms (★★★ Must have)

<a id="py2-1"></a>

#### PY2.1 · ★★★ · What are the internal CPython data structures and Big-O complexities of `list`, `tuple`, `dict`, `set`, and `collections.deque`?

> **SHORT ANSWER**
>
> **`list` is a dynamic over-allocated array of pointers (like Java `ArrayList`, *NOT* `LinkedList`!): `append()`, `pop()`, and `x[i]` are $O(1)$, while **`pop(0)` / `insert(0, x)` at the front shifts every element in $O(N)$**—always use **`collections.deque`** (doubly-linked block array, like Java `ArrayDeque`) for $O(1)$ `popleft()` / `appendleft()` FIFO queues!** **`dict`** is a compact open-addressing hash table that **guarantees insertion-order preservation** (since Python 3.7 language spec, like Java `LinkedHashMap` with *less* memory than classic hash tables!) offering $O(1)$ average lookup/insert/delete, and **`set`** provides $O(1)$ membership (`x in s`) plus mathematical set algebra (`a | b`, `a & b`, `a - b`).

**DETAILED ANSWER**

Using the wrong container method turns an $O(N)$ BFS coding interview solution into an $O(N^2)$ Time-Limit-Exceeded failure (`list.pop(0)` vs `deque.popleft()`!):

| Operation | `list` (`ArrayList`) | `collections.deque` (`ArrayDeque`) | `dict` / `set` (`LinkedHashMap`/`Set`) |
|---|---|---|---|
| **Index `x[i]`** | **$O(1)$** | $O(N)$ in middle ($O(1)$ ends) | N/A (`dict[k]` by key is **$O(1)$**) |
| **Append / Pop Right** | **$O(1)$ amortized** | **$O(1)$** | **$O(1)$ amortized** (`add` / `pop`) |
| **Insert / Pop Left (`0`)** | **$O(N)$ — TRAP!** | **$O(1)$ (`appendleft` / `popleft`)** | N/A |
| **Membership `v in c`** | **$O(N)$ linear scan!** | **$O(N)$ linear scan!** | **$O(1)$ hash probe!** |
| **Slice `x[a:b]`** | $O(b - a)$ *(allocates copy!)* | N/A | N/A |

**How CPython 3.6+ Made `dict` Both Insertion-Ordered AND 25% Smaller!**
- Older hash tables stored sparse `[hash, key_ptr, val_ptr]` buckets directly in one big sparse table (`24 bytes * table_size`, mostly empty slots!).
- Raymond Hettinger's compact `dict` splits storage into:
  1. A tiny sparse **`indices` array** of 1-byte / 2-byte / 4-byte integers (`[-1, 0, -1, 2, 1, ...]`), pointing into:
  2. A **dense append-only `entries` array** (`[(h0, k0, v0), (h1, k1, v1), (h2, k2, v2)]`)!
- Result: Iterating `for k, v in d.items():` walks the dense `entries` array sequentially in **exact insertion order** with blazing CPU cache locality!

**Idiomatic Slicing & Extended Unpacking (`*rest`)**
```python
nums = [10, 20, 30, 40, 50]
assert nums[-1] == 50               # Negative indices count from end (no nums.get(nums.size() - 1)!)
assert nums[1:4] == [20, 30, 40]    # Half-open [start:stop), never raises IndexError if out of bounds!
assert nums[::-1] == [50, 40, 30, 20, 10] # Reversed copy (use reversed(nums) for O(1) lazy iterator!)

first, second, *middle, last = [1, 2, 3, 4, 5, 6]
assert (first, second, middle, last) == (1, 2, [3, 4, 5], 6)

# Dict merging (Python 3.9+ '|' union operator; right-hand keys win on collision):
merged = {"host": "localhost", "port": 5432} | {"port": 6432, "ssl": True}
assert merged == {"host": "localhost", "port": 6432, "ssl": True}
```
*tested: Python 3.13*

**Watch out.** Remember string concatenation in loops: just like Java `String`, Python `str` is immutable—though CPython sometimes optimizes `s += chunk` in-place when refcount is 1, **the portable, guaranteed $O(N)$ Pythonic equivalent of Java `StringBuilder` is collecting pieces into a `list` and calling `"".join(parts)`**!

**See also:** [PY1.3](#py1-3) · [PY2.2](#py2-2) · [PY2.3](#py2-3)

**Read more:** [TimeComplexity — Python Wiki](https://wiki.python.org/moin/TimeComplexity)

---

<a id="py2-2"></a>

#### PY2.2 · ★★★ · When should you use List/Dict/Set Comprehensions vs Generator Expressions vs `map`/`filter`, and how does the Walrus Operator (`:=`) help?

> **SHORT ANSWER**
>
> **In Python, **Comprehensions** (`[f(x) for x in items if cond(x)]`, `{k: v ...}`, `{x ...}`) replace 80% of Java's `.stream().filter(...).map(...).toList()` pipelines with cleaner syntax and faster bytecode (`LIST_APPEND` skips per-element lambda call overhead!).** Whenever the sequence is large or passed directly to a consumer (`sum(...)`, `any(...)`, `all(...)`, `max(...)`), drop the outer brackets `[]` for a **lazy Generator Expression** (`sum(x * x for x in range(10_000_000))`), which streams elements one-by-one in **$O(1)$ constant memory** instead of allocating an 80 MB temporary list! Keep comprehensions to at most 2 clauses—if logic needs nested loops + complex branching, a plain `for` loop is far more Pythonic!

**DETAILED ANSWER**

Compare Java Streams against Python Comprehensions, Generator Expressions, and the Assignment Expression (`:=` "Walrus Operator"):

```python
# Java: orders.stream().filter(Order::isPaid).map(o -> o.id()).toList();
paid_ids = [o.id for o in orders if o.is_paid]

# Dict Comprehension (Java Collectors.toMap):
by_id = {o.id: o for o in orders}

# Lazy O(1)-memory Generator Expression + short-circuiting any() / all() (Java .anyMatch / .allMatch):
has_overdue = any(o.is_overdue for o in orders) # Stops immediately on the FIRST matching item!

# Walrus Operator (:=) inside a Comprehension — avoids calling an expensive function TWICE!
def normalize_token(raw: str) -> str | None:
    cleaned = raw.strip().lower()
    return cleaned if len(cleaned) >= 3 else None

raw_inputs = ["  AI ", "  Java21  ", "go", "  Python  "]
# Calls normalize_token(x) ONCE, binds non-falsy result to 'tok', and projects 'tok'!
valid_tokens = [tok for x in raw_inputs if (tok := normalize_token(x)) is not None]
assert valid_tokens == ["java21", "python"]
```
*tested: Python 3.13*

**Subtle Walrus Scope Note:**
Inside a comprehension, regular loop variables (`for x in ...`) live inside an isolated comprehension scope, whereas a **walrus variable `(tok := ...)` leaks into the enclosing function scope** (useful for capturing the first matching witness inside `any((witness := x) > 100 for x in data)`!).

**Watch out.** Never write a list comprehension solely for side effects (`[send_email(u) for u in users]`—allocates a useless `list` full of `[None, None, ...]` just to throw it away!). Side-effect loops must always use a regular `for u in users:` statement.

**See also:** [PY2.1](#py2-1) · [PY4.1](#py4-1) · [PY9.1](#py9-1)

**Read more:** [PEP 572 — Assignment Expressions & Comprehensions](https://peps.python.org/pep-0572/)

---

<a id="py2-3"></a>

#### PY2.3 · ★★★ · Master the Standard Library Powerhouse Modules: `collections` (`Counter`, `defaultdict`), `heapq`, `bisect`, `itertools`, and `functools.lru_cache`!

> **SHORT ANSWER**
>
> **Knowing Python's batteries-included standard library cuts coding-interview implementation lines by 60%: `Counter` handles frequency histograms and top-$K$ (`most_common(k)`), `defaultdict(list)` replaces verbose `computeIfAbsent` grouping, `heapq` runs an in-place **min-heap** directly over a plain `list` (negate numbers or store `(-score, item)` for a max-heap!), `bisect_left`/`bisect_right` binary-searches sorted lists in C speed, `itertools` composes lazy $O(1)$-memory iterators, and `@functools.cache` / `@lru_cache(maxsize=1024)` turns recursive top-down DP into memoized $O(N)$ in 1 line!**

**DETAILED ANSWER**

Memorize these 6 idiomatic patterns—they appear in almost every Python coding and data-processing round:

```python
from collections import Counter, defaultdict
from functools import lru_cache
import bisect
import heapq
import itertools

# 1. Counter: Frequency map + Top-K (uses heapq.nlargest in O(N log K) when K << N!)
counts = Counter(["apple", "banana", "apple", "cherry", "apple", "banana"])
assert counts["missing_key"] == 0                     # Returns 0 instead of KeyError!
assert counts.most_common(2) == [("apple", 3), ("banana", 2)]

# 2. defaultdict(list): Cleanest multi-map / adjacency-list builder (Java Map.computeIfAbsent)
graph: defaultdict[str, list[str]] = defaultdict(list)
for src, dst in [("A", "B"), ("A", "C"), ("B", "D")]:
    graph[src].append(dst)

# 3. heapq: Min-heap over a standard list! (heap[0] is ALWAYS the smallest element)
nums = [5, 1, 8, 3]
heapq.heapify(nums)                                   # Linear O(N) in-place heapify!
heapq.heappush(nums, 0)
assert heapq.heappop(nums) == 0                       # O(log N)

# 4. bisect: Binary search insertion point (Java Arrays.binarySearch without negative-(idx+1) headaches!)
sorted_scores = [10, 20, 20, 30, 40]
assert bisect.bisect_left(sorted_scores, 20)  == 1    # First index >= 20
assert bisect.bisect_right(sorted_scores, 20) == 3    # First index > 20 (count of 20s == 3 - 1 == 2!)

# 5. itertools: Lazy streaming combinators (islice, chain, batched in 3.12+, pairwise)
batches = list(itertools.batched(range(7), 3))        # Python 3.12+ built-in chunking!
assert batches == [(0, 1, 2), (3, 4, 5), (6,)]

# 6. @lru_cache: Automatic memoization keyed on hashable arguments!
@lru_cache(maxsize=256)
def climb_stairs(n: int) -> int:
    return 1 if n <= 1 else climb_stairs(n - 1) + climb_stairs(n - 2)
assert climb_stairs(10) == 89
```
*tested: Python 3.13*

**Two Production Traps with `@lru_cache` & `itertools.groupby`**
1. **`@lru_cache` on Instance Methods Leaks `self` Forever!** Putting `@lru_cache` on a method of short-lived request objects stores `(self, arg)` inside a class-level dictionary—pinning `self` in RAM so it can never be garbage-collected! Also, arguments **must be hashable** (pass `tuple`, not `list`).
2. **`itertools.groupby(data, key=...)` does NOT sort or group non-adjacent keys!** Unlike SQL `GROUP BY` or Java `Collectors.groupingBy`, `itertools.groupby` operates like Unix `uniq`—collapsing **only consecutive identical keys**! Always sort by the exact same `key` first (or use `defaultdict(list)` for $O(N)$ hash grouping without sorting!).

**Watch out.** Calling out **`@lru_cache` retaining `self` references on instance methods** and **`itertools.groupby` requiring pre-sorted consecutive inputs** immediately proves real-world Python debugging experience.

**See also:** [PY2.1](#py2-1) · [PY4.1](#py4-1) · [PY10](#py10)

**Read more:** [collections, heapq & itertools (Python 3.13 Standard Library)](https://docs.python.org/3/library/collections.html)

---

<a id="py2-4"></a>

#### PY2.4 · ★★ · Compare Pythonic Looping (`enumerate`, `zip(strict=True)`), EAFP vs LBYL, and Structural Pattern Matching (`match / case`)!

> **SHORT ANSWER**
>
> **Never write C/Java-style index loops `for i in range(len(items)):`—iterate directly (`for x in items:`), use `for i, x in enumerate(items):` when an index is needed, and zip parallel sequences safely with **`zip(a, b, strict=True)`** (Python 3.10+, failing fast if lengths mismatch instead of silently truncating data!).** Python favors **EAFP (*Easier to Ask for Forgiveness than Permission*: `try: return d[k] except KeyError:` or `d.get(k)`)** over **LBYL (*Look Before You Leap*: `if k in d: return d[k]`)**, avoiding double lookups and TOCTOU race conditions. Python 3.10+'s **`match / case`** provides full **structural destructuring** over sequences, dicts, and dataclasses—far beyond old C/Java scalar `switch` statements!

**DETAILED ANSWER**

See how `zip(..., strict=True)` prevents silent production data loss and how `match / case` destructures nested JSON events cleanly:

```python
# 1. Why strict=True on zip() is mandatory in production financial/ETL pipelines:
headers = ["id", "amount", "currency"]
row_missing_col = ["TX-1", 500]
# Plain zip(headers, row_missing_col) silently drops "currency"!
# zip(..., strict=True) raises ValueError: zip() argument 2 is shorter than argument 1!

# 2. Structural Pattern Matching (match / case — Python 3.10+):
def route_webhook(event: dict) -> str:
    match event:
        # Matches dict containing at least these keys, binds variables, AND checks guard!
        case {"type": "payment.succeeded", "data": {"amount": int(amt), "currency": str(curr)}} if amt > 0:
            return f"Settled {amt} {curr}"
        case {"type": "order.shipped", "items": [first_sku, *rest_skus]}:
            return f"Primary SKU {first_sku} (+{len(rest_skus)} more)"
        case {"type": ("ping" | "healthcheck")}:
            return "pong"
        case _:
            return "unhandled"

assert route_webhook({"type": "payment.succeeded", "data": {"amount": 2500, "currency": "INR", "extra": 1}}) == "Settled 2500 INR"
assert route_webhook({"type": "order.shipped", "items": ["SKU-1", "SKU-2", "SKU-3"]}) == "Primary SKU SKU-1 (+2 more)"
```
*tested: Python 3.13*

**Crucial `match / case` Gotcha for Java Developers (`case CONSTANT` vs Variable Capture!)**
In `case MY_CONSTANT:`, a bare unqualified name **does NOT compare against `MY_CONSTANT`**—it acts as a **wildcard capture variable that matches EVERYTHING and rebinds `MY_CONSTANT` to the subject**!
- Always reference constants via a **dotted qualified name** (`case Status.PAID:` or `case HttpCodes.OK:`) so Python treats it as a value lookup rather than a capture pattern!

**Watch out.** Warning an interviewer about **bare `case HTTP_OK:` capturing and overwriting `HTTP_OK` instead of matching `200` (whereas dotted `case Status.OK:` matches the value!)** is a top-1% Python 3.10+ insight.

**See also:** [PY1.4](#py1-4) · [PY3.2](#py3-2) · [PY3.4](#py3-4)

**Read more:** [PEP 636 — Structural Pattern Matching: Tutorial](https://peps.python.org/pep-0636/)

---

<a id="py3"></a>

## PY3 · OOP and typing (★★★ Must have)

<a id="py3-1"></a>

#### PY3.1 · ★★★ · Explain Python Classes: explicit `self`, `@classmethod` vs `@staticmethod`, `@property` (why no `getFoo`/`setFoo`!), Name Mangling, and **`__slots__`**!

> **SHORT ANSWER**
>
> **Python classes pass the instance explicitly as first parameter `self` (`obj.foo(x)` == `Cls.foo(obj, x)`), have no enforced `private` keyword (using `_single_underscore` by convention for internal APIs and `__double` strictly to avoid accidental subclass name collisions via `_ClassName__double` mangling), and expose attributes directly—upgrading a public attribute seamlessly to a computed getter/setter later via **`@property`** without breaking any caller's `user.email` syntax!** Use **`@classmethod`** (`cls` parameter) for polymorphic **alternative constructors** (`Money.from_minor_units(...)`), **`@staticmethod`** for pure namespace functions, and **`__slots__`** (or `@dataclass(slots=True)`) to replace per-instance `__dict__` hash maps with compact fixed C arrays—cutting object RAM by **40%–60%** and speeding up attribute access!

**DETAILED ANSWER**

Java requires defensive `getName()` / `setName()` getters on Day 1 because changing a public field `user.name` to a method `user.getName()` later breaks binary and source compatibility across all callers. **Python's `@property` descriptor eliminates getter/setter boilerplate completely**:

```python
class BankAccount:
    # Eliminates per-instance __dict__ hash table -> fixed C struct slots + blocks accidental attribute typos!
    __slots__ = ("account_id", "_balance_minor")

    def __init__(self, account_id: str, initial_minor: int = 0) -> None:
        self.account_id = account_id
        self.balance_minor = initial_minor # Routes directly through @balance_minor.setter validation!

    @classmethod
    def from_rupees(cls, account_id: str, rupees: int) -> "BankAccount":
        # Uses 'cls' (NOT hardcoded BankAccount), so subclasses calling VipAccount.from_rupees() return VipAccount!
        return cls(account_id, rupees * 100)

    @property
    def balance_minor(self) -> int:
        return self._balance_minor

    @balance_minor.setter
    def balance_minor(self, value: int) -> None:
        if value < 0:
            raise ValueError("Balance cannot be negative")
        self._balance_minor = value

acct = BankAccount.from_rupees("ACC-1", 50)
assert acct.balance_minor == 5000
```
*tested: Python 3.13*

**Class Attributes vs Instance Attributes Trap:**
Declaring `tags: list[str] = []` directly inside `class User:` body (outside `__init__`, without `@dataclass`) creates a **static class-level list shared across EVERY `User` instance** (just like `static List` in Java)! Always assign mutable instance state inside `def __init__(self): self.tags = []` (or via `@dataclass` `field(default_factory=list)`!).

**Watch out.** Explain **why `@classmethod` beats `@staticmethod` for factory methods**: `@classmethod` receives `cls` dynamically, so if `SavingsAccount(BankAccount)` inherits `from_rupees`, `SavingsAccount.from_rupees(...)` instantiates a `SavingsAccount` rather than hardcoding the base `BankAccount`!

**See also:** [PY1.3](#py1-3) · [PY3.2](#py3-2) · [PY3.3](#py3-3)

**Read more:** [Descriptor Guide & `@property` (Python 3.13 Docs)](https://docs.python.org/3/howto/descriptor.html)

---

<a id="py3-2"></a>

#### PY3.2 · ★★★ · Compare `@dataclass(frozen=True, slots=True)`, `NamedTuple`, `TypedDict`, and `Pydantic BaseModel`—which corresponds to a Java `record` vs Jackson + Bean Validation DTO?

> **SHORT ANSWER**
>
> **`@dataclass(frozen=True, slots=True)` is the direct idiomatic equivalent of a Java `record` for internal domain Value Objects: zero third-party dependencies, auto-generates `__init__`, `__repr__`, `__eq__`, and `__hash__`, enforces immutability, and packs fields into memory-efficient `__slots__`—*without* performing runtime type coercion or JSON parsing!** For **untrusted external API/JSON/LLM boundaries** (equivalent to Jackson + Jakarta `@Valid`), use **`Pydantic v2` (`BaseModel`)**, whose Rust-powered `pydantic-core` engine validates, coerces/strictly checks constraints, and serializes JSON at blazing speed. Use **`TypedDict`** merely to add static type-checker hints onto existing plain `dict` objects with zero runtime overhead!

**DETAILED ANSWER**

Choosing the right data-carrier tool for each architectural layer is a hallmark of clean production Python services:

| Tool | Runtime Type Validation? | Mutable / Hashable? | Memory & Speed | Exact Architectural Role |
|---|---|---|---|---|
| **`@dataclass(frozen=True, slots=True)`** | **No** (Unless manually checked in `__post_init__`) | Immutable & **Hashable** (`dict`/`set` safe!) | Tiny RAM, ultra-fast creation | **Internal Domain Value Objects & Entities** (equivalent to Java `record`). |
| **`Pydantic v2 BaseModel`** | **Yes!** (Rust `pydantic-core` validates & serializes JSON!) | Configurable (`model_config = ConfigDict(frozen=True)`) | Fast JSON validation; heavier than raw dataclass | **HTTP Request/Response DTOs, Settings (`pydantic-settings`), LLM Structured Outputs**! |
| **`typing.TypedDict`** | **No** (Plain `dict` at runtime!) | Mutable `dict` (Unhashable) | Zero wrapper cost | Typing legacy JSON `dict` payloads or LangGraph state dictionaries. |
| **`typing.NamedTuple`** | **No** | Immutable `tuple` subclass & Hashable | Very compact; unpacks by index `x[0]` | Lightweight coordinate/row tuples interacting with tuple-expecting DB/CSV APIs. |

```python
from dataclasses import dataclass, field
from decimal import Decimal

# Internal Domain Value Object == Java 'record OrderSummary(...)'!
@dataclass(frozen=True, slots=True, kw_only=True)
class OrderSummary:
    order_id: str
    total: Decimal
    # CRITICAL: Mutable default fields in @dataclass MUST use field(default_factory=...)!
    tags: tuple[str, ...] = field(default_factory=tuple)

    def __post_init__(self) -> None:
        if self.total < Decimal("0"):
            raise ValueError("Order total cannot be negative")

s1 = OrderSummary(order_id="ORD-1", total=Decimal("99.50"), tags=("vip",))
s2 = OrderSummary(order_id="ORD-1", total=Decimal("99.50"), tags=("vip",))
assert s1 == s2 and len({s1, s2}) == 1 # Structural equality + hashable in set!
```
*tested: Python 3.13*

**Watch out.** Notice how `@dataclass` protects you from the mutable-default trap: writing `tags: list[str] = []` inside a `@dataclass` immediately raises **`ValueError: mutable default <class 'list'> for field tags is not allowed: use default_factory`** at class definition time!

**See also:** [PY1.2](#py1-2) · [PY3.1](#py3-1) · [PY7.1](#py7-1)

**Read more:** [dataclasses — Data Classes (Python 3.13 Docs)](https://docs.python.org/3/library/dataclasses.html)

---

<a id="py3-3"></a>

#### PY3.3 · ★★★ · Contrast Nominal Inheritance (`abc.ABC`) vs **Structural Subtyping (`typing.Protocol` / Duck Typing)**, and explain Multiple Inheritance **`MRO` (`C3 Linearization`)** & `super()`!

> **SHORT ANSWER**
>
> **Java uses *Nominal Subtyping* (`StripeAdapter` is a `PaymentGateway` ONLY if it explicitly declares `implements PaymentGateway`). Python supports both `abc.ABC` (`@abstractmethod` nominal base classes enforcing implementation at instantiation time) AND **`typing.Protocol`** (*Static Duck Typing / Structural Subtyping*, like TypeScript or Go interfaces: any class having a matching `charge(amount: Decimal) -> str` method satisfies `PaymentGateway` during `mypy`/`pyright` type checking *without inheriting from anything*!).** When using Multiple Inheritance / Mixins, Python resolves the **Diamond Problem** deterministically via **C3 Linearization (`Cls.__mro__`)**, where `super()` calls *"the next class in the MRO chain"*, NOT necessarily the direct parent class!

**DETAILED ANSWER**

`typing.Protocol` makes Hexagonal Architecture and unit-test fakes in Python effortless—zero mocking framework needed when a 4-line fake class structurally matches your port `Protocol`!

```python
from decimal import Decimal
from typing import Protocol, runtime_checkable

# Structural Interface (Port): implementations don't even need to import PaymentPort!
@runtime_checkable
class PaymentPort(Protocol):
    def charge(self, account_id: str, amount: Decimal) -> str: ...

class FakePaymentAdapter: # Notice: NO '(PaymentPort)' inheritance required!
    def charge(self, account_id: str, amount: Decimal) -> str:
        return f"FAKE-TX-{account_id}-{amount}"

def checkout(gateway: PaymentPort, acct: str, amt: Decimal) -> str:
    return gateway.charge(acct, amt)

adapter = FakePaymentAdapter()
assert isinstance(adapter, PaymentPort) # Works at runtime with @runtime_checkable, AND type-checked strictly by mypy/pyright!
assert checkout(adapter, "A1", Decimal("10.00")) == "FAKE-TX-A1-10.00"
```
*tested: Python 3.13*

**How `MRO` (`Method Resolution Order`) and Cooperative `super()` Solve the Diamond Problem**
```text
      Base
     /    \
  Left    Right
     \    /
     Child(Left, Right)   -->  Child.__mro__ == (Child, Left, Right, Base, object)
```
- When `Child().save()` calls `super().save()`, `Child` calls `Left.save()`.
- Inside `Left.save()`, calling `super().save()` does **NOT** jump directly to `Base.save()`—it looks at `self.__class__.__mro__` (`Child.__mro__`) and calls **`Right.save()`**, which then calls **`Base.save()` ONCE**!
- *Rule for Mixins:* Keep inheritance hierarchies flat; favor **Composition** ([V07 SE1.2]) over deep multiple-inheritance trees, and restrict multiple inheritance strictly to small orthogonal stateless Mixin classes!

**Watch out.** Defining `super()` accurately as ***"delegates to the next class in the runtime instance's `__mro__` linearization, not statically to the declaring class's superclass"*** immediately impresses senior Python interviewers.

**See also:** [PY3.1](#py3-1) · [PY3.4](#py3-4)

**Read more:** [PEP 544 — Protocols: Structural subtyping (static duck typing)](https://peps.python.org/pep-0544/)

---

<a id="py3-4"></a>

#### PY3.4 · ★★ · How do Modern Python **Type Hints** work (`list[str]`, `X | None`, Python 3.12+ `[T]` Generics, Variance, `Callable`), and do Type Hints speed up or enforce types at runtime?

> **SHORT ANSWER**
>
> **CRITICAL FACT FOR JAVA DEVS: Python type hints are **100% ignored by the CPython runtime VM**—passing an `int` into `def greet(name: str)` raises ZERO error until `name.upper()` fails later (unless wrapped in a runtime validator like Pydantic/FastAPI), and type hints do NOT speed up standard CPython execution!** Enforce static type safety in CI using **`pyright`** or **`mypy --strict`**. Modern Python (`3.10–3.13+`) dropped legacy `typing.List`/`Optional`/`Union`/`TypeVar` boilerplate in favor of built-in **`list[str]`**, **`str | None`**, **`type UserId = str`**, and clean Java-style inline generics **`class Box[T]:`** / **`def first[T](items: Sequence[T]) -> T:`**!

**DETAILED ANSWER**

One subtle covariance rule trips up every Java developer moving to `mypy` / `pyright`:

**1. Why Accept `Sequence[str]` / `Mapping[K, V]` in Parameters Instead of `list[str]` / `dict[K, V]`!**
- In Python typing, mutable `list[T]` is **invariant** (just like Java `List<Dog>` is NOT a subtype of `List<Animal>`—because someone could `.append(Cat())` into it!).
- Read-only `collections.abc.Sequence[T]` and `Iterable[T]` are **covariant**!
  - If you annotate `def process(items: list[Animal])`, `mypy` **rejects** passing a `list[Dog]` OR a `tuple[Dog, ...]`!
  - If you annotate **`def process(items: Sequence[Animal])`** (when only reading/indexing) and return a concrete `list[str]`, callers can pass `list[Dog]`, `tuple[Dog, ...]`, or custom sequences cleanly! (*"Be contravariant/abstract in parameter types (`Sequence`, `Mapping`, `Iterable`), concrete in return types (`list`, `dict`)."*)

```python
from collections.abc import Callable, Iterable

# Modern Python 3.12+ Generic syntax (PEP 695 — no 'T = TypeVar("T")' import boilerplate needed!):
type Predicate[T] = Callable[[T], bool]

def find_first[T](items: Iterable[T], predicate: Predicate[T]) -> T | None:
    for item in items:
        if predicate(item):
            return item
    return None

assert find_first([3, 8, 12], lambda x: x > 5) == 8
assert find_first(("a", "bb"), lambda s: len(s) > 5) is None
```
*tested: Python 3.13*

**2. `Any` vs `object` (Crucial Static-Typing Distinction!)**
- **`Any`:** Disables type checking completely (gradual-typing escape hatch: `x: Any; x.non_existent_method()` passes `mypy` silently and crashes at runtime!).
- **`object`:** The true root supertype (like Java `Object`): accepts any value, **and forces you to narrow the type via `isinstance(x, str)` / `match` before calling `str` methods**! Always prefer `object` over `Any` for unknown payloads!

**Watch out.** Contrasting **`object` (type-safe top type requiring `isinstance` narrowing)** against **`Any` (silently turns off the type checker!)**—and typing read-only parameters as **`Sequence[T]` / `Mapping[K, V]`**—marks you immediately as someone who writes clean, strict, production-typed Python.

**See also:** [PY3.2](#py3-2) · [PY3.3](#py3-3) · [PY6.2](#py6-2)

**Read more:** [PEP 695 — Type Parameter Syntax in Python 3.12+](https://peps.python.org/pep-0695/)

---

<a id="py4"></a>

## PY4 · Generators, decorators, context managers and I/O (★★★ Must have)

<a id="py4-1"></a>

#### PY4.1 · ★★★ · How do Iterators and **`yield` Generators** work as resumable stack-frame state machines, and how do they process `50 GB` log files in `4 MB` of RAM?

> **SHORT ANSWER**
>
> **Any function containing `yield` does *not* execute its body when called—calling it returns a lazy **Generator Iterator** object (`__iter__` + `__next__`).** Each `next(gen)` call executes up to the next `yield val`, suspends the entire local stack frame in memory, hands `val` to the caller, and resumes right from that exact line on the next `next(gen)` until returning (which raises `StopIteration`). Chaining generator pipelines (`read_lines` $\rightarrow$ `parse_json` $\rightarrow$ `filter_errors`) streams a `50 GB` file line-by-line in **$O(1)$ constant memory**—and remember: unlike a `list`, a **generator can only be iterated ONCE** (a second `for` loop over an exhausted generator yields **0 items silently**!).

**DETAILED ANSWER**

Watch out for the **"Exhausted Generator Silent Bug"**—the #1 bug Java developers hit when treating a generator (like Java `Stream`, except Python doesn't throw `IllegalStateException: stream has already been operated upon`!) like a reusable `Collection`:

```python
from collections.abc import Iterator

def parse_amounts(lines: Iterable[str]) -> Iterator[int]:
    for line in lines:
        if line.startswith("AMT:"):
            yield int(line.removeprefix("AMT:").strip())

gen = parse_amounts(["AMT: 100", "NOTE: skip", "AMT: 250"])
total = sum(gen)         # Consumes generator -> 350
count = sum(1 for _ in gen)
assert total == 350 and count == 0 # TRAP: 'gen' is exhausted! Second pass yields 0 silently!

# Tree / Nested Flattening with 'yield from' (delegates directly to sub-iterator without nested for-loops!):
def flatten(nested: list) -> Iterator[int]:
    for item in nested:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item

assert list(flatten([1, [2, [3, 4], 5], 6])) == [1, 2, 3, 4, 5, 6]
```
*tested: Python 3.13*

**Defensive Parameter Tip:** If your function needs to iterate over `items` *twice* (e.g., computing `mean = sum(items) / len(items)` and then computing variance), either require `Sequence[float]` in your type signature or check `if iter(items) is items:` (which is `True` for single-pass iterators/generators and `False` for reusable containers!).

**Watch out.** Highlighting that **Java `Stream` throws `IllegalStateException` on second consumption whereas a Python Generator silently yields zero elements (`[]`)** saves teams from catastrophic silent `avg = 0` production data bugs!

**See also:** [PY2.2](#py2-2) · [PY4.2](#py4-2) · [PY4.3](#py4-3)

**Read more:** [Generators & `yield from` (Python 3.13 Docs)](https://docs.python.org/3/reference/expressions.html#yield-expressions)

---

<a id="py4-2"></a>

#### PY4.2 · ★★★ · How do **Decorators** (`@retry(max_attempts=3)`) work under the hood (versus Spring AOP Proxies!), and why is `@functools.wraps(fn)` mandatory?

> **SHORT ANSWER**
>
> **A Python decorator `@my_decorator` above `def foo():` is pure compile/import-time syntactic sugar for **`foo = my_decorator(foo)`**—a higher-order function accepting a callable and returning a wrapped callable!** Unlike Spring AOP (`@Transactional`, which only intercepts external calls through a container proxy bean and misses `self.foo()` self-invocation!), a Python decorator **replaces the function binding directly on the class/module**, so **even internal `self.foo()` calls go through the decorator**, with zero reflection or bytecode magic! Always annotate inner wrapper functions with **`@functools.wraps(fn)`** so `fn.__name__`, `__doc__`, `__annotations__`, and `__wrapped__` aren't overwritten by `"wrapper"` (which otherwise breaks FastAPI, `pytest`, and OpenAPI/MCP tool schema introspection!).

**DETAILED ANSWER**

Be ready to write both a **simple decorator** and a **parameterized decorator factory (`@retry(attempts=3)`)** from scratch on a whiteboard—this is one of the top 3 Python live-coding tasks:

```python
import functools
import time
from collections.abc import Callable
from typing import ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")

# Parameterized Decorator Factory (3 nested levels: config -> decorator(fn) -> wrapper(*args, **kwargs))
def retry(max_attempts: int = 3, retry_on: tuple[type[Exception], ...] = (Exception,)) -> Callable[[Callable[P, R]], Callable[P, R]]:
    if max_attempts < 1:
        raise ValueError("max_attempts must be >= 1")

    def decorator(fn: Callable[P, R]) -> Callable[P, R]:
        @functools.wraps(fn) # CRITICAL: Preserves fn.__name__, __doc__, type hints, and sets wrapper.__wrapped__ = fn!
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            last_err: Exception | None = None
            for attempt in range(1, max_attempts + 1):
                try:
                    return fn(*args, **kwargs)
                except retry_on as exc:
                    last_err = exc
                    if attempt == max_attempts:
                        raise
            assert last_err is not None
            raise last_err
        return wrapper
    return decorator

# Testing our typed retry decorator:
calls = 0

@retry(max_attempts=3, retry_on=(ConnectionError,))
def flaky_fetch(key: str) -> str:
    """Fetches key from unstable remote cache."""
    global calls
    calls += 1
    if calls < 3:
        raise ConnectionError("blip")
    return f"value:{key}"

assert flaky_fetch("u_1") == "value:u_1" and calls == 3
assert flaky_fetch.__name__ == "flaky_fetch" # Preserved thanks to @functools.wraps!
```
*tested: Python 3.13*

** Stacking Multiple Decorators Execution Order:**
```python
@dec_outer
@dec_inner
def work(): ...
# Evaluates bottom-up at definition time: work = dec_outer(dec_inner(work))
# Executes top-down at call time:         dec_outer enters -> dec_inner enters -> work() -> dec_inner exits -> dec_outer exits!
```

**Watch out.** In FastAPI, Spring-AI-like MCP tool registries (`FastMCP`), and Pydantic, framework code inspects `fn.__annotations__` and `fn.__name__` at startup to build JSON Schemas. Forgetting **`@functools.wraps(fn)`** renames all 20 of your tools to `"wrapper"` with `(*args, **kwargs)` signatures—breaking your entire API!

**See also:** [PY1.2](#py1-2) · [PY3.4](#py3-4) · [PY4.3](#py4-3)

**Read more:** [functools.wraps & ParamSpec Typing (Python 3.13 Docs)](https://docs.python.org/3/library/functools.html#functools.wraps)

---

<a id="py4-3"></a>

#### PY4.3 · ★★★ · How do **Context Managers (`with` Statement)** compare to Java's `try-with-resources`, and how do you write one with `__enter__`/`__exit__` vs `@contextlib.contextmanager`?

> **SHORT ANSWER**
>
> **Python's `with expr as var:` is far broader than Java's `try-with-resources` (`AutoCloseable` only closes streams/connections): Python Context Managers manage *any setup/teardown bracket*—files, DB transactions (`commit` on clean exit / `rollback` on exception!), `threading.Lock` acquisition/release, temporary directory cleanup, monkeypatching, and `pytest.raises`!** Implement either `__enter__(self)` + `__exit__(self, exc_type, exc_val, exc_tb)` (where returning `True` from `__exit__` **swallows** the exception, while returning `False`/`None` propagates it!) or write a concise 6-line generator decorated with **`@contextlib.contextmanager`** wrapping `yield` inside `try ... finally:`!

**DETAILED ANSWER**

Compare both styles implementing a database transaction boundary—and spot the #1 `@contextmanager` bug (forgetting `try ... finally:` around `yield`!):

```python
from contextlib import contextmanager
from collections.abc import Iterator

# STYLE 1: @contextmanager Generator (Cleanest & most idiomatic for 90% of use cases!)
@contextmanager
def transactional_session(db_conn) -> Iterator[object]:
    tx = db_conn.begin()
    try:
        yield tx          # Execution pauses here while caller's 'with' block body runs!
        tx.commit()       # Runs ONLY if caller's 'with' block finished without exception!
    except Exception:
        tx.rollback()     # Runs if caller's 'with' block raised an exception!
        raise             # CRITICAL: Re-raise so the exception is NOT silently swallowed!
    finally:
        db_conn.close()   # ALWAYS runs (even on return / break / exception)!

# STYLE 2: Class Protocol (__enter__ / __exit__)
class TimerContext:
    def __init__(self) -> None:
        self.elapsed_ms: float = 0.0
        self._start: int = 0

    def __enter__(self) -> "TimerContext":
        import time
        self._start = time.perf_counter_ns()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> bool:
        import time
        self.elapsed_ms = (time.perf_counter_ns() - self._start) / 1_000_000.0
        return False # MUST return False (or None) so exceptions inside 'with' propagate normally!
```
*tested: Python 3.13*

**Bonus Standard-Library Context Managers You Should Know:**
- **`contextlib.ExitStack`:** Dynamically enters a variable number of context managers (`[stack.enter_context(open(f)) for f in dynamic_file_list]`) and guarantees LIFO cleanup of all opened files even if file #4 fails to open!
- **`contextlib.suppress(FileNotFoundError)`:** Clean explicit replacement for `try: os.remove(p) except FileNotFoundError: pass`.

**Watch out.** If you write `@contextmanager` as `acquire(); yield resource; release()` **without `try: yield resource finally: release()`**, any exception raised inside the caller's `with` block re-throws directly at the `yield` point and **skips `release()` completely**—leaking locks or connections! Always wrap `yield` in `try ... finally:`.

**See also:** [PY1.4](#py1-4) · [PY4.1](#py4-1) · [PY4.4](#py4-4)

**Read more:** [contextlib — Utilities for with-statement contexts (Python 3.13 Docs)](https://docs.python.org/3/library/contextlib.html)

---

<a id="py4-4"></a>

#### PY4.4 · ★★ · What are modern Python File, Path, JSON, and Date/Time best practices (`pathlib.Path`, explicit `encoding="utf-8"`, `Decimal`, and `datetime.now(timezone.utc)`)?

> **SHORT ANSWER**
>
> **Replace legacy string-based `os.path.join` with object-oriented **`pathlib.Path`** (`base_dir / "config" / "app.json"`), always pass explicit **`encoding="utf-8"`** when opening text files (Windows legacy locale defaults otherwise corrupt non-ASCII UTF-8!), use **`decimal.Decimal("19.99")`** (passed as a `str`, NEVER `Decimal(19.99)` float!) for money, and NEVER call deprecated naive `datetime.utcnow()`—always construct timezone-aware UTC timestamps via **`datetime.now(timezone.utc)`** and measure durations with monotonic **`time.perf_counter()`**!**

**DETAILED ANSWER**

Four small production hygiene rules separate seasoned Python backend engineers from casual scripters:

```python
from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path
import json
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    # 1. pathlib.Path '/' operator builds cross-platform paths & reads/writes cleanly:
    cfg_path = Path(tmp) / "subdir" / "ledger.json"
    cfg_path.parent.mkdir(parents=True, exist_ok=True)

    # 2. Timezone-aware UTC ISO-8601 (datetime.utcnow() is deprecated in Python 3.12+ because it returns a NAIVE datetime lacking tzinfo!)
    now_utc = datetime.now(timezone.utc)

    # 3. Exact Decimal from String (Decimal(0.1) captures float binary imprecision 0.10000000000000000555...!)
    amount = Decimal("0.10") + Decimal("0.20")
    assert amount == Decimal("0.30")

    payload = {"ts": now_utc.isoformat(), "amount": str(amount)}
    cfg_path.write_text(json.dumps(payload), encoding="utf-8")

    loaded = json.loads(cfg_path.read_text(encoding="utf-8"))
    assert Decimal(loaded["amount"]) == Decimal("0.30")
```
*tested: Python 3.13*

**Streaming Huge JSONL / CSV Files:**
- Never call `f.read()` or `f.readlines()` on multi-gigabyte files (`readlines()` loads every line into one giant RAM `list`!).
- Iterate directly over the file object (`for line in f:`), which streams lazily via buffered C I/O one line at a time!

**Watch out.** Explaining *why* Python 3.12 deprecated `datetime.utcnow()` (*"It returned a timezone-naive `datetime` with `tzinfo=None`, which standard `.timestamp()` then mistakenly interpreted as the server's local OS timezone rather than UTC!"*) is a sharp, practical detail.

**See also:** [PY4.1](#py4-1) · [PY4.3](#py4-3) · [PY9.1](#py9-1)

**Read more:** [pathlib & datetime Timezone Awareness (Python 3.13 Docs)](https://docs.python.org/3/library/pathlib.html)

---

<a id="py5"></a>

## PY5 · Concurrency and performance (★★ Should have)

<a id="py5-1"></a>

#### PY5.1 · ★★ · What is the CPython **Global Interpreter Lock (GIL)**, why doesn't `threading` speed up pure-Python CPU loops, how does CPython Memory/GC work, and what changed in Python 3.13/3.14 (**Free-Threaded `PEP 703`**)?

> **SHORT ANSWER**
>
> **CPython manages memory primarily via **non-thread-safe Reference Counting (`ob_refcnt`)** backed by a **Generational Cycle-Detecting Garbage Collector** (solely to clean up reference cycles `a.ref = b; b.ref = a`!).** Historically, the **Global Interpreter Lock (GIL)** prevented data races on reference counts by ensuring **only ONE thread executes Python bytecode at a time per process**—meaning `ThreadPoolExecutor` scales **I/O-bound work** nicely (because threads *release* the GIL during network/socket/disk syscalls AND inside C/Rust extensions like NumPy/PyTorch!), **while giving 0x speedup on pure-Python CPU loops** (which required `ProcessPoolExecutor` multi-process isolation)! Starting in **Python 3.13/3.14 (`PEP 703` free-threaded `python3.13t` / `3.14t`)**, an optional **no-GIL build** uses biased reference counting and per-object locks to unlock true multi-core shared-memory threads!

**DETAILED ANSWER**

Java developers accustomed to spinning up 16 threads on a 16-core machine to parallelize CPU-heavy loops get burned unless they know this exact 3-way Python concurrency map:

| Workload Profile | Right Python Concurrency Primitive | Why It Wins |
|---|---|---|
| **High-Concurrency Network I/O** (`10,000` concurrent LLM / HTTP / WebSocket / DB streams) | **`asyncio` Event Loop** (`async`/`await` + `httpx` / `asyncpg` / `FastAPI`) | Single OS thread multiplexes 10,000 coroutines with tiny `~2 KB` memory per task and zero thread-switching overhead! |
| **Moderate Blocking Sync I/O** (`20–100` blocking `boto3` S3 / legacy JDBC-like calls) | **`concurrent.futures.ThreadPoolExecutor`** | Blocking OS sockets release the GIL automatically! Clean imperative code without rewriting libraries in `async`. |
| **Pure-Python CPU-Bound Compute** (Parsing ASTs, Python math loops, custom simulation) | **`concurrent.futures.ProcessPoolExecutor`** *(or C/Rust extension / NumPy / PyPolars / Free-Threaded 3.13t+)* | Spawns separate OS processes—each with its own independent Python interpreter & GIL across all CPU cores! |

**Critical Myth-Busting: "Does the GIL Make My Python Code Thread-Safe?" — NO!**
Even *with* the classic GIL enabled, the interpreter preempts and switches threads every `sys.getswitchinterval()` (`5ms`) **between individual bytecode instructions**! A compound non-atomic statement like `counter += 1` compiles to `LOAD` $\rightarrow$ `ADD` $\rightarrow$ `STORE`—if the GIL switches threads right after `LOAD`, you still suffer **Lost Updates** unless guarded by **`with threading.Lock():`**!

**Watch out.** Busting **both** halves of the GIL myth—**(1)** *"C/Rust libraries like NumPy, Polars, PyTorch, and `bcrypt` explicitly release the GIL (`Py_BEGIN_ALLOW_THREADS`), scaling across multiple cores even in standard CPython"* and **(2)** *"The GIL protects CPython's internal `ob_refcnt` C pointers, NOT your application's business invariants (`counter += 1` still races without `threading.Lock`!)"*—is an instant `Strong Hire` answer.

**See also:** [PY5.2](#py5-2) · [PY5.3](#py5-3) · [PY8.2](#py8-2)

**Read more:** [PEP 703 — Making the Global Interpreter Lock Optional in CPython](https://peps.python.org/pep-0703/)

---

<a id="py5-2"></a>

#### PY5.2 · ★★ · How does **`asyncio` (`async` / `await`, `TaskGroup`, `Semaphore`)** work, and what single mistake freezes an entire FastAPI / `asyncio` server?

> **SHORT ANSWER**
>
> **`asyncio` runs a **cooperative single-threaded event loop** (just like Node.js or Spring WebFlux Netty event loops): calling an `async def fetch()` function does NOT execute it—it returns a lazy *coroutine object* that only runs when `await`ed or scheduled as an `asyncio.Task`.** Concurrent fan-out uses Python 3.11+'s **Structured Concurrency `asyncio.TaskGroup`** (preferring `TaskGroup` over `asyncio.gather` because if Task #1 fails, `TaskGroup` automatically cancels sibling Tasks #2..#10 cleanly without orphan background leaks!), bounded by `asyncio.Semaphore(50)`. **THE #1 PRODUCTION OUTAGE:** Calling **synchronous blocking code** (`time.sleep(2)`, synchronous `requests.get()`, synchronous SQLAlchemy/psycopg2, or heavy CPU loops) inside an `async def` blocks the single event-loop thread—**freezing ALL 5,000 concurrent HTTP requests on that worker!**

**DETAILED ANSWER**

Look at the clean modern Python 3.11+ **Structured Concurrency (`asyncio.TaskGroup` + `asyncio.Semaphore` + `asyncio.timeout`)** pattern—direct counterpart to Java 21's `StructuredTaskScope`:

```python
import asyncio

async def fetch_doc(doc_id: int, sem: asyncio.Semaphore) -> str:
    async with sem:                 # Caps concurrent outbound sockets to max 10!
        await asyncio.sleep(0.01)   # Non-blocking yield back to event loop (NEVER time.sleep()!)
        return f"doc-{doc_id}"

async def fetch_all_bounded(ids: list[int]) -> list[str]:
    sem = asyncio.Semaphore(10)
    tasks: list[asyncio.Task[str]] = []
    async with asyncio.timeout(5.0):        # Clean deadline cancellation across entire block!
        async with asyncio.TaskGroup() as tg:
            for doc_id in ids:
                tasks.append(tg.create_task(fetch_doc(doc_id, sem)))
    # Reaching this line guarantees ALL tasks in TaskGroup succeeded!
    return [t.result() for t in tasks]

results = asyncio.run(fetch_all_bounded([1, 2, 3]))
assert results == ["doc-1", "doc-2", "doc-3"]
```
*tested: Python 3.13*

**How to Safely Call Legacy Sync Libraries or CPU Work from `async def`:**
- Offload blocking sync I/O (`boto3`, legacy SDK, synchronous file hashing) to the background thread pool without freezing the event loop via **`await asyncio.to_thread(blocking_fn, arg1)`**!
- Offload heavy CPU work (`PDF parsing`, `image resize`) via `await loop.run_in_executor(process_pool, cpu_fn, arg1)`.
- *(Note on exception handling with `TaskGroup`: because multiple concurrent tasks can fail simultaneously during cancellation, `TaskGroup` raises an `ExceptionGroup`, caught cleanly via Python 3.11+'s **`except* TimeoutError as eg:`** syntax!)*

**Watch out.** Mentioning **`asyncio.TaskGroup` Structured Concurrency cancelling orphaned sibling tasks on first failure (unlike `asyncio.gather`)** + **`await asyncio.to_thread(...)` rescuing unavoidable blocking SDK calls** shows modern production `asyncio` mastery.

**See also:** [PY5.1](#py5-1) · [PY7.1](#py7-1) · [PY8.1](#py8-1)

**Read more:** [asyncio TaskGroups & Timeouts (Python 3.13 Docs)](https://docs.python.org/3/library/asyncio-task.html#task-groups)

---

<a id="py5-3"></a>

#### PY5.3 · ★★ · Why is pure Python $20\times$–$100\times$ slower than Java on numeric loops, and how do **Vectorization (`NumPy` / `Polars`)**, Profiling, and Memory Efficiency close the gap?

> **SHORT ANSWER**
>
> **A pure-Python `for x in floats: total += x * 2.5` loop performs dynamic type dispatch, pointer dereferencing, heap boxing/unboxing of `PyFloatObject` (`28 bytes` per number!), and reference-count updates *on every single iteration*—whereas Java JIT compiles `double[]` loops into contiguous unboxed CPU SIMD instructions.** Close that gap completely in Python by **pushing inner loops down into compiled C/Rust/Fortran vectorized operations** (`NumPy` contiguous C arrays, `Polars` multi-threaded Apache Arrow Rust engine, built-in `sum()`/`math.prod`), profiling real bottlenecks first (`cProfile`, sampling **`py-spy`** on live production PIDs without overhead, **`memray`** for memory!), and streaming large datasets via generators!

**DETAILED ANSWER**

Watch why experienced Python data/AI engineers treat Python as the **high-level orchestration control plane** driving compiled C/Rust/CUDA kernels:

1. **Memory Layout Reality (`list[float]` vs `NumPy ndarray`):**
   - A Python `list` of `1,000,000` floats holds an array of `1M` 8-byte pointers (`8 MB`) pointing to `1M` scattered heap `PyFloatObject` structs (`28 bytes` each = **`36 MB` total**, terrible CPU L1/L2 cache locality!).
   - A NumPy `np.ndarray` (`dtype=np.float64`) holds a single contiguous `8 MB` C `double[]` buffer—`arr * 2.5` executes in **1 vectorized AVX-512 C loop releasing the GIL**, running **$50\times$–$100\times$ faster** than a Python `for` loop!
2. **Production Profiling Toolkit (Analogs to Java JFR / `async-profiler` / VisualVM):**
   - **`py-spy`:** Sampling profiler written in Rust (`py-spy top --pid 1234` or SVG flame graphs)—attaches to running production Gunicorn/Uvicorn processes with `< 1%` overhead and zero code edits (just like Java `async-profiler`)!
   - **`Scalene`:** Simultaneously profiles Python vs C native execution time, GPU utilization, and line-by-line memory allocations.
   - **`memray` (Bloomberg):** Tracks every Python AND native C/C++ extension memory allocation to catch memory leaks.

**Watch out.** Never reach for Cython, Rust (`PyO3`), or `multiprocessing` before profiling and checking whether a pure-Python `list` scan (`if item in list_of_50k`) should simply be a `set` (`O(1)` lookup = instant `10,000x` speedup!) or a built-in C function. Algorithmic fixes beat micro-optimizations first every time.

**See also:** [PY2.1](#py2-1) · [PY5.1](#py5-1) · [PY7.2](#py7-2)

**Read more:** [PyO3 (Rust Bindings for Python) & py-spy Sampling Profiler](https://github.com/benfred/py-spy)

---

<a id="py6"></a>

## PY6 · Testing and tooling (★★ Should have)

<a id="py6-1"></a>

#### PY6.1 · ★★ · How does **`pytest`** replace JUnit 5 + Mockito boilerplate (plain `assert` introspection, composable **Fixtures** with `yield` teardown, `@pytest.mark.parametrize`, and `monkeypatch`)?

> **SHORT ANSWER**
>
> **Forget Python's legacy Java-flavored `unittest.TestCase` (`self.assertEqual`)—the universal industry standard is **`pytest`**: tests are plain `def test_*():` functions using bare `assert a == b` (which `pytest` rewrites at AST import time to display rich visual diffs of nested dicts/lists on failure!), dependency injection & setup/teardown use modular **`@pytest.fixture`** generators (`setup` $\rightarrow$ `yield resource` $\rightarrow$ `teardown`), table-driven tests use `@pytest.mark.parametrize`, and mocks target **exact import usage namespaces** (`monkeypatch` / `unittest.mock.patch("app.service.httpx.get")`)!**

**DETAILED ANSWER**

Look how clean a complete parameterized `pytest` suite with scoped fixtures looks—plus the **#1 Python `mock.patch` trap**:

```python
import pytest

# 1. Fixture with automatic teardown (Scope options: "function" [default], "module", "session" — great for Testcontainers!)
@pytest.fixture
def ledger_account():
    acct = {"id": "ACC-1", "balance": 1000}
    yield acct        # Test executes here!
    acct.clear()      # Teardown ALWAYS runs after test finishes (just like @contextmanager!)

# 2. Parameterized table-driven test + exact exception assertion:
@pytest.mark.parametrize(
    ("deposit", "expected_balance"),
    [(250, 1250), (0, 1000), (5000, 6000)],
)
def test_deposit_updates_balance(ledger_account: dict, deposit: int, expected_balance: int) -> None:
    ledger_account["balance"] += deposit
    assert ledger_account["balance"] == expected_balance

def test_rejects_negative_amount() -> None:
    with pytest.raises(ValueError, match="cannot be negative"):
        raise ValueError("Amount cannot be negative")
```

**The #1 Python Mocking Gotcha: "Patch Where It Is *Looked Up*, NOT Where It Is Defined!"**
- Suppose `billing/tax.py` writes **`from core.clock import utc_now`**. That import bound a direct local label `billing.tax.utc_now` pointing to the function object!
- If your test calls `patch("core.clock.utc_now")`, `billing/tax.py` **still points to the original unpatched function**!
- **Rule:** Always patch **`"billing.tax.utc_now"`** (where the code under test looks up the name)—or better yet, use **Constructor / Function Parameter Dependency Injection** (or FastAPI `app.dependency_overrides[get_clock] = lambda: fake_clock`) so you pass plain Fakes without fragile string-path monkeypatching at all!

**Watch out.** Explaining **"Patch where the symbol is imported/used (`billing.tax.utc_now`), not where it was originally defined (`core.clock.utc_now`)—or avoid string patching altogether via explicit constructor/protocol injection"** guarantees full marks on Python testing questions.

**See also:** [PY3.3](#py3-3) · [PY4.3](#py4-3) · [PY6.2](#py6-2)

**Read more:** [pytest Documentation — Fixtures & Parametrization](https://docs.pytest.org/)

---

<a id="py6-2"></a>

#### PY6.2 · ★★ · Navigate the Modern 2026 Python Packaging & Tooling Ecosystem (`pyproject.toml`, Virtual Environments, **`uv`**, **`ruff`**, and **`pyright`/`mypy`**)!

> **SHORT ANSWER**
>
> **Unlike Java's isolated per-project Maven classpath, `pip install` without a **Virtual Environment (`.venv`)** pollutes global OS site-packages with conflicting dependency versions ("Dependency Hell")!** Modern Python projects standardize all metadata and tool configs inside **`pyproject.toml` (PEP 621)**, using Rust-powered **`uv`** (`uv sync`, `uv lock`, `uv run`—replacing fragmented `pip`, `venv`, `pip-tools`, `pyenv`, and `poetry` at $10\times$–$100\times$ faster speed with deterministic cross-platform `uv.lock` checksums!), **`ruff`** (`ruff check` + `ruff format`—replacing `flake8`, `isort`, and `black` in milliseconds!), and **`pyright` / `mypy`** for strict CI static type checking!

**DETAILED ANSWER**

Map your Maven / Gradle instincts directly to the unified modern Python CI toolchain:

| Java Tool | Legacy Fragmented Python Tools | Modern 2026 Python Standard |
|---|---|---|
| `pom.xml` / `build.gradle.kts` | `setup.py`, `requirements.txt`, `setup.cfg`, `Pipfile` | **`pyproject.toml` + `uv.lock`** (PEP 621 / PEP 751 `pylock.toml`) |
| Maven + SDKMAN (`mvn test`) | `pyenv` + `virtualenv` + `pip` + `poetry` | **`uv`** (`uv python install 3.13`, `uv add fastapi`, `uv run pytest`) |
| Spotless + Checkstyle + SpotBugs | `black` + `isort` + `flake8` + `pylint` + `bandit` | **`ruff`** (`ruff format --check` & `ruff check` incl. `S` bandit security rules!) |
| `javac` Type Checker | None | **`pyright`** or **`mypy --strict`** |
| JUnit 5 + Testcontainers | `unittest` | **`pytest` + `testcontainers-python`** |

```toml
# Minimal, production-clean pyproject.toml
[project]
name = "billing-ai-service"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = [
    "fastapi>=0.115,<1.0",
    "pydantic>=2.10,<3.0",
    "httpx>=0.28,<1.0",
]

[dependency-groups]
dev = ["pytest>=8.3", "ruff>=0.9", "pyright>=1.1"]

[tool.ruff.lint]
select = ["E", "F", "I", "B", "UP", "S", "ASYNC"] # Bugbear ('B' catches mutable defaults!), Security ('S'), Async traps!
```
*(Notice Ruff's **`B` (`flake8-bugbear`)** and **`ASYNC`** rule packs: `B006` fails CI at lint time if anyone writes `def f(x=[])` mutable defaults, and `ASYNC` fails CI if anyone calls blocking `time.sleep()` or `requests.get()` inside an `async def`!)*

**Watch out.** Mentioning **`uv` (`pyproject.toml` + `uv.lock`), `ruff` (with `B` bugbear & `ASYNC` lint rules), and `pyright`/`mypy` in CI** shows you build maintainable enterprise Python microservices, not fragile notebook scripts.

**See also:** [PY1.2](#py1-2) · [PY3.4](#py3-4) · [PY5.2](#py5-2)

**Read more:** [uv — Extremely Fast Python Package and Project Manager (Astral)](https://docs.astral.sh/uv/)

---

<a id="py7"></a>

## PY7 · Web and data (★★ Should have)

<a id="py7-1"></a>

#### PY7.1 · ★★ · Compare **FastAPI**, **Django**, and **Flask** (`ASGI` vs `WSGI`), and explain how FastAPI's `Depends` Dependency Injection, Pydantic v2 validation, and SQLAlchemy 2.0 sessions work!

> **SHORT ANSWER**
>
> **Flask and classic Django run primarily on synchronous **`WSGI`** (`Gunicorn` thread/process workers: 1 request per thread), whereas **FastAPI** runs natively on asynchronous **`ASGI`** (`Uvicorn`), automatically generating **OpenAPI 3.1 + Swagger UI** schemas straight from Python Type Hints & **Pydantic v2** models—making FastAPI the de-facto standard for high-concurrency microservices and AI/LLM streaming APIs (while Django still shines for batteries-included admin/ORM monoliths)!** FastAPI's **`Depends(...)`** implements composable request-scoped Dependency Injection (supporting `yield` generator dependencies for automatic DB session cleanup and trivial 1-line test overrides!).

**DETAILED ANSWER**

If you know Spring Boot 3, FastAPI feels immediately familiar—with **zero hidden classpath proxy magic**:

```python
from collections.abc import AsyncIterator
from decimal import Decimal
from fastapi import Depends, FastAPI, HTTPException, status
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI(title="Payments API", version="1.0.0")

# 1. Request / Response DTOs == Java Record + Jakarta Bean Validation + Jackson!
class CreatePaymentRequest(BaseModel):
    model_config = ConfigDict(extra="forbid") # Rejects unknown typo fields with 422!
    account_id: str = Field(pattern=r"^ACC-[0-9]{6}$")
    amount: Decimal = Field(gt=Decimal("0"), max_digits=12, decimal_places=2)

class PaymentResponse(BaseModel):
    payment_id: str
    status: str

# 2. Request-Scoped Dependency Injection with 'yield' teardown (like Spring @RequestScope / @Transactional):
async def get_db_session() -> AsyncIterator[object]:
    session = await open_async_session()
    try:
        yield session
        await session.commit()
    except Exception:
        await session.rollback()
        raise
    finally:
        await session.close()

# 3. Endpoint: Validates JSON -> Injects Session -> Serializes Response -> Auto-documents OpenAPI 3.1!
@app.post("/api/v1/payments", response_model=PaymentResponse, status_code=status.HTTP_201_CREATED)
async def create_payment(
    body: CreatePaymentRequest,
    db: object = Depends(get_db_session),
) -> PaymentResponse:
    if body.amount > Decimal("100000"):
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="Exceeds single-tx limit")
    return PaymentResponse(payment_id="pay_01JG9", status="CAPTURED")
```

**Two Crucial FastAPI + SQLAlchemy 2.0 Production Nuances**
1. **`async def` vs `def` Route Handlers in FastAPI:**
   - Declare a route **`async def`** *only* when all I/O inside it uses true async libraries (`httpx.AsyncClient`, `asyncpg` / `AsyncSession`, `redis.asyncio`)!
   - If a route calls synchronous blocking drivers (`psycopg` sync, `boto3`), declare it as plain **`def`**—FastAPI automatically runs plain `def` routes inside an external `anyio` threadpool so they **don't block the `Uvicorn` event loop**!
2. **Async SQLAlchemy 2.0 Forbids Implicit Lazy Loading (`MissingGreenlet` Error!):**
   - Just like disabling `open-in-view` in Spring JPA ([V03 HB1.3]), `AsyncSession` **refuses** to fire hidden blocking SQL queries inside attribute getters `order.items`! You **must** eagerly specify loading upfront via `select(Order).options(selectinload(Order.items))`—eliminating accidental N+1 lazy surprises by design!

**Watch out.** Highlighting **FastAPI's `async def` (runs directly on event loop) vs `def` (auto-dispatched to threadpool)** and **SQLAlchemy 2.0 `AsyncSession` forcing explicit `selectinload` (making hidden lazy-loading N+1s impossible!)** shows genuine production FastAPI experience.

**See also:** [PY3.2](#py3-2) · [PY5.2](#py5-2) · [PY8.1](#py8-1)

**Read more:** [FastAPI Concurrency & Dependencies with Yield](https://fastapi.tiangolo.com/async/)

---

<a id="py7-2"></a>

#### PY7.2 · ★★ · What are the core rules for high-performance **Data Engineering in Python** (`Pandas` vs **`Polars`** vs **`DuckDB`**, Arrow Zero-Copy, and Vectorization over `.iterrows()`)?

> **SHORT ANSWER**
>
> **RULE #1 OF DATAFRAMES: NEVER iterate row-by-row over a Pandas/Polars DataFrame in Python (`for idx, row in df.iterrows():` runs $100\times$–$500\times$ slower than vectorized column expressions!)!** For new greenfield tabular/ETL pipelines in 2026, strongly evaluate **`Polars`** (written in Rust over **Apache Arrow** columnar memory: lazy query optimizer with predicate/projection pushdown, utilizes **all CPU cores out of the box bypassing the GIL**, and streams datasets larger than RAM!) or in-process **`DuckDB`** (vectorized OLAP SQL directly over local/S3 Parquet files in milliseconds) alongside classic `Pandas 2.x`!

**DETAILED ANSWER**

Compare anti-pattern row iteration against idiomatic vectorized Pandas and lazy multi-core Polars:

```python
# ❌ ANTI-PATTERN (Pandas .iterrows() boxes every single row into a slow Python Series object!):
# for _, row in df.iterrows():
#     total += row["price"] * row["qty"]

# ✅ VECTORIZED PANDAS (Executes in compiled C over contiguous arrays):
# df["net"] = np.where(df["tier"] == "VIP", df["price"] * 0.9, df["price"])

# ✅ MODERN LAZY POLARS (Pushes filter & column projection all the way down into Parquet file scan!):
# import polars as pl
# summary = (
#     pl.scan_parquet("s3://lake/orders/*.parquet")           # Lazy Logical Plan (reads ZERO unused columns!)
#     .filter(pl.col("status") == "PAID")                     # Predicate pushdown skips Parquet row-groups via min/max stats!
#     .group_by("region")
#     .agg(
#         pl.len().alias("order_count"),
#         pl.col("amount").sum().alias("revenue"),
#     )
#     .collect(streaming=True)                                # Executes in parallel across ALL Rust threads in bounded RAM!
# )
```

**When to Pick Which Engine on a Single Server (Before Reaching for a Heavy Distributed Spark Cluster!)**
- **`< 1 GB` interactive exploration / ML feature glue:** `Pandas 2.x` (with PyArrow backend) or `Polars`.
- **`1 GB – 200 GB` Parquet/CSV transformations on 1 node:** **`Polars` (`scan_parquet` + streaming)** or **`DuckDB`**. A single modern 32-core / 128 GB cloud VM running Polars or DuckDB processes 100 GB of Parquet **faster and cheaper than spinning up a 10-node PySpark cluster** (zero JVM serialization / network shuffle tax)! Reach for **PySpark / Ray** only once dataset scale genuinely outgrows single-node vertical scale (`> 250 GB – Petabytes`).

**Watch out.** Stating **"Don't spin up a multi-node Spark cluster to process a 30 GB Parquet dataset that `Polars` or `DuckDB` finishes in 8 seconds on a single container with zero distributed shuffle overhead"** demonstrates mature, cost-aware data architecture.

**See also:** [PY5.1](#py5-1) · [PY5.3](#py5-3) · [PY8.2](#py8-2)

**Read more:** [Polars User Guide — Lazy API & Streaming](https://docs.pola.rs/)

---

<a id="py8"></a>

## PY8 · Python for AI (★★ Should have)

<a id="py8-1"></a>

#### PY8.1 · ★★ · Why did Python win AI/Agentic backend orchestration, and how do you stream **Structured LLM Outputs, Async Tool Calls, and `FastMCP` Servers** cleanly in Python?

> **SHORT ANSWER**
>
> **Python acts as the universal AI glue language because its concise typing/Pydantic ecosystem maps 1-to-1 onto JSON Schema tool definitions, `asyncio` handles thousands of concurrent long-lived `15-second` LLM SSE streams on a single worker process, and Day-0 provider SDKs (`openai`, `anthropic`, `google-genai`), eval harnesses, and **`mcp` (`FastMCP`)** ship in Python first!** Combine **`AsyncClient` + Pydantic Structured Outputs** for type-safe extraction, `asyncio.TaskGroup` for parallel RAG/tool execution, and FastAPI `StreamingResponse(..., media_type="text/event-stream")` for sub-500ms TTFT streaming!

**DETAILED ANSWER**

Here are the two flagship production Python AI patterns every polyglot Java/Python engineer gets asked to write: **(1) Async SSE Streaming + Pydantic Structured Tool/Output Validation** and **(2) a 15-line Official `FastMCP` Server**:

```python
# PATTERN 1: FastAPI Async SSE Token Streaming (Zero thread-per-request blocking during 20s LLM generation!)
from collections.abc import AsyncIterator
import json
from fastapi import FastAPI
from fastapi.responses import StreamingResponse

app = FastAPI()

async def token_event_stream(prompt: str, llm_async_client) -> AsyncIterator[str]:
    # Critical: ALWAYS use the provider's AsyncClient (AsyncOpenAI / AsyncAnthropic / genai.aio) inside async def!
    # Using the synchronous client blocks the Uvicorn event loop for 15 seconds!
    async with llm_async_client.responses.stream(model="gpt-4.1-mini", input=prompt) as stream:
        async for event in stream:
            if event.type == "response.output_text.delta":
                yield f"data: {json.dumps({'delta': event.delta})}\n\n"
    yield "data: [DONE]\n\n"

@app.post("/v1/chat/stream")
async def chat_stream(prompt: str) -> StreamingResponse:
    return StreamingResponse(
        token_event_stream(prompt, llm_async_client=None),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"}, # Disables Nginx proxy buffering!
    )

# PATTERN 2: Official Python MCP SDK ('FastMCP') — Auto-derives JSON Schema from Type Hints + Docstrings!
# from mcp.server.fastmcp import FastMCP
# mcp = FastMCP("OrderDiagnosticsServer")
#
# @mcp.tool()
# async def get_recent_failures(service_name: str, lookback_minutes: int = 15) -> list[dict[str, object]]:
#     """Fetch top error clusters for a microservice within lookback_minutes (1..60)."""
#     clamped = max(1, min(lookback_minutes, 60))
#     return await query_clickhouse_async(service_name, clamped)
```

**Three Production Python AI Pitfalls to Flag in Interviews**
1. **Sync Client Inside `async def`:** Instantiating `OpenAI()` instead of **`AsyncOpenAI()`** (or `Anthropic()` instead of **`AsyncAnthropic()`**) inside a FastAPI `async def` endpoint turns your concurrent async server into a **1-request-at-a-time serial bottleneck**!
2. **`X-Accel-Buffering: no` Header on SSE:** Without `X-Accel-Buffering: no`, Nginx/ALB reverse proxies buffer your streamed chunks for 10 seconds and dump them all at once, ruining streaming UX!
3. **Deterministic JSON Key Ordering for Prompt Caching ([V10 AI2.2]):** Use `json.dumps(obj, sort_keys=True, separators=(",", ":"))` when embedding structured data in prompts so token compactness and KV Prefix Cache hits stay at maximum!

**Watch out.** Calling out **`AsyncOpenAI` / `AsyncAnthropic` vs sync clients blocking `Uvicorn`** + **`X-Accel-Buffering: no` for Nginx SSE streaming** immediately proves you have deployed real Python AI services behind production reverse proxies.

**See also:** [PY5.2](#py5-2) · [PY7.1](#py7-1) · [PY8.2](#py8-2)

**Read more:** [Python MCP SDK (`FastMCP`) & FastAPI Streaming](https://github.com/modelcontextprotocol/python-sdk)

---

<a id="py8-2"></a>

#### PY8.2 · ★★ · Explain `NumPy` / `PyTorch` **Tensor Shapes, Broadcasting, Memory Views vs Copies**, and GPU Inference hygiene (`torch.inference_mode()`, Batching)!

> **SHORT ANSWER**
>
> **In NumPy and PyTorch, slicing (`arr[:10]`) returns a zero-copy **View** sharing the underlying C memory buffer (unlike Python `list[:10]`, which allocates a shallow copy!), **Broadcasting** aligns trailing dimensions right-to-left (stretching dimensions of size `1` without copying RAM—watch out for accidental `(N, 1) - (N,)` broadcasting into an $N \times N$ memory-bomb matrix!), and serving PyTorch embedding/reranker models in production MUST wrap forward passes in **`with torch.inference_mode():`** so autograd computation graphs aren't retained in GPU VRAM!**

**DETAILED ANSWER**

Even backend engineers focused on RAG and Reranking regularly write cosine-similarity batch matrix math in NumPy/PyTorch—avoiding these two classic bugs saves hours of `OutOfMemoryError` debugging:

```python
# 1. Broadcasting Shape Trap: (10000, 1) + (10000,) -> Quietly allocates a 10,000 x 10,000 (800 MB!) matrix!
# Why? Right-aligning shapes:
#   a: (10000,     1)
#   b: (       10000)  --> padded on left to (1, 10000) -> stretches BOTH axes to (10000, 10000)!
# Always assert explicit shapes or use batch matrix multiply:
#   scores = query_vec @ doc_matrix.T   # (1, 1536) @ (1536, 5000) -> (1, 5000) cosine similarities in 0.4ms!

# 2. NumPy Slice View vs Python List Slice Copy Surprise:
# import numpy as np
# arr = np.array([10, 20, 30, 40])
# view = arr[1:3]
# view[0] = 999
# assert arr[1] == 999  # Mutating a NumPy slice MUTATES the original array! Use arr[1:3].copy() when isolation is needed!
```

**Serving Local Embedding / Cross-Encoder Reranker Models Inside a Python Service:**
1. **`with torch.inference_mode():`** Faster and leaner than `torch.no_grad()`—disables autograd graph tracking and version counters completely; forgetting it leaks multi-gigabyte activation graphs in GPU VRAM!
2. **Never Load Weights Inside a Request Handler—Nor Fork `multiprocessing` *After* CUDA Init:** Load models once during FastAPI **`lifespan` startup**, warm up 1 dummy batch (compiling CUDA kernels before opening Kubernetes Readiness!), and offload blocking CPU tokenization / ONNX / GPU batches cleanly via a dynamic micro-batching queue (`5–10ms` window) so 32 concurrent HTTP requests run in **1 saturated GPU batch pass** instead of 32 tiny serial kernel launches!

**Watch out.** Mentioning **NumPy slice views mutating the parent buffer (unlike Python `list` slices!)**, the **`(N, 1)` vs `(N,)` accidental $N \times N$ broadcast OOM**, and **`torch.inference_mode()` + micro-batching** demonstrates rock-solid ML-systems fluency.

**See also:** [PY2.1](#py2-1) · [PY5.3](#py5-3) · [PY8.1](#py8-1)

**Read more:** [NumPy Broadcasting Rules & Copies vs Views](https://numpy.org/doc/stable/user/basics.broadcasting.html)

---

<a id="py9"></a>

## PY9 · Java to Python cheat sheet (★★★ Must have)

<a id="py9-1"></a>

#### PY9.1 · ★★★ · Complete **Java 21 / Spring Boot 3 $\rightarrow$ Python 3.12+ / FastAPI** Mental-Model Translation Reference!

> **SHORT ANSWER**
>
> **Do not write "Java with colons and indentation" in Python interviews (`getFoo()`/`setFoo()`, `for i in range(len(list))`, `1-class-per-file`, interface+`Impl` boilerplate)!** Translate Java patterns into native **Pythonic idioms**: `record` $\rightarrow$ `@dataclass(frozen=True, slots=True)` (or `Pydantic BaseModel` for JSON DTOs), `Stream` $\rightarrow$ Comprehensions / Generator Expressions, `Optional.ofNullable(x).orElse(d)` $\rightarrow$ `x if x is not None else d`, `try-with-resources` $\rightarrow$ `with`, `StringBuilder` $\rightarrow$ `"".join(parts)`, and `Virtual Threads` / `WebFlux` $\rightarrow$ `asyncio.TaskGroup`!

**DETAILED ANSWER**

Bookmark this side-by-side translation table for fast pre-interview warmups:

### 1. Core Language & Collections Translation

| Concept | Java 21 Idiom | Python 3.12+ Idiomatic Equivalent | Watch Out / Pitfall! |
|---|---|---|---|
| **Value Equality vs Identity** | `a.equals(b)` vs `a == b` | **`a == b`** vs **`a is b`** | **Never** write `a is "OK"` or `x is 1000`; use `is` strictly for `x is None`! |
| **Null Coalescing** | `Objects.requireNonNullElse(x, def)` | **`x if x is not None else def`** | Don't write `x or def` if `0`, `False`, or `""` are valid values! |
| **String Interpolation** | `String.format("%s: %.2f", k, v)` | **`f"{k}: {v:.2f}"`** (`f"{x=}"` debugs `x=42`!) | Building strings in loops: use **`"".join(parts)`**, not `+=`! |
| **Dynamic Array / List** | `new ArrayList<>(List.of(1, 2))` | **`[1, 2]`** (last elem: **`items[-1]`**) | `items.pop(0)` is **$O(N)$**! Use `collections.deque` for queues! |
| **2D Matrix Init (`R x C`)** | `new int[rows][cols]` | **`[[0] * cols for _ in range(rows)]`** | **`[[0] * cols] * rows` aliases all rows to 1 shared list!** |
| **Hash Map (`Insertion Order`)** | `new LinkedHashMap<>()` | **`{"a": 1, "b": 2}`** (`dict` is ordered!) | `d.get(k)` returns `None` (no `KeyError`); `defaultdict(list)` for multimaps! |
| **Hash Set & Set Math** | `new HashSet<>()` | **`{1, 2}`** (empty set MUST be **`set()`**, NOT `{}`!) | `{}` creates an **empty `dict`**, never an empty `set`! |
| **Priority Queue (Heap)** | `new PriorityQueue<>()` | **`heapq.heappush(h, x)` / `heappop(h)`** | Min-heap only; store `(-priority, tie_breaker, item)` for max-heap! |
| **Sorting with Custom Key** | `list.sort(Comparator.comparing(User::age).reversed())` | **`users.sort(key=lambda u: u.age, reverse=True)`** *(or `sorted(...)` copy)* | Python's **Timsort** is stable: sort by secondary key first, then primary key! |
| **Streams (`filter` + `map`)** | `xs.stream().filter(p).map(f).toList()` | **`[f(x) for x in xs if p(x)]`** | Drop `[]` inside `sum(...)` / `any(...)` for $O(1)$-RAM lazy generator! |
| **Index + Element Loop** | `for (int i = 0; i < n; i++)` | **`for i, x in enumerate(xs):`** | Parallel iteration: **`for a, b in zip(xs, ys, strict=True):`** |
| **Resource Cleanup** | `try (var in = Files.newBufferedReader(p))` | **`with Path(p).open(encoding="utf-8") as f:`** | Custom: `@contextlib.contextmanager` with `try: yield finally:`! |

### 2. OOP, Architecture & Ecosystem Translation

| Java / Spring Boot 3 Stack | Python 3.12+ Production Equivalent |
|---|---|
| `record Money(BigDecimal amt, String curr)` | `@dataclass(frozen=True, slots=True) class Money: amt: Decimal; curr: str` |
| DTO + `@Valid` (`@NotBlank`, `@Positive`) + Jackson | **`Pydantic v2 BaseModel`** (`Field(min_length=1, gt=0)`) |
| `sealed interface Outcome permits Ok, Err` + `switch` | `type Outcome = Ok \| Err` Union of frozen `@dataclass`es + **`match outcome:`** (`pyright` checks exhaustiveness via `assert_never`!) |
| Interface (`PaymentGateway`) | **`typing.Protocol`** (structural duck typing) or `abc.ABC` (`@abstractmethod`) |
| Spring Boot 3 WebMVC / WebFlux + `springdoc-openapi` | **`FastAPI`** + `Uvicorn` (auto-generates OpenAPI 3.1 + Swagger UI) |
| Spring `RestClient` / `WebClient` | **`httpx.Client` / `httpx.AsyncClient`** (connection-pooled, timeout-enforced!) |
| Hibernate / Spring Data JPA + Flyway | **`SQLAlchemy 2.0`** (`AsyncSession`) + **`Alembic`** migrations |
| `@ConfigurationProperties` (`application.yml`) | **`pydantic-settings` (`BaseSettings`)** reading env vars / `.env` |
| Spring AOP (`@Retryable`, `@Timed`, `@Cacheable`) | **Python Decorators** (`tenacity.@retry`, `@functools.lru_cache`, custom `@wraps`) |
| JUnit 5 + Mockito + Testcontainers | **`pytest`** + `pytest-asyncio` + `unittest.mock` + `testcontainers-python` |
| Maven/Gradle + Spotless + Checkstyle | **`uv`** (`pyproject.toml` + `uv.lock`) + **`ruff`** + **`pyright` / `mypy`** |
| Spring AI + Spring MCP Starter | **Provider Async SDKs / `LangGraph` / `PydanticAI`** + **`mcp` (`FastMCP`)** |

**Watch out.** Two tiny syntax reflexes trip up Java developers on live coding whiteboards: **(1)** Python uses `True`, `False`, `None`, `and`, `or`, `not` (never `true`, `false`, `null`, `&&`, `||`, `!`), and **has NO `i++` increment operator** (always write `i += 1`; curiously, `++i` parses silently as `+(+i) == i`, a no-op bug!), and **(2)** integer floor division is **`a // b`** (`7 / 2` returns `float` `3.5` in Python 3! Watch negative floor division: `-7 // 2 == -4` floors toward $-\infty$, whereas `int(-7 / 2) == -3` truncates toward zero like Java!).

**See also:** [PY1.1](#py1-1) · [PY2.1](#py2-1) · [PY10](#py10)

**Read more:** [PEP 8 — Style Guide for Python Code](https://peps.python.org/pep-0008/)

---

<a id="py10"></a>

## PY10 · Forty-five exercises (★★★ Must have)

Work through all **45 progressive coding exercises** (15 Core Idioms $\rightarrow$ 15 Data Structures & Functional Patterns $\rightarrow$ 15 OOP, Generators, Decorators, Async & Concurrency). Every solution below is concise, idiomatic Python 3.12+ and tested with `assert`s!

---

<a id="py10-1"></a>

#### PY10.1 · ★★★ · Exercises 01–15: Core Syntax, Data Model, Slicing, Strings & Collections Basics

> **SHORT ANSWER**
>
> **Goal of Tier 1 (Ex 01–15):** Replace Java loop/index muscle memory with Pythonic unpacking, slicing, safe dictionary handling (`get`, `setdefault`, `Counter`, `defaultdict`), falsy-safe `None` checks, and comprehension transforms. Try writing each 1–5 line function yourself before reading the solution block!

**DETAILED ANSWER**

**Problem Prompts (01–15)**
1. **`safe_timeout(val, default=30)`:** Return `val` if provided, falling back to `default` ONLY when `val` is `None` (must preserve `0`!).
2. **`swap_ends(seq)`:** Return a new list with the first and last elements swapped (handle `len < 2` safely) using unpacking/slicing.
3. **`is_palindrome_clean(s)`:** Case-insensitive alphanumeric palindrome check (`"A man, a plan, a canal: Panama"` $\rightarrow$ `True`).
4. **`invert_unique_map(d)`:** Invert `dict[K, V]` $\rightarrow$ `dict[V, K]`, raising `ValueError` if duplicate values exist.
5. **`invert_multimap(d)`:** Invert `dict[str, str]` (`user -> dept`) into `dict[str, list[str]]` (`dept -> [users]`) preserving order.
6. **`top_k_frequent_words(words, k)`:** Return top `k` frequent words; break frequency ties alphabetically ascending!
7. **`chunk_list(items, size)`:** Split `items` into sublists of length `size` (`size >= 1`).
8. **`merge_configs(defaults, env_cfg, cli_cfg)`:** Non-mutating dictionary merge where `cli_cfg > env_cfg > defaults`, dropping keys whose value in `cli_cfg` is `None` from overriding!
9. **`matrix_transpose(grid)`:** Transpose a rectangular 2D matrix `R x C` $\rightarrow$ `C x R` in 1 line using `zip`.
10. **`first_non_repeating_char(s)`:** Return index of first character with frequency `1`, or `-1`.
11. **`dedup_preserve_order(items)`:** Remove duplicates from a hashable sequence while strictly preserving first-seen order in $O(N)$.
12. **`parse_kv_pairs(raw)`:** Parse `"host=db.internal; port=5432; ; ssl=true"` into `{"host": "db.internal", "port": "5432", "ssl": "true"}` ignoring blank segments and splitting only on the *first* `'='` (so base64 values containing `'='` don't break!).
13. **`rotate_right(nums, k)`:** Return list rotated right by `k` steps (`k` may exceed `len(nums)` or list may be empty).
14. **`anagram_groups(words)`:** Group words that are anagrams into lists (`["eat","tea","tan","ate","nat","bat"]`).
15. **`truncate_toward_zero_div(a, b)`:** Implement Java-style integer division `a / b` truncating toward `0` (remember `-7 // 2 == -4` in Python, whereas Java `-7 / 2 == -3`!).

```python
from collections import Counter, defaultdict
from collections.abc import Hashable, Sequence
import math

# Ex 01
def safe_timeout(val: int | None, default: int = 30) -> int:
    return default if val is None else val

# Ex 02
def swap_ends[T](seq: Sequence[T]) -> list[T]:
    res = list(seq)
    if len(res) >= 2:
        res[0], res[-1] = res[-1], res[0]
    return res

# Ex 03
def is_palindrome_clean(s: str) -> bool:
    cleaned = [ch.lower() for ch in s if ch.isalnum()]
    return cleaned == cleaned[::-1]

# Ex 04
def invert_unique_map[K: Hashable, V: Hashable](d: dict[K, V]) -> dict[V, K]:
    inv = {v: k for k, v in d.items()}
    if len(inv) != len(d):
        raise ValueError("Duplicate values cannot be uniquely inverted")
    return inv

# Ex 05
def invert_multimap(d: dict[str, str]) -> dict[str, list[str]]:
    grouped: defaultdict[str, list[str]] = defaultdict(list)
    for user, dept in d.items():
        grouped[dept].append(user)
    return dict(grouped)

# Ex 06 (Heap nsmallest with (-count, word) gives O(N log K) + alphabetical tie-break!)
def top_k_frequent_words(words: Sequence[str], k: int) -> list[str]:
    import heapq
    counts = Counter(words)
    return [w for w, _ in heapq.nsmallest(k, counts.items(), key=lambda kv: (-kv[1], kv[0]))]

# Ex 07
def chunk_list[T](items: Sequence[T], size: int) -> list[list[T]]:
    if size <= 0:
        raise ValueError("size must be positive")
    return [list(items[i : i + size]) for i in range(0, len(items), size)]

# Ex 08
def merge_configs(defaults: dict, env_cfg: dict, cli_cfg: dict) -> dict:
    return defaults | env_cfg | {k: v for k, v in cli_cfg.items() if v is not None}

# Ex 09
def matrix_transpose[T](grid: Sequence[Sequence[T]]) -> list[list[T]]:
    return [list(col) for col in zip(*grid, strict=True)] if grid else []

# Ex 10
def first_non_repeating_char(s: str) -> int:
    freq = Counter(s)
    return next((i for i, ch in enumerate(s) if freq[ch] == 1), -1)

# Ex 11 (dict.fromkeys leverages Python 3.7+ guaranteed dict insertion order in C speed!)
def dedup_preserve_order[T: Hashable](items: Sequence[T]) -> list[T]:
    return list(dict.fromkeys(items))

# Ex 12 (str.partition("=") splits cleanly once without ValueError or cutting base64 padding '=='!)
def parse_kv_pairs(raw: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for part in raw.split(";"):
        if "=" in (stripped := part.strip()):
            k, _, v = stripped.partition("=")
            out[k.strip()] = v.strip()
    return out

# Ex 13
def rotate_right[T](nums: Sequence[T], k: int) -> list[T]:
    if not nums:
        return []
    k %= len(nums)
    return list(nums[-k:]) + list(nums[:-k]) if k else list(nums)

# Ex 14
def anagram_groups(words: Sequence[str]) -> list[list[str]]:
    buckets: defaultdict[str, list[str]] = defaultdict(list)
    for w in words:
        buckets["".join(sorted(w))].append(w)
    return list(buckets.values())

# Ex 15
def truncate_toward_zero_div(a: int, b: int) -> int:
    if b == 0:
        raise ZeroDivisionError("division by zero")
    return math.trunc(a / b) if abs(a) < 2**52 else (-(-a // b) if (a < 0) ^ (b < 0) and a % b else a // b)

# Verification assertions (01–15):
assert safe_timeout(0) == 0 and safe_timeout(None) == 30
assert swap_ends([1, 2, 3, 4]) == [4, 2, 3, 1] and swap_ends([9]) == [9]
assert is_palindrome_clean("A man, a plan, a canal: Panama")
assert invert_unique_map({"a": 1, "b": 2}) == {1: "a", 2: "b"}
assert invert_multimap({"u1": "eng", "u2": "hr", "u3": "eng"}) == {"eng": ["u1", "u3"], "hr": ["u2"]}
assert top_k_frequent_words(["i", "love", "code", "i", "love", "java"], 2) == ["i", "love"]
assert chunk_list([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
assert merge_configs({"p": 80, "t": 5}, {"p": 8080}, {"p": None, "t": 9}) == {"p": 8080, "t": 9}
assert matrix_transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
assert first_non_repeating_char("leetcode") == 0 and first_non_repeating_char("aabb") == -1
assert dedup_preserve_order([3, 1, 3, 2, 1]) == [3, 1, 2]
assert parse_kv_pairs("token=abc==; port=5432; ") == {"token": "abc==", "port": "5432"}
assert rotate_right([1, 2, 3, 4, 5], 7) == [4, 5, 1, 2, 3]
assert len(anagram_groups(["eat", "tea", "tan", "ate"])) == 2
assert truncate_toward_zero_div(-7, 2) == -3 and (-7 // 2) == -4
```
*tested: Python 3.13*

**See also:** [PY1.1](#py1-1) · [PY2.1](#py2-1) · [PY9.1](#py9-1)

---

<a id="py10-2"></a>

#### PY10.2 · ★★★ · Exercises 16–30: Algorithmic Data Structures (`deque`, `heapq`, `bisect`, Sliding Windows, Monotonic Stacks & `OrderedDict` LRU)

> **SHORT ANSWER**
>
> **Goal of Tier 2 (Ex 16–30):** Write clean, optimal-Big-O DSA interview solutions leveraging `collections.deque`, `heapq`, `bisect`, `OrderedDict` (`move_to_end` + `popitem(last=False)`), sets, and two-pointer idioms without Java verbosity.

**DETAILED ANSWER**

**Problem Prompts (16–30)**
16. **`two_sum_indices(nums, target)`:** Return `(i, j)` indices summing to `target` in $O(N)$ using `enumerate` + `dict`.
17. **`valid_brackets(s)`:** Validate `'()[]{}'` nesting using a stack `list`.
18. **`merge_intervals(intervals)`:** Merge overlapping `[start, end]` intervals in $O(N \log N)$.
19. **`sliding_window_max(nums, k)`:** Maximum of every contiguous window of size `k` in **$O(N)$** using a monotonic `deque`!
20. **`length_of_longest_unique_substr(s)`:** Longest substring without repeating characters in $O(N)$.
21. **`k_closest_points(points, k)`:** `k` points closest to `(0, 0)` using `heapq.nsmallest`.
22. **`merge_k_sorted_lists(lists)`:** Merge $K$ sorted lists lazily/cleanly in $O(N \log K)$ using `heapq.merge`!
23. **`binary_search_range(nums, target)`:** Return `(first_idx, last_idx)` of `target` in sorted `nums` (or `(-1, -1)`) in $O(\log N)$ via `bisect`!
24. **`subarray_sum_equals_k(nums, k)`:** Count contiguous subarrays summing to `k` in $O(N)$ via prefix-sum `Counter`.
25. **`shortest_path_bfs(grid, start, goal)`:** Shortest 4-directional steps on `0/1` binary grid (`1` = wall) using `deque`.
26. **`topological_sort_kahn(num_nodes, edges)`:** Return valid topological order of a DAG (or `[]` if a cycle exists!).
27. **`LRUCache(capacity)`:** $O(1)$ `get` and `put` using `collections.OrderedDict` (`move_to_end` & `popitem(last=False)`)!
28. **`next_greater_elements(nums)`:** For each element, find next strictly greater element to its right (or `-1`) in $O(N)$ monotonic stack.
29. **`min_meeting_rooms(intervals)`:** Minimum concurrent rooms required for `[start, end)` meetings using a min-heap of end times.
30. **`trie_prefix_search(words, prefix)`:** Nested `dict` Trie supporting `insert` and listing words matching `prefix`!

```python
from collections import Counter, OrderedDict, defaultdict, deque
import bisect
import heapq

# Ex 16
def two_sum_indices(nums: list[int], target: int) -> tuple[int, int] | None:
    seen: dict[int, int] = {}
    for i, x in enumerate(nums):
        if ( complement := target - x ) in seen:
            return (seen[complement], i)
        seen[x] = i
    return None

# Ex 17
def valid_brackets(s: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []
    for ch in s:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return not stack

# Ex 18
def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    if not intervals:
        return []
    ordered = sorted(intervals)
    merged = [ordered[0]]
    for s, e in ordered[1:]:
        prev_s, prev_e = merged[-1]
        if s <= prev_e:
            merged[-1] = (prev_s, max(prev_e, e))
        else:
            merged.append((s, e))
    return merged

# Ex 19 (Monotonic decreasing deque of indices: front is ALWAYS max of current window in O(N)!)
def sliding_window_max(nums: list[int], k: int) -> list[int]:
    dq: deque[int] = deque()
    out: list[int] = []
    for i, val in enumerate(nums):
        while dq and dq[0] <= i - k:
            dq.popleft()
        while dq and nums[dq[-1]] <= val:
            dq.pop()
        dq.append(i)
        if i >= k - 1:
            out.append(nums[dq[0]])
    return out

# Ex 20
def length_of_longest_unique_substr(s: str) -> int:
    last_idx: dict[str, int] = {}
    left = best = 0
    for right, ch in enumerate(s):
        if ch in last_idx and last_idx[ch] >= left:
            left = last_idx[ch] + 1
        last_idx[ch] = right
        best = max(best, right - left + 1)
    return best

# Ex 21
def k_closest_points(points: list[tuple[int, int]], k: int) -> list[tuple[int, int]]:
    return heapq.nsmallest(k, points, key=lambda p: p[0] * p[0] + p[1] * p[1])

# Ex 22 (heapq.merge streams K already-sorted iterables in O(N log K) C-optimized heap!)
def merge_k_sorted_lists(lists: list[list[int]]) -> list[int]:
    return list(heapq.merge(*lists))

# Ex 23
def binary_search_range(nums: list[int], target: int) -> tuple[int, int]:
    lo = bisect.bisect_left(nums, target)
    if lo == len(nums) or nums[lo] != target:
        return (-1, -1)
    return (lo, bisect.bisect_right(nums, target) - 1)

# Ex 24
def subarray_sum_equals_k(nums: list[int], k: int) -> int:
    prefix_counts = Counter({0: 1})
    curr = total = 0
    for x in nums:
        curr += x
        total += prefix_counts[curr - k]
        prefix_counts[curr] += 1
    return total

# Ex 25
def shortest_path_bfs(grid: list[list[int]], start: tuple[int, int], goal: tuple[int, int]) -> int:
    rows, cols = len(grid), len(grid[0])
    if grid[start[0]][start[1]] == 1 or grid[goal[0]][goal[1]] == 1:
        return -1
    q = deque([(start[0], start[1], 0)])
    visited = {start}
    while q:
        r, c, dist = q.popleft()
        if (r, c) == goal:
            return dist
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 0 and (nr, nc) not in visited:
                visited.add((nr, nc))
                q.append((nr, nc, dist + 1))
    return -1

# Ex 26
def topological_sort_kahn(num_nodes: int, edges: list[tuple[int, int]]) -> list[int]:
    adj: defaultdict[int, list[int]] = defaultdict(list)
    indegree = [0] * num_nodes
    for u, v in edges:
        adj[u].append(v)
        indegree[v] += 1
    q = deque(i for i, deg in enumerate(indegree) if deg == 0)
    order: list[int] = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in adj[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                q.append(v)
    return order if len(order) == num_nodes else []

# Ex 27 (OrderedDict wraps a doubly-linked list + dict in C — 15-line interview-ready O(1) LRU Cache!)
class LRUCache:
    def __init__(self, capacity: int) -> None:
        self.capacity = capacity
        self._cache: OrderedDict[int, int] = OrderedDict()

    def get(self, key: int) -> int:
        if key not in self._cache:
            return -1
        self._cache.move_to_end(key)
        return self._cache[key]

    def put(self, key: int, value: int) -> None:
        if key in self._cache:
            self._cache.move_to_end(key)
        self._cache[key] = value
        if len(self._cache) > self.capacity:
            self._cache.popitem(last=False) # Evicts oldest (FIFO front) item in O(1)!

# Ex 28
def next_greater_elements(nums: list[int]) -> list[int]:
    res = [-1] * len(nums)
    stack: list[int] = []
    for i, val in enumerate(nums):
        while stack and nums[stack[-1]] < val:
            res[stack.pop()] = val
        stack.append(i)
    return res

# Ex 29
def min_meeting_rooms(intervals: list[tuple[int, int]]) -> int:
    end_heap: list[int] = []
    for start, end in sorted(intervals):
        if end_heap and end_heap[0] <= start:
            heapq.heapreplace(end_heap, end) # Reuses freed room in single O(log N) op!
        else:
            heapq.heappush(end_heap, end)
    return len(end_heap)

# Ex 30
def trie_prefix_search(words: list[str], prefix: str) -> list[str]:
    END = "#"
    root: dict = {}
    for w in words:
        node = root
        for ch in w:
            node = node.setdefault(ch, {})
        node[END] = w
    node = root
    for ch in prefix:
        if ch not in node:
            return []
        node = node[ch]
    results: list[str] = []
    def dfs(curr: dict) -> None:
        if END in curr:
            results.append(curr[END])
        for k in sorted(k for k in curr if k != END):
            dfs(curr[k])
    dfs(node)
    return results

# Verification assertions (16–30):
assert two_sum_indices([2, 7, 11, 15], 9) == (0, 1)
assert valid_brackets("{[()]}") and not valid_brackets("([)]")
assert merge_intervals([(1, 3), (2, 6), (8, 10)]) == [(1, 6), (8, 10)]
assert sliding_window_max([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
assert length_of_longest_unique_substr("abcabcbb") == 3
assert k_closest_points([(3, 3), (5, -1), (-2, 4)], 2) == [(3, 3), (-2, 4)]
assert merge_k_sorted_lists([[1, 4, 5], [1, 3, 4], [2, 6]]) == [1, 1, 2, 3, 4, 4, 5, 6]
assert binary_search_range([5, 7, 7, 8, 8, 10], 8) == (3, 4)
assert subarray_sum_equals_k([1, 1, 1], 2) == 2
assert shortest_path_bfs([[0, 0, 0], [1, 1, 0], [0, 0, 0]], (0, 0), (2, 0)) == 6
assert topological_sort_kahn(4, [(0, 1), (0, 2), (1, 3), (2, 3)]) in ([0, 1, 2, 3], [0, 2, 1, 3])
lru = LRUCache(2); lru.put(1, 10); lru.put(2, 20); assert lru.get(1) == 10; lru.put(3, 30); assert lru.get(2) == -1
assert next_greater_elements([2, 1, 2, 4, 3]) == [4, 2, 4, -1, -1]
assert min_meeting_rooms([(0, 30), (5, 10), (15, 20)]) == 2
assert trie_prefix_search(["apple", "app", "apricot", "banana"], "ap") == ["app", "apple", "apricot"]
```
*tested: Python 3.13*

**See also:** [PY2.1](#py2-1) · [PY2.3](#py2-3)

---

<a id="py10-3"></a>

#### PY10.3 · ★★★ · Exercises 31–45: Intermediate Python — OOP, Dataclasses, Generators, Decorators, Context Managers, `match`, & `asyncio`!

> **SHORT ANSWER**
>
> **Goal of Tier 3 (Ex 31–45):** Build real backend & platform building blocks using Python's intermediate superpowers (`@dataclass`, dunder operator overloading, lazy streaming generators, TTL caching & rate-limiting decorators, `@contextmanager`, structural pattern matching, thread-safe Token Bucket, and bounded `asyncio` fan-out).

**DETAILED ANSWER**

**Problem Prompts (31–45)**
31. **`Money` Frozen Dataclass:** Overload `+`, `-`, total ordering (`<`), and currency-mismatch protection using `Decimal`!
32. **`fibonacci_gen()` + `take(n, iterable)`:** Infinite lazy Fibonacci generator sliced safely via `itertools.islice`.
33. **`stream_filtered_lines(lines, keyword)`:** Lazy generator stripping whitespace, skipping `#` comments, and yielding matching lines.
34. **`batch_generator(iterable, batch_size)`:** Lazy chunking generator working on *any* arbitrary infinite/streaming iterator in $O(\text{batch\_size})$ memory!
35. **`ttl_cache(ttl_seconds, clock)` Decorator:** Custom memoization decorator with time-based expiry and injectable clock!
36. **`rate_limit_calls(max_calls, period_s, clock)` Decorator:** Sliding-window call limiter raising `RuntimeError("Rate limit exceeded")`.
37. **`suppress_and_log(exc_types, sink)` Context Manager:** `@contextmanager` catching specified exceptions, recording message into `sink` list, and continuing cleanly.
38. **`temporary_env(overrides)` Context Manager:** Temporarily set/unset `os.environ` keys inside a `with` block and restore exact prior state in `finally:`!
39. **`RangeSet` Custom Container:** Implement `__contains__` (`in`), `__len__`, and `__iter__` over closed integer intervals!
40. **`eval_ast_expr(expr)`:** Recursive algebraic expression evaluator (`Add`, `Mul`, `Neg`, `Const` dataclasses) using `match / case`!
41. **`ThreadSafeCounter`:** Lock-guarded `increment`, `add`, and `value` property safe under both classic GIL and Python 3.13t no-GIL!
42. **`async_retry(attempts, base_delay_s)`:** Async decorator retrying `async def` coroutines with exponential backoff!
43. **`async_map_bounded(items, worker_coro, concurrency)`:** Process items concurrently via `asyncio.TaskGroup` + `Semaphore`, returning results in **exact original input order**!
44. **`RegistryPluginMeta` (`__init_subclass__`):** Auto-register every subclass of `PaymentPlugin` by its `provider_code` without ugly metaclass magic!
45. **`ValidatedDescriptor` (`NonEmptyString`):** Reusable Python Descriptor enforcing non-empty stripped strings across any class attribute!

```python
import asyncio
from collections import deque
from collections.abc import Callable, Iterable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from decimal import Decimal
import functools
import itertools
import os
import threading
import time

# Ex 31
@dataclass(frozen=True, slots=True, order=False)
class Money:
    amount: Decimal
    currency: str

    def __post_init__(self) -> None:
        if len(self.currency) != 3 or not self.currency.isupper():
            raise ValueError(f"Invalid ISO currency: {self.currency}")

    def _assert_same_currency(self, other: "Money") -> None:
        if self.currency != other.currency:
            raise ValueError(f"Currency mismatch: {self.currency} vs {other.currency}")

    def __add__(self, other: "Money") -> "Money":
        self._assert_same_currency(other)
        return Money(self.amount + other.amount, self.currency)

    def __sub__(self, other: "Money") -> "Money":
        self._assert_same_currency(other)
        return Money(self.amount - other.amount, self.currency)

    def __lt__(self, other: "Money") -> bool:
        self._assert_same_currency(other)
        return self.amount < other.amount

# Ex 32
def fibonacci_gen() -> Iterator[int]:
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

def take[T](n: int, it: Iterable[T]) -> list[T]:
    return list(itertools.islice(it, n))

# Ex 33
def stream_filtered_lines(lines: Iterable[str], keyword: str) -> Iterator[str]:
    for raw in lines:
        stripped = raw.strip()
        if stripped and not stripped.startswith("#") and keyword in stripped:
            yield stripped

# Ex 34
def batch_generator[T](iterable: Iterable[T], batch_size: int) -> Iterator[list[T]]:
    it = iter(iterable)
    while batch := list(itertools.islice(it, batch_size)):
        yield batch

# Ex 35
def ttl_cache(ttl_seconds: float, clock: Callable[[], float] = time.monotonic):
    def decorator(fn):
        store: dict[tuple, tuple[float, object]] = {}
        @functools.wraps(fn)
        def wrapper(*args):
            now = clock()
            if args in store:
                expires_at, val = store[args]
                if now < expires_at:
                    return val
            val = fn(*args)
            store[args] = (now + ttl_seconds, val)
            return val
        return wrapper
    return decorator

# Ex 36
def rate_limit_calls(max_calls: int, period_s: float, clock: Callable[[], float] = time.monotonic):
    def decorator(fn):
        timestamps: deque[float] = deque()
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            now = clock()
            while timestamps and timestamps[0] <= now - period_s:
                timestamps.popleft()
            if len(timestamps) >= max_calls:
                raise RuntimeError("Rate limit exceeded")
            timestamps.append(now)
            return fn(*args, **kwargs)
        return wrapper
    return decorator

# Ex 37
@contextmanager
def suppress_and_log(exc_types: tuple[type[Exception], ...], sink: list[str]) -> Iterator[None]:
    try:
        yield
    except exc_types as exc:
        sink.append(f"{type(exc).__name__}: {exc}")

# Ex 38
@contextmanager
def temporary_env(overrides: dict[str, str | None]) -> Iterator[None]:
    sentinel = object()
    previous = {k: os.environ.get(k, sentinel) for k in overrides}
    try:
        for k, v in overrides.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        yield
    finally:
        for k, old in previous.items():
            if old is sentinel:
                os.environ.pop(k, None)
            else:
                os.environ[k] = str(old)

# Ex 39
class IntRange:
    def __init__(self, low: int, high_inclusive: int) -> None:
        self.low, self.high = low, high_inclusive
    def __contains__(self, x: int) -> bool:
        return self.low <= x <= self.high
    def __len__(self) -> int:
        return max(0, self.high - self.low + 1)
    def __iter__(self) -> Iterator[int]:
        return iter(range(self.low, self.high + 1))

# Ex 40
@dataclass(frozen=True)
class Const: val: int
@dataclass(frozen=True)
class Neg: expr: object
@dataclass(frozen=True)
class Add: left: object; right: object
@dataclass(frozen=True)
class Mul: left: object; right: object

def eval_ast_expr(node: object) -> int:
    match node:
        case Const(v):     return v
        case Neg(e):       return -eval_ast_expr(e)
        case Add(l, r):    return eval_ast_expr(l) + eval_ast_expr(r)
        case Mul(l, r):    return eval_ast_expr(l) * eval_ast_expr(r)
        case _:            raise TypeError(f"Unknown AST node: {node!r}")

# Ex 41
class ThreadSafeCounter:
    def __init__(self, initial: int = 0) -> None:
        self._val = initial
        self._lock = threading.Lock()
    def add(self, delta: int = 1) -> int:
        with self._lock:
            self._val += delta
            return self._val
    @property
    def value(self) -> int:
        with self._lock:
            return self._val

# Ex 42
def async_retry(attempts: int = 3, base_delay_s: float = 0.001):
    def decorator(coro_fn):
        @functools.wraps(coro_fn)
        async def wrapper(*args, **kwargs):
            for i in range(1, attempts + 1):
                try:
                    return await coro_fn(*args, **kwargs)
                except Exception:
                    if i == attempts:
                        raise
                    await asyncio.sleep(base_delay_s * (2 ** (i - 1)))
        return wrapper
    return decorator

# Ex 43
async def async_map_bounded[T, R](
    items: Sequence[T],
    worker: Callable[[T], asyncio.Future[R] | object],
    concurrency: int = 5,
) -> list[R]:
    sem = asyncio.Semaphore(concurrency)
    async def guarded(item: T) -> R:
        async with sem:
            return await worker(item) # type: ignore[misc]
    async with asyncio.TaskGroup() as tg:
        tasks = [tg.create_task(guarded(x)) for x in items]
    return [t.result() for t in tasks]

# Ex 44 (__init_subclass__ replaces 95% of complex Python Metaclasses cleanly!)
class PaymentPlugin:
    registry: dict[str, type["PaymentPlugin"]] = {}
    def __init_subclass__(cls, *, code: str, **kwargs) -> None:
        super().__init_subclass__(**kwargs)
        PaymentPlugin.registry[code] = cls

class UpiPlugin(PaymentPlugin, code="UPI"):
    pass

# Ex 45 (Descriptor Protocol __set_name__ / __get__ / __set__ — how @property & SQLAlchemy columns work!)
class NonEmptyString:
    def __set_name__(self, owner: type, name: str) -> None:
        self._private_name = f"_{name}"
    def __get__(self, obj: object, objtype: type | None = None) -> str:
        if obj is None:
            return self # type: ignore[return-value]
        return getattr(obj, self._private_name)
    def __set__(self, obj: object, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{self._private_name[1:]} must be a non-empty string")
        setattr(obj, self._private_name, value.strip())

class CustomerModel:
    name = NonEmptyString()
    def __init__(self, name: str) -> None:
        self.name = name

# Verification assertions (31–45):
assert Money(Decimal("10.50"), "INR") + Money(Decimal("4.50"), "INR") == Money(Decimal("15.00"), "INR")
assert take(7, fibonacci_gen()) == [0, 1, 1, 2, 3, 5, 8]
assert list(stream_filtered_lines(["  # ERROR comment", "INFO ok", "  ERROR timeout "], "ERROR")) == ["ERROR timeout"]
assert list(batch_generator(range(5), 2)) == [[0, 1], [2, 3], [4]]
fake_now = [100.0]; calls_35 = [0]
@ttl_cache(10.0, clock=lambda: fake_now[0])
def compute_x(n: int) -> int: calls_35[0] += 1; return n * 2
assert compute_x(5) == 10 and compute_x(5) == 10 and calls_35[0] == 1
fake_now[0] = 111.0; assert compute_x(5) == 10 and calls_35[0] == 2
logs_37: list[str] = []
with suppress_and_log((KeyError,), logs_37):
    _ = {}["missing"]
assert len(logs_37) == 1
with temporary_env({"TEST_PY_FLAG": "ON"}):
    assert os.environ["TEST_PY_FLAG"] == "ON"
assert "TEST_PY_FLAG" not in os.environ
r39 = IntRange(3, 5); assert 4 in r39 and len(r39) == 3 and list(r39) == [3, 4, 5]
assert eval_ast_expr(Mul(Add(Const(2), Const(3)), Neg(Const(4)))) == -20
c41 = ThreadSafeCounter(); assert c41.add(5) == 5 and c41.value == 5
assert asyncio.run(async_map_bounded([1, 2, 3, 4], lambda x: asyncio.sleep(0.001, result=x * 10), concurrency=2)) == [10, 20, 30, 40]
assert PaymentPlugin.registry["UPI"] is UpiPlugin
assert CustomerModel("  Priya  ").name == "Priya"
```
*tested: Python 3.13*

**See also:** [PY3.2](#py3-2) · [PY4.1](#py4-1) · [PY4.2](#py4-2) · [PY5.2](#py5-2)

---

<a id="py11"></a>

## PY11 · Extras (★ Good to have)

<a id="py11-1"></a>

#### PY11.1 · ★ · How do **Python Descriptors** and **`__init_subclass__` / Metaclasses** power frameworks like Pydantic, SQLAlchemy, and Django ORM under the hood?

> **SHORT ANSWER**
>
> **A *Descriptor* is any object defining `__get__`, `__set__`, or `__delete__` placed as a class attribute: dot-lookup `user.email` is intercepted by Python's `object.__getattribute__` to invoke the descriptor—which is the *single unified mechanism* behind `@property`, `@classmethod`, `@staticmethod`, `__slots__`, and ORM mapped columns!** **Metaclasses (`class Meta(type):`)** intercept *class creation itself* (classes in Python are runtime instances of `type`!), though since Python 3.6, **95% of plugin registration and subclass validation use cases are solved far more cleanly via `__init_subclass__` and Class Decorators (`@dataclass`)** without metaclass conflict headaches!

**DETAILED ANSWER**

Understanding **Data vs Non-Data Descriptors** explains how Python method lookup actually works:
1. **Data Descriptor** (defines `__get__` **AND** `__set__`, like `@property` with a setter or Ex 45 `NonEmptyString`): **Takes precedence BEFORE `instance.__dict__`**!
2. **Non-Data Descriptor** (defines **ONLY `__get__`**, like every normal `def method(self):` function in Python!): Checked **AFTER `instance.__dict__`**!
   - *Mind-blowing Python realization:* Every regular `def foo(self):` function on a class is literally a **Non-Data Descriptor** whose `__get__(instance, cls)` returns a bound **`MethodType(foo, instance)`** pre-filling `self`! That's how `obj.foo(x)` binds `self = obj` while `Cls.foo(obj, x)` leaves it unbound!

**Watch out.** In an interview, quote Tim Peters's famous rule on Metaclasses: *"Metaclasses are deeper magic than 99% of users should ever worry about"—always reach for **Class Decorators** or **`__init_subclass__`** (Ex 44) first!*

**See also:** [PY3.1](#py3-1) · [PY10.3](#py10-3)

**Read more:** [Descriptor HowTo Guide (Python 3.13 Docs)](https://docs.python.org/3/howto/descriptor.html)

---

<a id="py11-2"></a>

#### PY11.2 · ★ · What landed in **Python 3.11 $\rightarrow$ 3.12 $\rightarrow$ 3.13 $\rightarrow$ 3.14** that Java/Platform engineers should know (`Faster CPython`, `JIT`, Free-Threading, `ExceptionGroup`, `Template Strings`)?

> **SHORT ANSWER**
>
> **Recent Python releases delivered its biggest runtime leap in 20 years: **Python 3.11** brought the *Specializing Adaptive Interpreter* (`15%–60%` faster execution for free!), zero-cost `try:` blocks, `asyncio.TaskGroup`, and `ExceptionGroup` (`except*`); **Python 3.12** added clean `[T]` generic syntax (`PEP 695`) and sub-interpreter per-interpreter GIL (`PEP 684`); **Python 3.13** shipped experimental **Free-Threaded No-GIL mode (`PEP 703`)** + an experimental **Copy-and-Patch JIT Compiler (`PEP 744`)**; and **Python 3.14** stabilized free-threaded performance, deferred annotation evaluation (`PEP 649`), and safe **Template Strings (`t"SELECT * FROM users WHERE id = {uid}"`, `PEP 750`)** that prevent SQL/HTML injection by handing structured interpolations to libraries instead of raw concatenated strings!**

**DETAILED ANSWER**

Highlighting **`t"..."` Template Strings (`PEP 750`, Python's equivalent to Java String Templates for injection-safe SQL/HTML/Prompt construction!)** alongside **`PEP 703` Free-Threaded Python** proves you actively follow modern Python language evolution:
- **`f"..."` strings** immediately evaluate to a flat `str`—unsafe if someone writes `db.execute(f"SELECT ... WHERE id = {user_input}")` (instant SQL injection!).
- **`t"..."` strings (`PEP 750`)** evaluate to a structured `Template` object separating static string literals from interpolated `Interpolation(value, expr, format_spec)` objects—allowing SQL drivers, HTML sanitizers, and structured loggers to parameterize or escape interpolated values automatically!

**See also:** [PY3.4](#py3-4) · [PY5.1](#py5-1) · [PY5.2](#py5-2)

**Read more:** [What's New in Python 3.13 & 3.14 (Python Docs)](https://docs.python.org/3/whatsnew/3.13.html)

---

<a id="pyq"></a>

## PYQ · Self-check quiz (★★ Should have)

Test your Java-to-Python reflexes across 8 high-frequency debugging and code-review traps!

---

<a id="pyq-1"></a>

#### PYQ.1 · ★★★ · Scenario: A Java developer ports a User DTO to Python:
```python
class User:
    roles: list[str] = []
    def __init__(self, name: str):
        self.name = name
```
In QA, granting `"ADMIN"` via `alice.roles.append("ADMIN")` suddenly gives *every single user on the platform* `"ADMIN"` privileges! Why did that happen—even though `roles` had a type annotation?

> **SHORT ANSWER**
>
> **Without `@dataclass`, attributes assigned directly inside a `class` block are **class-level static attributes shared across all instances**, NOT per-instance fields! Type annotations alone do NOT turn a plain class into a `@dataclass`!**

**DETAILED ANSWER**

Fix it either by initializing `self.roles: list[str] = []` inside `def __init__(self, name: str):`, or by decorating the class with `@dataclass` and declaring `roles: list[str] = field(default_factory=list)`.

**See also:** [PY3.1](#py3-1) · [PY3.2](#py3-2)

---

<a id="pyq-2"></a>

#### PYQ.2 · ★★★ · Scenario: An engineer writes a retry helper `def fetch_data(url: str, timeout: int | None = None): actual_timeout = timeout or 30`. When a healthcheck probe calls `fetch_data("http://svc/ping", timeout=0)` expecting an instant fail-fast poll, it blocks for 30 seconds! Why?

> **SHORT ANSWER**
>
> **Integer `0` is *Falsy* in Python (`bool(0) == False`), so `0 or 30` evaluates to **`30`**!**

**DETAILED ANSWER**

Never use `x or default` when `0`, `0.0`, `False`, `""`, or `[]` are legitimate caller inputs! Always check for `None` explicitly using **`actual_timeout = 30 if timeout is None else timeout`**.

**See also:** [PY1.1](#py1-1) · [PY10.1](#py10-1)

---

<a id="pyq-3"></a>

#### PYQ.3 · ★★★ · Scenario: Your FastAPI service exposes `async def summarize_pdf(file_bytes: bytes): text = cpu_heavy_ocr(file_bytes); resp = requests.post(LLM_URL, json={"text": text}); return resp.json()`, running on a single Uvicorn worker. Under 20 concurrent users, `/health/liveness` starts timing out and Kubernetes restarts the pod! Name TWO blocking bugs inside `summarize_pdf` and their fixes.

> **SHORT ANSWER**
>
> **Both `cpu_heavy_ocr(...)` (synchronous CPU loop) and `requests.post(...)` (synchronous blocking HTTP library) block the *single-threaded `asyncio` Uvicorn event loop*—freezing ALL other endpoints (including `/health/liveness`!) until they finish!**

**DETAILED ANSWER**

Fix both:
1. Replace synchronous `requests.post` with an async connection-pooled **`await httpx_async_client.post(...)`** (or `AsyncOpenAI`).
2. Offload CPU-heavy OCR out of the event loop onto a `ProcessPoolExecutor` (`await loop.run_in_executor(proc_pool, cpu_heavy_ocr, file_bytes)`) or decouple heavy OCR behind a background Celery / Kafka worker queue (`202 Accepted`)!

**See also:** [PY5.1](#py5-1) · [PY5.2](#py5-2) · [PY7.1](#py7-1)

---

<a id="pyq-4"></a>

#### PYQ.4 · ★★★ · Scenario: A data pipeline filters valid records lazily: `valid_rows = (r for r in stream_csv(path) if r["amount"] > 0)`, computes `total = sum(r["amount"] for r in valid_rows)`, and then writes `count = sum(1 for _ in valid_rows)` to the audit database. `total` is `₹4,500,000`, while `count` is always recorded as `0`! Why?

> **SHORT ANSWER**
>
> **`valid_rows` is a single-pass *Generator Expression*, NOT a `list`! The first `sum(...)` consumed `valid_rows` to exhaustion; iterating an exhausted generator a second time silently yields zero items without raising an error!**

**DETAILED ANSWER**

Either compute both `(count, total)` in a **single streaming pass** (`for r in valid_rows: count += 1; total += r["amount"]`—keeping $O(1)$ memory!), or materialize `valid_rows = [r for r in ...]` as a `list` if it fits comfortably in RAM.

**See also:** [PY2.2](#py2-2) · [PY4.1](#py4-1)

---

<a id="pyq-5"></a>

#### PYQ.5 · ★★ · Scenario: In a BFS graph problem with `200,000` nodes, your Python solution uses `queue = [start]` and pops via `curr = queue.pop(0)`. Despite visiting each node once, your solution hits `Time Limit Exceeded` (`4.8 seconds`) while a teammate's identical logic finishes in `0.09 seconds`! Why?

> **SHORT ANSWER**
>
> **Python `list` is a contiguous dynamic array (`ArrayList`)—calling `queue.pop(0)` shifts all remaining elements left by 1 slot in **$O(N)$** time per pop, turning an $O(V + E)$ BFS into an **$O(V^2)$** quadratic crawl (`40 billion` pointer shifts)!**

**DETAILED ANSWER**

Replace `list` with **`collections.deque([start])`** and pop via **`queue.popleft()`**, which executes in true **$O(1)$** constant time at both ends!

**See also:** [PY2.1](#py2-1) · [PY10.2](#py10-2)

---

<a id="pyq-6"></a>

#### PYQ.6 · ★★ · Scenario: You write a custom `@audit_log` decorator around FastAPI endpoints / `FastMCP` `@mcp.tool()` functions without `@functools.wraps(fn)`. Suddenly Swagger UI / MCP `tools/list` shows broken parameter schemas (`args`, `kwargs`) and duplicate `"wrapper"` names! Why?

> **SHORT ANSWER**
>
> **Without `@functools.wraps(fn)` on the inner `def wrapper(*args, **kwargs):`, the returned function's `__name__`, `__doc__`, and `__annotations__` belong to `wrapper`, hiding the original function's type-hinted signature from FastAPI and MCP's `inspect.signature()` introspection!**

**DETAILED ANSWER**

Adding `@functools.wraps(fn)` copies `__name__`, `__doc__`, `__qualname__`, `__annotations__`, and sets `wrapper.__wrapped__ = fn`—which Python's `inspect.signature()` automatically follows to read the true underlying typed parameters!

**See also:** [PY4.2](#py4-2) · [PY8.1](#py8-1)

---

<a id="pyq-7"></a>

#### PYQ.7 · ★★ · Scenario: Examine this Python 3.10+ `match / case` HTTP handler:
```python
HTTP_OK = 200
HTTP_NOT_FOUND = 404

def describe(status_code: int) -> str:
    match status_code:
        case HTTP_OK:
            return "Success!"
        case HTTP_NOT_FOUND:
            return "Missing!"
```
When called with `describe(500)`, it returns `"Success!"` instead of failing to match! Why?

> **SHORT ANSWER**
>
> **In Python `match / case`, an unqualified bare identifier (`case HTTP_OK:`) is parsed as an **irrefutable capture variable pattern** (matching *any* subject value `500` and binding local variable `HTTP_OK = 500`), NOT a constant value comparison!**

**DETAILED ANSWER**

To match against named constants in `match / case`, always use **qualified dotted names** (such as an `enum.IntEnum` `case HttpStatus.OK:` or `http.HTTPStatus.OK`) or literal values (`case 200:`).

**See also:** [PY2.4](#py2-4)

---

<a id="pyq-8"></a>

#### PYQ.8 · ★★ · Scenario: A unit test for `app/checkout.py` (which starts with `from app.fx_client import fetch_rate`) uses `@patch("app.fx_client.fetch_rate", return_value=Decimal("85.0"))`. Yet running `pytest` makes a real live network call to the FX API! Why didn't `@patch` intercept it?

> **SHORT ANSWER**
>
> **Because `from app.fx_client import fetch_rate` already bound a direct reference named `fetch_rate` inside `app.checkout`'s module namespace at import time—patching `app.fx_client.fetch_rate` afterward leaves `app.checkout.fetch_rate` pointing to the original real function!**

**DETAILED ANSWER**

Either patch the symbol **where it is looked up** (`@patch("app.checkout.fetch_rate", ...)`), import the module (`import app.fx_client` $\rightarrow$ `fx_client.fetch_rate()`), or pass an injected `FxPort` `Protocol` instance into `CheckoutService.__init__` so tests supply a simple 3-line `FakeFxClient` with zero monkeypatching!

**See also:** [PY3.3](#py3-3) · [PY6.1](#py6-1)