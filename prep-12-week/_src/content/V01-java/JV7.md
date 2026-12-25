# JV7 · Build and test tooling
RATING: 2
DEPTH: Asked as "how do you manage dependencies and test a service?". Know how Maven and Gradle resolve versions, how to find a conflict, what a BOM is, and how you use JUnit, Mockito and quality gates without over-mocking.

## Notes
Build tools turn source into a tested artifact the same way on every machine. The interview questions are about repeatability (the same inputs give the same output), dependency control (which version wins and why) and tests that are fast and trustworthy.

### Maven and Gradle
| | Maven | Gradle |
|---|---|---|
| Model | fixed lifecycle (validate, compile, test, package, verify, install, deploy) | task graph you can extend |
| Config | XML `pom.xml` | Groovy or Kotlin DSL |
| Version conflict | nearest definition in the dependency tree wins | highest version wins (default) |
| Shared versions | BOM with `dependencyManagement` and `scope import` | `platform(...)` or version catalogs |
| Speed | slower for large builds | incremental builds, build cache, daemon |

### Dependency scopes and configurations
Maven scopes: `compile`, `provided` (the runtime supplies it), `runtime`, `test`. Gradle separates `api` and `implementation` (what leaks to consumers), `compileOnly`, `runtimeOnly` and `testImplementation`. Keep test libraries out of production artifacts.

### Test pyramid for a Java service
Many fast unit tests, fewer integration tests (database, HTTP) using real dependencies in containers, a few end-to-end tests. Mocks isolate your code from slow or unreliable collaborators; they are a tool, not a goal.

WATCH: Version ranges and `latest` make builds irreproducible. Pin versions and update them on purpose.

CHEAT:
- Maven mediation: nearest definition wins; Gradle: highest version wins.
- Find a conflict: `mvn dependency:tree`, `gradle dependencies` or `dependencyInsight`; the Maven enforcer plugin can fail the build on convergence problems.
- A BOM (bill of materials) pins a consistent set of versions: Maven `import` scope, Gradle `platform`.
- `provided` and `compileOnly` mean "not packaged".
- Reproducible builds: pinned versions, fixed plugin versions, no timestamps, locked dependencies.
- JUnit 5 = Platform + Jupiter + Vintage; `@ParameterizedTest`, extensions instead of runners and rules.
- TestNG: groups, data providers, dependent tests, parallel config; JUnit 5 covers most of this now.
- Mockito: `mock` (all stubbed), `spy` (real object, partly stubbed); strict stubs catch unused stubbings.
- Do not mock types you do not own or value objects; prefer fakes or real objects in integration tests.
- Coverage shows what ran, not what is verified: pair JaCoCo with mutation testing and review.
- Quality gates (Checkstyle, Spotless, SonarQube) belong in CI so every change meets the same bar.

## Questions
### 1. ★★★ How do Maven and Gradle resolve dependency versions, and how do you diagnose a conflict?
KEYWORDS: dependency mediation, nearest wins, bom, dependency tree, enforcer, dependencyinsight, version conflict
> **Maven picks the version that is nearest to your project in the dependency tree (the first declaration wins on a tie). Gradle picks the highest version requested anywhere in the graph.** You can force either: declare the version yourself (Maven `dependencyManagement`, Gradle constraints or `platform`).
> **Diagnose with `mvn dependency:tree -Dverbose` or `gradle dependencyInsight --dependency name`,** then align versions with a BOM, and enforce it with the Maven enforcer plugin or Gradle's strict versions.

Typical symptom: `NoSuchMethodError` or `ClassNotFoundException` at run time, because two libraries want different versions of a third and the build chose one. Fixes: upgrade the library that is behind, exclude the transitive dependency, or manage the version centrally. A BOM (Spring Boot's dependency management is one) gives a tested set of versions, so you leave version numbers off the dependencies it covers.

```text
mvn dependency:tree -Dverbose -Dincludes=com.fasterxml.jackson.core
gradle dependencyInsight --dependency jackson-databind --configuration runtimeClasspath
```

**Follow-ups to expect**
- What is a transitive dependency? One that your dependency needs. You inherit it unless you exclude it.
- Why do builds become irreproducible? Version ranges, snapshots, and unpinned plugins.

WATCH: Excluding a transitive dependency to "fix" a conflict can hide a real incompatibility. Run the tests.
SEE: JV7.2
READ: [Maven: Dependency Mechanism](https://maven.apache.org/guides/introduction/introduction-to-dependency-mechanism.html) · [Gradle: Dependency resolution](https://docs.gradle.org/current/userguide/dependency_resolution.html)

### 2. ★★ What are the main differences between Maven and Gradle, and when would you choose each?
KEYWORDS: maven, gradle, build tool, incremental build, build cache, multi-module, lifecycle, kotlin dsl
> **Maven is convention-based and uniform: a fixed lifecycle, declarative XML and a huge plug-in ecosystem, so every project looks the same.** **Gradle is more flexible and faster on big builds (incremental builds, build cache, daemon, parallel execution), with the build written in Groovy or Kotlin.**
> Choose Maven for predictability and simple builds; Gradle for large multi-module builds and custom logic. Both can build the same project, and many teams use both in different repositories.

Multi-module builds: Maven uses a parent POM with modules; Gradle uses settings and subprojects with convention plug-ins. For reproducibility use the wrapper (`mvnw`, `gradlew`) so everyone uses the same tool version. Gradle's flexibility is also a risk: unrestricted build scripts can become hard to read.

**Follow-ups to expect**
- What is a Gradle version catalog? A central file (`libs.versions.toml`) with the dependency versions.
- Where do you cache? Local repository (`~/.m2`, `~/.gradle`) and a shared build cache in CI.

SEE: JV7.1
READ: [Maven Getting Started](https://maven.apache.org/guides/getting-started/) · [Gradle User Manual](https://docs.gradle.org/current/userguide/userguide.html)

### 3. ★★★ JUnit 5 or TestNG: how do they differ?
KEYWORDS: junit 5, testng, jupiter, parameterized tests, extensions, data provider, test lifecycle, parallel tests
> **JUnit 5 (Platform, Jupiter, Vintage) has a modular design, `@ParameterizedTest`, nested tests, and an extension model that replaces runners and rules. TestNG has groups, data providers, test dependencies and XML-driven suites built in.**
> For new Java code, JUnit 5 is the default and is supported best by Spring Boot, IDEs and CI tools. TestNG remains common in existing codebases.

Lifecycle: JUnit 5 uses `@BeforeEach`, `@AfterEach`, `@BeforeAll`, `@AfterAll`; TestNG uses `@BeforeMethod`, `@AfterMethod`, `@BeforeClass`. Parameterised tests: JUnit's `@ParameterizedTest` with `@ValueSource`, `@CsvSource`, `@MethodSource`; TestNG's `@DataProvider`. JUnit creates a new test instance per test method by default, so fields are not shared between tests. Parallel execution is configurable in both.

**Follow-ups to expect**
- How do you migrate? JUnit's Vintage engine runs old JUnit 4 tests; TestNG to JUnit 5 is a rewrite of annotations and assertions.
- How do you test exceptions? `assertThrows(Type.class, () -> ...)` in JUnit 5.

SEE: JV7.4
READ: [JUnit 5 User Guide](https://junit.org/junit5/docs/current/user-guide/) · [TestNG documentation](https://testng.org/)

### 4. ★★★ How do you use Mockito well: mock, spy, strict stubs, and when not to mock?
KEYWORDS: mockito, mock, spy, stubbing, strict stubs, argument captor, over-mocking, test double
> **A mock replaces a collaborator, and you stub its answers and verify its calls. A spy wraps a real object and lets you stub only some methods.** Use strict stubs (`MockitoExtension`) so unused stubbings fail the test.
> **Do not mock what you do not own (use an adapter or a fake), value objects, or the class under test. Too many mocks test the implementation, not the behaviour,** and break on every refactoring.

Good practice: mock only the boundaries (a repository, an HTTP client), keep the logic in plain objects that need no mocks, and test collaboration with a few `verify` calls on important side effects. `ArgumentCaptor` captures what was passed. Prefer fakes (an in-memory repository) for stateful collaborators, and Testcontainers for real databases in integration tests. Mockito's mock maker uses an agent: recent JDKs warn about dynamic agent loading, so the Mockito documentation describes how to configure the agent explicitly; check the version notes for your JDK and Mockito.

**Follow-ups to expect**
- `when(...).thenReturn` or `doReturn(...).when(...)`? The second form is needed for spies and for void methods.
- Mock a static method? Possible with `mockStatic`, but it is usually a sign to introduce an injectable dependency.

WATCH: `verify(mock, times(n))` on everything makes tests brittle. Verify outcomes, not every call.
SEE: JV7.3, JV7.5
READ: [Mockito documentation](https://javadoc.io/doc/org.mockito/mockito-core/latest/org/mockito/Mockito.html) · [Mocks Aren't Stubs (Martin Fowler)](https://martinfowler.com/articles/mocksArentStubs.html)

### 5. ★★ What do quality gates and coverage tell you, and what do they not?
KEYWORDS: quality gate, jacoco, sonarqube, checkstyle, spotless, code coverage, mutation testing
> **Coverage (JaCoCo) shows which lines or branches ran during the tests, not whether the tests check anything.** A test with no assertions gives full coverage. **Mutation testing (PIT) changes the code and checks that tests fail,** which measures test strength.
> Quality gates in CI (Spotless for formatting, Checkstyle for rules, SonarQube for bugs, smells and security hotspots, a coverage floor on new code) make the bar the same for every change.

Use gates on *new code* to avoid a big-bang cleanup of old code, and fail the build on blocker issues. Chasing a high overall coverage number leads to low-value tests. Review the tests themselves: are the assertions meaningful, are edge cases and failures covered?

**Follow-ups to expect**
- What coverage target is sensible? A floor on new code (around 70 to 80%) plus attention to critical paths; numbers are a guide, not a goal.
- Static analysis false positives? Suppress with a reason, not blindly.

SEE: JV7.4
READ: [JaCoCo documentation](https://www.jacoco.org/jacoco/trunk/doc/) · [PIT mutation testing](https://pitest.org/)

## Practice
**Exercise 1: create and fix a conflict (30 minutes).** In a small project add two libraries that need different versions of a third. Show the conflict with the dependency tree, then fix it with a BOM or a managed version. Done when the tree shows one version and the app runs.

**Exercise 2: refactor out a mock (30 minutes).** Take a test with five mocks, move the logic into a plain class that needs none, and keep one mock at the boundary. Done when the test still passes after you rename an internal method.

**Exercise 3: mutation check (30 minutes).** Run PIT on a small class with high line coverage and read the surviving mutants. Done when you can name one test that is missing.

## Further reading
- [Maven: Introduction to the Dependency Mechanism](https://maven.apache.org/guides/introduction/introduction-to-dependency-mechanism.html) - scopes, mediation, BOM import
- [Gradle User Manual](https://docs.gradle.org/current/userguide/userguide.html) - dependency resolution, build cache, plug-ins
- [JUnit 5 User Guide](https://junit.org/junit5/docs/current/user-guide/) - annotations, parameterised tests, extensions
- [Mockito Javadoc](https://javadoc.io/doc/org.mockito/mockito-core/latest/org/mockito/Mockito.html) - the full feature list with examples
- [Mocks Aren't Stubs (Martin Fowler)](https://martinfowler.com/articles/mocksArentStubs.html) - the test double vocabulary
- [JaCoCo documentation](https://www.jacoco.org/jacoco/trunk/doc/) - what the coverage counters mean
