# JV5 · Java 17 to 25
RATING: 3
DEPTH: Very likely asked at senior level as "what changed in Java since 8" or "what do you use from Java 17 or 21". Know records, sealed types, pattern matching, virtual threads, what is final and what is still preview, and how to choose an LTS.

## Notes
Java ships a feature release every six months. Only some releases are long-term support (LTS): 8, 11, 17, 21 and 25. Production systems usually stay on LTS. Employers ask this topic to learn whether you write modern Java and whether you can migrate old code safely.

### Release facts (checked on openjdk.org, December 2026)
| Release | General availability | LTS | Features a backend engineer should know |
|---|---|---|---|
| 17 | September 2021 | yes | sealed classes (JEP 409), strong encapsulation of JDK internals (JEP 403), records and text blocks already final |
| 21 | 19 September 2023 | yes | virtual threads (JEP 444), record patterns (440), pattern matching for `switch` (441), sequenced collections (431), generational ZGC (439) |
| 25 | 16 September 2025 | yes | scoped values final (506), flexible constructor bodies (513), compact source files and instance `main` (512), module import declarations (511), compact object headers (519), generational Shenandoah (521) |
| 26 | 17 March 2026 | no | HTTP/3 in the HTTP client (517), structured concurrency sixth preview (525), G1 throughput work (522) |
| 27 | 15 September 2026 | no | G1 default in all environments (523), compact object headers by default (534), post-quantum hybrid key exchange for TLS 1.3 (527), structured concurrency seventh preview (533) |

LTS releases come every two years, so the next one after 25 is expected to be 29 in September 2027 (a pattern, not a promise). Releases between LTS versions get updates only for six months.

### Features by Java version (final, not preview)
- 9: modules, `List.of`. 10: `var`. 11: `HttpClient`, `String.isBlank` and `strip`.
- 14: switch expressions. 15: text blocks. 14/15: helpful `NullPointerException` messages.
- 16: records, pattern matching for `instanceof`. 17: sealed classes.
- 18: UTF-8 is the default charset. 21: virtual threads, record patterns, pattern matching for `switch`, sequenced collections.
- 22: unnamed variables and patterns (`_`). 24: stream gatherers, no more pinning in `synchronized`.
- 25: scoped values, flexible constructor bodies.

### Still preview in 25 and later
Structured concurrency (fifth preview in 25, sixth in 26, seventh in 27), primitive types in patterns, stable values and lazy constants. Preview features need `--enable-preview` and can change: do not use them in production code.

WATCH: Say "final" or "preview" for every feature you mention. Mixing them up is the most common way to lose credibility on this topic.

CHEAT:
- LTS releases: 8, 11, 17, 21, 25. Java 27 is out (15 September 2026) but not LTS.
- Records (16), sealed classes (17), pattern matching for `switch` and record patterns (21) are final.
- Virtual threads are final since 21; `synchronized` stopped pinning them in 24 (JEP 491).
- Scoped values are final in 25 (JEP 506). Structured concurrency is still preview (seventh preview in 27).
- Switch expressions (14), text blocks (15), `var` (10) are everyday syntax now.
- Since 17 the JDK internals are strongly encapsulated: `--add-opens` is needed for deep reflection.
- Since 18 the default charset is UTF-8. Since 24 the Security Manager cannot be enabled.
- Java 27 makes G1 the default collector everywhere and compact object headers the default.
- A migration from 8 to 21 or 25 breaks on removed APIs (Java EE modules, Nashorn), illegal reflective access and old libraries.

## Questions
### 1. ★★★ What problems do records, sealed types and pattern matching solve? Show an exhaustive `switch`.
KEYWORDS: records, sealed classes, pattern matching, exhaustive switch, algebraic data types, record patterns
> **Records remove the boilerplate of immutable data classes. Sealed types list every allowed subtype. Pattern matching tests and takes a value apart in one step.** Together they model "one of these shapes" as data, and the compiler checks that a `switch` over a sealed type covers every case, so no `default` is needed.
> Adding a new subtype later makes every incomplete `switch` fail to compile.

A **record** declares `private final` fields, a canonical constructor, accessors, `equals`, `hashCode` and `toString`. A compact constructor validates the arguments. Records are shallowly immutable and cannot extend a class. A **sealed** interface or class names its permitted subclasses (`permits`), which must be `final`, `sealed` or `non-sealed`. **Pattern matching for `switch`** (final in 21) accepts type patterns, record patterns, guards (`when`) and `null`.

```java run
public class Main {
    sealed interface Shape permits Circle, Rectangle, Square { }

    record Circle(double radius) implements Shape {
        Circle {
            if (radius <= 0) {
                throw new IllegalArgumentException("radius must be positive");   // compact constructor
            }
        }
    }

    record Rectangle(double width, double height) implements Shape { }

    record Square(double side) implements Shape { }

    static double area(Shape s) {
        return switch (s) {                                            // exhaustive: the compiler checks every case
            case Circle c -> Math.PI * c.radius() * c.radius();
            case Rectangle(double w, double h) -> w * h;               // record pattern
            case Square sq when sq.side() == 0 -> 0;                   // guard
            case Square sq -> sq.side() * sq.side();
        };
    }

    public static void main(String[] args) {
        assert area(new Rectangle(2, 3)) == 6.0;
        assert area(new Square(4)) == 16.0;
        assert Math.abs(area(new Circle(1)) - Math.PI) < 1e-12;
        assert new Rectangle(1, 2).equals(new Rectangle(1, 2));
        try {
            new Circle(-1);
            throw new AssertionError("expected an exception");
        } catch (IllegalArgumentException expected) {
            // validation in the compact constructor
        }
        System.out.println("ok");
    }
}
```

**Follow-ups to expect**
- When not to use a record? When the type needs mutable state, inheritance, or a JPA entity (entities need a no-argument constructor and mutable fields).
- Why avoid `default` in a switch over a sealed type? It switches off the completeness check.
- Records and serialisation or Jackson? Both work with records in current versions.

WATCH: A record is only shallowly immutable. A record with a `List` component needs `List.copyOf` in its compact constructor.
SEE: JV5.2, JV5.3
READ: [Records (Java Language Updates)](https://docs.oracle.com/en/java/javase/25/language/records.html) · [Sealed Classes (Java Language Updates)](https://docs.oracle.com/en/java/javase/25/language/sealed-classes-and-interfaces.html)

### 2. ★★★ How does pattern matching work for `instanceof` and `switch`?
KEYWORDS: pattern matching, instanceof, switch, guard, when, null handling, dominance, record patterns
> **`obj instanceof String s` tests the type and binds `s` in one step, with no cast.** In a `switch`, `case Integer i when i > 5 ->` matches by type and an extra condition (a guard); `case null` handles null explicitly. Record patterns such as `case Point(int x, int y)` take a record apart and can be nested.
> Order matters: a more general pattern before a specific one is a compile error (dominance).

Without a `case null`, a `switch` on `null` throws `NullPointerException`. Pattern variables have flow-sensitive scope: after `if (!(o instanceof String s)) return;` the name `s` is usable. Java 25 still has *primitive types in patterns* as a preview, so `case int i` on a boxed value is not yet standard.

```java run
public class Main {
    record Point(int x, int y) { }

    record Line(Point from, Point to) { }

    static String describe(Object o) {
        return switch (o) {
            case null -> "null";
            case Integer i when i > 100 -> "big int";
            case Integer i -> "int " + i;
            case String s -> "string of " + s.length();
            case Line(Point(var x1, var y1), Point(var x2, var y2)) -> "line length^2 " + ((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
            default -> "other";
        };
    }

    public static void main(String[] args) {
        assert describe(null).equals("null");
        assert describe(500).equals("big int") && describe(7).equals("int 7");
        assert describe("abc").equals("string of 3");
        assert describe(new Line(new Point(0, 0), new Point(3, 4))).equals("line length^2 25");
        Object o = "text";
        if (o instanceof String s && s.length() == 4) {
            assert s.equals("text");                                   // s is in scope here, no cast
        }
        System.out.println("ok");
    }
}
```

**Follow-ups to expect**
- Why does Java use guards and not `&&` in a case? A case label is a pattern; the guard is a separate boolean condition.
- Is it faster than `instanceof` chains? About the same; the gain is correctness and exhaustiveness.

WATCH: A `default` with a sealed hierarchy hides new subtypes. Keep it only for open hierarchies such as `Object`.
SEE: JV5.1
READ: [Pattern Matching (Java Language Updates)](https://docs.oracle.com/en/java/javase/25/language/pattern-matching.html) · [JEP 441: Pattern Matching for switch](https://openjdk.org/jeps/441)

### 3. ★★★ What changed in your daily code between Java 8 and Java 21 or 25?
KEYWORDS: java 8, java 21, var, text blocks, switch expressions, records, virtual threads, httpclient, modern java
> **Less boilerplate and more safety.** `var`, text blocks, switch expressions, records, sealed types, pattern matching, `List.of`/`Map.of`, `Stream.toList()`, the standard `HttpClient`, helpful NullPointerException messages and UTF-8 by default. **For concurrency:** virtual threads (21) and scoped values (25); `synchronized` no longer pins virtual threads (24).
> **For the platform:** modules and strong encapsulation (since 9 and 17), the Security Manager is gone, and ZGC and G1 improved. Library choice changed too: Jakarta EE namespaces, Spring Boot 3 and 4 need Java 17 or newer.

How to answer in an interview: pick five changes you actually use and show the before and after. Examples: a `Map.of` instead of the static initialiser block; a text block for JSON or SQL; `switch` expression with `yield`; `record` for DTOs; `HttpClient` instead of `HttpURLConnection`; `Optional.orElseThrow()`; `try-with-resources` on an existing variable (Java 9); `String.repeat`, `isBlank`, `strip` (11).

```java run
import java.util.List;
import java.util.Map;

public class Main {
    record User(String name, int age) { }

    public static void main(String[] args) {
        var users = List.of(new User("ann", 31), new User("bob", 17));          // var, List.of, record
        String json = """
                {"name": "ann", "adult": true}
                """;                                                           // text block
        String label = switch (users.get(1).age() / 18) {                      // switch expression
            case 0 -> "minor";
            default -> "adult";
        };
        var adults = users.stream().filter(u -> u.age() >= 18).map(User::name).toList();   // Stream.toList (16)
        assert label.equals("minor") && adults.equals(List.of("ann"));
        assert json.strip().startsWith("{\"name\"");
        assert Map.of("k", 1).get("k") == 1;
        System.out.println("ok");
    }
}
```

**Follow-ups to expect**
- What would you not use yet? Preview features such as structured concurrency.
- What about the module system? Most applications run on the class path; modules matter for the JDK itself and for libraries that ship `module-info`.

SAY: "In daily code I use records for data, switch expressions with pattern matching, text blocks for SQL and JSON, and virtual threads for blocking I/O. I have not put preview APIs into production."
SEE: JV5.1, JV5.4
READ: [Java Language Updates](https://docs.oracle.com/en/java/javase/25/language/) · [dev.java: Learn Java](https://dev.java/learn/)

### 4. ★★★ How do you choose a Java version for production, and what does LTS mean?
KEYWORDS: lts, long-term support, java version, release cadence, support timeline, jdk 25, jdk 27, upgrade
> **Choose the newest LTS that your frameworks support, and plan the next upgrade.** Java 25 is the current LTS (September 2025); the earlier ones are 21, 17, 11 and 8. A non-LTS release such as 26 or 27 gets updates for only six months.
> **LTS means vendors provide security updates for years,** with different dates per vendor (Oracle, Eclipse Temurin, Amazon Corretto, Red Hat and others). Look up the vendor's own timeline before you promise a date.

Practical rules. (1) New services start on the current LTS. (2) Keep a CI job that builds on the next release, so the upgrade is small. (3) Check what your framework needs: Spring Boot 3 requires Java 17 or later, and Boot 4 builds on Spring Framework 7 with a Java 17 baseline and support up to the newest LTS. (4) Container images: use a maintained JRE or JDK image and pin the tag. (5) Do not run production on a release that has lost updates.

The cost of staying on an old LTS is unpatched security issues and missing performance work (for example, generational ZGC in 21, compact object headers in 25). The cost of running a short-lived release is a forced upgrade every six months.

**Follow-ups to expect**
- Is Java 27 worth it? Only if you have the capacity for six-month upgrades; most teams wait for the next LTS.
- Who pays for support? OpenJDK builds from several vendors are free; some vendors sell extended support.

WATCH: Quote dates only after checking the vendor page. Support timelines differ and change.
SEE: JV5.5, JV5.6
READ: [OpenJDK: JDK 25](https://openjdk.org/projects/jdk/25/) · [OpenJDK: JDK 27](https://openjdk.org/projects/jdk/27/) · [Spring Boot system requirements](https://docs.spring.io/spring-boot/system-requirements.html)

### 5. ★★ What do virtual threads, scoped values, stream gatherers and structured concurrency look like today (final or preview)?
KEYWORDS: virtual threads, scoped values, stream gatherers, structured concurrency, preview, jep 444, jep 506, jep 485
> **Final:** virtual threads (21), stream gatherers (24), scoped values (25), sequenced collections (21), record patterns (21). **Still preview:** structured concurrency (fifth preview in 25, sixth in 26, seventh in 27), primitive patterns, stable values and lazy constants.
> Preview APIs need `--enable-preview` and may change, so keep them out of production code.

What each gives you. *Virtual threads* make blocking code scalable (see the concurrency topic). *Scoped values* are immutable per-call context that replaces many `ThreadLocal` uses. *Stream gatherers* (`Stream.gather`) let you write custom intermediate operations such as windowing (`Gatherers.windowFixed`) and scan. *Structured concurrency* treats forked subtasks as one unit of work with fail-fast cancellation.

```java run
import java.util.List;
import java.util.stream.Gatherers;

public class Main {
    static final ScopedValue<String> USER = ScopedValue.newInstance();

    public static void main(String[] args) throws Exception {
        List<List<Integer>> windows = List.of(1, 2, 3, 4, 5).stream()
                .gather(Gatherers.windowFixed(2))                       // stream gatherers, final since Java 24
                .toList();
        assert windows.equals(List.of(List.of(1, 2), List.of(3, 4), List.of(5)));

        ScopedValue.where(USER, "alice").run(() -> {                    // scoped values, final in Java 25
            assert USER.get().equals("alice");
        });

        Thread vt = Thread.ofVirtual().start(() -> { });                // virtual threads, final since Java 21
        vt.join();
        assert vt.isVirtual();
        System.out.println("ok");
    }
}
```

**Follow-ups to expect**
- How do you try a preview feature? `javac --release 25 --enable-preview` and `java --enable-preview`.
- Why do previews exist? So that the community can test an API before it is frozen for good.

WATCH: A preview class file only runs on the exact Java version that compiled it.
SEE: JV5.4
READ: [JEP 485: Stream Gatherers](https://openjdk.org/jeps/485) · [JEP 506: Scoped Values](https://openjdk.org/jeps/506) · [JEP 505: Structured Concurrency (Fifth Preview)](https://openjdk.org/jeps/505)

### 6. ★★★ What breaks when you migrate from Java 8 or 11 to 17, 21 or 25, and how do you do it safely?
KEYWORDS: migration, java 8, strong encapsulation, add-opens, removed apis, jakarta, security manager, jdeps
> **The common breakages are: strong encapsulation of JDK internals (`InaccessibleObjectException`, fix with libraries upgrades or `--add-opens`), removed modules and APIs (Java EE and CORBA in 11, Nashorn), old libraries and bytecode tools that cannot read new class files, and the `javax` to `jakarta` rename in Jakarta EE 9+ frameworks.**
> **Migrate in steps:** build and test on the new JDK, upgrade dependencies first, run `jdeps` and `jdeprscan`, fix warnings, then change the language level.

A checklist. (1) Run the build and tests on the target JDK while still compiling for the old release. (2) Update the build plugins, test frameworks and mocking libraries (Mockito, ByteBuddy, Lombok, JaCoCo, ASM versions must understand the new class file format). (3) `jdeps --jdk-internals` lists uses of internal APIs. (4) Reflection into `java.base` fails by default since Java 17 (JEP 403): upgrade the library, and use `--add-opens` only as a stop-gap. (5) Java EE APIs (JAXB, JAX-WS, `javax.annotation`) must be added as dependencies; Spring Boot 3 and later use `jakarta.*`. (6) The default charset is UTF-8 since 18; the Security Manager is deprecated for removal and cannot be enabled since 24; finalisation is deprecated for removal. (7) Container behaviour: the JVM reads cgroup limits, so re-check heap sizes. (8) Measure: GC defaults and performance changed.

**Follow-ups to expect**
- 8 to 25 in one jump or in steps? Both work. Steps (8 to 11 to 17 to 21) isolate the breakages; one jump is fine for small services with good tests.
- What is the cheapest win after the upgrade? Switching to virtual threads for blocking I/O, and updating the base image.

WATCH: A green build on the new JDK is not enough. Run the integration tests and a load test: reflection and bytecode problems appear at run time.
SEE: JV5.4
READ: [JEP 403: Strongly Encapsulate JDK Internals](https://openjdk.org/jeps/403) · [Spring Boot 3.0 Migration Guide](https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.0-Migration-Guide)

### 7. ★★ What are text blocks, `var` and switch expressions, and what are the style rules?
KEYWORDS: text blocks, var, switch expression, yield, local variable type inference, java 15
> **Text blocks (`"""`) are multi-line string literals with incidental indentation removed. `var` infers the type of a local variable. Switch expressions return a value, use `->` with no fall-through, and must be exhaustive.**
> Use `var` when the type is obvious on the right-hand side; never for fields or method signatures.

Text block rules: the closing delimiter position sets the indentation; trailing spaces are removed; `\` at a line end suppresses the newline; `.formatted(...)` fills values. Good for SQL, JSON and HTML. `var` is not dynamic typing: the type is fixed at compile time. A switch expression with several statements uses `yield` to return a value. A `switch` over an enum without a `default` is checked for completeness when it is an expression.

```java run
import java.util.List;

public class Main {
    enum Day { MON, TUE, SAT, SUN }

    public static void main(String[] args) {
        String sql = """
                SELECT id, name
                FROM users
                WHERE age > %d
                """.formatted(18);
        assert sql.startsWith("SELECT id, name\n") && sql.endsWith("age > 18\n");

        var days = List.of(Day.MON, Day.SAT);
        for (var d : days) {
            int hours = switch (d) {                                   // exhaustive without default for an enum
                case MON, TUE -> 8;
                case SAT, SUN -> {
                    int base = 0;
                    yield base;                                        // a block needs yield
                }
            };
            assert hours == (d == Day.MON ? 8 : 0);
        }
        System.out.println("ok");
    }
}
```

**Follow-ups to expect**
- Can `var` hurt readability? Yes, in `var x = service.process();` where the type is unclear.
- Is the `switch` statement still fall-through? The old `case X:` form still falls through; the arrow form does not.

SEE: JV5.3
READ: [Text Blocks (Java Language Updates)](https://docs.oracle.com/en/java/javase/25/language/text-blocks.html)

### 8. ★★ What do flexible constructor bodies and compact source files (Java 25) change?
KEYWORDS: flexible constructor bodies, jep 513, compact source files, jep 512, instance main, module import, jep 511
> **Flexible constructor bodies (final in 25) let you run statements before `super(...)` or `this(...)`, as long as they do not use the object being built.** You can validate or compute arguments first, and assign your own fields early. **Compact source files and instance `main` (final in 25)** let a small program be a file with a plain `void main()`, and module import declarations (`import module java.base;`) import a whole module.
> The first fixes the old "overridable method called from a super constructor" trap; the second is for teaching and scripts.

Before 25, `super(...)` had to be the first statement, so validation needed a static helper method. Now `Child(int x) { if (x < 0) throw new IllegalArgumentException(); super(x); }` is legal. Code before `super` cannot read `this` and cannot call instance methods, but it can assign fields of the subclass, so a parent constructor that calls an overridden method sees initialised values.

**Follow-ups to expect**
- Are these features for production? Flexible constructor bodies yes; compact source files mainly for learning and scripts.
- Can you still run single-file programs with `java File.java`? Yes, since Java 11.

SEE: JV5.3
READ: [JEP 513: Flexible Constructor Bodies](https://openjdk.org/jeps/513) · [JEP 512: Compact Source Files and Instance Main Methods](https://openjdk.org/jeps/512)

### 9. ★ What do Java 26 and 27 add that matters to a backend engineer?
KEYWORDS: java 26, java 27, g1 default, compact object headers, http/3, post-quantum tls, jep 523, jep 534
> **Java 26 (March 2026): HTTP/3 in the `HttpClient` (JEP 517) and less synchronisation in G1 (JEP 522). Java 27 (September 2026): G1 becomes the default collector in all environments (JEP 523), compact object headers are on by default (JEP 534, less heap per object), and TLS 1.3 gets a post-quantum hybrid key exchange (JEP 527).**
> Neither is an LTS release. Their features reach the next LTS.

What to say: compact object headers shrink each object header from 12 bytes to 8 on typical 64-bit JVMs, which lowers heap use and can improve cache behaviour; check the exact numbers in the JEP and measure your own service. "G1 in all environments" matters for small containers where the JVM used to pick the serial collector. The post-quantum key exchange protects recorded traffic against a future quantum computer.

**Follow-ups to expect**
- Should you move to 27 now? Test it in CI; production waits for an LTS unless you can upgrade every six months.

WATCH: These were checked on the openjdk.org release pages for this document. Verify again before you quote them.
SEE: JV5.4
READ: [JEP 523: Make G1 the Default Garbage Collector in All Environments](https://openjdk.org/jeps/523) · [JEP 534: Compact Object Headers by Default](https://openjdk.org/jeps/534) · [JEP 517: HTTP/3 for the HTTP Client API](https://openjdk.org/jeps/517)

## Practice
**Exercise 1: model with sealed types (30 minutes).** Take a class hierarchy with an `instanceof` chain (for example payment methods). Rewrite it as a sealed interface with records and a `switch`. Add a new subtype and confirm the compiler lists every switch to fix. Done when no `default` remains.

**Exercise 2: a migration dry run (45 minutes).** Take any older project or a sample that uses `javax.xml.bind`, `Nashorn` or reflection into `sun.misc`. Compile and run it on JDK 25, run `jdeps --jdk-internals`, and fix each message. Done when you can list the three most common breakages from your own run.

**Exercise 3: version cheat sheet (20 minutes).** From memory write a table of Java 8, 11, 17, 21, 25 with the three features of each. Check it against the OpenJDK release pages. Done when you can mark each feature final or preview without looking.

## Further reading
- [OpenJDK: JDK 25](https://openjdk.org/projects/jdk/25/) - the JEP list and schedule of the current LTS
- [OpenJDK: JDK 21](https://openjdk.org/projects/jdk/21/) - the previous LTS: virtual threads, record patterns, sequenced collections
- [Java Language Updates](https://docs.oracle.com/en/java/javase/25/language/) - records, sealed classes, pattern matching and text blocks explained
- [dev.java](https://dev.java/learn/) - the official learning site for modern Java
- [JEP 403: Strongly Encapsulate JDK Internals](https://openjdk.org/jeps/403) - why old reflection code fails on 17 and later
- [JEP 444: Virtual Threads](https://openjdk.org/jeps/444) - the design and rules of use
