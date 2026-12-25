# JV6 · I/O, time, reflection and serialisation
RATING: 2
DEPTH: Asked often in short form: "how do you handle money?", "Instant or LocalDateTime?", "what is wrong with Java serialisation?". Know the pitfalls of BigDecimal and java.time well; the rest at the level of one clear paragraph each.

## Notes
These are the library areas where small misunderstandings cause production bugs: wrong money totals, wrong times after a clock change, garbled text, and security holes from deserialisation. Each has one safe default.

### Safe defaults
| Area | Default |
|---|---|
| Money | `BigDecimal` built from a `String`, or integer cents; explicit scale and `RoundingMode` |
| Points in time | `Instant` for storage and logs; `ZonedDateTime` (with a region ID) for human schedules |
| Text bytes | always name the charset: `StandardCharsets.UTF_8` |
| Files | `java.nio.file.Files` and `Path`, in try-with-resources |
| Object transfer | JSON or a schema format; avoid native Java serialisation |
| Plug-ins | `ServiceLoader` |

### java.time types
| Type | Meaning | Use for |
|---|---|---|
| `Instant` | a point on the UTC time line | timestamps, storage |
| `LocalDate`, `LocalTime`, `LocalDateTime` | wall-clock reading, no zone | birthdays, opening hours, "09:30" |
| `ZonedDateTime` | local date-time plus region rules | meetings in a city, DST-aware maths |
| `OffsetDateTime` | local date-time plus a fixed offset | APIs and databases that store offsets |
| `Duration`, `Period` | time-based and date-based amounts | elapsed time vs calendar months |

WATCH: Never build money from a `double`: `new BigDecimal(0.1)` is 0.1000000000000000055511151231257827...

CHEAT:
- `BigDecimal`: construct from `String`; `equals` compares scale (`1.0` is not `1.00`), use `compareTo`; always give `divide` a scale and `RoundingMode`.
- Banker's rounding is `HALF_EVEN`; the "school" rule is `HALF_UP`.
- `Instant` for machines, `ZonedDateTime` for people, `LocalDateTime` has no zone and cannot identify a moment.
- Use region IDs (`Europe/Amsterdam`), not fixed offsets or abbreviations.
- Inject a `Clock` to test time-dependent code.
- `DateTimeFormatter` is thread-safe; `SimpleDateFormat` is not.
- UTF-8 is the default charset since Java 18, but still pass the charset explicitly.
- `Files.lines` and `Files.walk` must be closed.
- Native Java deserialisation of untrusted data is a remote-code-execution risk; use `ObjectInputFilter` if you cannot avoid it.
- `Proxy.newProxyInstance` proxies interfaces only; class proxies need CGLIB or ByteBuddy.
- Reflection into JDK internals is blocked since Java 17 unless the package is opened.
- `ServiceLoader` finds implementations declared in `META-INF/services` or in `module-info` (`provides ... with`).

## Questions
### 1. ★★★ How do you handle money in Java, and what are the `BigDecimal` pitfalls?
KEYWORDS: bigdecimal, money, rounding, roundingmode, scale, compareto, floating point, cents
> **Never use `double` or `float` for money.** Use `BigDecimal` built from a `String` (or an integer count of the smallest unit), with an explicit scale and rounding mode.
> **Pitfalls:** `new BigDecimal(0.1)` carries the binary error; `equals` compares scale as well as value (`1.0` is not equal to `1.00`), so use `compareTo`; `divide` without a scale and rounding mode throws for non-terminating results such as 1/3.

Binary floating point cannot represent 0.1 exactly, so sums drift. `BigDecimal` stores an unscaled integer and a scale. Choose the scale from the currency (two decimals for EUR, none for JPY) and the rounding rule from the business rule: `HALF_EVEN` (banker's rounding) avoids bias over many operations and is common in finance, `HALF_UP` matches what people expect on paper. A `BigDecimal` as a `HashMap` key is a trap, because `1.0` and `1.00` are different keys: normalise with `setScale` or `stripTrailingZeros`.

```java run
import java.math.BigDecimal;
import java.math.RoundingMode;

public class Main {
    public static void main(String[] args) {
        assert 0.1 + 0.2 != 0.3;                                         // double cannot represent these exactly
        assert new BigDecimal("0.1").add(new BigDecimal("0.2")).equals(new BigDecimal("0.3"));
        assert !new BigDecimal(0.1).equals(new BigDecimal("0.1"));       // built from a double: carries the error
        assert !new BigDecimal("1.0").equals(new BigDecimal("1.00"));    // equals compares the scale too
        assert new BigDecimal("1.0").compareTo(new BigDecimal("1.00")) == 0;
        BigDecimal third = BigDecimal.ONE.divide(new BigDecimal("3"), 4, RoundingMode.HALF_EVEN);
        assert third.toString().equals("0.3333");
        try {
            BigDecimal.ONE.divide(new BigDecimal("3"));                  // no scale: cannot be represented exactly
            throw new AssertionError("expected an exception");
        } catch (ArithmeticException expected) {
            // Non-terminating decimal expansion
        }
        assert new BigDecimal("2.345").setScale(2, RoundingMode.HALF_EVEN).toString().equals("2.34");
        assert new BigDecimal("2.345").setScale(2, RoundingMode.HALF_UP).toString().equals("2.35");
        System.out.println("ok");
    }
}
```

**Follow-ups to expect**
- Cents as `long` instead? Fast and simple, but you must handle currencies with other decimals and any division by hand.
- How do you store it in the database? `NUMERIC(19,4)` or similar, mapped to `BigDecimal`; never `FLOAT`.
- Is there a money API? JSR 354 (`javax.money`) exists as a library; many teams use a small own `Money(amount, currency)` record.

WATCH: Round only at the end of a calculation and at the boundaries the business defines, not after every step.
SEE: JV6.2
READ: [BigDecimal Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/math/BigDecimal.html)

### 2. ★★★ What is the difference between `Instant`, `LocalDateTime`, `ZonedDateTime` and `OffsetDateTime`, and what are the DST traps?
KEYWORDS: java.time, instant, localdatetime, zoneddatetime, offsetdatetime, dst, time zone, clock
> **`Instant` is a moment on the UTC time line (use it for timestamps and storage). `LocalDateTime` is a wall-clock reading with no zone: it does not identify a moment. `ZonedDateTime` adds a region ID such as `Europe/Amsterdam` and its daylight-saving rules; `OffsetDateTime` adds only a fixed offset.**
> **DST traps:** a local time can fall in a gap (it does not exist) or an overlap (it happens twice). `plusDays(1)` keeps the wall-clock time, `plusHours(24)` keeps elapsed time.

Rules of thumb. Store and log `Instant` (or UTC). For "every Monday at 09:30 in Amsterdam", store the `LocalDateTime` or time and the zone ID, and compute the instant late, because governments change rules. Convert at the edge with `atZone(zone)` and `withZoneSameInstant(otherZone)`. Never use fixed offsets or three-letter abbreviations to mean a place. Inject a `java.time.Clock` instead of calling `Instant.now()` everywhere, so tests can fix the time.

```java run
import java.time.Clock;
import java.time.Instant;
import java.time.LocalDateTime;
import java.time.ZoneId;
import java.time.ZoneOffset;
import java.time.ZonedDateTime;

public class Main {
    public static void main(String[] args) {
        ZoneId ams = ZoneId.of("Europe/Amsterdam");
        ZonedDateTime gap = ZonedDateTime.of(LocalDateTime.of(2026, 3, 29, 2, 30), ams);   // 02:30 does not exist
        assert gap.toLocalTime().toString().equals("03:30");

        ZonedDateTime saturday = ZonedDateTime.of(LocalDateTime.of(2026, 3, 28, 9, 30), ams);
        assert saturday.plusDays(1).toLocalTime().toString().equals("09:30");     // wall-clock time kept
        assert saturday.plusHours(24).toLocalTime().toString().equals("10:30");   // 24 real hours later

        Instant moment = Instant.parse("2026-06-01T12:00:00Z");
        assert moment.atZone(ams).getHour() == 14;                                // UTC+2 in summer
        assert moment.atOffset(ZoneOffset.UTC).getHour() == 12;

        Clock fixed = Clock.fixed(moment, ZoneOffset.UTC);                        // testable "now"
        assert Instant.now(fixed).equals(moment);
        System.out.println("ok");
    }
}
```

**Follow-ups to expect**
- `Duration` or `Period`? `Duration` is exact seconds; `Period` is calendar units (a month is not a fixed number of seconds).
- What about `java.util.Date` and `SimpleDateFormat`? Legacy, mutable, and the formatter is not thread-safe; convert at the boundary with `toInstant()`.
- Which type goes in a JSON API? ISO-8601 strings: `Instant` as `2026-06-01T12:00:00Z`, or an offset date-time.

WATCH: A `LocalDateTime` in a database column of an international system is a bug waiting for the first user in another zone.
SEE: JV6.1
READ: [Date Time (Java Tutorials)](https://docs.oracle.com/javase/tutorial/datetime/index.html) · [ZonedDateTime Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/ZonedDateTime.html)

### 3. ★★ What is NIO.2 and how do `Path` and `Files` differ from `java.io.File`?
KEYWORDS: nio.2, path, files, java.io.file, try-with-resources, files.walk, files.lines, atomic move
> **`Path` and `Files` (Java 7) replace `File`.** They have real error reporting (exceptions with causes instead of `false`), symbolic-link support, atomic move, directory walking and one-line read/write helpers (`readString`, `writeString`, `lines`, `walk`).
> **Streams from `Files.lines`, `Files.walk` and `Files.list` hold open handles: close them with try-with-resources.**

Use `Files.readString(path)` and `Files.writeString(path, text)` for small files, `Files.newBufferedReader` for streaming text, and `Files.copy(..., REPLACE_EXISTING)` or `Files.move(..., ATOMIC_MOVE)` for safe replacement (write to a temp file in the same directory, then move). `Path.resolve` joins paths; `normalize` removes `..`, and a path from user input must be checked with `startsWith(base)` after normalising to prevent path traversal.

```java run
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardCopyOption;
import java.util.stream.Stream;

public class Main {
    public static void main(String[] args) throws IOException {
        Path dir = Files.createTempDirectory("nio");
        try {
            Path tmp = dir.resolve("data.tmp");
            Path target = dir.resolve("data.txt");
            Files.writeString(tmp, "héllo\nworld\n", StandardCharsets.UTF_8);
            Files.move(tmp, target, StandardCopyOption.ATOMIC_MOVE);          // readers never see a half-written file
            assert Files.readString(target, StandardCharsets.UTF_8).startsWith("héllo");
            try (Stream<String> lines = Files.lines(target)) {
                assert lines.count() == 2;
            }
            Path evil = dir.resolve("../outside.txt").normalize();
            assert !evil.startsWith(dir);                                    // the traversal check
        } finally {
            try (Stream<Path> walk = Files.walk(dir)) {
                walk.sorted(java.util.Comparator.reverseOrder()).forEach(p -> p.toFile().delete());
            }
        }
        System.out.println("ok");
    }
}
```

**Follow-ups to expect**
- `File.delete()` returns `false` on failure. `Files.delete` throws a specific exception.
- Large files? Stream them; memory-map with `FileChannel.map` for random access.

WATCH: `Files.walk` without closing leaks directory handles.
SEE: JV6.4
READ: [File I/O (Featuring NIO.2) (Java Tutorials)](https://docs.oracle.com/javase/tutorial/essential/io/fileio.html) · [Files Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### 4. ★★ What are the charset pitfalls when converting bytes and text?
KEYWORDS: charset, utf-8, encoding, getbytes, standardcharsets, default charset, mojibake, jep 400
> **Bytes only become text through a charset, so always name it:** `s.getBytes(StandardCharsets.UTF_8)`, `new String(bytes, StandardCharsets.UTF_8)`, `Files.readString(path, UTF_8)`. Since Java 18 (JEP 400) the default charset is UTF-8, but code, files and other systems may still use something else.
> **Wrong charset gives mojibake (`Ã©` for `é`) or silent replacement characters.** `String.length()` counts UTF-16 units, not user-visible characters.

Problems to know. A `String` has no encoding; a byte array does. `System.out` uses the console's encoding (`stdout.encoding`), which can differ from the file default. HTTP bodies carry the charset in `Content-Type`. Emoji and some scripts need two `char`s (a surrogate pair), so `length()` and `charAt` can split them: use `codePointCount` and code-point streams. For decoding untrusted input use a `CharsetDecoder` with `REPORT` to fail on malformed bytes instead of replacing them.

```java run
import java.nio.charset.StandardCharsets;

public class Main {
    public static void main(String[] args) {
        String s = "é";
        byte[] utf8 = s.getBytes(StandardCharsets.UTF_8);
        assert utf8.length == 2;
        assert new String(utf8, StandardCharsets.ISO_8859_1).equals("Ã©");       // wrong charset: mojibake
        assert new String(utf8, StandardCharsets.UTF_8).equals(s);
        String emoji = "😀";
        assert emoji.length() == 2 && emoji.codePointCount(0, emoji.length()) == 1;
        System.out.println("ok");
    }
}
```

**Follow-ups to expect**
- What does `file.encoding` do now? It can still be set; the default is UTF-8 unless you ask for the native charset.
- Why does "é" sometimes have two code points? Composed versus decomposed forms: normalise with `java.text.Normalizer`.

WATCH: A test that passes on a UTF-8 laptop can fail on a build server with a different locale if the charset is implicit.
SEE: JV6.3
READ: [JEP 400: UTF-8 by Default](https://openjdk.org/jeps/400) · [StandardCharsets Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/charset/StandardCharsets.html)

### 5. ★★ What are reflection, annotations and dynamic proxies used for, and what do they cost?
KEYWORDS: reflection, annotations, dynamic proxy, proxy.newproxyinstance, methodhandle, setaccessible, cglib, framework
> **Reflection reads and calls classes at run time by name; annotations add metadata that frameworks read; a dynamic proxy creates an object implementing given interfaces whose calls go to an `InvocationHandler`.** Spring, Hibernate, Jackson and JUnit are built on them: dependency injection, AOP, serialisation, test discovery.
> **Costs:** slower than direct calls (less so with `MethodHandle` and caching), no compile-time checks, and since Java 17 `setAccessible(true)` on JDK internals fails unless the package is opened.

A JDK dynamic proxy works only for interfaces. To proxy a class, frameworks generate a subclass (CGLIB, ByteBuddy), so the class and its methods must not be `final`. This is why a self-call inside a Spring bean skips the proxy. Annotation processing at compile time (Lombok, MapStruct, Dagger) avoids run-time reflection and gives faster start-up, which is why frameworks move there for native images.

```java run
import java.lang.reflect.InvocationHandler;
import java.lang.reflect.Proxy;
import java.util.ArrayList;
import java.util.List;

public class Main {
    interface Greeter {
        String greet(String name);
    }

    public static void main(String[] args) throws Exception {
        List<String> calls = new ArrayList<>();
        Greeter real = name -> "hello " + name;
        InvocationHandler handler = (proxy, method, a) -> {
            calls.add(method.getName());                                 // cross-cutting logic: logging, timing, security
            return method.invoke(real, a);
        };
        Greeter proxy = (Greeter) Proxy.newProxyInstance(
                Greeter.class.getClassLoader(), new Class<?>[] {Greeter.class}, handler);
        assert proxy.greet("ann").equals("hello ann");
        assert calls.equals(List.of("greet"));

        var m = String.class.getMethod("length");                        // reflection: call by name
        assert (int) m.invoke("abcd") == 4;
        System.out.println("ok");
    }
}
```

**Follow-ups to expect**
- Reflection or `MethodHandle`? Method handles are faster after JIT and checked at link time; reflection is simpler.
- Why do frameworks need `--add-opens`? Strong encapsulation blocks deep reflection into the JDK.

SEE: JV6.7
READ: [Reflection (Java Tutorials)](https://docs.oracle.com/javase/tutorial/reflect/index.html) · [Proxy Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/reflect/Proxy.html)

### 6. ★★ Why is Java deserialisation dangerous, and what do you use instead?
KEYWORDS: deserialisation, java serialization, objectinputfilter, gadget chain, remote code execution, json, serialversionuid
> **Deserialising untrusted bytes with `ObjectInputStream` can execute attacker-chosen code through "gadget chains" in classes on your class path.** It is a long-running source of remote-code-execution vulnerabilities (OWASP: insecure deserialisation).
> **Avoid native Java serialisation.** Exchange data as JSON, Protobuf or Avro into plain data types. If you must read serialised objects, set an allow-list `ObjectInputFilter` (a process-wide filter since JEP 290 and JEP 415).

Why it is risky: deserialisation creates objects and runs methods (`readObject`, `readResolve`) before your code can check anything. Other problems: the format ties you to class structure (`serialVersionUID`), it leaks private fields, and records and enums have their own rules. Safer designs: map to a DTO, validate it, then build the domain object. Jackson has a similar risk with polymorphic typing enabled for arbitrary classes, so keep it restricted.

```java
ObjectInputFilter filter = ObjectInputFilter.Config.createFilter("com.example.dto.*;java.base/*;!*");
ObjectInputStream in = new ObjectInputStream(input);
in.setObjectInputFilter(filter);                    // allow-list: everything else is rejected
```

**Follow-ups to expect**
- How do you find usages? Search for `ObjectInputStream`, `readObject`, and libraries that use Java serialisation (some caches and session stores).
- Is `Serializable` always bad? It is fine in-process. The risk is untrusted input.

WATCH: A filter that blocks known bad classes (a deny-list) is weaker than an allow-list.
SEE: JV6.5
READ: [Serialization Filtering (Java docs)](https://docs.oracle.com/en/java/javase/25/core/serialization-filtering1.html) · [OWASP Deserialization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Deserialization_Cheat_Sheet.html)

### 7. ★ What are `ServiceLoader` and the Java module system (JPMS) used for?
KEYWORDS: serviceloader, jpms, module-info, provides, uses, java modules, plugin, spi
> **`ServiceLoader` discovers implementations of an interface at run time (plug-ins, drivers, SPI).** On the class path, an implementation lists itself in `META-INF/services/<interface>`; in the module system `module-info.java` uses `provides X with Y` and `uses X`.
> **JPMS (Java 9) adds strong encapsulation:** a module exports only the packages it chooses, and `requires` declares dependencies. Most applications still run on the class path; the JDK itself and some libraries are modular.

Use `ServiceLoader.load(Service.class)` and iterate (it is lazy). JDBC drivers and logging backends are found this way. JPMS gives reliable configuration and a smaller runtime (`jlink`), but mixing it with frameworks that use reflection needs `opens` declarations. Spring Boot applications normally run as class-path applications.

**Follow-ups to expect**
- Why `--add-opens`? A module can allow deep reflection into a package only if it `opens` it.
- ServiceLoader or Spring? Spring's DI is richer; `ServiceLoader` has no dependencies and is good for small plug-in points.

SEE: JV6.5
READ: [ServiceLoader Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ServiceLoader.html) · [JEP 261: Module System](https://openjdk.org/jeps/261)

## Practice
**Exercise 1: money without surprises (20 minutes).** Write `Money(BigDecimal amount, String currency)` as a record with scale taken from the currency, `add`, `multiply(rate)` and `allocate(int parts)` that never loses a cent. Done when 100.00 split in 3 sums to 100.00 and a test with 0.1 + 0.2 passes.

**Exercise 2: DST day (20 minutes).** For a weekly 09:30 meeting in Amsterdam, print the matching New York times for six weeks around the March clock changes. Done when you can explain each shift.

**Exercise 3: charset round trip (15 minutes).** Write a file with `é` and an emoji in UTF-8, read it back with ISO-8859-1, then correctly. Done when you can show the bytes and explain the wrong output.

## Further reading
- [Date Time (Java Tutorials)](https://docs.oracle.com/javase/tutorial/datetime/index.html) - `java.time` explained by topic
- [BigDecimal Javadoc](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/math/BigDecimal.html) - scale, precision, rounding modes
- [File I/O (Featuring NIO.2) (Java Tutorials)](https://docs.oracle.com/javase/tutorial/essential/io/fileio.html) - paths, files, walking trees
- [JEP 400: UTF-8 by Default](https://openjdk.org/jeps/400) - what changed in Java 18
- [Reflection (Java Tutorials)](https://docs.oracle.com/javase/tutorial/reflect/index.html) - classes, methods, fields at run time
- [OWASP Deserialization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Deserialization_Cheat_Sheet.html) - the attack and the defences
