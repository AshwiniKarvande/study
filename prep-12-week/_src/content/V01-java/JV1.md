# JV1 · Language core and OOP traps
RATING: 3
DEPTH: Asked in almost every Java interview, often as trap questions. Know the short answers cold and be able to code the equals, initialisation-order, generics and exception examples from memory.

## Notes
Core Java questions test whether you know who decides what. The compiler decides overloads, generics and constant folding. The JVM decides overriding and class initialisation at run time. You decide equality, copying and closing. Nearly every trap in this topic is a wrong guess about one of these three.

### Identity, equality and immutability
- `==` compares references for objects and values for primitives. `equals` compares logical value only if the class overrides it; the default is identity.
- `hashCode` must agree with `equals`: equal objects, equal hash codes. A hash table uses the hash code to pick a bucket and `equals` to match a key inside it.
- `final` freezes a variable, not the object behind it. Real immutability needs private final fields, no mutators and defensive copies of mutable inputs and outputs.
- `String` is immutable and pooled. Literals and constant expressions are interned. `new String("a")` is not.
- Pass-by-value: a method gets a copy of the argument. For an object, the copy is a reference.

### Who decides: compiler or JVM
| Question | Decided by | Based on |
|---|---|---|
| Which overload is called | compiler, at compile time | the declared (static) argument types |
| Which override runs | JVM, at run time | the actual class of the receiver |
| Is a generic call type-safe | compiler, then erased | the declared type arguments |
| Which field is read | compiler | the declared type (fields are hidden, not overridden) |
| Is `"a" + "b"` one pooled string | compiler | a constant expression, folded and interned |

### Construction and inheritance
- Class initialisation happens once, superclass first. Each `new` then runs: default values, `super(...)`, this class's field initialisers and instance blocks in source order, then the constructor body.
- Java does not change method dispatch during construction, so an override called from a superclass constructor sees default values (`null`, `0`). Since Java 25 a constructor may run code before `super(...)`, but that code must not use `this`, apart from assigning fields that have no initialiser.
- An interface gives a type without state. If two inherited defaults clash, a class method wins, then the more specific interface. Otherwise you override and choose with `A.super.m()`.
- Inheritance couples a subclass to the parent's implementation. Prefer composition and forwarding unless the parent is designed and documented for extension.

### Generics
Generics are a compile-time check. The compiler replaces type parameters with their bounds, inserts casts and generates bridge methods. Generics are invariant and erased. Arrays are covariant and reified. Use `? extends T` to read and `? super T` to write (PECS).

### Exceptions
- Checked exceptions (`Exception` but not `RuntimeException`) must be caught or declared. Unchecked ones (`RuntimeException`, `Error`) need not be.
- try-with-resources closes resources in reverse order and records failures from `close()` as suppressed exceptions on the primary one.
- `finally` runs on normal and exceptional exits, but not if the JVM stops. A `return` or `throw` inside it replaces the original outcome.

EXAMPLE: A superclass constructor calls `init()`. The subclass overrides `init()` and reads a field that it initialises in its own declaration. The field is still `null` when the override runs.

```java
class Base { Base() { init(); } void init() { } }
class Sub extends Base {
    private String name = "sub";
    @Override void init() { System.out.println(name); }   // prints null
}
```

WATCH: `assertEquals` passes for a class that overrides only `equals`. Only a hash-based collection shows the missing `hashCode`, so put the object in a `HashSet` in the test.

CHEAT:
- Equal objects must have equal hash codes. Unequal objects may collide. Override both methods or neither.
- `final` is shallow. Copy mutable inputs and outputs, or use `List.copyOf`.
- `new String("a") == "a"` is false. Literals and constant expressions are interned; compare with `equals`.
- Java is pass-by-value. For objects the value is a reference, so you can mutate the object but not rebind the caller's variable.
- Initialisation order: statics once, then `super(...)`, field initialisers and instance blocks, then the constructor body.
- Never call an overridable method from a constructor. Java 25 allows assigning fields before `super(...)`.
- Interface defaults: the class wins, then the most specific interface, otherwise override and call `A.super.m()`.
- Erasure means no `new T()`, no `new T[n]`, no `instanceof List<String>`, no `List<int>`.
- PECS: producer extends, consumer super. Generics are invariant, arrays are covariant.
- Use checked exceptions only for recoverable conditions. Translate at layer boundaries and keep the cause.
- try-with-resources closes in reverse order. A failing `close()` becomes a suppressed exception.
- Never `return` or `throw` from `finally`.
- The Integer cache covers -128 to 127. Compare boxed values with `equals`. Unboxing `null` throws.
- Overloads are chosen at compile time (strict, then boxing, then varargs). Overrides are chosen at run time.
- A single-constant enum is the safest singleton. Use `EnumMap` and `EnumSet` for enum keys.

## Questions
### 1. ★★★ What is the equals/hashCode contract, and what breaks if you override only one of them?
KEYWORDS: equals, hashCode, contract, HashMap, HashSet, Objects.hash, equivalence relation, collisions
> **Equal objects must have equal hash codes, so override both or neither.** `equals` must be reflexive, symmetric, transitive, consistent, and `false` for `null`. If you override only `equals`, equal objects usually get different hash codes, so `HashSet.contains` and `HashMap.get` miss them. If you override only `hashCode`, the bucket is found but `equals` still says "different". Build both from the same fields.

The `Object` Javadoc sets the rules. `equals` is an equivalence relation on non-null references. It is reflexive (`x.equals(x)`), symmetric (`x.equals(y)` exactly when `y.equals(x)`), transitive, and consistent: the answer does not change while the compared state does not change. `x.equals(null)` is `false`. For `hashCode`: it returns the same value on repeated calls in one run while the compared state is unchanged, and equal objects must return equal values. Unequal objects may share a hash code (a collision), but fewer collisions make hash tables faster. The value does not have to be the same in the next JVM run.

**Why one method alone is a bug**

A hash table works in two steps. The hash code picks a bucket, then `equals` compares keys inside that bucket.
- Only `equals` overridden: `Object.hashCode` is based on identity, so two equal objects have different hash codes and land in different buckets. `contains` never reaches `equals`, and a `HashSet` can hold both "equal" objects.
- Only `hashCode` overridden: the lookup reaches the right bucket, but `equals` is still identity. The key is not found unless it is the same instance.

**How to write them**
- Use the same fields in both. `hashCode` may use fewer fields than `equals`, never more.
- `Objects.equals` handles `null` fields. `Objects.hash(a, b)` builds a hash, but it allocates a varargs array and boxes primitives, so avoid it in hot paths.
- Compare `double` and `float` fields with `Double.compare` and `Float.compare`, so `NaN` and `-0.0` behave. Use `Arrays.equals` and `Arrays.hashCode` for array fields.
- A constant `hashCode` is legal but turns the table into a list. Never do it.
- If a field that feeds `hashCode` changes after the object became a map key, the entry is lost. The collections topic covers that failure in detail.
- For plain data carriers, prefer a record or generated code.

EXAMPLE: `EqualsOnly` below behaves like a value in `assertEquals`, but a `HashSet` treats two equal instances as different objects. `Both` fixes it.

```java run
import java.util.HashSet;
import java.util.Objects;
import java.util.Set;

public class Main {
    static final class EqualsOnly {
        final int x, y;
        EqualsOnly(int x, int y) { this.x = x; this.y = y; }
        @Override public boolean equals(Object o) {
            return o instanceof EqualsOnly p && p.x == x && p.y == y;
        }
    }
    static final class Both {
        final int x, y;
        Both(int x, int y) { this.x = x; this.y = y; }
        @Override public boolean equals(Object o) {
            return o instanceof Both p && p.x == x && p.y == y;
        }
        @Override public int hashCode() { return Objects.hash(x, y); }
    }
    public static void main(String[] args) {
        assert new EqualsOnly(1, 2).equals(new EqualsOnly(1, 2));
        Set<EqualsOnly> broken = new HashSet<>();
        broken.add(new EqualsOnly(1, 2));
        assert !broken.contains(new EqualsOnly(1, 2));   // identity hash codes differ
        broken.add(new EqualsOnly(1, 2));
        assert broken.size() == 2;                       // "duplicates" in a Set

        Set<Both> good = new HashSet<>();
        good.add(new Both(1, 2));
        assert good.contains(new Both(1, 2));
        good.add(new Both(1, 2));
        assert good.size() == 1;
    }
}
```

**Follow-ups to expect**
- Can two different objects have the same hash code? Yes. Collisions are normal and allowed. Only equal objects must have equal hash codes.
- Is `Objects.hash` fine everywhere? It is fine in most code. In a hot path, combine the field hashes by hand (`31 * h + field.hashCode()`) to avoid the array and boxing.
- What if `equals` compares a field that `hashCode` ignores? That is legal, because equal objects still have equal hash codes. The opposite is a bug.

WATCH: A test with `assertEquals` passes without `hashCode`. Add a test that puts the object into a `HashSet` and looks it up.
SAY: "Equal objects must produce equal hash codes. Hash tables find the bucket with the hash code, then confirm with equals, so overriding only one breaks lookups."
SEE: JV1.2, JV1.3
READ: [Object (Java SE 25 API)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Object.html)

### 2. ★ Should equals use getClass() or instanceof, and how do records change this?
KEYWORDS: getClass, instanceof, symmetry, transitivity, Liskov substitution, record, proxy, subclass
> **It is a design choice: `instanceof` lets a subclass equal its parent, `getClass()` does not.** With `instanceof`, a subclass that adds state cannot keep `equals` both symmetric and transitive. With `getClass()` the contract holds, but substitution breaks: a proxy or an anonymous subclass never equals the real object. Avoid the problem with final classes, composition, or records, whose `equals` is generated from all components.

Here are the two common shapes of the type check.

```java
// instanceof: any subtype of Point can be equal
return o instanceof Point p && x == p.x && y == p.y;
// getClass: only the exact same class can be equal
return o != null && getClass() == o.getClass() && x == ((Point) o).x && y == ((Point) o).y;
```

**The problem with state in subclasses.** A `ColorPoint` adds a `color` to `Point`. If `ColorPoint.equals` insists on another `ColorPoint`, then `point.equals(colorPoint)` is `true` but `colorPoint.equals(point)` is `false`. That breaks symmetry. If `ColorPoint.equals` ignores the colour when it meets a plain `Point`, symmetry returns but transitivity breaks: a red point equals the plain point, the plain point equals a blue point, but red does not equal blue. You cannot extend a concrete class with a new value field and keep the equals contract. This is Joshua Bloch's well-known result in Effective Java, Item 10.

**What to choose**
- Use `instanceof` with a final class (or a final `equals`) when equality is defined by the supertype. `List` works this way: an `ArrayList` can equal a `LinkedList` with the same elements, because `List.equals` is specified for every `List`.
- Use `getClass()` when subclasses may add state and the exact type is part of the identity. The price is broken substitution. A subclass that a framework creates at run time (a lazy-loading proxy from an ORM, a CGLIB proxy, a mock, or an anonymous subclass from double-brace initialisation) is never equal to the base type. This is a real source of bugs with JPA entities.
- Best of all, make the class `final`, or use composition: a `ColorPoint` that has a `Point`.

**Records.** A record is implicitly final, so the question goes away. Its generated `equals` returns `true` when the other object is an instance of the same record class and every component is equal. References are compared with `Objects.equals`, primitives with the wrapper's `compare` method. `hashCode` is consistent with that, but the exact formula is unspecified. Two catches: equality is shallow, so an array component compares by identity, and a mutable component makes the record mutable in practice. You may override `equals` in a record, but you must then keep the contract yourself.

```java run
import java.util.Arrays;

public class Main {
    static class Point {
        final int x, y;
        Point(int x, int y) { this.x = x; this.y = y; }
        @Override public boolean equals(Object o) {
            return o instanceof Point p && p.x == x && p.y == y;
        }
        @Override public int hashCode() { return 31 * x + y; }
    }
    static class ColorPoint extends Point {
        final String color;
        ColorPoint(int x, int y, String color) { super(x, y); this.color = color; }
        @Override public boolean equals(Object o) {
            return o instanceof ColorPoint c && super.equals(o) && c.color.equals(color);
        }
        @Override public int hashCode() { return 31 * super.hashCode() + color.hashCode(); }
    }
    record Pair(int a, String b) { }
    record Tagged(int[] values) { }

    public static void main(String[] args) {
        Point plain = new Point(1, 2);
        ColorPoint red = new ColorPoint(1, 2, "red");
        assert plain.equals(red);              // Point looks only at x and y
        assert !red.equals(plain);             // ColorPoint demands a ColorPoint: not symmetric
        assert new Pair(1, "x").equals(new Pair(1, "x"));
        assert new Pair(1, "x").hashCode() == new Pair(1, "x").hashCode();
        int[] data = {1, 2};
        assert new Tagged(data).equals(new Tagged(data));           // same array instance
        assert !new Tagged(data).equals(new Tagged(data.clone()));  // arrays compare by identity
        assert Arrays.equals(data, data.clone());
    }
}
```

WATCH: In an interview, name the trade-off and say which one you pick and why. "I use `instanceof` on final classes and records, and I avoid inheriting value state."
SEE: JV1.1, JV1.8
READ: [Record (Java SE 25 API)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Record.html)

### 3. ★★★ How do you design an immutable class in Java, and why do you need defensive copies?
KEYWORDS: immutable, defensive copy, final, unmodifiable, List.copyOf, record, thread safety, aliasing
> **Make the class `final`, the fields `private final`, add no setters, and copy every mutable object that enters or leaves the class.** `final` only freezes the reference, not the object it points to, so a stored `List` or `Date` can still change from outside. Copy in the constructor, and return an immutable copy or view from getters. Immutable objects are thread-safe and safe as map keys. The price is extra allocation.

An object is immutable when its state cannot change after construction. Oracle's tutorial gives a short recipe.
1. Make the class `final`, or give it a private constructor and static factories, so nobody can override methods and add mutation.
2. Make all fields `private` and `final`.
3. Provide no setters or other mutators.
4. Copy mutable objects that arrive through the constructor, and copy or wrap mutable objects that leave through getters.
5. Do not let `this` escape from the constructor.

**Why `final` is not enough.** A `final` field cannot be assigned again, but the object it refers to can still change (JLS 4.12.4). A class with `private final List<String> tags` is mutable if that list is shared. Arrays and `java.util.Date` are mutable too. Use `clone()` for arrays, and prefer `Instant` or `LocalDate` to `Date`.

**Defensive copies.** Copy at both boundaries.
- In the constructor, so the caller does not keep a handle: `this.tags = List.copyOf(tags)`. `List.copyOf` (Java 10) returns an unmodifiable list and rejects `null` elements.
- In getters, return an immutable collection or a copy. `Collections.unmodifiableList(list)` only wraps the list. It is a read-only view, so later changes to the underlying list show through. Combine a view with a copy.
- Validate the copy, not the original. Otherwise another thread can change the original between your check and your copy.

**Records.** A record is shallowly immutable: its fields cannot be assigned again, but a `List` component is still shared. Copy in a compact constructor.

```java
record Order(String id, List<String> lines) {
    Order { lines = List.copyOf(lines); }
}
```

**Why bother.** Immutable objects need no locks to share between threads, as long as all fields are final and `this` does not escape. They are safe as `HashMap` keys, easy to cache and reuse, and a failed update cannot leave them half changed. The price is one new object per change. Use a builder or "wither" methods (`withName(...)`) for large objects. The tutorial notes that the cost of creating objects is often overestimated.

```java run
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class Main {
    static final class Leaky {
        private final List<String> tags;
        Leaky(List<String> tags) { this.tags = tags; }      // keeps the caller's list
        List<String> tags() { return tags; }                // hands out its own list
    }
    static final class Safe {
        private final List<String> tags;
        Safe(List<String> tags) { this.tags = List.copyOf(tags); }   // immutable copy
        List<String> tags() { return tags; }
    }
    public static void main(String[] args) {
        List<String> input = new ArrayList<>(List.of("a", "b"));
        Leaky leaky = new Leaky(input);
        Safe safe = new Safe(input);
        input.add("c");                              // the caller changes its own list
        assert leaky.tags().size() == 3;             // the "immutable" object changed
        assert safe.tags().size() == 2;
        leaky.tags().clear();                        // and any caller can empty it
        assert leaky.tags().isEmpty();
        try {
            safe.tags().add("x");
            assert false : "unreachable";
        } catch (UnsupportedOperationException expected) {
            System.out.println("the copy rejects changes");
        }
        List<String> view = Collections.unmodifiableList(input);
        input.add("d");
        assert view.contains("d");                   // a view shows later changes
    }
}
```

**Follow-ups to expect**
- Is `String` immutable in every sense? Its characters and length never change. The JDK caches the hash code inside the object, which callers cannot observe.
- How do you "change" an immutable object? Create a modified copy with a constructor, a builder, or a `withX` method.
- Does a class with only final fields count as immutable? Not if a field refers to a mutable object that is shared.

WATCH: A getter that returns the internal list or array undoes everything. Look for `return items;` in code review.
SEE: JV1.4, JV1.5
READ: [A Strategy for Defining Immutable Objects](https://docs.oracle.com/javase/tutorial/essential/concurrency/imstrat.html) · [List (Java SE 25 API)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/List.html)

### 4. ★★★ Why is String immutable, what is the string pool, and what does new String("a") == "a" return?
KEYWORDS: String, immutable, string pool, intern, StringBuilder, concatenation, ==, constant expression
> **`String` is immutable, so it can be pooled, cached, shared between threads and used as a map key. `new String("a") == "a"` is `false`.** Literals and compile-time constants are interned in the string pool, so equal literals are one object. `new String("a")` always creates a separate object, so `==` compares two references. Compare strings with `equals`. Use `StringBuilder` when you build text in a loop.

**Why immutable.** A string used as a class name, file path, URL or SQL text cannot change after a security check. Strings are safe to share between threads without locks. The hash code can be cached inside the object, which makes strings fast map keys. And the JVM can share one instance among equal literals.

**The pool.** The JLS says that string literals, and strings that are values of constant expressions, are interned: there is one shared instance per distinct value.
- `"hello" == "hello"` is `true`.
- `"hel" + "lo" == "hello"` is `true`, because javac folds a constant expression. The same holds when the parts are `final` variables with constant initialisers.
- `new String("hello") == "hello"` is `false`, because `new` always creates a fresh object.
- `half + "lo"`, where `half` is an ordinary variable, creates a new object at run time.
- `s.intern()` returns the pooled instance. `s.intern() == t.intern()` exactly when `s.equals(t)`.

So `==` on strings is almost always a bug. Use `equals`, or `Objects.equals` if `null` is possible.

**Is intern() useful?** Rarely. It can save memory if you hold millions of equal, long-lived strings, but the pool is a hash table with its own cost. G1 can also deduplicate strings by itself (`-XX:+UseStringDeduplication`, JEP 192). Measure before you intern.

**Building strings**
- A single expression such as `a + b + c` is fine. Since Java 9, javac compiles it to an `invokedynamic` call (JEP 280), so the JVM can choose an efficient strategy.
- In a loop, `s += x` creates a new string and copies all earlier characters on each pass, which is O(n squared). Use one `StringBuilder`. It is fast and not thread-safe. `StringBuffer` is the old synchronised version and is rarely needed.
- For collections, use `String.join` or `Collectors.joining`.
- Since Java 9, strings that contain only Latin-1 characters use one byte per character internally (compact strings, JEP 254). Your code does not change.

```java run
public class Main {
    public static void main(String[] args) {
        String a = "hello";
        String b = "hello";
        String c = new String("hello");
        assert a == b;                       // the same pooled literal
        assert a != c;                       // a new object on the heap
        assert a.equals(c);
        assert a == c.intern();              // intern returns the pooled instance
        String half = "hel";
        assert a != half + "lo";             // computed at run time: a new object
        final String constHalf = "hel";
        assert a == constHalf + "lo";        // constant expression: folded by javac
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < 3; i++) sb.append(i).append(',');
        assert sb.toString().equals("0,1,2,");
    }
}
```

**Follow-ups to expect**
- What does `intern()` do, and when would you use it? It returns the canonical pooled instance. Use it rarely, only after measuring a real memory problem.
- Is `s1 + s2` always a new object? Yes, unless both sides are constant expressions, which javac folds into one pooled string.
- Why `char[]` for passwords? You can overwrite a `char[]` after use. A `String` cannot be wiped and stays in memory until it is collected.

SAY: "Strings are immutable, so literals can be pooled and shared. `new String` bypasses the pool, so `==` is false. I always use equals."
SEE: JV1.3, JV1.13
READ: [String (Java SE 25 API)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/String.html) · [JEP 280: Indify String Concatenation](https://openjdk.org/jeps/280)

### 5. ★★ Is Java pass-by-value or pass-by-reference? Show it with an object.
KEYWORDS: pass by value, pass by reference, parameter, reference, swap, argument, copy
> **Java is always pass-by-value.** A method receives a copy of the argument. For an object, that copy is a copy of the reference. So the method can change the object and the caller sees it, but assigning a new object to the parameter changes only the local copy. That is why you cannot write a `swap(a, b)` method for two variables.

When you call `f(x)`, Java copies the value of `x` into the parameter. There is no other mode.
- For a primitive, the value is the number itself, so the method works on a private copy.
- For an object, `x` holds a reference. That reference is what gets copied. The caller's variable and the parameter now point at the same object.

This gives two effects, and the program below shows both. First, the method can follow the reference and change the object. The caller sees this. Second, the method can assign a new object to its parameter. This changes only the local copy, so the caller sees nothing. The second effect is what separates pass-by-value from pass-by-reference. In a language with real references, such as C++ with `T&`, the parameter is an alias of the caller's variable, so a `swap` function works. Java has no such alias.

The confusion has two sources. People see the first effect and conclude "by reference". And immutable types such as `String` and `Integer` hide the first effect, because "changing" them creates a new object, so they seem to behave like primitives.

Practical consequences:
- Return the new value instead of expecting the callee to update your variable.
- If you need several results, return a small record.
- The callee holds a live handle to your mutable object. That is why defensive copies matter at API boundaries.

```java run
public class Main {
    static void mutate(StringBuilder sb) { sb.append(" world"); }          // changes the shared object
    static void reassign(StringBuilder sb) { sb = new StringBuilder("x"); } // changes only the copy
    static void swap(StringBuilder a, StringBuilder b) {
        StringBuilder tmp = a; a = b; b = tmp;                              // swaps two local copies
    }
    static void increment(int n) { n++; }
    static void fill(int[] array) { array[0] = 99; }                        // arrays are objects too

    public static void main(String[] args) {
        StringBuilder text = new StringBuilder("hello");
        mutate(text);
        assert text.toString().equals("hello world");
        reassign(text);
        assert text.toString().equals("hello world");     // unchanged by the reassignment
        StringBuilder a = new StringBuilder("A"), b = new StringBuilder("B");
        swap(a, b);
        assert a.toString().equals("A") && b.toString().equals("B");
        int count = 1;
        increment(count);
        assert count == 1;
        int[] numbers = {1, 2, 3};
        fill(numbers);
        assert numbers[0] == 99;
        String s = "x";
        s.concat("y");                                    // returns a new string, s is unchanged
        assert s.equals("x");
    }
}
```

SAY: "Java is always pass-by-value. With objects, the value that is copied is the reference."
WATCH: Do not answer "primitives by value, objects by reference". Interviewers listen for the exact point: the reference itself is passed by value.
SEE: JV1.3
READ: [Passing Information to a Method (Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/javaOO/arguments.html)

### 6. ★★ In what order does Java initialise statics, fields, instance blocks and constructors, and why is calling an overridable method from a constructor a bug?
KEYWORDS: initialisation order, static block, instance initialiser, constructor, super, overridable method, flexible constructor bodies, JEP 513
> **Statics run once when the class is initialised, superclass first. For each `new`, fields get default values, then the superclass constructor runs, then this class's field initialisers and instance blocks, then the constructor body.** So a superclass constructor that calls an overridable method runs the subclass override before the subclass fields are set, and it sees `null` or `0`. Call only `private`, `final` or `static` methods from constructors.

**Class initialisation** (JLS 12.4) happens once per class, the first time the class is needed: a `new`, a static method call, or use of a non-constant static field. The superclass is initialised first. Static field initialisers and `static { }` blocks run in source order.

**Object creation** (JLS 12.5) follows these steps.
1. Memory is allocated and every field gets its default value (`0`, `false`, `null`).
2. The constructor starts with the superclass constructor (`super(...)`, explicit or implicit). That constructor follows the same steps.
3. This class's field initialisers and instance initialiser blocks run, in source order.
4. The rest of the constructor body runs.

**The bug.** Unlike C++, Java does not change method dispatch while an object is being built. The JLS states this explicitly. If a superclass constructor calls an overridable method, the subclass version runs while the subclass fields are still at step 1, so it reads `null` or `0`. Even a `final` field can be seen with its default value. A field initialiser can also overwrite what the early call did, because it runs after `super(...)` returns.

**Fixes.** Do not call overridable methods from constructors. Methods that are `private`, `final` or `static` are safe. Alternatively use a factory method plus an `init()` step, pass data through constructor parameters, or make the class `final`.

**Java 25.** Flexible constructor bodies (JEP 513, final in Java 25) allow statements before `super(...)`. That code must not use `this`, with one exception: it may assign fields that are declared in the same class and have no initialiser. In the program, `Fixed` assigns `name` before `super()`, so the override sees the real value. The feature also lets a constructor validate its arguments before calling the superclass. Use it only when your runtime is Java 25 or newer.

```java run
import java.util.ArrayList;
import java.util.List;

public class Main {
    static final List<String> LOG = new ArrayList<>();

    static class Parent {
        static { LOG.add("Parent static"); }
        { LOG.add("Parent instance block"); }
        Parent() { LOG.add("Parent constructor"); describe(); }
        void describe() { }
    }
    static class Child extends Parent {
        static { LOG.add("Child static"); }
        private String name = "child";
        { LOG.add("Child instance block"); }
        Child() { LOG.add("Child constructor"); }
        @Override void describe() { LOG.add("describe sees name=" + name); }
    }
    static class Fixed extends Parent {
        private final String name;            // blank final: no initialiser
        Fixed(String name) {
            this.name = name;                 // Java 25: allowed before super(...)
            super();
        }
        @Override void describe() { LOG.add("describe sees name=" + name); }
    }
    public static void main(String[] args) {
        new Child();
        assert LOG.equals(List.of("Parent static", "Child static", "Parent instance block",
            "Parent constructor", "describe sees name=null", "Child instance block",
            "Child constructor")) : LOG;
        LOG.clear();
        new Fixed("fixed");
        assert LOG.equals(List.of("Parent instance block", "Parent constructor",
            "describe sees name=fixed")) : LOG;
    }
}
```

WATCH: A `private final String name = "child";` is a constant variable, and javac inlines its value. An override would then see the right value by accident. Use a non-constant initialiser when you test this trap.
SEE: JV1.8, JV1.16
READ: [JLS 12.5: Creation of New Class Instances](https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.5) · [JEP 513: Flexible Constructor Bodies](https://openjdk.org/jeps/513)

### 7. ★★★ When do you choose an interface over an abstract class, and how does Java resolve the diamond problem with default methods?
KEYWORDS: interface, abstract class, default method, static method, private method, diamond problem, multiple inheritance, Interface.super
> **Use an interface for a capability or contract. Use an abstract class when subclasses share state or constructor logic.** Since Java 8 interfaces can have `default` and `static` methods, and since Java 9 `private` ones, but never instance fields. A class can implement many interfaces but extend one class. If two defaults clash, the class must override and can pick one with `A.super.m()`. A method from a class always beats an interface default.

| Feature | Interface | Abstract class |
|---|---|---|
| Instance fields (state) | No, only constants | Yes |
| Constructors | No | Yes |
| How many a class can use | Many | One |
| Method bodies | `default`, `static`, `private` | Any |
| Member access | Public (private since Java 9) | Any level |

**Choose by purpose.** An interface describes a role (`Comparable`, `Runnable`) or a contract between modules. Use an abstract class when subclasses share fields, need common constructor logic, or follow a template method (an algorithm skeleton that calls abstract steps). Often the best design uses both: an interface for the contract and an optional skeletal abstract class, as `List` and `AbstractList` do. Interfaces are easier to mock, easier to implement with lambdas and easier to evolve in public APIs.

**What default methods are for.** Java 8 added them so a published interface can grow without breaking existing implementors. `Collection.stream()`, `List.sort(...)` and `Map.getOrDefault(...)` are defaults. Static interface methods hold helpers, and private ones let defaults share code. A default method has no instance state: it can only call the interface's other methods. It also cannot redefine `equals`, `hashCode` or `toString`; that is a compile-time error (JLS 9.2).

**The diamond problem.** In C++ the diamond duplicates state. Java interfaces have no state, so the only conflict is which behaviour to inherit. The rules:
1. A method inherited from a class wins over any interface default ("class wins").
2. Otherwise the most specific interface wins: a sub-interface's default overrides its parent's.
3. Otherwise the compiler reports an error, and the class must override the method. It can call a parent's version explicitly with `Walker.super.move()`.

```java run
public class Main {
    interface Walker { default String move() { return "walk"; } }
    interface Swimmer { default String move() { return "swim"; } }
    interface Runner extends Walker { @Override default String move() { return "run"; } }

    static class Duck implements Walker, Swimmer {          // must override: unrelated defaults
        @Override public String move() { return Walker.super.move() + "+" + Swimmer.super.move(); }
    }
    static class Base { public String move() { return "base"; } }
    static class Robot extends Base implements Walker { }   // the class method wins
    static class Sprinter implements Walker, Runner { }     // the more specific interface wins
    // static class Bad implements Walker, Swimmer { }      // does not compile: unrelated defaults

    public static void main(String[] args) {
        assert new Duck().move().equals("walk+swim");
        assert new Robot().move().equals("base");
        assert new Sprinter().move().equals("run");
    }
}
```

**Follow-ups to expect**
- When would you still choose an abstract class? When subclasses share fields or constructor logic, when you need `protected` hooks, or when some methods must stay `final`.
- Why can an interface not provide a default `equals`? Every class inherits `Object.equals`, and the class always wins, so such a default could never run. The compiler forbids it.
- Can a functional interface have default methods? Yes, as long as exactly one abstract method remains.

WATCH: Adding a default method to a widely used interface can still clash with a method in someone's class or with another interface. Add defaults carefully.
SEE: JV1.8, JV1.16
READ: [Default Methods (Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/IandI/defaultmethods.html) · [JLS 9.4.1.3: Inheriting Methods with Override-Equivalent Signatures](https://docs.oracle.com/javase/specs/jls/se25/html/jls-9.html#jls-9.4.1.3)

### 8. ★★ Why do people say "favour composition over inheritance", and what is the fragile base class problem?
KEYWORDS: composition, inheritance, fragile base class, delegation, decorator, forwarding, design for inheritance, Liskov
> **Inheritance couples a subclass to the implementation details of its superclass, so a harmless change in the parent can break the child.** Composition keeps the other object in a private field and forwards calls, so it depends only on the public contract. Inherit only for a true is-a relationship in a class that is designed and documented for extension. Otherwise delegate, and make your own classes `final`.

**The problem.** A subclass depends on how its superclass works inside, not only on what it promises. `CountingSet` below overrides `add` and `addAll` to count insertions. It looks right, but the inherited `addAll` calls `add` for every element, so three elements are counted twice and `added` is 6. The `AbstractCollection` documentation describes this self-use, but `HashSet` makes no promise about it. If you "fix" the subclass by dropping its `addAll` override, it works only until the JDK changes the implementation.

Other forms of the same fragility:
- The parent adds a method that clashes with one in your subclass.
- The parent changes which overridable methods it calls, or in what order.
- The parent exposes `protected` fields, and the subclass relies on their exact behaviour.
- The subclass breaks an invariant that the parent's other methods assume.

A change that is safe for the parent's own callers can break its subclasses. That is what "fragile" means.

**Composition and delegation.** Hold the other object in a private field and forward calls to it. The wrapper depends only on the public contract, so internal changes in the wrapped class cannot break it. You can swap the wrapped object, wrap any implementation of an interface, and stack behaviours (the decorator pattern). The cost is forwarding code, which an IDE can generate, and the wrapper is not a subtype of the wrapped class.

**When inheritance is fine**
- A true is-a relationship in a class that is designed and documented for extension, with its self-use documented: `AbstractList` and `HttpServlet` are examples.
- Closed hierarchies that you control, such as sealed types.
- Otherwise make classes `final`. Effective Java puts it as "design and document for inheritance, or else prohibit it".

```java run
import java.util.Collection;
import java.util.HashSet;
import java.util.List;
import java.util.Set;

public class Main {
    static class CountingSet<E> extends HashSet<E> {                // inheritance
        int added;
        @Override public boolean add(E e) { added++; return super.add(e); }
        @Override public boolean addAll(Collection<? extends E> c) {
            added += c.size();
            return super.addAll(c);              // the inherited addAll calls add() again
        }
    }
    static class CountingSetByDelegation<E> {                      // composition
        private final Set<E> inner = new HashSet<>();
        int added;
        boolean add(E e) { added++; return inner.add(e); }
        boolean addAll(Collection<? extends E> c) {
            boolean changed = false;
            for (E e : c) changed |= add(e);
            return changed;
        }
        int size() { return inner.size(); }
    }
    public static void main(String[] args) {
        CountingSet<String> a = new CountingSet<>();
        a.addAll(List.of("x", "y", "z"));
        assert a.size() == 3;
        assert a.added == 6;                     // three elements counted twice
        CountingSetByDelegation<String> b = new CountingSetByDelegation<>();
        b.addAll(List.of("x", "y", "z"));
        assert b.size() == 3 && b.added == 3;
    }
}
```

WATCH: Do not say "never use inheritance". Say that you use it for designed extension points and prefer delegation for reuse.
SEE: JV1.6, JV1.7
READ: [AbstractCollection (Java SE 25 API)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/AbstractCollection.html) · [Object-Oriented Programming (dev.java)](https://dev.java/learn/language/oop/)

### 9. ★★★ What is type erasure, and what are its practical consequences?
KEYWORDS: type erasure, generics, bridge method, reifiable, generic array, heap pollution, type token, unchecked cast
> **The compiler checks generics and then erases them: at run time `List<String>` and `List<Integer>` are both plain `List`, and casts appear where you read elements.** So you cannot write `new T()`, `new T[n]`, `instanceof List<String>` or `List<int>`. An unchecked cast can plant a wrong object that fails later with a `ClassCastException`, far from the mistake. Frameworks recover generic types from subclasses or fields through reflection.

**What erasure does.** The Oracle tutorial lists three steps. javac replaces each type parameter with its bound, or with `Object` if it has none. It inserts casts where generic values are used. And it generates bridge methods so that overriding still works. No new class is created per parameterisation, so generics cost nothing at run time. Erasure also keeps generic code compatible with class files from before Java 5. The price is that type arguments are not available at run time.

**Consequences**

| Restriction | Why | Workaround |
|---|---|---|
| `new T()` | `T` is gone at run time | pass a `Supplier<T>` or a `Class<T>` |
| `new T[n]` or `new List<String>[n]` | arrays check element types at run time | `List<List<String>>`, `Array.newInstance`, or an `IntFunction<T[]>` |
| `obj instanceof List<String>` | only `List` exists | `instanceof List<?>` and check the elements |
| `List<int>` | type arguments must be reference types | `List<Integer>` or `IntStream` |
| `f(List<String>)` and `f(List<Integer>)` | the same erasure | give the methods different names |
| a generic `Exception` subclass | `catch` could not tell them apart | use a plain exception with a field |

**Heap pollution.** A raw type or an unchecked cast can put the wrong object into a generic collection, and the compiler only warns. The failure appears later, at a cast that javac inserted where you read the element. That is far from the real bug. Treat unchecked warnings as bugs, and suppress one only with a comment that says why it is safe.

**Bounds.** `<T extends Comparable<? super T>>` erases to `Comparable`. With several bounds, the first one is used.

**Type tokens.** Reflection can still read the generic information that javac stores for declarations: field types, method signatures and `extends` clauses. An anonymous subclass such as `new TypeToken<List<String>>() { }` records its type argument in its superclass signature. Jackson's `TypeReference` and Spring's `ParameterizedTypeReference` work this way. The type of a local variable is never available.

**Bridge methods.** `Money implements Comparable<Money>` declares `compareTo(Money)`. javac also generates a synthetic `compareTo(Object)` that casts and calls it, so the interface contract is met at the bytecode level. The program finds it with `isBridge()`.

```java run
import java.lang.reflect.Method;
import java.lang.reflect.ParameterizedType;
import java.lang.reflect.Type;
import java.util.ArrayList;
import java.util.List;

public class Main {
    static abstract class TypeToken<T> {                 // anonymous subclasses keep T
        final Type type =
            ((ParameterizedType) getClass().getGenericSuperclass()).getActualTypeArguments()[0];
    }
    static class Money implements Comparable<Money> {
        final long cents;
        Money(long cents) { this.cents = cents; }
        @Override public int compareTo(Money other) { return Long.compare(cents, other.cents); }
    }
    @SuppressWarnings({"unchecked", "rawtypes"})
    static void pollute(List<String> strings) {
        ((List) strings).add(42);                        // compiles with a warning only
    }
    public static void main(String[] args) {
        assert new ArrayList<String>().getClass() == new ArrayList<Integer>().getClass();
        List<String> names = new ArrayList<>();
        pollute(names);                                  // no error here
        assert names.size() == 1;
        try {
            String first = names.get(0);                 // the inserted cast fails here
            assert false : "unreachable " + first;
        } catch (ClassCastException expected) {
            System.out.println("ClassCastException far from pollute()");
        }
        TypeToken<List<String>> token = new TypeToken<>() { };
        assert token.type.toString().equals("java.util.List<java.lang.String>");
        boolean bridge = false;
        for (Method m : Money.class.getDeclaredMethods()) {
            if (m.isBridge() && m.getName().equals("compareTo")) bridge = true;
        }
        assert bridge;                                   // compareTo(Object) was generated
    }
}
```

**Follow-ups to expect**
- How does Jackson know the element type of a `List<Order>`? From the generic signature of a field or method, or from a type-token subclass. Plain `List.class` carries no element type.
- Why can you not create `new T[n]`? Arrays check their element type at run time, and `T` has been erased. Use `Array.newInstance(clazz, n)`, an `IntFunction<T[]>`, or a `List<T>`.
- What is a bridge method? A synthetic method that javac adds so a generic override still matches the erased signature.

SAY: "Generics are checked at compile time and erased afterwards, so at run time a `List<String>` is just a `List`."
SEE: JV1.10
READ: [Type Erasure (Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/generics/erasure.html) · [Restrictions on Generics (Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/generics/restrictions.html)

### 10. ★★ What do `? extends` and `? super` mean (PECS), and why is List<String> not a List<Object>?
KEYWORDS: wildcard, PECS, bounded type, upper bound, lower bound, invariance, covariance, ArrayStoreException
> **Generics are invariant: `List<String>` is not a `List<Object>`, because otherwise you could add an `Integer` through the `List<Object>` view.** Wildcards restore flexibility. `? extends T` is a producer: you can read `T`s but not add. `? super T` is a consumer: you can add `T`s but read only `Object`. PECS means Producer Extends, Consumer Super. Arrays are covariant instead and fail at run time with `ArrayStoreException`.

**Invariance.** Suppose `List<String>` were a `List<Object>`. Then `List<Object> o = strings; o.add(42);` would compile, and the original `List<String>` would hold an `Integer`. So the compiler refuses. The two types are unrelated, and their common supertype is `List<?>`. Arrays took the other route. `String[]` is an `Object[]`, so the same trick compiles and fails at run time with `ArrayStoreException`. Generics move that check to compile time.

**Wildcards give the flexibility back**

| Type | You can read | You can add |
|---|---|---|
| `List<? extends Number>` | `Number` | nothing (except `null`) |
| `List<? super Integer>` | `Object` | `Integer` and its subtypes |
| `List<?>` | `Object` | nothing (except `null`) |
| `List<Number>` | `Number` | `Number` and its subtypes |

**PECS.** If a parameter produces values that you read, use `? extends T`. If it consumes values that you write, use `? super T`. In `copy(dest, src)`, `src` produces and `dest` consumes. JDK examples: `Collections.copy(List<? super T>, List<? extends T>)`, `Comparator<? super T>` in `List.sort`, and `Function<? super T, ? extends R>` in `Stream.map`. If a parameter does both, use the exact type without a wildcard. Do not use a wildcard in a return type, because it forces every caller to deal with it. This is Oracle's own guideline.

**Why `? super` matters in bounds.** `<T extends Comparable<? super T>>` lets a subclass be sorted with a comparison that its parent defines. Without `? super`, a class that extends a `Comparable` parent could not be passed to a generic sort method.

```java run
import java.util.ArrayList;
import java.util.List;

public class Main {
    static double sum(List<? extends Number> numbers) {         // producer: we only read
        double total = 0;
        for (Number n : numbers) total += n.doubleValue();
        return total;
    }
    static void fill(List<? super Integer> sink, int count) {   // consumer: we only write
        for (int i = 0; i < count; i++) sink.add(i);
    }
    static <T> void copy(List<? super T> dest, List<? extends T> src) {
        for (T item : src) dest.add(item);
    }
    public static void main(String[] args) {
        List<Integer> ints = new ArrayList<>(List.of(1, 2, 3));
        List<Double> doubles = List.of(0.5, 0.5);
        assert sum(ints) == 6.0 && sum(doubles) == 1.0;
        List<Number> numbers = new ArrayList<>();
        List<Object> objects = new ArrayList<>();
        fill(numbers, 2);
        fill(objects, 1);
        copy(numbers, ints);
        copy(numbers, doubles);
        assert numbers.size() == 7 : numbers;
        // List<Number> n = ints;                    // does not compile: generics are invariant
        // List<? extends Number> ro = ints; ro.add(1);   // does not compile: cannot add
        Object[] array = new String[1];              // arrays are covariant ...
        try {
            array[0] = 42;                           // ... so the mistake shows up at run time
            assert false : "unreachable";
        } catch (ArrayStoreException expected) {
            System.out.println("ArrayStoreException");
        }
    }
}
```

WATCH: `List<? extends Number>` is not strictly read-only. You can still call `clear()` or remove through the iterator. You just cannot add a new element.
SEE: JV1.9
READ: [Guidelines for Wildcard Use (Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/generics/wildcardGuidelines.html) · [Wildcards and Subtyping (Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/generics/subtyping.html)

### 11. ★★★ Checked or unchecked exceptions? How do you design custom exceptions and translate them between layers?
KEYWORDS: checked exception, unchecked exception, RuntimeException, custom exception, exception translation, exception chaining, cause, DataAccessException
> **Use checked exceptions only when the caller can realistically recover. Use unchecked ones for programming errors and for failures the caller cannot fix.** Most modern code, including Spring and Hibernate, uses unchecked exceptions because checked ones leak implementation details and do not work with lambdas. Keep a small domain hierarchy with a message and a `cause`. At layer boundaries, translate low-level exceptions into domain ones and keep the original as the cause.

**The mechanics.** `Throwable` has two branches. `Error` (for example `OutOfMemoryError`) is for failures that ordinary code should not try to handle. `Exception` is for the rest. Everything under `Exception` is checked, so the compiler forces you to catch it or declare it with `throws`, except `RuntimeException` and its subclasses, which are unchecked (JLS 11.1.1).

**A usable guideline**
- Programming errors (a null argument, a bad index, a violated precondition, an illegal state): unchecked. The caller cannot fix a bug at run time, so a forced `catch` helps nobody.
- A recoverable condition where you want every caller to decide (a payment was declined, a file chosen by the user is missing): checked is defensible.
- Everything else in application code (database down, remote call failed, configuration missing): unchecked, handled once at a boundary, where you map it to a response or a retry.

Checked exceptions have real costs. Every layer must declare or wrap them. They leak implementation types, such as `SQLException` in a service interface. Adding one to a method breaks all callers. And they do not work with lambdas, because the standard functional interfaces declare no exceptions. That is why Spring translates `SQLException` into the unchecked `DataAccessException` hierarchy.

**Custom exceptions**
- Extend `RuntimeException` (or `Exception` if it is truly checked). Offer a constructor with a message and one with a message plus a `cause`.
- Name the failure, not the layer: `OrderNotFoundException`, not `ServiceException`. Keep the hierarchy small: one base type per module and a few subclasses that callers want to tell apart.
- Add fields that help handling, such as an id or an error code. Do not put secrets or personal data in the message.
- Do not use exceptions for normal control flow. Creating one captures a stack trace, which is slow.

**Translation and chaining.** At a layer boundary, catch the low-level exception and throw one that fits the layer's abstraction. Pass the original as the cause, as the program shows. The caller then sees `OrderNotFoundException` instead of `SQLException`, and the log still shows the whole chain. Log or rethrow, not both: log once, at the boundary that finally handles the failure. Inside a lambda, wrap a checked exception (`UncheckedIOException` exists for `IOException`).

```java run
public class Main {
    static class OrderNotFoundException extends RuntimeException {
        final long orderId;
        OrderNotFoundException(long orderId, Throwable cause) {
            super("Order " + orderId + " not found", cause);
            this.orderId = orderId;
        }
    }
    static String loadFromDatabase(long id) throws java.sql.SQLException {
        throw new java.sql.SQLException("no row", "02000");
    }
    static String findOrder(long id) {
        try {
            return loadFromDatabase(id);
        } catch (java.sql.SQLException e) {
            throw new OrderNotFoundException(id, e);        // translate, keep the cause
        }
    }
    public static void main(String[] args) {
        try {
            findOrder(7);
            assert false : "unreachable";
        } catch (OrderNotFoundException e) {
            assert e.orderId == 7;
            assert e.getCause() instanceof java.sql.SQLException;
            assert e.getMessage().equals("Order 7 not found");
        }
    }
}
```

**Follow-ups to expect**
- Why did Spring and Hibernate choose unchecked exceptions? Persistence failures are rarely recoverable at the call site. Checked ones would force `throws` clauses through every layer and leak the persistence technology.
- What do you do with a checked exception inside a stream lambda? Wrap it in an unchecked one (for example `UncheckedIOException`), or move the call into a helper method that wraps it.
- Where do you log exceptions? Once, at the boundary that finally handles them, such as a REST exception handler. Not in every layer.

WATCH: Never write an empty `catch`. If you catch `InterruptedException` and do not rethrow it, restore the flag with `Thread.currentThread().interrupt()`.
SEE: JV1.12
READ: [Unchecked Exceptions: The Controversy (Java Tutorials)](https://docs.oracle.com/javase/tutorial/essential/exceptions/runtime.html) · [Consistent Exception Hierarchy (Spring Framework)](https://docs.spring.io/spring-framework/reference/data-access/dao.html)

### 12. ★★ How does try-with-resources work, what are suppressed exceptions, and what traps does finally have?
KEYWORDS: try-with-resources, AutoCloseable, suppressed exception, finally, return in finally, exception masking, addSuppressed
> **try-with-resources closes every `AutoCloseable` automatically, in reverse order of declaration, even when the body throws.** If both the body and `close()` throw, the body's exception wins and the `close()` exception is attached with `addSuppressed`. In a plain `finally`, a `return` or `throw` replaces the original result or exception, so never return from `finally`.

**try-with-resources.** You declare resources in parentheses after `try`. The JLS rules:
- Resources open from left to right and close in reverse order, after the body and before any `catch` or `finally` block runs.
- If opening a resource throws, the resources that are already open are closed.
- A `null` resource is skipped.
- Since Java 9 you can name an existing `final` or effectively final variable: `try (r1; r2) { ... }`.

**Suppressed exceptions.** If the body throws and `close()` also throws, only one exception can propagate. The body's exception wins. The `close()` exception is attached to it with `addSuppressed` and can be read with `getSuppressed()`. The program shows two resources whose `close()` fails: both failures are suppressed, in closing order. The old `try { ... } finally { r.close(); }` pattern did the opposite. An exception from `close()` replaced the real one, and you debugged the symptom instead of the cause.

**Traps in plain `finally`**
- `return` in `finally` replaces the returned value and discards any exception in flight. javac warns about this with `-Xlint:finally`.
- A `throw` in `finally` masks the original exception.
- The value to return is fixed before `finally` runs. `finally { x = 99; }` does not change a returned `int`, but it does change a returned mutable object.
- `finally` does not run if the JVM exits (`System.exit`, a crash) or the thread never leaves an endless loop.
- Do not close resources by hand when try-with-resources fits.

```java run
import java.util.ArrayList;
import java.util.List;

public class Main {
    static final List<String> LOG = new ArrayList<>();

    static class Res implements AutoCloseable {
        final String name;
        Res(String name) { this.name = name; LOG.add("open " + name); }
        @Override public void close() {
            LOG.add("close " + name);
            throw new IllegalStateException("close failed: " + name);
        }
    }
    @SuppressWarnings("finally")
    static int trap() {
        try {
            throw new RuntimeException("lost");
        } finally {
            return 2;                          // swallows the exception
        }
    }
    public static void main(String[] args) {
        try (Res a = new Res("a"); Res b = new Res("b")) {
            throw new IllegalArgumentException("body failed");
        } catch (IllegalArgumentException e) {
            assert e.getMessage().equals("body failed");
            assert e.getSuppressed().length == 2;
            assert e.getSuppressed()[0].getMessage().equals("close failed: b");
        }
        assert LOG.equals(List.of("open a", "open b", "close b", "close a")) : LOG;
        assert trap() == 2;
    }
}
```

WATCH: Resources opened in the declaration are closed before the `catch` block runs. You cannot use them inside `catch`.
SEE: JV1.11
READ: [The try-with-resources Statement (Java Tutorials)](https://docs.oracle.com/javase/tutorial/essential/exceptions/tryResourceClose.html) · [Throwable (Java SE 25 API)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Throwable.html)

### 13. ★★ Why does Integer a = 127, b = 127 give a == b but 128 does not, and what else can go wrong with boxing?
KEYWORDS: Integer cache, autoboxing, unboxing, valueOf, NullPointerException, ==, equals, wrapper
> **`Integer.valueOf` caches the values -128 to 127, so autoboxing returns the same object for small numbers and a new object for larger ones.** `==` on two `Integer` references compares identity, so use `equals` for boxed values. Other traps: unboxing a `null` throws `NullPointerException`, and boxing inside hot loops creates garbage.

**What happens.** Autoboxing turns `Integer a = 127` into `Integer.valueOf(127)`. `valueOf` keeps a cache of `Integer` objects for -128 to 127, so two boxings of 127 return the same object. For 128 a new object is created each time. The JLS guarantees identical objects for -128 to 127, for `true` and `false`, and for chars up to `\u007f`. Outside that range it promises nothing, and a JVM may cache more. `Long`, `Short`, `Byte` and `Character` have similar caches. Compare boxed values with `equals`.

**Other boxing traps**
- Unboxing `null` throws `NullPointerException`. `int n = map.get(key)` fails if the key is missing. Check for `null`, or use `getOrDefault`.
- The conditional operator can unbox. In `flag ? boxedInteger : 0` the operands are `Integer` and `int`, so the result type is `int`, and a `null` is unboxed. Use `Integer.valueOf(0)` to keep both sides boxed.
- `Long.equals(Integer)` is `false`. `Long one = 1L; one.equals(1)` is `false`, because the literal `1` boxes to `Integer`.
- `==` between an `Integer` and an `int` unboxes the `Integer`, so `c == 128` works. Mixed code like this hides the difference, so avoid it.
- `new Integer(5)` is deprecated since Java 9. Use `valueOf` or autoboxing.
- Performance: a boxed value is an object, about 16 bytes for an `Integer` on a typical 64-bit JVM, and a `List<Integer>` stores references to these objects. A `Long total` updated in a loop allocates on almost every pass. Use primitives, `IntStream`, or a primitive-collection library in hot paths.

```java run
import java.util.HashMap;
import java.util.Map;

public class Main {
    public static void main(String[] args) {
        Integer a = 127, b = 127;
        Integer c = 128, d = 128;
        assert a == b;                       // both come from the cache (-128 to 127)
        assert c != d;                       // two objects (default JVM settings)
        assert c.equals(d);
        assert c == 128;                     // a primitive on one side: unboxed numeric compare
        Long one = 1L;
        assert !one.equals(1);               // the literal 1 is boxed to Integer, not Long
        assert one.equals(1L);

        Map<String, Integer> stock = new HashMap<>();
        try {
            int count = stock.get("apple");  // unboxes null
            assert false : "unreachable " + count;
        } catch (NullPointerException expected) {
            System.out.println("NullPointerException from unboxing");
        }
        Integer missing = null;
        boolean flag = true;
        try {
            Integer result = flag ? missing : 0;     // Integer and int: the type is int
            assert false : "unreachable " + result;
        } catch (NullPointerException expected) {
            System.out.println("NullPointerException from the conditional operator");
        }
        Integer safe = flag ? missing : Integer.valueOf(0);   // both boxed: no unboxing
        assert safe == null;
    }
}
```

WATCH: Say "with default settings" when you claim `128 == 128` is false. The JLS only guarantees the cache for -128 to 127.
SEE: JV1.4, JV1.16
READ: [JLS 5.1.7: Boxing Conversion](https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.7) · [Autoboxing and Unboxing (Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/data/autoboxing.html)

### 14. ★ What do inner, nested and anonymous classes capture, why must captured variables be effectively final, and how can an inner class leak memory?
KEYWORDS: inner class, static nested class, anonymous class, effectively final, capture, this$0, memory leak, lambda
> **A static nested class is just a namespaced class. An inner (non-static) class holds a hidden reference to its outer instance.** Local classes, anonymous classes and lambdas can use local variables only if they are final or effectively final, because they capture copies. The hidden outer reference can keep a large object alive: a long-lived callback written as an inner or anonymous class leaks its outer instance. Prefer static nested classes, or lambdas that do not use `this`.

**Four kinds**
- A *static nested class* is an ordinary class placed inside another for naming and access. It has no outer instance. Builders and `Map.Entry` are examples.
- An *inner class* (a non-static member class) belongs to an instance of the outer class and can read its fields. You create it with `outer.new Inner()`.
- A *local class* is declared inside a method.
- An *anonymous class* is a local class without a name, written in place: `new Runnable() { ... }`.

**Capturing variables.** Local and anonymous classes, and lambdas, may use local variables of the enclosing method only if those are `final` or effectively final (assigned once and never changed). The captured value is copied, so a variable that kept changing would diverge from its copy. The JLS gives the reason: capturing a changing variable would likely cause concurrency problems. Typical workarounds for a counter are `AtomicInteger` or a one-element array, but a different design is usually better. In an anonymous class `this` is the anonymous object. In a lambda `this` is the enclosing instance.

**The hidden reference.** An inner or anonymous class created in an instance context gets a synthetic field, usually named `this$0`, that holds the outer instance. If the inner object outlives the outer one, the outer object and everything it references cannot be collected. Classic cases are listeners, callbacks passed to long-lived executors, and objects stored in static caches. Since JDK 18, javac leaves the field out when the inner class never uses the outer instance. A class that does use it, a serialisable inner class, and code from older compilers still carry it. A lambda captures `this` only when it uses it. Double-brace initialisation (`new ArrayList<>() {{ add("a"); }}`) creates an anonymous subclass with the hidden reference, so use `List.of(...)` instead.

**Rules of thumb.** Make nested classes `static` unless they need the outer instance. Keep long-lived callbacks free of outer references. Unregister listeners.

```java run
import java.lang.reflect.Field;
import java.util.function.Supplier;

public class Main {
    private final byte[] payload = new byte[1024];
    class Inner { int size() { return payload.length; } }     // uses the outer instance
    static class Nested { int size() { return 0; } }          // has no outer instance

    static boolean hasOuterReference(Class<?> c) {
        for (Field f : c.getDeclaredFields()) {
            if (f.getType() == Main.class && f.isSynthetic()) return true;
        }
        return false;
    }
    public static void main(String[] args) {
        assert hasOuterReference(Inner.class);
        assert !hasOuterReference(Nested.class);
        Main outer = new Main();
        Main.Inner inner = outer.new Inner();
        assert inner.size() == 1024;
        int base = 10;                        // effectively final: never reassigned
        Supplier<Integer> s = () -> base + 1;
        assert s.get() == 11;
        // base++;                            // would break the capture: does not compile
    }
}
```

WATCH: "Effectively final" means the variable is never reassigned. It does not mean the object behind it is immutable.
SEE: JV1.6
READ: [Nested Classes (Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/javaOO/nested.html) · [JLS 15.27.2: Lambda Body](https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.27.2)

### 15. ★ Why is an enum the best way to write a singleton, and what else are enums good for?
KEYWORDS: enum, singleton, EnumMap, EnumSet, constant-specific body, ordinal, values, switch expression
> **An enum is a fixed set of instances, created once by the JVM, even under serialisation and reflection.** That makes a single-constant enum the safest singleton. Constants can carry fields and their own method bodies, which replaces `switch` on a type code. Use `EnumMap` and `EnumSet` for enum keys: they are array and bit-vector based, fast, and iterate in declaration order.

**What an enum is.** An enum is a class with a fixed set of instances, created when the class is initialised. Its constructor is implicitly private, and `new` is a compile-time error. Enums extend `java.lang.Enum`, so they cannot extend another class, but they can implement interfaces. Compare with `==`. `values()` returns a new array on every call, so cache it in hot code. `valueOf` throws `IllegalArgumentException` for an unknown name. `ordinal()` changes when you reorder constants, so never store it. In JPA use `@Enumerated(EnumType.STRING)`.

**Singleton.** Write `enum Registry { INSTANCE; ... }`. Class initialisation is thread-safe. Serialisation keeps a single instance, because enum constants are serialised by name. Reflection cannot create a second instance: `Constructor.newInstance` throws `IllegalArgumentException` for enums. That is why Effective Java recommends it. The limits: it cannot extend a class, it is created when the enum class is first used, and it is hard to replace in tests. In Spring applications let the container manage singleton beans instead.

**Behaviour per constant.** Constants can have fields set through the constructor, or a body per constant that implements an abstract method, as `Op` does in the program. This replaces `switch` on a type code, and adding a constant forces you to implement the method. A `switch` expression over an enum without `default` must cover every constant, so adding a constant breaks the build where you forgot it. A `default` branch hides that safety net.

**EnumMap and EnumSet.** `EnumMap` is backed by an array indexed by ordinal. `EnumSet` is a bit vector. Both are compact and fast, iterate in declaration order, and are the standard replacements for `HashMap<MyEnum, V>` and for `int` bit flags.

```java run
import java.lang.reflect.Constructor;
import java.util.EnumMap;
import java.util.EnumSet;
import java.util.Map;

public class Main {
    enum Op {
        ADD("+") { int apply(int a, int b) { return a + b; } },
        MUL("*") { int apply(int a, int b) { return a * b; } };
        final String symbol;
        Op(String symbol) { this.symbol = symbol; }
        abstract int apply(int a, int b);
    }
    enum Registry { INSTANCE; int hits; int hit() { return ++hits; } }
    enum Day { MON, TUE, WED, THU, FRI, SAT, SUN }

    public static void main(String[] args) throws Exception {
        assert Op.ADD.apply(2, 3) == 5 && Op.MUL.apply(2, 3) == 6;
        assert Op.valueOf("MUL").symbol.equals("*");
        assert Registry.INSTANCE.hit() == 1 && Registry.INSTANCE.hit() == 2;
        Constructor<Registry> ctor = Registry.class.getDeclaredConstructor(String.class, int.class);
        ctor.setAccessible(true);
        try {
            ctor.newInstance("COPY", 1);
            assert false : "unreachable";
        } catch (IllegalArgumentException expected) {
            System.out.println(expected.getMessage());
        }
        Map<Day, Integer> hours = new EnumMap<>(Day.class);
        hours.put(Day.FRI, 6);
        hours.put(Day.MON, 8);
        assert hours.keySet().iterator().next() == Day.MON;    // declaration order
        EnumSet<Day> weekend = EnumSet.of(Day.SAT, Day.SUN);
        assert EnumSet.complementOf(weekend).size() == 5;
        assert Day.values() != Day.values();                   // a fresh array each call
    }
}
```

WATCH: Keep enum state immutable. A mutable field in an enum is global mutable state shared by the whole JVM.
READ: [Enum Types (Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/javaOO/enum.html) · [EnumSet (Java SE 25 API)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/EnumSet.html)

### 16. ★★ What is the difference between overloading and overriding, and how does Java choose among overloads?
KEYWORDS: overloading, overriding, static dispatch, dynamic dispatch, overload resolution, varargs, boxing, null argument, covariant return
> **Overloading is chosen by the compiler from the declared argument types. Overriding is chosen at run time from the actual class of the object.** Overloads with the same name and different parameters are separate methods, so `print(Object)` is called for a variable declared as `Object` even if it holds a `String`. Overload resolution tries exact and widening matches first, then boxing, and varargs last. Static, private and final methods and fields are never overridden.

| Aspect | Overloading | Overriding |
|---|---|---|
| Signature | same name, different parameters | same name and parameter types |
| Chosen | at compile time | at run time |
| Chosen from | declared types of the arguments | actual class of the receiver |
| Return type | free | same, or a covariant subtype |
| Checked exceptions | free | not broader than the parent's |

**Overriding rules.** Always write `@Override`, so a typo becomes a compile error. An override may not reduce visibility. `static` methods are hidden, not overridden, and `private` and `final` methods cannot be overridden. Fields are hidden too: `a.name` uses the declared type of `a`, not the object's class.

**Overload resolution** (JLS 15.12.2) runs in three phases. It stops at the first phase that finds an applicable method, then picks the most specific one.
1. Strict: widening and subtyping only, no boxing and no varargs.
2. Loose: boxing and unboxing are allowed.
3. Variable arity: varargs methods are considered.

Consequences you can predict:
- `f(5)` with `f(long)` and `f(Integer)` calls `f(long)`: widening in phase 1 beats boxing in phase 2.
- `g(null)` with `g(Object)` and `g(String)` calls `g(String)`, the most specific. With `g(String)` and `g(Integer)` the call is ambiguous and does not compile.
- A varargs method is used only if nothing else fits. Declaring `m(Object...)` next to `m(Object)` can change which method `m(null)` calls.
- `list.remove(1)` on a `List<Integer>` removes the element at index 1, because `remove(int)` wins in phase 1. To remove the value 1, write `list.remove(Integer.valueOf(1))`.

**Static dispatch has a consequence.** With `describe(Animal)` and `describe(Dog)`, the call `describe(a)` for a variable declared as `Animal` that holds a `Dog` runs `describe(Animal)`. Java does not dispatch on argument types at run time. The Visitor pattern exists to get around this.

```java run
import java.util.ArrayList;
import java.util.List;

public class Main {
    static class Animal { String name = "animal"; String sound() { return "..."; } }
    static class Dog extends Animal { String name = "dog"; @Override String sound() { return "woof"; } }
    static String describe(Animal a) { return "animal"; }
    static String describe(Dog d) { return "dog"; }
    static String f(long x) { return "long"; }
    static String f(Integer x) { return "Integer"; }
    static String f(int... x) { return "varargs"; }
    static String g(Object o) { return "Object"; }
    static String g(String s) { return "String"; }

    public static void main(String[] args) {
        Animal a = new Dog();
        assert a.sound().equals("woof");            // overriding: the run-time class decides
        assert describe(a).equals("animal");        // overloading: the declared type decides
        assert a.name.equals("animal");             // fields are hidden, not overridden
        assert f(5).equals("long");                 // widening beats boxing
        assert f().equals("varargs");               // varargs only when nothing else fits
        assert g(null).equals("String");            // the most specific overload
        Object o = "text";
        assert g(o).equals("Object");               // declared type, not the actual type
        List<Integer> list = new ArrayList<>(List.of(10, 20, 30));
        list.remove(1);                             // remove(int index)
        assert list.equals(List.of(10, 30));
        list.remove(Integer.valueOf(10));           // remove(Object)
        assert list.equals(List.of(30));
    }
}
```

WATCH: Mention that overload resolution ignores the return type and the run-time type of the arguments. Those two points are what interviewers test.
SEE: JV1.6, JV1.13
READ: [JLS 15.12.2: Determine Method Signature](https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2) · [Overriding and Hiding Methods (Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/IandI/override.html)

## Practice
**Exercise 1: break equals and hashCode on purpose (30 minutes).**
1. Write `Money(long cents, String currency)` with `equals` only. Put two equal instances into a `HashSet` and a `HashMap` and print what `contains` and `get` return.
2. Add `hashCode` with `Objects.hash` and run again.
3. Add a subclass that adds a field and overrides `equals` with `instanceof`. Show that symmetry breaks. Then rewrite the base as a record and compare.

Done when: you can name the five properties of `equals` without notes and explain why the first version put "duplicates" into the set.

**Exercise 2: predict the output (25 minutes).**
1. Write three classes (grandparent, parent, child). Give each a static block, an instance block, a field initialiser that prints, and a constructor that prints. Let the parent constructor call an overridable method that the child overrides.
2. Write down the expected output before you run the program. Run it and fix every mismatch in your mental model.
3. Remove the bug in three ways: a `private` method, a factory method with `init()`, and (Java 25) assigning the field before `super(...)`.

Done when: your prediction matches the output twice in a row and you can state the order in one breath.

**Exercise 3: generics and exceptions lab (45 minutes).**
1. Write `static <T> void copy(List<? super T> dst, List<? extends T> src)` and call it with `List<Number>` and `List<Integer>`. Then change the signature to `List<T>` for both and see which calls stop compiling.
2. Prove erasure with reflection: print the classes of two lists with different type arguments, and read the generic superclass of an anonymous `TypeToken` subclass.
3. Write a resource whose `close()` throws. Use it in try-with-resources with a body that also throws and print `getSuppressed()`. Then rewrite it with `try`/`finally` and watch the body exception disappear.

Done when: you can explain PECS using your own `copy` method as the example, and say why `try`/`finally` loses the body exception.

## Further reading
- [Object (Java SE 25 API)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Object.html) - the official equals and hashCode contract
- [Lesson: Generics (Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/generics/index.html) - bounded types, wildcards, erasure and the restrictions, with examples
- [JLS chapter 12: Execution](https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html) - exact rules for class initialisation and object creation
- [JEP 513: Flexible Constructor Bodies](https://openjdk.org/jeps/513) - Java 25 change to constructors and the overridable-method trap
- [A Strategy for Defining Immutable Objects](https://docs.oracle.com/javase/tutorial/essential/concurrency/imstrat.html) - Oracle's checklist for immutable classes
- [Default Methods (Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/IandI/defaultmethods.html) - interface evolution and conflict rules
- [Lesson: Exceptions (Java Tutorials)](https://docs.oracle.com/javase/tutorial/essential/exceptions/index.html) - checked and unchecked exceptions, chaining and try-with-resources
- [Object-Oriented Programming (dev.java)](https://dev.java/learn/language/oop/) - modern overview of classes, interfaces, records and inheritance
