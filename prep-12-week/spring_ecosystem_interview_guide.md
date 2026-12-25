# Spring Ecosystem Interview Preparation Guide

| Topic | Title | Rating | Questions | Status |
| :--- | :--- | :--- | :---: | :--- |
| **[SP1](#sp1)** | Core and AOP | ★★★ Must have | 4 | Ready |
| **[SP2](#sp2)** | Spring Boot | ★★★ Must have | 4 | Ready |
| **[SP3](#sp3)** | Web | ★★★ Must have | 3 | Ready |
| **[SP4](#sp4)** | Transactions and Spring Data | ★★★ Must have | 4 | Ready |
| **[SP5](#sp5)** | Testing | ★★★ Must have | 3 | Ready |
| **[SP6](#sp6)** | Resilience and Spring Cloud | ★★ Should have | 2 | Ready |
| **[SP7](#sp7)** | Scheduling and batch | ★★ Should have | 2 | Ready |
| **[SP8](#sp8)** | Caching and messaging | ★ Good to have | 2 | Ready |
| **[SPQ](#spq)** | Self-check quiz | ★★ Should have | 8 | Ready |

---

<a id="sp1"></a>
## SP1 · Core and AOP (★★★ Must have)

<a id="sp1-1"></a>
#### SP1.1 · ★★★ · Why does Spring recommend constructor injection over field injection, and how are circular dependencies affected?

> **SHORT ANSWER**
>
> **Constructor injection guarantees immutability, prevents partially initialized objects, and lets you instantiate classes in unit tests without starting a Spring container.** Field injection hides dependencies behind reflection, forbids `final` fields, and masks Single Responsibility Principle violations. Constructor injection fails fast at startup when a circular dependency exists, whereas field/setter injection can resolve cycles via early singleton exposure—though Spring Boot disables circular references by default (`spring.main.allow-circular-references=false`) to encourage cleaner design.

**DETAILED ANSWER**

Here are the three primary injection styles in Spring.

```java
// 1. Constructor injection (Recommended; @Autowired is optional on single constructor)
@Service
public class OrderService {
    private final PaymentGateway gateway;
    public OrderService(PaymentGateway gateway) { this.gateway = gateway; }
}

// 2. Field injection (Discouraged in production code)
@Service
public class LegacyOrderService {
    @Autowired private PaymentGateway gateway;
}
```

**Why constructor injection wins**

- **Immutability and thread safety:** Dependencies can be declared `final`. The JVM guarantees safe publication of `final` fields across threads once the constructor finishes.
- **Explicit contract and easy testing:** You cannot call `new OrderService(...)` in a plain JUnit test without supplying its collaborators. With field injection, `new LegacyOrderService()` compiles cleanly and throws a `NullPointerException` at run time unless you use reflection or boot a heavy Spring context.
- **Design smell detector:** When a constructor grows to 8 parameters, the pain is immediate and obvious—your class is doing too much. Field injection quietly hides 15 `@Autowired` fields without visual friction.

**How circular dependencies behave.** Suppose `BeanA` depends on `BeanB`, and `BeanB` depends on `BeanA`.
- With **constructor injection**, Spring faces a chicken-and-egg problem: it cannot invoke `new BeanA(beanB)` before creating `BeanB`, nor `new BeanB(beanA)` before creating `BeanA`. It immediately throws `BeanCurrentlyInCreationException`.
- With **setter or field injection**, Spring uses a three-level singleton cache (`singletonObjects`, `earlySingletonObjects`, `singletonFactories`). It instantiates `BeanA` via its no-arg constructor, exposes an early object reference factory before populating fields, instantiates `BeanB` (injecting the early `BeanA` reference), finishes `BeanB`, and finally injects `BeanB` into `BeanA`.
- Since Spring Boot 2.6, circular references are **prohibited by default** even for field/setter injection. Fix cycles by redesigning (extracting shared logic into `BeanC`), using application events, or applying `@Lazy` on one constructor parameter so Spring injects a lazy-initializing proxy instead of the real target at startup.

```java
import org.springframework.context.annotation.*;

public class CircularDemo {
    @Configuration
    static class Config {
        @Bean A a(@Lazy B b) { return new A(b); } // @Lazy breaks the startup cycle with a proxy
        @Bean B b(A a) { return new B(a); }
    }
    record A(B b) { String ping() { return "pong"; } }
    record B(A a) { String callA() { return a.ping(); } }

    public static void main(String[] args) {
        try (var ctx = new AnnotationConfigApplicationContext(Config.class)) {
            B b = ctx.getBean(B.class);
            assert "pong".equals(b.callA());
        }
    }
}
```
*tested: compiled and run with Spring Context 6.2*

**Watch out.** Never say "constructor injection makes circular dependencies impossible, so I use `@Autowired` fields to fix them." Say: "Constructor injection surfaces architectural cycles early; I refactor the shared responsibility into a third component, or use `@Lazy` only as a pragmatic stopgap."

**See also:** [SP1.2](#sp1-2) · [SP1.3](#sp1-3)

**Read more:** [Dependency Injection (Spring Framework Reference)](https://docs.spring.io/spring-framework/reference/core/beans/dependencies/factory-collaborators.html)

---

<a id="sp1-2"></a>
#### SP1.2 · ★★★ · Walk through the Spring Bean lifecycle, and explain what happens when a Prototype bean is injected into a Singleton bean.

> **SHORT ANSWER**
>
> **A bean goes through instantiation, dependency population, `*Aware` callbacks, `BeanPostProcessor` before-init hooks, `@PostConstruct` / `InitializingBean`, `BeanPostProcessor` after-init hooks (where AOP proxies are created), ready state, and `@PreDestroy` on shutdown.** When you inject a `prototype` bean directly into a `singleton`, injection happens **only once** when the singleton is created, turning the prototype into an effective singleton. To get a fresh prototype per call, use `ObjectProvider<T>`, `@Lookup` method injection, or a scoped proxy.

**DETAILED ANSWER**

Understanding where `BeanPostProcessor` sits in the lifecycle explains how almost all of Spring's magic (`@Transactional`, `@Async`, `@Autowired`, `@PostConstruct`) actually works.

**Key phases of the Singleton Bean lifecycle**

1. **Definition loading:** `BeanFactoryPostProcessor` implementations (like `ConfigurationClassPostProcessor`) read and modify `BeanDefinition` metadata *before* any regular bean is instantiated.
2. **Instantiation & Population:** Spring calls the constructor (or factory method) and populates properties/dependencies.
3. **Aware interfaces:** If implemented, `BeanNameAware`, `BeanClassLoaderAware`, and `ApplicationContextAware` setters run.
4. **`BeanPostProcessor.postProcessBeforeInitialization`:** Common annotation processors run here; notably, `CommonAnnotationBeanPostProcessor` invokes **`@PostConstruct`** methods at this stage.
5. **Initialization callbacks:** `InitializingBean.afterPropertiesSet()` runs, followed by any custom `@Bean(initMethod = "...")`.
6. **`BeanPostProcessor.postProcessAfterInitialization`:** **AOP proxy wrapping happens here.** `AbstractAutoProxyCreator` inspects the initialized target bean and returns a JDK Dynamic Proxy or CGLIB subclass instead of the raw instance.
7. **Destruction (on context close):** `@PreDestroy` runs, then `DisposableBean.destroy()`, then custom `destroyMethod`. *(Note: Spring does **not** track or call destruction callbacks on `prototype` beans after handing them out!)*

**The Prototype-in-Singleton trap.** Because a singleton is instantiated and wired once at startup, a direct constructor parameter `private final TaskContext prototypeCtx` holds the exact same instance forever.

**What to choose to get a fresh Prototype every time**

- **`ObjectProvider<T>` (or `jakarta.inject.Provider<T>`):** Cleanest and explicit. Inject `ObjectProvider<PrototypeBean>` into the singleton constructor and call `provider.getObject()` inside the business method.
- **`@Lookup` method injection:** Declare an abstract or no-op method annotated with `@Lookup` on your singleton; Spring overrides the method via CGLIB to call `beanFactory.getBean(...)`.
- **`@Scope(value = "prototype", proxyMode = ScopedProxyMode.TARGET_CLASS)`:** Spring injects a CGLIB proxy into the singleton; every method call on that proxy delegates to a newly fetched or scope-bound target instance (very common for `@RequestScope` or `@SessionScope` beans, care needed with `prototype` because *every method call* on the proxy creates a new instance!).

```java
import org.springframework.beans.factory.ObjectProvider;
import org.springframework.beans.factory.config.ConfigurableBeanFactory;
import org.springframework.context.annotation.*;
import java.util.UUID;

public class ScopeDemo {
    @Component
    @Scope(ConfigurableBeanFactory.SCOPE_PROTOTYPE)
    static class CommandContext {
        final String id = UUID.randomUUID().toString();
    }

    @Component
    static class BrokenWorker {
        private final CommandContext ctx; // Injected ONCE!
        BrokenWorker(CommandContext ctx) { this.ctx = ctx; }
        String execute() { return ctx.id; }
    }

    @Component
    static class CorrectWorker {
        private final ObjectProvider<CommandContext> ctxProvider;
        CorrectWorker(ObjectProvider<CommandContext> ctxProvider) { this.ctxProvider = ctxProvider; }
        String execute() { return ctxProvider.getObject().id; } // Fresh every call
    }

    public static void main(String[] args) {
        try (var ctx = new AnnotationConfigApplicationContext(
                CommandContext.class, BrokenWorker.class, CorrectWorker.class)) {
            BrokenWorker broken = ctx.getBean(BrokenWorker.class);
            assert broken.execute().equals(broken.execute()); // Same ID!

            CorrectWorker correct = ctx.getBean(CorrectWorker.class);
            assert !correct.execute().equals(correct.execute()); // Distinct IDs!
        }
    }
}
```
*tested: compiled and run*

**Watch out.** Interviewers frequently follow up with: "Does `@PreDestroy` run on a prototype bean?" The answer is **no**. Spring creates, initializes, and hands over a prototype bean, then drops its reference to prevent memory leaks. Cleanup of prototype resources is the caller's responsibility.

**See also:** [SP1.1](#sp1-1) · [SP1.3](#sp1-3)

**Read more:** [Bean Scopes & Singleton Beans with Prototype-bean Dependencies](https://docs.spring.io/spring-framework/reference/core/beans/factory-scopes.html#beans-factory-scopes-sing-prot-interaction)

---

<a id="sp1-3"></a>
#### SP1.3 · ★★★ · How does Spring AOP proxying work (JDK Dynamic Proxy vs CGLIB), and why does self-invocation bypass `@Transactional` or `@Async`?

> **SHORT ANSWER**
>
> **Spring AOP is proxy-based at run time: callers hold a wrapper proxy that runs advice (transactions, security, caching, async) before delegating to the real target object.** JDK Dynamic Proxies implement one or more interfaces; CGLIB generates a runtime bytecode subclass of the target class (and is Spring Boot's default). When a method inside the target calls `this.otherMethod()`, execution stays on the raw `this` reference and never passes through the outer proxy, silently skipping all annotations on `otherMethod()`.

**DETAILED ANSWER**

Here is the mental model of what happens during an external call versus a self-invocation.

```text
External Caller ──► [ Proxy ($Transactional / @Async interceptor) ] ──► [ Target Bean: methodA() ]
                                                                               │
                       (Bypasses Proxy completely!) ◄── this.methodB() ────────┘
```

**JDK Dynamic Proxy vs CGLIB**

| Dimension | JDK Dynamic Proxy (`java.lang.reflect.Proxy`) | CGLIB (Bytecode generation subclass) |
| :--- | :--- | :--- |
| **Requirement** | Target **must** implement at least one interface. | Target class and advised methods **cannot be `final`** (or `private`). |
| **Injected Type** | Can only be injected by its interface type, not concrete class. | Can be injected by interface or concrete class type. |
| **Spring Boot Default** | Used only if `spring.aop.proxy-target-class=false` (and interface exists). | **Default** (`proxy-target-class=true`) for consistency. |

**Why self-invocation fails.** Inside `OrderService.placeOrder()`, the Java keyword `this` always points to the unwrapped `OrderService` target instance, never the CGLIB wrapper sitting in front of it. Therefore, calling `this.sendAuditAsync()` or `this.saveInNewTransaction()` is a plain Java virtual method call with zero Spring interception. Also note that `private` methods can never be overridden in a CGLIB subclass, so Spring AOP ignores annotations on `private` methods even for external calls.

**Four ways to solve self-invocation**

1. **Extract a collaborator bean (Best practice):** Move the `@Transactional` or `@Async` method into a separate `@Service` (e.g., `OrderPersistenceService` or `AuditNotificationService`). Often self-invocation is a hint that two responsibilities live in one class.
2. **Self-inject via `ObjectProvider` or `@Lazy`:** Inject `ObjectProvider<OrderService>` (or `@Lazy OrderService self`) and call `self.otherMethod()`.
3. **Programmatic execution:** Instead of declarative `@Transactional`, inject `TransactionTemplate` and call `transactionTemplate.execute(...)`. Instead of `@Async`, submit directly to a Spring-managed `TaskExecutor`.
4. **Compile-time / Load-time AspectJ weaving:** Modifies the actual bytecode of the target class rather than wrapping it in a proxy, so `this.method()` and even `private` methods get advised—at the cost of extra build/agent complexity.

```java
import org.springframework.aop.support.AopUtils;
import org.springframework.context.annotation.*;
import org.springframework.scheduling.annotation.*;
import java.util.concurrent.CompletableFuture;

public class SelfInvocationDemo {
    @Configuration
    @EnableAsync
    static class AppConfig {
        @Bean MailService mailService(@Lazy MailService self) { return new MailService(self); }
    }

    static class MailService {
        private final MailService self;
        MailService(MailService self) { this.self = self; }

        public CompletableFuture<String> outerDirect() {
            return innerAsync(); // BUG: calls raw 'this', runs synchronously on main thread!
        }
        public CompletableFuture<String> outerViaProxy() {
            return self.innerAsync(); // WORKS: routes through CGLIB proxy
        }
        @Async
        public CompletableFuture<String> innerAsync() {
            return CompletableFuture.completedFuture(Thread.currentThread().getName());
        }
    }

    public static void main(String[] args) throws Exception {
        String callerThread = Thread.currentThread().getName();
        try (var ctx = new AnnotationConfigApplicationContext(AppConfig.class)) {
            MailService svc = ctx.getBean(MailService.class);
            assert AopUtils.isCglibProxy(svc);
            assert svc.outerDirect().get().equals(callerThread);     // Ran on main thread!
            assert !svc.outerViaProxy().get().equals(callerThread);  // Ran on async executor!
        }
    }
}
```
*tested: compiled and run*

**Watch out.** In an interview, avoid recommending `((MyService) AopContext.currentProxy()).otherMethod()` as your first choice—it couples business logic to Spring AOP internals and requires `@EnableAspectJAutoProxy(exposeProxy = true)`. Extracting a collaborator or using `TransactionTemplate` is far cleaner.

**See also:** [SP1.4](#sp1-4) · [SP4.1](#sp4-1)

**Read more:** [Understanding AOP Proxies (Spring Framework Reference)](https://docs.spring.io/spring-framework/reference/core/aop/proxying.html)

---

<a id="sp1-4"></a>
#### SP1.4 · ★★ · What happens under the hood with `@Configuration(proxyBeanMethods = true)` vs `false` (Full vs Lite mode)?

> **SHORT ANSWER**
>
> **With `proxyBeanMethods = true` (Full mode, the default), Spring wraps the `@Configuration` class in a CGLIB subclass so inter-bean method calls like `serviceA(repo())` return the single container-managed singleton from the context instead of calling `new` twice.** With `proxyBeanMethods = false` (Lite mode, also used on `@Component` classes), no CGLIB subclass is generated, startup is faster with less reflection/bytecode overhead, and direct calls to `@Bean` methods execute like normal Java methods—creating duplicate, unmanaged instances if you aren't careful.

**DETAILED ANSWER**

Consider two `@Bean` methods inside the same configuration class where one calls the other directly.

```java
@Configuration // defaults to proxyBeanMethods = true
public class DataConfig {
    @Bean
    public AuditRepository auditRepository() {
        return new AuditRepository();
    }

    @Bean
    public UserService userService() {
        return new UserService(auditRepository()); // Direct method call!
    }
}
```

**Full Mode (`proxyBeanMethods = true`)**
- At startup, `ConfigurationClassPostProcessor` enhances `DataConfig` using CGLIB.
- Every `@Bean` method is intercepted: when `DataConfig.auditRepository()` is called from inside `userService()`, the CGLIB interceptor checks whether `auditRepository` is *currently the method being invoked by the container* or a nested call. Since it's a nested call, it delegates to `beanFactory.getBean("auditRepository")`.
- Result: The `AuditRepository` inside `UserService` is guaranteed to be the **exact same singleton instance** registered in the `ApplicationContext` (complete with any AOP proxies wrapped around it).
- Constraints: `@Configuration` classes and their `@Bean` methods cannot be `final` or `private`.

**Lite Mode (`proxyBeanMethods = false` or `@Bean` inside `@Component`)**
- Spring skips CGLIB enhancement completely. `DataConfig` remains a plain Java object.
- If `userService()` calls `auditRepository()` directly, Java simply executes `new AuditRepository()` a second time! You end up with two instances: one managed by Spring, and a second raw, unproxied instance tucked inside `UserService`.
- **How to safely wire in Lite Mode:** Inject dependencies as **method parameters** instead of calling the sibling method:
  ```java
  @Bean
  public UserService userService(AuditRepository auditRepository) { // Safe in both modes!
      return new UserService(auditRepository);
  }
  ```
- Almost all of Spring Boot's internal `@AutoConfiguration` classes set `proxyBeanMethods = false` to optimize startup speed, memory footprint, and GraalVM native-image compatibility, relying exclusively on method parameter injection.

**Watch out.** Always pass `@Bean` collaborators via method arguments rather than calling sibling `@Bean()` methods directly. That way your configuration works identically whether `proxyBeanMethods` is `true` or `false`, and you guarantee you receive any `BeanPostProcessor` proxies applied to that collaborator.

**See also:** [SP1.3](#sp1-3) · [SP2.1](#sp2-1)

**Read more:** [Full @Configuration vs "lite" @Bean mode](https://docs.spring.io/spring-framework/reference/core/beans/java/configuration-annotation.html#beans-java-basic-concepts)

---

<a id="sp2"></a>
## SP2 · Spring Boot (★★★ Must have)

<a id="sp2-1"></a>
#### SP2.1 · ★★★ · How does Spring Boot Auto-Configuration work internally, and how does `@ConditionalOnMissingBean` evaluate cleanly?

> **SHORT ANSWER**
>
> **`@SpringBootApplication` activates `@EnableAutoConfiguration`, which uses `AutoConfigurationImportSelector` to load candidate configuration classes listed in `META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports`.** Each candidate is gated by `@Conditional*` annotations (`@ConditionalOnClass`, `@ConditionalOnProperty`, `@ConditionalOnMissingBean`). Critically, Spring processes all **user-defined** beans *before* evaluating auto-configurations, so `@ConditionalOnMissingBean` reliably backs off whenever you define your own bean of that type.

**DETAILED ANSWER**

`@SpringBootApplication` is a meta-annotation combining three crucial annotations:
1. `@SpringBootConfiguration`: Specialized `@Configuration` marking the primary app config.
2. `@ComponentScan`: Scans the current package and sub-packages for `@Component`, `@Service`, `@Repository`, `@Controller`, and user `@Configuration` classes.
3. `@EnableAutoConfiguration`: Triggers automatic configuration of the context based on classpath jars and properties.

**Step-by-step mechanics**

1. **Candidate discovery:** `AutoConfigurationImportSelector` scans every JAR on the classpath for `META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports` (which replaced `spring.factories` for auto-configuration in Spring Boot 2.7 / removed in 3.0). Hundreds of candidate class names are read.
2. **Fast bytecode filtering (no classloading yet!):** Before loading candidate `.class` files with `Class.forName` (which would throw `NoClassDefFoundError` if optional libraries like Kafka or Redis aren't on the classpath), Spring uses ASM bytecode metadata (`spring-autoconfigure-metadata.properties` and `MetadataReader`) to inspect `@ConditionalOnClass`. Candidates referencing missing libraries are discarded immediately.
3. **Ordering & User precedence:** Auto-configuration classes are deferred until **after** all user `@ComponentScan` and explicit `@Bean` definitions have been registered into the `BeanDefinitionRegistry`. Among auto-configurations themselves, ordering is controlled via `@AutoConfigureBefore`, `@AutoConfigureAfter`, and `@AutoConfigureOrder`.
4. **Fine-grained bean conditions:** Remaining classes register their `@Bean` methods only if conditions pass—most famously `@ConditionalOnMissingBean(DataSource.class)`. Because user definitions ran first, if you declared your own `@Bean DataSource myDataSource()`, Boot's default Hikari `DataSource` bean silently steps aside.

```java
// How an Auto-Configuration class is structured in Spring Boot 3+
@AutoConfiguration(after = DataSourceAutoConfiguration.class)
@ConditionalOnClass(JdbcTemplate.class)
@ConditionalOnSingleCandidate(DataSource.class)
@EnableConfigurationProperties(JdbcProperties.class)
public class CustomJdbcAutoConfiguration {

    @Bean
    @ConditionalOnMissingBean(JdbcOperations.class)
    public JdbcTemplate jdbcTemplate(DataSource dataSource, JdbcProperties properties) {
        JdbcTemplate template = new JdbcTemplate(dataSource);
        template.setFetchSize(properties.getTemplate().getFetchSize());
        return template;
    }
}
```

**Debugging auto-configuration.** Start your app with `--debug` (or `debug=true` in `application.properties`) to print the **Conditions Evaluation Report**, which explicitly lists every *Positive Match*, *Negative Match* (and exact `@Conditional` reason it failed), and *Exclusions*.

**Watch out.** Never put `@ConditionalOnMissingBean` inside a regular user `@Configuration` class! User `@Configuration` order depends on classpath/filesystem scanning order, leading to flaky Heisenbugs. `@ConditionalOnMissingBean` is strictly guaranteed to be deterministic only inside deferred `@AutoConfiguration` classes.

**See also:** [SP1.4](#sp1-4) · [SP2.2](#sp2-2)

**Read more:** [Creating Your Own Auto-configuration (Spring Boot Reference)](https://docs.spring.io/spring-boot/reference/features/developing-auto-configuration.html)

---

<a id="sp2-2"></a>
#### SP2.2 · ★★ · Why prefer `@ConfigurationProperties` over `@Value`, and what is the exact precedence order of externalized configuration?

> **SHORT ANSWER**
>
> **`@ConfigurationProperties` provides type-safe, hierarchical binding into structured objects (including immutable Java `record`s), supports JSR-380 Bean Validation (`@NotBlank`, `@Min`) at startup, enables relaxed naming (`my-prop`, `MY_PROP`, `myProp`), and generates IDE autocomplete metadata.** `@Value` evaluates single expressions one field at a time without relaxed binding or grouped validation. Configuration sources follow a deterministic override hierarchy where command-line arguments beat environment variables, which beat profile-specific files (`application-{profile}.yml`), which beat base `application.yml`.

**DETAILED ANSWER**

Compare how both approaches handle a real microservice client configuration.

```java
// @ConfigurationProperties with an immutable Java Record + Startup Validation
@ConfigurationProperties(prefix = "payment.client")
@Validated
public record PaymentClientProperties(
    @NotNull URI baseUrl,
    @DefaultValue("3s") Duration connectTimeout,
    @Min(1) @Max(10) int maxRetries,
    List<String> allowedCurrencies
) {}
```

With `@EnableConfigurationProperties(PaymentClientProperties.class)` (or `@ConfigurationPropertiesScan`), Spring binds:
```yaml
payment:
  client:
    base-url: https://api.payments.internal
    connect-timeout: 500ms
    max-retries: 3
    allowed-currencies: [USD, EUR, INR]
```
If `max-retries` is set to `0` or `base-url` is missing, the application fails fast on startup with a clear `BindValidationException` listing the property path, rejected value, and constraint message.

**Key differences at a glance**

| Feature | `@ConfigurationProperties` | `@Value("${...}")` |
| :--- | :--- | :--- |
| **Relaxed Binding** | **Yes** (`PAYMENT_CLIENT_BASE_URL` env var maps automatically to `payment.client.base-url`). | **Limited** (Requires exact match or fragile property naming). |
| **Complex Types** | Lists, Maps, nested POJOs/Records, `Duration`, `DataSize`. | Primitives, Strings, basic arrays; complex types require ugly SpEL. |
| **Validation** | Full `@Validated` + Jakarta Bean Validation at startup. | Fails only on missing placeholder or type mismatch. |
| **SpEL (`#{...}`)** | **No** (deliberately excluded for predictability). | **Yes** (`@Value("#{systemProperties['user.region']}")`). |

**Configuration Precedence (Highest wins over Lowest)**
1. **Test overrides** (`@DynamicPropertySource`, `@SpringBootTest(properties = ...)`).
2. **Command-line arguments** (`--server.port=9090`).
3. **JVM System properties** (`-Dserver.port=9090`).
4. **OS Environment variables** (`SERVER_PORT=9090` — standard in Kubernetes/Docker).
5. **External config files outside the JAR** (`./config/application-{profile}.yml`, then `./config/application.yml`).
6. **Packaged config files inside the JAR** (`classpath:/application-{profile}.yml`, then `classpath:/application.yml`).
7. **`@PropertySource` annotations** on `@Configuration` classes and `SpringApplication.setDefaultProperties`.

**Watch out.** A classic production bug happens when developers have both `application.yml` inside `src/main/resources` and a profile-specific `application-prod.yml`. Profile-specific files **always override** non-profile files regardless of whether they are inside or outside the packaged JAR (in Spring Boot 2.4+ config data processing), unless overridden by OS environment variables or CLI flags.

**See also:** [SP2.1](#sp2-1) · [SP5.1](#sp5-1)

**Read more:** [Externalized Configuration (Spring Boot Reference)](https://docs.spring.io/spring-boot/reference/features/external-config.html)

---

<a id="sp2-3"></a>
#### SP2.3 · ★★★ · How do you production-harden Spring Boot Actuator for Kubernetes observability (probes, Micrometer metrics, security)?

> **SHORT ANSWER**
>
> **Expose only necessary endpoints (`health`, `info`, `prometheus`) on a separate internal management port or secure them via Spring Security, enable Kubernetes liveness and readiness probe groups, and prevent sensitive endpoints (`env`, `heapdump`, `threaddump`, `Mappings`) from ever being public.** Liveness checks only internal app health (restart container if broken), whereas Readiness checks downstream dependencies like DB or broker connectivity (stop routing traffic temporarily without restarting the pod).

**DETAILED ANSWER**

Out of the box, Spring Boot exposes **only `/actuator/health`** over HTTP (`management.endpoints.web.exposure.include=health`) for security by default. Misconfiguring this to `include=*` on a public port is one of the top cloud security vulnerabilities: `/actuator/env` can leak secrets/metadata, `/actuator/heapdump` allows attackers to download gigabytes of live JVM memory containing session tokens and credentials, and `/actuator/shutdown` (if enabled) terminates the service.

**Liveness vs Readiness in Kubernetes**

- **Liveness (`/actuator/health/liveness`):** Answers *"Is the internal state of this JVM irreversibly wedged (e.g., deadlocked internal event loop)?"* **Never put external DB or third-party API health indicators inside Liveness!** If your database blips for 10 seconds and Liveness fails, Kubernetes kills and restarts *all* your pods simultaneously, causing a cascading thundering-herd outage when they try to reconnect on boot.
- **Readiness (`/actuator/health/readiness`):** Answers *"Can this pod currently serve traffic?"* Including `db` or `redis` checks in the `readiness` group makes sense when the pod genuinely cannot process any request without them: Kubernetes removes the pod from the `Service` endpoints until the DB recovers, without killing the JVM.

**Recommended Production `application.yml`**

```yaml
management:
  server:
    port: 8081 # Isolate management traffic on a non-public internal port!
  endpoints:
    web:
      exposure:
        include: health,info,prometheus
  endpoint:
    health:
      probes:
        enabled: true # Auto-enabled on K8s, explicit for clarity
      show-details: when_authorized
      group:
        readiness:
          include: readinessState,db
        liveness:
          include: livenessState
  metrics:
    tags:
      application: ${spring.application.name}
```

**Micrometer & Observability (Spring Boot 3+):** Spring Boot uses **Micrometer** as its vendor-neutral metrics/tracing facade (like SLF4J, but for observability). Using `ObservationRegistry` (or `@Observed`), a single instrumentation point automatically emits **both** a Micrometer Timer metric (scraped by Prometheus) and a distributed Trace span (exported via OpenTelemetry / Zipkin).

**Watch out.** When asked about custom `HealthIndicator` implementations, mention **caching or timeouts**. Prometheus or K8s kubelet may poll `/actuator/health` every 5 seconds across 50 pods; if a custom `HealthIndicator` makes an uncached synchronous HTTP ping to an external payment gateway on every check, your health checks will DDoS your downstream vendor!

**See also:** [SP2.2](#sp2-2) · [SP6.1](#sp6-1)

**Read more:** [Kubernetes Probes & Production-ready Features (Spring Boot Reference)](https://docs.spring.io/spring-boot/reference/actuator/endpoints.html#actuator.endpoints.kubernetes-probes)

---

<a id="sp2-4"></a>
#### SP2.4 · ★★ · How do Java 21+ Virtual Threads (`spring.threads.virtual.enabled=true`) and GraalVM Native Images change Spring Boot execution?

> **SHORT ANSWER**
>
> **Enabling Virtual Threads (`spring.threads.virtual.enabled=true` in Spring Boot 3.2+) replaces platform thread pools in Tomcat/Jetty, `@Async`, and schedulers with lightweight JVM-managed virtual threads, letting blocking MVC/JDBC code scale to tens of thousands of concurrent I/O operations without rewriting in reactive WebFlux.** GraalVM Native Image uses Spring AOT (Ahead-of-Time) processing at build time to resolve bean definitions, generate proxy classes, and eliminate runtime classpath scanning, trading longer build times and static reflection hints for sub-100ms startup and drastically lower base RAM.

**DETAILED ANSWER**

Historically, Java web apps faced a stark choice: write simple imperative Spring MVC code (capped by ~200 OS platform threads, ~1MB stack each) or rewrite everything in reactive Spring WebFlux (`Mono`/`Flux`) to handle high I/O concurrency.

**1. Virtual Threads (Project Loom + Spring Boot 3.2+)**
- Setting `spring.threads.virtual.enabled=true` configures embedded Tomcat/Jetty to spawn a fresh **Virtual Thread per HTTP request** (instead of a fixed 200-thread pool), and rewires `SimpleAsyncTaskExecutor` (`@Async`), Spring Scheduler, Kafka/Rabbit listeners, etc. to use virtual threads.
- When a virtual thread hits blocking network I/O (e.g., JDBC query, `RestClient` call, Redis lookup), the JVM unmounts the virtual thread from its underlying OS carrier thread in nanoseconds, freeing the carrier thread to run other requests.
- **What Virtual Threads do NOT solve:**
  - **CPU-bound workloads:** Virtual threads do not make CPUs faster; heavy computation still saturates carrier threads (`ForkJoinPool` sized to CPU cores).
  - **Downstream connection bottlenecks:** If 10,000 virtual threads simultaneously ask HikariCP for a DB connection from a 20-connection pool, 9,980 virtual threads will queue up smoothly without OS thread exhaustion—but your DB pool throughput is still 20 concurrent queries! Use `Semaphore` rather than thread pool size for rate-limiting resources.
  - **Thread pinning (Java 21 caveat, largely resolved in Java 24+ JEP 491):** In Java 21, blocking I/O *inside* a `synchronized` block pinned the virtual thread to its OS carrier thread. Upgrading JDBC drivers (which replaced `synchronized` with `ReentrantLock`) or running on JDK 24+ eliminates pinning.
  - **`ThreadLocal` memory bloat:** Avoid caching massive mutable buffers in `ThreadLocal` variables when spawning millions of short-lived virtual threads.

**2. Spring AOT & GraalVM Native Image**
- Standard Spring relies heavily on runtime reflection, dynamic classpath scanning, `@Conditional` evaluation at boot, and runtime CGLIB generation. GraalVM's closed-world static analysis requires knowing all reachable classes, reflection targets, and proxies *at compile time*.
- During `mvn -Pnative native:compile`, Spring's **AOT Engine** starts the context up to the bean-definition phase at build time, evaluates fixed conditions, generates Java source code to instantiate/wire beans directly without reflection, pre-generates proxy bytecode, and emits GraalVM `reflect-config.json` / resource hints.
- **Trade-offs:**
  - **Pros:** Startup drops from `2–5 seconds` to `30–80 milliseconds`; idle RSS memory shrinks by 50–75% (ideal for AWS Lambda, Knative scale-to-zero, CLI tools).
  - **Cons:** Profiles and `@ConditionalOnProperty` evaluated at build time become baked in unless explicitly flexible; slower CI builds (minutes); Peak throughput and GC latency of the JIT (C2 compiler + ZGC/G1 on long-running JVM services) often still beat Native Image's Serial/G1 GC over multi-hour runs.

**Watch out.** If an interviewer asks "Does Virtual Threads kill Spring WebFlux?", give a nuanced answer: "For 90% of I/O-bound microservices doing standard request-response REST and SQL, Virtual Threads with Spring MVC + `RestClient` gives WebFlux-grade concurrency with vastly simpler debugging and stack traces. WebFlux still shines for true streaming pipelines, backpressure-aware event streams, and Spring Cloud Gateway."

**See also:** [SP3.2](#sp3-2) · [SP3.3](#sp3-3)

**Read more:** [Virtual Threads & GraalVM Native Images (Spring Boot Reference)](https://docs.spring.io/spring-boot/reference/packaging/native-image/index.html)

---

<a id="sp3"></a>
## SP3 · Web (★★★ Must have)

<a id="sp3-1"></a>
#### SP3.1 · ★★★ · Trace a request through Spring MVC: where do Servlet Filters, Spring Security, `DispatcherServlet`, `HandlerInterceptor`, and `@ControllerAdvice` sit?

> **SHORT ANSWER**
>
> **An HTTP request hits the Servlet Container (Tomcat), passes through the Servlet `FilterChain` (where Spring Security's `DelegatingFilterProxy` / `FilterChainProxy` authenticates and authorizes), enters `DispatcherServlet`, runs `HandlerInterceptor.preHandle`, undergoes argument resolution/validation (`@RequestBody` + `@Valid`), executes the `@RestController` method, passes through `postHandle`, serializes the response, and triggers `afterCompletion`.** `@RestControllerAdvice` catches exceptions thrown inside `DispatcherServlet` (interceptors and controllers), *not* exceptions thrown earlier inside Servlet Filters unless explicitly forwarded or routed to `HandlerExceptionResolver`.

**DETAILED ANSWER**

Confusing **Servlet Filters** with **Spring MVC `HandlerInterceptor`s**—especially regarding exception handling and security—is one of the most frequent traps in backend interviews.

```text
HTTP Request
  │
  ▼
[ Servlet Container (Tomcat / Jetty) ]
  │
  ▼
[ Servlet FilterChain ]  ◄── Request logging (MDC traceId), CORS Filter,
  │                          DelegatingFilterProxy ──► Spring Security FilterChainProxy (JWT / OAuth2 auth)
  ▼
[ DispatcherServlet ]  (Spring MVC boundary starts here)
  ├── 1. HandlerMapping locates target @Controller method + HandlerInterceptor chain
  ├── 2. HandlerInterceptor.preHandle()  (Returns boolean; false aborts controller call)
  ├── 3. HandlerAdapter invokes ArgumentResolvers (Jackson @RequestBody, @Valid -> MethodArgumentNotValidException)
  ├── 4. @RestController method executes business Service
  │       └── (If Exception thrown in steps 2–4 ──► @RestControllerAdvice / @ExceptionHandler -> RFC 9457 ProblemDetail)
  ├── 5. HttpMessageConverter writes JSON response body (@RestController writes BEFORE postHandle!)
  ├── 6. HandlerInterceptor.postHandle() (Skipped if exception occurred)
  └── 7. HandlerInterceptor.afterCompletion() (Always runs if preHandle returned true, like a finally block)
```

**Filter vs `HandlerInterceptor`: What to choose**

- **Use a Servlet `Filter` (`OncePerRequestFilter`)** for cross-cutting concerns at the raw HTTP protocol level *independent of MVC*: authentication/security, setting MDC correlation IDs before security logs run, request/response body caching (`ContentCachingRequestWrapper`), compression, or rate limiting before routing overhead.
- **Use a `HandlerInterceptor`** when you need **Spring MVC context**: access to the resolved `HandlerMethod` (e.g., inspecting a custom `@AuditAction` annotation on the controller method), path variable maps (`HandlerMapping.URI_TEMPLATE_VARIABLES_ATTRIBUTE`), or tenant context tied to specific mapped endpoints.

**Centralized Error Handling (`@RestControllerAdvice` + `ProblemDetail`):**
Since Spring Framework 6 / Spring Boot 3, Spring natively implements **RFC 9457 (`ProblemDetail`)** (`application/problem+json`). Extending `ResponseEntityExceptionHandler` inside a `@RestControllerAdvice` automatically formats standard MVC exceptions (`MethodArgumentNotValidException`, `HttpMessageNotReadableException`), and lets you map domain exceptions cleanly:

```java
@RestControllerAdvice
public class GlobalExceptionHandler extends ResponseEntityExceptionHandler {

    @ExceptionHandler(InsufficientFundsException.class)
    public ProblemDetail handleInsufficientFunds(InsufficientFundsException ex) {
        ProblemDetail problem = ProblemDetail.forStatusAndDetail(
                HttpStatus.UNPROCESSABLE_ENTITY, ex.getMessage());
        problem.setTitle("Insufficient Funds");
        problem.setType(URI.create("https://api.bank.example/errors/insufficient-funds"));
        problem.setProperty("accountId", ex.accountId());
        return problem;
    }
}
```

**Watch out.** If your custom JWT `OncePerRequestFilter` throws an `ExpiredJwtException`, your `@RestControllerAdvice` **will not catch it** because the request hasn't reached `DispatcherServlet` yet! Handle filter-level security errors via Spring Security's `AuthenticationEntryPoint` and `AccessDeniedHandler` (which can inject and delegate to `HandlerExceptionResolver` so your `@RestControllerAdvice` renders a consistent `ProblemDetail` JSON).

**See also:** [SP3.2](#sp3-2) · [SP5.2](#sp5-2)

**Read more:** [DispatcherServlet & Exceptions (Spring Framework Reference)](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-servlet.html)

---

<a id="sp3-2"></a>
#### SP3.2 · ★★★ · How does Spring Security 6 authenticate stateless JWT APIs vs stateful sessions, and how does `@PreAuthorize` differ from HTTP filter security?

> **SHORT ANSWER**
>
> **Spring Security runs as a `SecurityFilterChain` bean inside the Servlet container; for stateless REST APIs, you disable session storage (`SessionCreationPolicy.STATELESS`) and CSRF, validate the Bearer token on every request (typically via `.oauth2ResourceServer(oauth2 -> oauth2.jwt(...))`), and populate a `SecurityContext` holding an `Authentication` object.** Filter-level rules (`requestMatchers`) guard URL patterns at the HTTP perimeter, whereas `@PreAuthorize` uses AOP proxies on `@Service` methods to enforce fine-grained, domain-object-aware authorization (`#order.ownerId == authentication.name`).

**DETAILED ANSWER**

Here is the canonical Spring Security 6+ configuration for a stateless JWT resource server alongside method-level security.

```java
@Configuration
@EnableWebSecurity
@EnableMethodSecurity // Replaces deprecated @EnableGlobalMethodSecurity
public class SecurityConfig {

    @Bean
    public SecurityFilterChain apiFilterChain(HttpSecurity http) throws Exception {
        return http
            // 1. Stateless REST APIs using Authorization headers (not cookies!) are immune to browser CSRF
            .csrf(AbstractHttpConfigurer::disable)
            .sessionManagement(sm -> sm.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
            // 2. Perimeter URL authorization
            .authorizeHttpRequests(auth -> auth
                .requestMatchers("/actuator/health/**", "/public/**").permitAll()
                .requestMatchers(HttpMethod.POST, "/api/v1/admin/**").hasRole("ADMIN")
                .anyRequest().authenticated()
            )
            // 3. Built-in OAuth2 / OIDC JWT signature, issuer, and expiry validation
            .oauth2ResourceServer(oauth2 -> oauth2.jwt(Customizer.withDefaults()))
            .build();
    }
}
```

**Core Architecture inside `FilterChainProxy`**
1. **Token Extraction & Authentication:** `BearerTokenAuthenticationFilter` extracts the `Authorization: Bearer <jwt>` header into a `BearerTokenAuthenticationToken` and passes it to `AuthenticationManager` -> `JwtAuthenticationProvider` -> `JwtDecoder` (which verifies the cryptographic JWS signature against cached JWKS public keys and checks `exp`/`nbf`/`iss` claims).
2. **`SecurityContextHolder`:** On success, a `JwtAuthenticationToken` (marked `authenticated = true` with granted authorities mapped from scopes/roles) is stored in a request-scoped `SecurityContext` (backed by a `ThreadLocal` by default, cleared automatically when the filter finishes!).
3. **Authorization (`AuthorizationFilter`):** Evaluates `requestMatchers` rules against the `Authentication`. Failure with no credentials triggers `AuthenticationEntryPoint` (**HTTP 401 Unauthorized**); failure with valid credentials lacking required roles triggers `AccessDeniedHandler` (**HTTP 403 Forbidden**).

**Defense in Depth: URL Security vs `@PreAuthorize` / `@PostAuthorize`**
- **HTTP Perimeter (`requestMatchers`):** Fast, coarse-grained ("Only authenticated users with `SCOPE_orders:read` can hit `/api/orders/**`"). Knows nothing about whether Order `#42` actually belongs to User `alice`.
- **Method Security (`@PreAuthorize`):** Runs via AOP interceptor right on your `@Service` layer—protecting business logic whether called from REST, GraphQL, gRPC, or a Kafka consumer! Supports SpEL referencing method arguments and return values:
  ```java
  @PreAuthorize("hasRole('ADMIN') or #customerId == authentication.name")
  public AccountSummary getSummary(String customerId) { ... }
  ```

**Watch out.** Two classic pitfalls interviewers probe:
1. **"When should CSRF NOT be disabled, even with JWTs?"** If you store the JWT inside an `HttpOnly` browser cookie instead of sending it via an `Authorization: Bearer` header! Browsers automatically attach cookies on cross-site requests, re-opening CSRF attacks.
2. **Self-invocation & `@Async`:** Because `@PreAuthorize` uses Spring AOP, internal `this.restrictedMethod()` calls bypass security ([SP1.3](#sp1-3)). Also, because `SecurityContextHolder` defaults to `ThreadLocal`, spawning a raw child thread loses the `Authentication` unless you wrap executors in `DelegatingSecurityContextAsyncTaskExecutor`.

**See also:** [SP1.3](#sp1-3) · [SP3.1](#sp3-1)

**Read more:** [Servlet Security Architecture (Spring Security Reference)](https://docs.spring.io/spring-security/reference/servlet/architecture.html)

---

<a id="sp3-3"></a>
#### SP3.3 · ★★ · Compare `RestTemplate`, `WebClient`, `RestClient`, and HTTP Interface Clients (`@HttpExchange`)—and when to pick Spring MVC vs WebFlux.

> **SHORT ANSWER**
>
> **For new synchronous Spring MVC services (especially with Java 21+ Virtual Threads), use `RestClient` or declarative `@HttpExchange` interfaces backed by `RestClient`—it offers `WebClient`'s modern fluent API without pulling in the Netty/Project Reactor dependency graph.** Use `WebClient` inside reactive Spring WebFlux stacks or when composing non-blocking event streams (`Flux`/`Mono`). `RestTemplate` remains supported in maintenance mode, while `@HttpExchange` offers a built-in, zero-extra-dependency alternative to OpenFeign.

**DETAILED ANSWER**

Spring's HTTP client landscape evolved significantly in Spring Framework 6.1 / Spring Boot 3.2+:

| Client | Programming Model | Extra Dependency | Status & Best Use Case |
| :--- | :--- | :--- | :--- |
| **`RestTemplate`** | Synchronous, template-method overloads | `spring-web` | Maintenance mode. Keep in existing legacy code, avoid in new projects. |
| **`RestClient`** | Synchronous, modern fluent API | `spring-web` | **Default choice** for imperative Spring MVC apps (pairs brilliantly with Virtual Threads). |
| **`WebClient`** | Reactive / Non-blocking (`Mono`/`Flux`) | `spring-webflux` + Reactor Netty | **Default choice** for reactive WebFlux apps, streaming SSE/NDJSON, or reactive scatter-gather. |
| **`@HttpExchange`** | Declarative annotated Java interface | `spring-web` | **Default choice** for clean typed SDKs (Spring generates proxy backed by `RestClient` or `WebClient`). |

**Example: Declarative `@HttpExchange` backed by `RestClient` with timeouts**

Always configure explicit connect and read timeouts on any production HTTP client—default infinite timeouts cause cascading thread/connection starvation!

```java
// 1. Declarative interface (Built into Spring 6 - no Spring Cloud OpenFeign needed!)
public interface InventoryClient {
    @GetExchange("/api/v1/stock/{sku}")
    StockResponse getStock(@PathVariable String sku);
}

// 2. Wiring RestClient with JDK HttpClient + explicit timeouts
@Configuration
public class HttpClientConfig {

    @Bean
    public InventoryClient inventoryClient(RestClient.Builder builder) {
        JdkClientHttpRequestFactory requestFactory = new JdkClientHttpRequestFactory(
                HttpClient.newBuilder().connectTimeout(Duration.ofSeconds(2)).build());
        requestFactory.setReadTimeout(Duration.ofSeconds(3));

        RestClient restClient = builder
                .baseUrl("https://inventory.internal")
                .requestFactory(requestFactory)
                .defaultStatusHandler(HttpStatusCode::is4xxClientError, (req, res) -> {
                    throw new InventoryClientException("Client error: " + res.getStatusCode());
                })
                .build();

        HttpServiceProxyFactory factory = HttpServiceProxyFactory
                .builderFor(RestClientAdapter.create(restClient))
                .build();
        return factory.createClient(InventoryClient.class);
    }
}
```

**Spring MVC vs Spring WebFlux**
- **Choose Spring MVC** (with Virtual Threads enabled) when: you rely on JDBC/JPA/Hibernate (which are inherently blocking!), your team prefers straightforward imperative debugging and stack traces, or you build standard CRUD/REST APIs. Calling blocking JPA inside a WebFlux event-loop thread (`reactor-http-nio-*`) freezes one of the tiny handful of event-loop threads (usually 1 per CPU core), tanking throughput across the entire server!
- **Choose Spring WebFlux** when: your entire stack is end-to-end non-blocking (R2DBC, Reactive Mongo/Redis, Kafka Reactor), you build an API Gateway (Spring Cloud Gateway), or you handle long-lived Server-Sent Events (SSE) / WebSockets with end-to-end reactive backpressure.

**Watch out.** Never call `.block()` on a `WebClient` inside a reactive WebFlux controller—Reactor's BlockHound / non-blocking thread check will throw an `IllegalStateException` at run time! If you just want synchronous calls in a servlet app, use `RestClient` instead of pulling in the entire `spring-boot-starter-webflux` stack just to call `.block()`.

**See also:** [SP2.4](#sp2-4) · [SP6.1](#sp6-1)

**Read more:** [REST Clients (Spring Framework Reference)](https://docs.spring.io/spring-framework/reference/integration/rest-clients.html)

---

<a id="sp4"></a>
## SP4 · Transactions and Spring Data (★★★ Must have)

<a id="sp4-1"></a>
#### SP4.1 · ★★★ · How does `@Transactional` work under the hood (propagation, isolation, rollback rules), and what are its silent failure modes?

> **SHORT ANSWER**
>
> **`@Transactional` wraps the bean in an AOP proxy (`TransactionInterceptor`) that binds a JDBC `Connection` / JPA `EntityManager` to the current thread (`TransactionSynchronizationManager`), sets `autoCommit = false`, runs your method, and commits—or rolls back by default ONLY on unchecked exceptions (`RuntimeException` and `Error`), NOT checked exceptions!** Its classic silent failure modes are self-invocation, non-public methods (prior to Spring 6's package-protected support, still never `private`), swallowing exceptions in `try-catch`, and checked exceptions committing partial writes.

**DETAILED ANSWER**

Understanding **Propagation** and **Rollback Rules** is non-negotiable for senior Spring interviews.

**Key Propagation Levels (`Propagation.*`)**
- **`REQUIRED` (Default):** Joins an existing active transaction on the current thread if one exists; otherwise opens a new one. *Gotcha:* Both outer and inner methods share the **exact same physical DB transaction**. If the inner `@Transactional(propagation = REQUIRED)` method throws a `RuntimeException`, it marks the shared transaction `rollbackOnly = true`. Even if the outer method catches and swallows the exception, commit at the end of the outer method fails with `UnexpectedRollbackException`!
- **`REQUIRES_NEW`:** Suspends the current transaction (holding its open DB connection idle!), checks out a **second physical DB connection** from HikariCP, executes in an independent transaction, and commits/rolls back immediately upon returning before resuming the outer transaction. *(Use for audit logs that must persist even if the main order rolls back—but beware connection-pool deadlock under high concurrency if pool size is small!)*
- **`NESTED`:** Uses a single physical JDBC connection with SQL `SAVEPOINT`s. Rolling back the inner call rolls back only to the savepoint without killing the outer transaction; rolling back the outer transaction rolls back everything. *(Supported by `DataSourceTransactionManager` / JDBC, limited in JPA depending on provider).*
- **`MANDATORY` / `NEVER`:** Enforces invariants (`MANDATORY` throws an exception if no active transaction exists; `NEVER` throws if one does).

**Isolation Levels (`Isolation.*`)**
Delegates to the database (`DEFAULT` uses the DB default: `READ_COMMITTED` in PostgreSQL/Oracle/SQL Server; `REPEATABLE_READ` in MySQL InnoDB):
- `READ_COMMITTED`: Prevents dirty reads.
- `REPEATABLE_READ`: Prevents dirty reads and non-repeatable reads.
- `SERIALIZABLE`: Prevents phantom reads and write skew at high concurrency/retry cost.

**Top 5 Silent `@Transactional` Traps**

1. **Checked Exceptions Commit by Default!** Inherited from EJB conventions, throwing `IOException` or a custom `class BillingException extends Exception` causes Spring to **COMMIT** all preceding DB changes! Fix: always specify `@Transactional(rollbackFor = Exception.class)` or throw unchecked domain exceptions (`extends RuntimeException`).
2. **Self-invocation & `private` methods:** Bypass the AOP proxy completely ([SP1.3](#sp1-3)).
3. **Read-only optimization forgotten (`@Transactional(readOnly = true)`):** Setting `readOnly = true` on query methods tells Hibernate to skip dirty-checking snapshots (saving huge CPU and heap memory on large result sets!), skips auto-flushing, and hints JDBC drivers/replicas to route to read-only replicas.
4. **Holding DB connections across slow network I/O:** Calling a slow 3-second external REST API or publishing to an HTTP webhook *inside* a `@Transactional` method holds a scarce HikariCP connection idle for 3 seconds, starving the entire application! Keep transactions tight around DB work (or use `TransactionTemplate` purely around the persistence step).
5. **Spawning threads inside `@Transactional`:** Transaction resources live in `ThreadLocal`. Queries executed inside `CompletableFuture.runAsync(...)` or `.parallelStream()` run *outside* your transaction on separate connections and cannot see uncommitted data!

```java
@Service
public class PaymentOrchestrator {
    private final TransactionTemplate txTemplate;
    private final PaymentClient paymentClient;
    private final OrderRepository orderRepo;

    public PaymentOrchestrator(PlatformTransactionManager txManager,
                               PaymentClient paymentClient, OrderRepository orderRepo) {
        this.txTemplate = new TransactionTemplate(txManager);
        this.paymentClient = paymentClient;
        this.orderRepo = orderRepo;
    }

    // Good pattern: Never hold a DB transaction open across slow external HTTP calls!
    public void processOrder(UUID orderId) {
        Order order = txTemplate.execute(status -> {
            Order o = orderRepo.findById(orderId).orElseThrow();
            o.markPaymentPending();
            return orderRepo.save(o);
        }); // DB Connection 1 released back to HikariCP immediately!

        Receipt receipt = paymentClient.chargeExternalGateway(order.total()); // Slow 2s HTTP call

        txTemplate.executeWithoutResult(status -> {
            Order o = orderRepo.findById(orderId).orElseThrow();
            o.markPaid(receipt.transactionId());
        }); // DB Connection 2 acquired briefly and committed
    }
}
```

**Watch out.** When asked "What happens if Method A (`REQUIRED`) calls Collaborator B's Method B (`REQUIRED`), Method B throws `RuntimeException`, and Method A catches it?", immediately name **`UnexpectedRollbackException`** because B marked the shared physical transaction `rollbackOnly`. That single detail signals real production experience.

**See also:** [SP1.3](#sp1-3) · [SP4.3](#sp4-3) · [SP4.4](#sp4-4)

**Read more:** [Declarative Transaction Management (Spring Framework Reference)](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative.html)

---

<a id="sp4-2"></a>
#### SP4.2 · ★★★ · What causes the N+1 query problem in JPA/Hibernate, how do you fix it without breaking pagination, and why disable `spring.jpa.open-in-view`?

> **SHORT ANSWER**
>
> **The N+1 problem occurs when 1 query fetches $N$ parent entities and lazy-loading an association inside a loop fires $N$ individual secondary `SELECT` queries.** Fix it with `@EntityGraph`, JPQL `JOIN FETCH`, DTO projections, or `@BatchSize`. Never combine collection `JOIN FETCH` (`@OneToMany`) directly with `Pageable`—Hibernate warns `HHH90003004` and loads the **entire table into JVM memory** to paginate! Also disable `spring.jpa.open-in-view` (OSIV) so lazy loading never secretly holds DB connections open during slow HTTP JSON serialization in controllers.

**DETAILED ANSWER**

Even when you set `@OneToMany(fetch = FetchType.LAZY)` (which is default for collections; note that `@ManyToOne` and `@OneToOne` dangerously default to **`FetchType.EAGER`**—always override them to `LAZY`!), accessing `author.getBooks()` inside a loop triggers 1 query for 50 authors + 50 separate `SELECT * FROM book WHERE author_id = ?` queries.

**Four ways to solve N+1—and their trade-offs**

1. **DTO Projections (Fastest for read-only views):** Fetch only the exact columns needed via Java `record` constructor expressions or Spring Data Interface Projections. Skips Hibernate's persistence context / dirty-checking tracking entirely.
2. **`@EntityGraph(attributePaths = "books")` or `LEFT JOIN FETCH`:** Tells Hibernate to pull parents and children in a **single SQL `JOIN`**.
   - *Trap 1 (`MultipleBagFetchException`):* Fetching two `List` (`@OneToMany`) collections simultaneously in one `JOIN FETCH` produces a Cartesian product ($M \times K$ duplicate rows) and throws `MultipleBagFetchException` unless changed to `Set` or split into sequential queries.
   - *Trap 2 (Pagination OOM disaster!):* In SQL, `LIMIT 10` limits *joined rows*, not parent entities (an author with 15 books spans 15 rows, cutting off their books mid-way). When Hibernate sees `JOIN FETCH` on a collection + `Pageable`, it emits **`HHH90003004: firstResult/maxResults specified with collection fetch; applying in memory`**, pulling millions of rows into Java heap and risking `OutOfMemoryError`!
3. **Two-Query ID Pagination Pattern (Safe Pagination + Collection Fetch):**
   - Query 1: Fetch just the paginated IDs: `SELECT a.id FROM Author a ORDER BY a.name LIMIT 20 OFFSET 0`.
   - Query 2: Fetch full entities + children for those 20 IDs: `SELECT a FROM Author a LEFT JOIN FETCH a.books WHERE a.id IN (:ids)`.
4. **`@BatchSize(size = 50)` (or `spring.jpa.properties.hibernate.default_batch_fetch_size=50`):** Replaces $N$ single-ID queries with $\lceil N / 50 \rceil$ batched `WHERE author_id IN (?, ?, ...)` queries—and works seamlessly with SQL `LIMIT`/`OFFSET` pagination!

```java
public interface AuthorRepository extends JpaRepository<Author, Long> {

    // Step 1: Paginate purely on parent IDs in SQL
    @Query("SELECT a.id FROM Author a WHERE a.country = :country")
    Page<Long> findAuthorIdsByCountry(@Param("country") String country, Pageable pageable);

    // Step 2: Eagerly fetch collection ONLY for the current page's IDs (zero in-memory paging!)
    @EntityGraph(attributePaths = "books")
    @Query("SELECT a FROM Author a WHERE a.id IN :ids")
    List<Author> findAllWithBooksByIdIn(@Param("ids") List<Long> ids);
}
```

**Why disable Open Session In View (`spring.jpa.open-in-view: false`)?**
Spring Boot leaves `open-in-view=true` by default for backwards compatibility (emitting a startup warning log). With OSIV enabled, `OpenEntityManagerInViewInterceptor` keeps the Hibernate `Session` open all the way through controller execution and Jackson JSON serialization.
- **Hidden N+1s in Jackson:** If a developer returns a JPA `@Entity` directly from a `@RestController`, Jackson traverses every getter and silently fires 200 lazy `SELECT` queries outside any explicit transaction!
- **Connection pool exhaustion:** While Jackson serializes a large payload over a slow mobile client socket—or while a controller waits on another call—the underlying JDBC connection can remain pinned to the request thread instead of returning to HikariCP immediately when the `@Service` method ends.
- **Best practice:** Set `spring.jpa.open-in-view: false`, map entities to immutable `record` DTOs inside `@Transactional(readOnly = true)` service methods (or return DTO projections directly), and never expose `@Entity` classes directly in REST responses.

**Watch out.** Mentioning that `@ManyToOne` defaults to `FetchType.EAGER` in the JPA specification—and that `EAGER` on `@ManyToOne` *still causes N+1 queries* when executing JPQL queries like `SELECT o FROM Order o`—is a guaranteed differentiator in Spring Data interviews.

**See also:** [SP4.1](#sp4-1) · [SP4.3](#sp4-3) · [SP5.3](#sp5-3)

**Read more:** [Spring Data JPA Projections & EntityGraph](https://docs.spring.io/spring-data/jpa/reference/jpa/query-methods.html)

---

<a id="sp4-3"></a>
#### SP4.3 · ★★★ · Explain the JPA Entity lifecycle, dirty checking, why `equals`/`hashCode` on JPA `@Entity` classes is tricky, and how `save()` behaves.

> **SHORT ANSWER**
>
> **A JPA entity moves between `Transient` (new), `Managed` (tracked inside an active Persistence Context, where any setter change is auto-flushed via dirty checking without calling `save()`), `Detached` (session closed), and `Removed`.** Never use Lombok `@Data` or `@EqualsAndHashCode` across mutable or generated `@Id` fields on a JPA `@Entity`: when a transient entity is saved, its `@Id` mutates from `null` to a database value, changing its `hashCode` and breaking any `HashSet`/`HashMap` holding it!

**DETAILED ANSWER**

Many subtle Spring Data bugs come from treating JPA entities like plain immutable value objects (`record`s).

**1. Dirty Checking & `SimpleJpaRepository.save()`**
- Inside an active `@Transactional` method (not marked `readOnly = true`), any entity loaded from a repository is **Managed** inside Hibernate's first-level cache (`PersistenceContext`).
- At flush time (before transaction commit or before an overlapping JPQL query), Hibernate compares every managed entity's current fields against its loaded snapshot (**Dirty Checking**) and automatically emits `UPDATE` statements—even if you never called `repository.save(entity)`!
- Conversely, if you have an entity with a **client-assigned ID** (e.g., `UUID` assigned in Java *before* persisting, without a `@Version` field), calling `repository.save(newEntity)` sees a non-null ID, assumes the entity might already exist, and executes **`em.merge()` (which fires an extra redundant `SELECT` before `INSERT`!)** instead of `em.persist()`. Fix client-assigned ID entities by adding a `@Version` field (which stays `null` until first flush) or implementing `Persistable<ID>`.

**2. Implementing `equals` and `hashCode` safely on JPA Entities**

Recall [JV1.2] from core Java—JPA adds two massive twists:
1. **Mutating generated IDs:** Before `persist()`, `entity.getId()` is `null`. After `persist()`, `entity.getId()` becomes `42L`. If `hashCode()` returns `Objects.hashCode(id)` and you put a new child entity into a parent's `@OneToMany Set<OrderLine> lines = new HashSet<>()`, saving the parent assigns IDs to the lines—changing their hash bucket so `lines.contains(line)` suddenly returns `false`!
2. **Hibernate Lazy Proxies:** Hibernate creates runtime ByteBuddy/CGLIB subclasses for lazy `@ManyToOne` associations. Using `getClass() == o.getClass()` fails when comparing a real `Customer` against `Customer$HibernateProxy`, and accessing `o.id` directly via field access instead of the getter `((Customer) o).getId()` reads `null` from the uninitialized proxy field instead of triggering proxy initialization!

**What to choose for Entity `equals` & `hashCode`**

- **Best (Natural `@NaturalId` / immutable business key):** Compare on an immutable unique business key (e.g., `isbn`, `sku`, or pre-assigned immutable `externalUuid`) using `instanceof` (or `Hibernate.getClass(this) == Hibernate.getClass(o)`).
- **Standard surrogate DB-generated `@Id` pattern (Vlad Mihalcea's pattern):**
  - `equals`: Check `this == o` first (handles two references to the same transient object or same managed instance inside one session); check `Hibernate.getClass(this) == Hibernate.getClass(o)`; return `id != null && Objects.equals(id, that.getId())`. (Two distinct unsaved transient entities with `id == null` are *never* equal to each other).
  - `hashCode`: Return a **constant per class** (`getClass().hashCode()`, or `Hibernate.getClass(this).hashCode()`). Why? Because `hashCode` *must never change* across `Transient` -> `Managed` state transitions! Having a constant hash per entity type means `HashSet` falls back to linear/tree bucket scan across elements of that entity in the set—completely negligible for typical small association `Set`s of 5–50 items, while 100% preserving the `Set` contract!

```java
@Entity
public class OrderItem {
    @Id
    @GeneratedValue(strategy = GenerationType.SEQUENCE)
    private Long id; // null when transient, populated on persist

    public Long getId() { return id; }

    @Override
    public final boolean equals(Object o) {
        if (this == o) return true;
        if (o == null || Hibernate.getClass(this) != Hibernate.getClass(o)) return false;
        OrderItem that = (OrderItem) o;
        return getId() != null && Objects.equals(getId(), that.getId());
    }

    @Override
    public final int hashCode() {
        return Hibernate.getClass(this).hashCode(); // Stable across Transient -> Managed -> Detached!
    }
}
```

**Watch out.** Never put Lombok `@Data` on a `@Entity`! `@Data` generates `equals`, `hashCode`, and `toString` across *all* fields—including bidirectional `@OneToMany` / `@ManyToOne` associations—which instantly triggers lazy-loading cascades across the whole database or crashes with `StackOverflowError`!

**See also:** [SP4.1](#sp4-1) · [SP4.2](#sp4-2)

**Read more:** [Implementing equals() and hashCode() (Hibernate ORM User Guide)](https://docs.jboss.org/hibernate/orm/6.6/userguide/html_single/Hibernate_User_Guide.html#mapping-model-pojo-equalshashcode)

---

<a id="sp4-4"></a>
#### SP4.4 · ★★ · When do you choose Optimistic Locking (`@Version`) vs Pessimistic Locking (`@Lock`) in Spring Data JPA?

> **SHORT ANSWER**
>
> **Choose Optimistic Locking (`@Version`) when read-to-write ratios are high and concurrent collisions on the exact same row are rare; Hibernate checks `WHERE id = ? AND version = ?` on update and throws `ObjectOptimisticLockingFailureException` on conflict without holding DB row locks.** Choose Pessimistic Locking (`@Lock(LockModeType.PESSIMISTIC_WRITE)` -> `SELECT ... FOR UPDATE`) when contention is high, conflicts are expensive to retry, or external side effects occur before commit.

**DETAILED ANSWER**

Suppose two concurrent requests read `Account(id=1, balance=100, version=5)`, both deduct `40`, and both attempt to save—the classic **Lost Update** anomaly (which default `READ_COMMITTED` isolation does *not* prevent on its own!).

**1. Optimistic Locking (`@Version`)**
Add a `@Version private long version;` column to the entity.
- **No database locks during reads:** Thousands of readers run freely without blocking writers.
- **Conflict detection at flush/commit:** Hibernate executes:
  ```sql
  UPDATE account SET balance = 60, version = 6 WHERE id = 1 AND version = 5;
  ```
- Transaction A updates 1 row and commits (`version` becomes `6`). Transaction B's `UPDATE` matches `0` rows! Hibernate detects `0` affected rows and Spring translates it into **`ObjectOptimisticLockingFailureException`**, rolling back Transaction B.
- **Handling conflicts:** Either return HTTP `409 Conflict` to the user (ideal for UI form edits via `ETag`), or automatically retry the **entire transaction** from scratch (loading fresh state!) using `@Retryable(retryFor = ObjectOptimisticLockingFailureException.class)` placed *outside* the `@Transactional` boundary.

**2. Pessimistic Locking (`PESSIMISTIC_WRITE`)**
```java
public interface WalletRepository extends JpaRepository<Wallet, UUID> {
    @Lock(LockModeType.PESSIMISTIC_WRITE)
    @QueryHints(@QueryHint(name = "jakarta.persistence.lock.timeout", value = "2000")) // Fail fast in 2s
    @Query("SELECT w FROM Wallet w WHERE w.id = :id")
    Optional<Wallet> findByIdForUpdate(@Param("id") UUID id);
}
```
- Emits `SELECT ... FROM wallet WHERE id = ? FOR UPDATE` inside an active `@Transactional` block.
- Transaction B blocks at the database row lock until Transaction A commits, then reads the freshly committed `balance = 60` and safely deducts `40` -> `20` on the first try.
- **Risks:** Deadlocks (if Tx 1 locks Account A then B, while Tx 2 locks Account B then A—always sort IDs deterministically before acquiring multiple pessimistic locks!) and connection pool exhaustion if lock wait timeouts aren't configured.

**3. Single Atomic SQL Update (Often beats both for simple counters/balances!)**
```java
@Modifying
@Query("UPDATE Wallet w SET w.balance = w.balance - :amount WHERE w.id = :id AND w.balance >= :amount")
int deductAtomically(@Param("id") UUID id, @Param("amount") BigDecimal amount);
```
Zero lost updates, zero optimistic retry storms, and minimal row-lock duration! *(Just remember `@Modifying(clearAutomatically = true)` if you read the entity again in the same persistence context, because bulk JPQL updates bypass Hibernate's 1st-level cache).*

**Watch out.** If you put `@Retryable` and `@Transactional` on the *same* method, confirm their AOP advice ordering! `@Retryable` **must** wrap *outside* `@Transactional` (so each retry starts a brand-new DB transaction and fresh `PersistenceContext`). You can enforce order via `@EnableTransactionManagement(order = Ordered.LOWEST_PRECEDENCE)`.

**See also:** [SP4.1](#sp4-1) · [SP6.1](#sp6-1)

**Read more:** [Locking in Spring Data JPA](https://docs.spring.io/spring-data/jpa/reference/jpa/locking.html)

---

<a id="sp5"></a>
## SP5 · Testing (★★★ Must have)

<a id="sp5-1"></a>
#### SP5.1 · ★★★ · Why do `@SpringBootTest` suites become painfully slow in CI, and how does Spring TestContext caching work (and break)?

> **SHORT ANSWER**
>
> **Spring caches started `ApplicationContext` instances across test classes keyed by their exact configuration fingerprint (active profiles, property overrides, mock beans, initializers) so the container boots once instead of per class.** Using `@MockBean` / `@MockitoBean`, `@DirtiesContext`, varying `@ActiveProfiles`, or per-class `@TestPropertySource` mutates that cache key, forcing Spring to boot dozens of heavy contexts sequentially (and eventually evicting older ones once the 32-context cache limit is hit). Keep the testing pyramid bottom-heavy: fast plain JUnit + Mockito unit tests, targeted test slices (`@WebMvcTest`, `@DataJpaTest`), and one shared base `@SpringBootTest` configuration.

**DETAILED ANSWER**

Booting a full `@SpringBootTest` (scanning classpath, starting Hibernate, Flyway, Kafka clients, Security, Tomcat) easily takes 5–12 seconds. If 40 integration test classes share the exact same `MergedContextConfiguration` key, the entire suite pays that 8-second startup cost **once** and runs 300 tests in 12 seconds. If each class defines slightly different `@MockitoBean` fields, startup explodes to $40 \times 8\text{s} = 320+\text{ seconds}$!

**What invalidates (mutates) the TestContext Cache Key?**
- **`@MockitoBean` / `@MockitoSpyBean`** *(introduced in Spring Boot 3.4 / Spring Framework 6.2 to replace deprecated `@MockBean` / `@SpyBean`)*: Replaces a real bean definition inside the `ApplicationContext`. Every unique combination of mocked bean types across test classes generates a **brand-new `ApplicationContext`**!
- **`@TestPropertySource` / `@SpringBootTest(properties = ...)` / `@DynamicPropertySource`** with differing values per test class.
- **`@ActiveProfiles("...")`** variations across classes.
- **`@DirtiesContext`**: Explicitly destroys and rebuilds the cached context (rarely justified—prefer cleaning DB tables with SQL `TRUNCATE` or `@Transactional` rollback rather than nuking the entire Spring container!).

**How to keep Integration Tests fast**

1. **Pure Unit Tests (70%+ of tests):** Zero Spring annotations! Instantiate your `@Service` directly via constructor injection (`new OrderService(mockGateway, fakeRepo)`). Runs in **5 milliseconds**.
2. **Test Slices (20% of tests):** Boot only the slim layer under test (`@WebMvcTest`, `@DataJpaTest`, `@JsonTest`, `@RestClientTest`).
3. **Standardized Base Integration Test (10% of tests):** Define a single abstract `AbstractIntegrationTest` (or custom meta-annotation `@IntegrationTest`) holding the shared Testcontainers, shared `@ActiveProfiles("test")`, and any common external boundary `@MockitoBean`s (like third-party billing SDKs) so **every** full integration test reuses 1 single cached `ApplicationContext`!

**Watch out.** In an interview, mention **Spring Boot 3.4's deprecation of `@MockBean` in favor of `@MockitoBean`** (from `spring-test` itself), and immediately follow up with its context-caching cost—interviewers love candidates who care about CI build times.

**See also:** [SP1.1](#sp1-1) · [SP5.2](#sp5-2) · [SP5.3](#sp5-3)

**Read more:** [Context Caching (Spring Framework Testing Reference)](https://docs.spring.io/spring-framework/reference/testing/testcontext-framework/ctx-management/caching.html)

---

<a id="sp5-2"></a>
#### SP5.2 · ★★★ · When should you choose `@WebMvcTest` (`MockMvc`) vs `@DataJpaTest` vs full `@SpringBootTest(webEnvironment = RANDOM_PORT)`?

> **SHORT ANSWER**
>
> **Use `@WebMvcTest` with `MockMvc` (or `MockMvcTester`) to rapidly test HTTP routing, Jackson serialization, `@Valid` Bean Validation, `@RestControllerAdvice` error mapping, and Spring Security filters without starting Tomcat or JPA.** Use `@DataJpaTest` to test custom JPQL/native queries, entity mappings, and constraints against a real DB container. Reserve `@SpringBootTest(webEnvironment = RANDOM_PORT)` with `TestRestTemplate` / `WebTestClient` for true end-to-end flows spanning HTTP, security, transaction boundaries, and persistence together.

**DETAILED ANSWER**

Each slice intentionally scans **only** a strict subset of beans—understanding what is *included* and *excluded* prevents frustrating `NoSuchBeanDefinitionException` errors and keeps tests focused.

| Annotation | Beans Loaded | Server / DB Behavior | Primary Goal |
| :--- | :--- | :--- | :--- |
| **`@WebMvcTest(OrderController.class)`** | Target `@RestController`, `@RestControllerAdvice`, `Filter`, `SecurityFilterChain`, Jackson `ObjectMapper`, `Validator`. *(Excludes `@Service`, `@Repository`!)* | Mocked Servlet environment (`MockMvc`), no real TCP socket. | Verify status codes, JSON contract, `@Valid` 400 ProblemDetails, 401/403 auth rules. |
| **`@DataJpaTest`** | `@Entity`, Spring Data `@Repository`, `EntityManager`, `TestEntityManager`, Flyway/Liquibase. *(Excludes `@Service`, `@Controller`!)* | Each `@Test` method is **`@Transactional` and rolls back automatically** after finishing! | Verify custom `@Query`, `@EntityGraph`, DB unique constraints, projections. |
| **`@SpringBootTest(RANDOM_PORT)`** | **Full ApplicationContext** (`@SpringBootApplication` scan). | Starts real embedded Tomcat on an ephemeral port; **Server threads do NOT share test transaction** (commits are real!). | Verify full vertical slices, actual transaction commits/rollbacks, filter-to-DB wiring. |

**Crucial `@Transactional` difference in Tests!**
- When you annotate a `@DataJpaTest` (or `MockMvc` test running on the test thread) with `@Transactional`, the test method and the code under test run on the **same thread**, so Spring rolls back all DB writes at the end of the test.
- *Beware the `@Transactional` Test Illusion!* Because the test holds the `PersistenceContext` open until the test finishes, Hibernate **might never flush** SQL statements to the database unless you explicitly call `entityManager.flush(); entityManager.clear();`! Without `flush()` and `clear()`, `repo.findById(id)` simply hands back the exact Java object reference sitting in memory without testing whether your column constraints work or whether reading from the DB actually rehydrates relationships!
- In `@SpringBootTest(webEnvironment = RANDOM_PORT)`, `TestRestTemplate` makes a real HTTP call over localhost TCP handled by a Tomcat worker thread. Putting `@Transactional` on that test method **does NOT roll back server-side commits** (and even worse, uncommitted test setup data seeded by the test won't even be visible to the Tomcat thread!). Clean state explicitly via SQL `@Sql` / `JdbcClient` cleanup or DB truncation between tests.

```java
@WebMvcTest(controllers = TransferController.class)
@Import(SecurityConfig.class) // Explicitly import custom SecurityFilterChain in slice tests
class TransferControllerSliceTest {

    @Autowired MockMvc mockMvc;
    @MockitoBean TransferService transferService;

    @Test
    void rejectsNegativeTransferAmountWithProblemDetail() throws Exception {
        mockMvc.perform(post("/api/v1/transfers")
                .with(jwt().authorities(new SimpleGrantedAuthority("SCOPE_transfers:write")))
                .contentType(MediaType.APPLICATION_JSON)
                .content("""
                    {"toAccount": "ACC-99", "amount": -50.00}
                    """))
            .andExpect(status().isBadRequest())
            .andExpect(content().contentTypeCompatibleWith(MediaType.APPLICATION_PROBLEM_JSON));

        verifyNoInteractions(transferService);
    }
}
```

**Watch out.** Always remember `entityManager.flush()` and `entityManager.clear()` inside `@DataJpaTest` before asserting on fetched entities. Calling out how first-level cache hides broken lazy-loading or missing `@Column(nullable = false)` constraints in `@Transactional` tests shows deep hands-on rigor.

**See also:** [SP3.1](#sp3-1) · [SP4.3](#sp4-3) · [SP5.3](#sp5-3)

**Read more:** [Auto-configured Spring MVC & Data JPA Tests (Spring Boot Reference)](https://docs.spring.io/spring-boot/reference/testing/spring-boot-applications.html#testing.spring-boot-applications.autoconfigured-spring-mvc-tests)

---

<a id="sp5-3"></a>
#### SP5.3 · ★★★ · Why use Testcontainers with `@ServiceConnection` instead of H2 in-memory databases for persistence tests?

> **SHORT ANSWER**
>
> **H2 only approximates production databases like PostgreSQL or MySQL, silently masking dialect differences, JSONB operators, window functions, PostgreSQL-specific locking/isolation semantics, and Flyway migration syntax errors.** Testcontainers spins up a real disposable Docker container (e.g., `postgres:17-alpine`, `redis`, `kafka`), and Spring Boot 3.1+'s `@ServiceConnection` automatically wires the container's dynamic host, port, and credentials into Spring's `DataSource` without boilerplate `@DynamicPropertySource` methods.

**DETAILED ANSWER**

Using H2 with `MODE=PostgreSQL` used to be common before fast Docker tooling existed, but it creates two painful failure modes:
1. **False positives:** Tests pass green in CI on H2, then crash in staging/production because a Flyway migration uses a PostgreSQL partial index, `ON CONFLICT DO UPDATE`, `jsonb_path_exists`, or PostgreSQL's stricter `GROUP BY` / type-casting rules.
2. **False negatives:** Developers avoid using powerful native database features (CTEs, Postgres `SKIP LOCKED`, `tsvector` full-text search) solely because H2 rejects them in tests!

**Modern Spring Boot 3.1+ Setup with `@ServiceConnection`**

Combine `@Testcontainers` (or the Singleton Container pattern for maximum context-cache reuse across all test classes!) with `@AutoConfigureTestDatabase(replace = AutoConfigureTestDatabase.Replace.NONE)` on `@DataJpaTest` so Spring Boot doesn't try to replace your container with an embedded H2 database.

```java
@DataJpaTest
@Testcontainers
@AutoConfigureTestDatabase(replace = AutoConfigureTestDatabase.Replace.NONE)
class LedgerRepositoryIntegrationTest {

    // @ServiceConnection replaces 10 lines of @DynamicPropertySource boilerplate!
    @Container
    @ServiceConnection
    static final PostgreSQLContainer<?> postgres =
            new PostgreSQLContainer<>("postgres:17-alpine");

    @Autowired LedgerRepository ledgerRepository;
    @Autowired TestEntityManager em;

    @Test
    void persistsAndQueriesJsonbMetadataInRealPostgres() {
        LedgerEntry saved = ledgerRepository.save(new LedgerEntry("TX-100", Map.of("channel", "UPI")));
        em.flush();
        em.clear(); // Force real SQL SELECT roundtrip from PostgreSQL!

        List<LedgerEntry> matches = ledgerRepository.findByMetadataChannel("UPI");
        assertThat(matches).extracting(LedgerEntry::txRef).containsExactly(saved.txRef());
    }
}
```

**Pro Tip for Multi-Class Suites (Singleton Container Pattern):**
If you put `@Container static PostgreSQLContainer` separately on 15 different test classes with `@Testcontainers`, JUnit starts and stops 15 separate Postgres containers—and each new dynamic port breaks Spring's TestContext cache ([SP5.1](#sp5-1))! Instead, start the container **once** in a static initializer block inside a shared `AbstractPostgresTest` base class (or declare a `@TestConfiguration` bean returning the `@ServiceConnection PostgreSQLContainer` imported across tests). Testcontainers' Ryuk sidecar container automatically cleans up the single Postgres container when the JVM test process exits.

**Watch out.** Never forget `@AutoConfigureTestDatabase(replace = Replace.NONE)` when pairing `@DataJpaTest` with an older `@DynamicPropertySource` setup (note: `@ServiceConnection` handles datasource registration cleanly, while legacy setups without `Replace.NONE` silently fell back to H2 if H2 happened to be on the test classpath!).

**See also:** [SP5.1](#sp5-1) · [SP5.2](#sp5-2)

**Read more:** [Testcontainers Support & Service Connections (Spring Boot Reference)](https://docs.spring.io/spring-boot/reference/testing/testcontainers.html)

---

<a id="sp6"></a>
## SP6 · Resilience and Spring Cloud (★★ Should have)

<a id="sp6-1"></a>
#### SP6.1 · ★★ · How do Circuit Breakers, Retries, Bulkheads, and Timeouts interact in Resilience4j / Spring Cloud CircuitBreaker—and in what order must they wrap?

> **SHORT ANSWER**
>
> **Timeouts cap individual call latency; Retries mask transient blips (only safe for idempotent calls!); Circuit Breakers fail fast (`CLOSED` -> `OPEN` -> `HALF_OPEN`) when a downstream dependency is degraded so callers stop hammering a dying service; and Bulkheads isolate concurrency pools so one slow dependency cannot consume every worker thread.** In Resilience4j, the default outer-to-inner execution order wraps `Retry ( Bulkhead / CircuitBreaker ( TimeLimiter ( Supplier ) ) )` so each failed attempt counts toward opening the Circuit Breaker, and once `OPEN`, retries stop immediately instead of retrying against a dead service.

**DETAILED ANSWER**

Without resilience boundaries, a single slow downstream dependency causes a **cascading failure**: threads pile up waiting 30 seconds on dead sockets, connection pools dry up, memory spikes, and upstream services topple like dominoes.

**The Four Core Patterns**

1. **Timeout (First line of defense):** Never make a network call without an explicit connect + read timeout ([SP3.3](#sp3-3)).
2. **Circuit Breaker (`CLOSED` $\rightarrow$ `OPEN` $\rightarrow$ `HALF_OPEN`):**
   - **`CLOSED`:** Traffic flows normally while a sliding window (count-based, e.g., last 100 calls, or time-based, e.g., last 60s) tracks failure rate *and* slow-call rate.
   - **`OPEN`:** Once failure rate exceeds threshold (e.g., `50%` after `minimumNumberOfCalls: 10`), the breaker trips `OPEN`. Calls fail **instantly in microseconds** (`CallNotPermittedException` -> invokes fallback, such as returning cached catalog data or degraded default) without touching the network, giving the downstream service breathing room to recover.
   - **`HALF_OPEN`:** After `waitDurationInOpenState` (e.g., `15s`), allows a small probe batch (`permittedNumberOfCallsInHalfOpenState: 5`) through. If they succeed, resets to `CLOSED`; if they fail, trips back to `OPEN`.
3. **Retry (With Exponential Backoff + Jitter!):**
   - **Idempotency is mandatory:** Never blindly retry a non-idempotent `POST /charge` unless you attach a deterministic **`Idempotency-Key`** header that the downstream server deduplicates!
   - **Exponential Backoff + Random Jitter:** If 500 clients fail simultaneously and all retry after an exact fixed `1000ms`, they create synchronized **retry storms** (thundering herd). Randomized jitter spreads retries smoothly over time.
   - **Ignore client errors:** Configure `ignoreExceptions` for `4xx` errors (`BadRequest`, `NotFound`)—retrying a malformed payload 3 times just wastes resources and falsely trips your Circuit Breaker!
4. **Bulkhead (Semaphore vs ThreadPool):** Caps max concurrent calls to Service B (e.g., `maxConcurrentCalls: 25`) so even if Service B hangs, the remaining capacity of your pod continues serving endpoints that only talk to Service A. (With Java 21 Virtual Threads, a **Semaphore Bulkhead** is lightweight and ideal).

```java
@Service
public class RecommendationGateway {
    private final RecommendationClient client;

    public RecommendationGateway(RecommendationClient client) { this.client = client; }

    // Default Resilience4j Aspect Order (Outer -> Inner):
    // Retry -> CircuitBreaker -> RateLimiter -> TimeLimiter -> Bulkhead -> Method
    @CircuitBreaker(name = "recommendations", fallbackMethod = "defaultRecommendations")
    @Retry(name = "recommendations")
    @Bulkhead(name = "recommendations")
    public List<ProductDto> fetchForUser(String userId) {
        return client.getRecommendations(userId); // Idempotent GET with 1.5s read timeout
    }

    // Fallback signature matches arguments + trailing Throwable
    private List<ProductDto> defaultRecommendations(String userId, Throwable ex) {
        return List.of(); // Graceful degradation: page still renders without recommendations!
    }
}
```

**Watch out.** Pay close attention to **Fallback + Aspect Ordering**: If `@CircuitBreaker` defines a `fallbackMethod`, and `@CircuitBreaker` sits *inside* `@Retry` (the default!), then if the fallback succeeds and swallows the exception, the outer `@Retry` sees a *successful return value* and **will NOT retry**! If you want transient errors retried *before* falling back, put the `fallbackMethod` on the outermost `@Retry` annotation (or adjust `resilience4j.*.aspect-order`) so retries exhaust first, while `CallNotPermittedException` (when the breaker is `OPEN`) is excluded from retryable exceptions.

**See also:** [SP3.3](#sp3-3) · [SP6.2](#sp6-2)

**Read more:** [Resilience4j Spring Boot 3 Aspect Order & Configuration](https://resilience4j.readme.io/docs/getting-started-3)

---

<a id="sp6-2"></a>
#### SP6.2 · ★★ · What still belongs in Spring Cloud today (Gateway, Config, OpenFeign) vs what Kubernetes/Platform infrastructure handles natively?

> **SHORT ANSWER**
>
> **In modern Kubernetes deployments, client-side service discovery (Eureka) and client-side load balancing are typically replaced by Kubernetes `Service` DNS/kube-proxy or a Service Mesh (Istio/Linkerd), and Config Server is often replaced by K8s `ConfigMap`/`Secret` + Vault.** Spring Cloud remains highly valuable at the **application edge** (`Spring Cloud Gateway` for Spring-native routing, OAuth2 Token Relay, rate limiting), `Spring Cloud Stream` for broker-agnostic messaging, and distributed resilience/contract testing (`Spring Cloud Contract`), while Spring Framework 6's built-in `@HttpExchange` reduces the need for `Spring Cloud OpenFeign`.

**DETAILED ANSWER**

Spring Cloud originally ported Netflix OSS patterns (`Eureka`, `Ribbon`, `Hystrix`, `Zuul`) before Kubernetes became the industry standard. Knowing what has retired and how architectures divide responsibilities between **Spring** and **Kubernetes** shows mature architectural judgment.

| Capability | Classic Spring Cloud (Pre-K8s / VM era) | Modern Spring Boot 3 + Kubernetes Approach |
| :--- | :--- | :--- |
| **Service Discovery & Load Balancing** | Netflix Eureka + Ribbon / Spring Cloud LoadBalancer | **K8s DNS + `Service`** (`http://inventory-svc:8080`) or Service Mesh (Envoy/Istio) for mTLS & L7 routing. |
| **Externalized Config & Secrets** | Spring Cloud Config Server (Git-backed) | **K8s `ConfigMap` / `Secret` / External Secrets Operator (Vault/AWS SM)**; Config Server still used in non-K8s or dynamic `@RefreshScope` auditing setups. |
| **API Gateway / BFF** | Netflix Zuul (Retired) | **Spring Cloud Gateway** (WebFlux or new MVC Server edition!) for OAuth2 BFF Token Relay, Redis RateLimiter, custom Java filters—or K8s Gateway API / Envoy. |
| **Declarative HTTP Client** | Spring Cloud OpenFeign | **Spring 6 built-in `@HttpExchange`** ([SP3.3](#sp3-3)), or OpenFeign where existing interceptors rely on it. |
| **Circuit Breaking** | Netflix Hystrix (Retired) | **Spring Cloud CircuitBreaker + Resilience4j** (or Istio outlier detection + application-level fallbacks). |
| **Distributed Tracing** | Spring Cloud Sleuth (Retired in Boot 3) | **Micrometer Tracing + OpenTelemetry** (`micrometer-tracing-bridge-otel`) built straight into Spring Boot 3 Actuator! |

**Why keep application-level Resilience4j even if you run Istio/Service Mesh?**
A Service Mesh sidecar (Envoy) can enforce network timeouts, mTLS, and retries returning HTTP `503`—but Envoy **cannot execute a domain-aware Java fallback** (like returning a degraded `OrderSummary` without loyalty points, reading from an in-memory Caffeine cache, or queueing a command for later). Network routing belongs in the platform; business graceful degradation belongs in application code.

**Watch out.** If you mention Netflix `Hystrix`, `Ribbon`, `Zuul`, or `Spring Cloud Sleuth` as your current go-to tools for a greenfield Spring Boot 3 project, an interviewer will immediately flag outdated knowledge—all four were retired years ago in favor of Resilience4j, Spring Cloud LoadBalancer/K8s, Spring Cloud Gateway, and Micrometer Tracing.

**See also:** [SP2.3](#sp2-3) · [SP3.3](#sp3-3) · [SP6.1](#sp6-1)

**Read more:** [Spring Cloud Architecture & Projects](https://spring.io/projects/spring-cloud)

---

<a id="sp7"></a>
## SP7 · Scheduling and batch (★★ Should have)

<a id="sp7-1"></a>
#### SP7.1 · ★★ · What are the single-threaded and multi-instance pitfalls of `@Scheduled`, and how do you coordinate scheduled jobs across multiple pods?

> **SHORT ANSWER**
>
> **By default, Spring runs all `@Scheduled` methods on a single-threaded `ScheduledExecutorService` (so one slow job delays every other job in the JVM!) and runs independently on *every* replica pod—causing duplicate billing emails or double payouts if you run 3 Kubernetes replicas.** Fix thread starvation by configuring a multi-threaded `ThreadPoolTaskScheduler` (or enabling Virtual Threads), and prevent multi-pod duplicate execution with distributed locking (**ShedLock**), Quartz in clustered JDBC mode, or externalizing triggers to Kubernetes `CronJob`s.

**DETAILED ANSWER**

Adding `@EnableScheduling` and `@Scheduled` looks deceptively trivial, hiding three production traps:

**1. `fixedRate` vs `fixedDelay` vs `cron`**
- **`fixedDelay = 5000`:** Waits 5 seconds *after the previous execution finishes* before starting the next run. Safe against overlapping executions on a single node.
- **`fixedRate = 5000`:** Schedules executions every 5 seconds measured *from start time to start time*. (Note: Spring still will not overlap executions of the *same* `@Scheduled` method concurrently unless you also put `@Async` on it—instead, delayed runs queue up and fire back-to-back immediately once the slow run finishes!).
- **`cron = "0 0 2 * * *"`, `zone = "Asia/Kolkata"`:** Notice Spring's cron has **6 fields** (`second minute hour day-of-month month day-of-week`), unlike Unix crontab's 5 fields! Always specify explicit `zone` so container UTC defaults don't shift business midnight cutoffs.

**2. The Single-Thread Starvation Trap**
Without custom configuration (`spring.task.scheduling.pool.size=5` or Virtual Threads), Spring creates a **pool of size 1**. If Job A hangs for 10 minutes waiting on an unconfigured FTP socket timeout, Job B (scheduled every 10 seconds to flush metrics or outbox events) completely freezes for 10 minutes! Also, any unhandled `RuntimeException` escapes to `ErrorHandler` (logged and swallowed by default, so add Micrometer `@Timed` / alerting so silent failures don't go unnoticed for weeks).

**3. Multi-Pod Duplicate Execution & ShedLock**
If 4 pods deploy your microservice, a `0 0 9 * * *` daily report runs **4 times simultaneously at 09:00:00**!
- **ShedLock (`@SchedulerLock`):** Lightweight library (not a full scheduler, just a distributed mutex backed by Postgres/MySQL, Redis, or Mongo). One pod acquires the lock row (`locked_until`), executes the job, and holds the lock at least for `lockAtLeastFor` (preventing pods with slight NTP clock skew from re-running a fast 50ms job milliseconds after the first pod finishes!). `lockAtMostFor` acts as a safety lease if the winning pod crashes mid-job (`kill -9`).

```java
@Component
public class DailyReconciliationJob {

    @Scheduled(cron = "0 30 1 * * *", zone = "UTC")
    // lockAtLeastFor guards against slight clock skew across K8s nodes;
    // lockAtMostFor auto-releases lock if pod OOMs/crashes mid-execution
    @SchedulerLock(name = "dailyReconciliation", lockAtLeastFor = "PT2M", lockAtMostFor = "PT30M")
    public void reconcileSettlements() {
        LockAssert.assertLocked();
        // Guaranteed to run on at most ONE pod for this schedule tick
    }
}
```

**Watch out.** Always explain *why* ShedLock requires `lockAtLeastFor`: if a job finishes in 20ms at `01:30:00.020` and releases the lock immediately, Pod B whose system clock is 150ms behind (`01:30:00.000` on Pod B's clock) wakes up and sees the lock already free, executing the job a second time!

**See also:** [SP2.4](#sp2-4) · [SP7.2](#sp7-2)

**Read more:** [Task Execution and Scheduling (Spring Framework Reference)](https://docs.spring.io/spring-framework/reference/integration/scheduling.html)

---

<a id="sp7-2"></a>
#### SP7.2 · ★★ · Explain Spring Batch's chunk-oriented architecture (`ItemReader`, `ItemProcessor`, `ItemWriter`), restartability, and fault tolerance.

> **SHORT ANSWER**
>
> **Spring Batch separates a `Job` into sequential/conditional `Step`s, where bulk data steps use Chunk-oriented processing: read and process items one-by-one (`ItemReader` $\rightarrow$ `ItemProcessor`) in memory until `chunkSize` (e.g., 500) is reached, then batch-write all 500 items (`ItemWriter`) and commit a single transaction—persisting the exact cursor offset into `ExecutionContext` (`BATCH_*` metadata tables).** If item #450,210 crashes the JVM, restarting the same `JobInstance` resumes cleanly from item #450,001 instead of reprocessing the first 450,000 rows.

**DETAILED ANSWER**

Writing a naive `for` loop inside a single `@Transactional` method over 5 million rows fails catastrophically: Hibernate's 1st-level cache explodes with `OutOfMemoryError`, DB transaction undo logs bloat, and a single malformed row at 99% rolls back 2 hours of work with zero checkpointing.

**Core Domain Model**
- **`Job` & `JobParameters`:** `Job` is the blueprint (e.g., `EndOfMonthBillingJob`). `JobInstance` = `Job` + identifying `JobParameters` (e.g., `billingMonth=2026-12`). Each attempt to run a failed `JobInstance` creates a new **`JobExecution`** (`STARTED`, `FAILED`, `COMPLETED`). Once a `JobInstance` reaches `COMPLETED`, Spring Batch forbids running it again with the exact same identifying parameters (built-in idempotency!).
- **Tasklet vs Chunk Step:**
  - `Tasklet`: Single discrete action (clean up temp directory, archive S3 file, execute stored procedure).
  - `Chunk` (`<I, O>`): Streamed pipeline (`ItemReader<I>` $\rightarrow$ `ItemProcessor<I, O>` $\rightarrow$ `ItemWriter<O>`). Note that returning `null` from `ItemProcessor.process(item)` cleanly **filters out** that item without counting it as an error!

```java
@Configuration
public class SettlementBatchConfig {

    @Bean
    public Step processTransactionsStep(JobRepository jobRepository,
                                        PlatformTransactionManager txManager,
                                        ItemStreamReader<RawTx> reader,
                                        ItemProcessor<RawTx, EnrichedTx> processor,
                                        JdbcBatchItemWriter<EnrichedTx> writer) {
        return new StepBuilder("processTransactionsStep", jobRepository)
                .<RawTx, EnrichedTx>chunk(500, txManager) // 1 DB commit + checkpoint every 500 items
                .reader(reader)
                .processor(processor)
                .writer(writer)
                .faultTolerant()
                .skip(MalformedRecordException.class)
                .skipLimit(100) // Skip up to 100 bad rows (log via SkipListener) without failing job!
                .retry(TransientDataAccessException.class)
                .retryLimit(3)
                .build();
    }
}
```

**How Fault-Tolerant `skip` Works During `ItemWriter` Failure:**
If `JdbcBatchItemWriter` fails with a constraint error while flushing a batch of 500 items, JDBC batch execution cannot always pinpoint which single row in the 500 caused the failure. Spring Batch rolls back that 500-item chunk transaction, switches internally to **single-item scan mode** for just that failed chunk (committing valid items 1-by-1 so it can isolate, skip, and pass the exact offending item to `SkipListener`), and then resumes normal 500-item fast chunks!

**Scaling Spring Batch**
1. **Multi-threaded Step:** Runs chunks concurrently across threads inside one JVM—**Warning:** Most standard stateful readers (`JpaPagingItemReader`, `FlatFileItemReader`) are **NOT thread-safe** (`saveState = false` breaks restartability unless synchronized or partitioned!).
2. **Partitioning (Best for scale & full restartability!):** A Manager step divides data into disjoint ranges (e.g., Partition 1: `id 1..100k`, Partition 2: `id 100k..200k` or separate files), giving each Worker step (local thread or remote K8s worker pod) its own dedicated `ItemReader` and its own tracked `StepExecution` checkpoint!

**Watch out.** Highlighting that **multi-threaded steps sacrifice reader cursor restartability**, whereas **Partitioned steps preserve independent `ExecutionContext` restartability per partition**, immediately sets you apart on batch design questions.

**See also:** [SP4.1](#sp4-1) · [SP7.1](#sp7-1)

**Read more:** [Configuring a Step & Scaling (Spring Batch Reference)](https://docs.spring.io/spring-batch/reference/step/chunk-oriented-processing.html)

---

<a id="sp8"></a>
## SP8 · Caching and messaging (★ Good to have)

<a id="sp8-1"></a>
#### SP8.1 · ★ · How does Spring's Cache Abstraction (`@Cacheable`, `@CachePut`, `@CacheEvict`) work, and how do you defend against cache stampedes and stale writes?

> **SHORT ANSWER**
>
> **Spring's `@EnableCaching` wraps beans in an AOP proxy that intercepts `@Cacheable` methods, computes a cache key from arguments, checks the configured `CacheManager` (e.g., in-memory Caffeine or distributed Redis), and short-circuits execution on a hit.** Defend against **cache stampedes** (hundreds of threads simultaneously missing an expired hot key and hammering the DB) using `@Cacheable(sync = true)` or Caffeine `AsyncLoadingCache` / probabilistic early refresh, and prevent stale reads by placing `@CacheEvict` carefully around transaction boundaries (`TransactionAwareCacheDecorator`).

**DETAILED ANSWER**

Spring's Cache Abstraction decouples your business code from the underlying store (`CaffeineCacheManager` for ultra-fast sub-microsecond local L1 heap cache; `RedisCacheManager` for shared L2 distributed cache across pods).

**Core Annotations & Mechanics**
- **`@Cacheable(cacheNames = "fxRates", key = "#base + ':' + #target", sync = true)`:** Checks cache before running the method; populates cache on miss. With `sync = true`, concurrent threads requesting the *same* missing key on the same JVM block on a per-key lock so **only 1 thread queries the database/API**, sharing the result with waiting threads (prevents local cache stampede! Note: `sync = true` cannot be combined with `unless`).
- **`@CachePut`:** *Always* executes the method and updates the cache with the return value (useful when updating an entity and wanting to warm the cache immediately, though risky under concurrent updates!).
- **`@CacheEvict(cacheNames = "fxRates", key = "...")`:** Removes stale entries (`beforeInvocation = false` by default, meaning eviction runs *after* the method succeeds).

```java
@Service
public class ProductCatalogService {

    // sync = true prevents 200 concurrent threads on this pod from stampeding DB on cold/expired key
    @Cacheable(cacheNames = "products", key = "#sku", sync = true)
    @Transactional(readOnly = true)
    public ProductView getBySku(String sku) {
        return loadFromDatabase(sku); // Return immutable DTO record, NEVER a managed JPA @Entity!
    }

    @CacheEvict(cacheNames = "products", key = "#command.sku()")
    @Transactional
    public void updatePrice(UpdatePriceCommand command) {
        applyPriceUpdate(command);
    }
}
```

**Four Production Caching Pitfalls**

1. **Never cache JPA `@Entity` instances directly!** Lazy Hibernate proxies detached from a closed `Session` throw `LazyInitializationException` when another thread reads them from Caffeine, or fail serialization/blow up payload sizes in Redis! Always cache immutable `record` DTOs.
2. **Default `SimpleKeyGenerator` traps:** If a `@Cacheable` method has zero arguments, the key is `SimpleKey.EMPTY`. If two *different* zero-arg methods mistakenly share the same `cacheNames = "referenceData"`, the second method gets the first method's cached return type and crashes with `ClassCastException`! Always give distinct domains distinct `cacheNames` or explicit key prefixes.
3. **Transaction vs Cache Race Condition:** If `@CacheEvict` (or `@CachePut`) runs *inside* `@Transactional` *before* the DB transaction commits to PostgreSQL, another concurrent request in the next 2 milliseconds can miss Redis, read the **old uncommitted DB row**, and re-populate Redis with stale data forever! Enable `TransactionAwareCacheDecorator` on `RedisCacheManager` so `put`/`evict` operations defer until `afterCommit`!
4. **Cache Avalanche & Cache Penetration (Redis):** Add small random jitter to Redis TTLs so 50,000 pre-warmed keys don't expire at the exact same second (avalanche), and cache short-TTL negative placeholders (or check a Bloom filter) when attackers query random non-existent IDs (penetration).

**Watch out.** Because `@Cacheable` uses Spring AOP proxies, calling `this.getBySku(sku)` from inside another method of `ProductCatalogService` completely bypasses the cache ([SP1.3](#sp1-3))!

**See also:** [SP1.3](#sp1-3) · [SP4.1](#sp4-1) · [SP4.2](#sp4-2)

**Read more:** [Cache Abstraction (Spring Framework Reference)](https://docs.spring.io/spring-framework/reference/integration/cache.html)

---

<a id="sp8-2"></a>
#### SP8.2 · ★ · How do you prevent the "Dual Write" bug between a database and Kafka/RabbitMQ, and design idempotent `@KafkaListener` consumers with DLQs?

> **SHORT ANSWER**
>
> **Saving to PostgreSQL and calling `kafkaTemplate.send(...)` inside one `@Transactional` method is an unsafe dual write: either Kafka sends a message for a DB transaction that fails to commit, or the DB commits and the JVM crashes before Kafka acknowledges.** Solve the producer side with the **Transactional Outbox Pattern** (write the domain entity and an `outbox_events` row in the **same local ACID DB transaction**, then relay outbox rows via Debezium CDC or a poller). Because delivery is **at-least-once**, design every `@KafkaListener` to be **idempotent** (tracking processed `event_id` in a unique DB table) and route poison pills to a Dead Letter Topic (DLT) via `DefaultErrorHandler` + `DeadLetterPublishingRecoverer`.

**DETAILED ANSWER**

Examine why every naive ordering of DB + Broker inside a single service method has a fatal window:

```text
Case A: DB commits first ──► JVM OOM / Network drop ──► Kafka send never happens! (Downstream permanently out of sync)
Case B: Kafka send inside @Transactional ──► Consumer reads event immediately ──► DB commit fails on constraint / deadlock! (Phantom event published for data that doesn't exist!)
```

**1. Producer Side: The Transactional Outbox Pattern**
1. Inside one `@Transactional` PostgreSQL transaction, `OrderService` inserts into `orders` **and** inserts a JSON payload row into `outbox_events(id, aggregate_id, topic, payload, created_at)`. Either both commit atomically or neither commits!
2. An asynchronous relay—either **Change Data Capture (Debezium)** tailing PostgreSQL's WAL log with near-zero latency, or a lightweight polling publisher (`SELECT ... FOR UPDATE SKIP LOCKED`)—publishes `outbox_events` to Kafka using `aggregate_id` (e.g., `orderId`) as the Kafka message key (preserving strict per-order partition ordering!) and marks/deletes the row upon broker ack.
*(Note: If the relay crashes right after Kafka acks but before marking the DB row sent, it will re-publish the same `event_id` on recovery—guaranteeing **at-least-once** delivery!)*

**2. Consumer Side: Idempotent `@KafkaListener` + Retries + Dead Letter Topic (DLT)**
Because every distributed broker delivers messages **at-least-once** (rebalances, producer retries, outbox replays), consumers **must be idempotent**:

```java
@Component
public class OrderEventsConsumer {
    private final ProcessedEventRepository processedEvents;
    private final InventoryService inventoryService;

    public OrderEventsConsumer(ProcessedEventRepository processedEvents, InventoryService inventoryService) {
        this.processedEvents = processedEvents;
        this.inventoryService = inventoryService;
    }

    @RetryableTopic(
        attempts = "4",
        backoff = @Backoff(delay = 1000, multiplier = 2.0),
        exclude = {DeserializationException.class, ValidationException.class}, // Send poison pills straight to DLT!
        dltStrategy = DltStrategy.FAIL_ON_ERROR
    )
    @KafkaListener(topics = "orders.placed.v1", groupId = "inventory-service")
    @Transactional
    public void onOrderPlaced(OrderPlacedEvent event) {
        // Atomic idempotency guard: INSERT INTO processed_events(event_id) ON CONFLICT DO NOTHING
        if (!processedEvents.tryClaimEventId(event.eventId())) {
            return; // Duplicate delivery already processed; safely ack!
        }
        inventoryService.reserveStock(event.orderId(), event.items());
    }
}
```

**Poison Pills & Partition Blocking vs Non-Blocking Retries:**
- If a malformed JSON message ("poison pill") hits a consumer without `ErrorHandlingDeserializer` and a Dead Letter Recoverer, the consumer throws a deserialization exception in an infinite loop, freezing the entire partition!
- **Blocking Retries (`DefaultErrorHandler` + `DeadLetterPublishingRecoverer`):** Pauses consumption on that partition during backoff, preserving **strict ordering** per key (`orderId`), then routes exhausted messages to `orders.placed.v1-dlt` with error stacktrace headers.
- **Non-Blocking Retries (`@RetryableTopic`):** Immediately publishes failed messages to delayed retry topics (`-retry-1000`, `-retry-2000`, `-dlt`) so subsequent unrelated orders on the main partition aren't blocked—at the trade-off that events for the *same* `orderId` can temporarily overtake the retrying message!

**Watch out.** Explicitly stating that **`@RetryableTopic` trades strict per-key partition ordering for non-blocking partition throughput**—whereas blocking `DefaultErrorHandler` preserves per-key ordering—is a senior-level distinction that impresses distributed systems interviewers.

**See also:** [SP4.1](#sp4-1) · [SP6.1](#sp6-1)

**Read more:** [Non-Blocking Retries & Dead Letter Topics (Spring for Apache Kafka Reference)](https://docs.spring.io/spring-kafka/reference/retrytopic.html)

---

<a id="spq"></a>
## SPQ · Self-check quiz (★★ Should have)

Test your readiness before your interview. Try answering each scenario aloud in 30–45 seconds before expanding the answer!

<a id="spq-1"></a>
#### SPQ.1 · ★★★ · Scenario: `OrderService.checkout()` calls `this.saveAuditLog()` annotated with `@Transactional(propagation = Propagation.REQUIRES_NEW)`. `checkout()` later throws a `RuntimeException`. Is the audit log saved in the database?

> **SHORT ANSWER**
>
> **No—the audit log rolls back with everything else (or runs without a transaction if `checkout()` wasn't transactional)!** Calling `this.saveAuditLog()` is a self-invocation on the raw target reference, completely bypassing the Spring AOP proxy that implements `@Transactional`. `REQUIRES_NEW` is never even seen by `TransactionInterceptor`.

**DETAILED ANSWER**

Because `this` inside `OrderService` refers to the unwrapped POJO rather than the CGLIB proxy, `saveAuditLog()` simply inherits whatever transaction context `checkout()` already opened on that thread (`REQUIRED` by default). When `checkout()` throws an unchecked exception, the single outer transaction rolls back both the order and the audit log. Fix this by moving `saveAuditLog()` into a separate `AuditLogService` collaborator bean.

**See also:** [SP1.3](#sp1-3) · [SP4.1](#sp4-1)

---

<a id="spq-2"></a>
#### SPQ.2 · ★★★ · Scenario: Inside `@Service`, a `@Transactional` method updates two tables, then throws `new IOException("S3 upload failed")`. What is the state of the two database tables?

> **SHORT ANSWER**
>
> **Both database table updates are COMMITTED!** By default, Spring's `@Transactional` rolls back **only** on unchecked exceptions (`RuntimeException` and `Error`), **not** checked exceptions like `IOException`.

**DETAILED ANSWER**

Spring's `RuleBasedTransactionAttribute.rollbackOn(Throwable ex)` returns `ex instanceof RuntimeException || ex instanceof Error` unless explicitly overridden. When `IOException` escapes the proxy, `TransactionInterceptor` commits the JDBC transaction before rethrowing `IOException` to the caller, leaving dirty/inconsistent data in your database! Always specify `@Transactional(rollbackFor = Exception.class)` if checked exceptions can escape, and better yet, avoid performing external S3 uploads inside an open DB transaction ([SP4.1](#sp4-1)).

**See also:** [SP4.1](#sp4-1)

---

<a id="spq-3"></a>
#### SPQ.3 · ★★★ · Scenario: Your REST endpoint returns `Page<OrderDto>` backed by a repository query `@Query("SELECT o FROM Order o JOIN FETCH o.items") Page<Order> findAllWithItems(Pageable p)`. Everything works in dev with 50 rows, then crashes pods with `OutOfMemoryError` in production. Why?

> **SHORT ANSWER**
>
> **Combining JPQL collection `JOIN FETCH` (`@OneToMany`) with `Pageable` forces Hibernate to omit `LIMIT`/`OFFSET` from the SQL query, pull the *entire* `orders` + `order_items` join across millions of rows into JVM RAM, and paginate in memory (`HHH90003004`).**

**DETAILED ANSWER**

SQL `LIMIT 20` restricts raw result-set rows, not distinct parent `Order` entities (an order with 25 items would have 5 items silently truncated!). To avoid returning corrupt partial collections, Hibernate logs warning `HHH90003004` and loads every row matching the `WHERE` clause into heap memory. Prevent this crash in production by setting `spring.jpa.properties.hibernate.query.fail_on_pagination_over_collection_fetch=true` (so tests fail immediately!) and refactoring to the **Two-Query ID Pagination Pattern** or `@BatchSize`.

**See also:** [SP4.2](#sp4-2)

---

<a id="spq-4"></a>
#### SPQ.4 · ★★ · Scenario: You wrote a custom `JwtAuthenticationFilter extends OncePerRequestFilter` that throws `InvalidTokenException` on tampered tokens, and added `@ExceptionHandler(InvalidTokenException.class)` to your `@RestControllerAdvice`. Why does the client get a raw Tomcat 500 error instead of your custom JSON `ProblemDetail`?

> **SHORT ANSWER**
>
> **`@RestControllerAdvice` only catches exceptions thrown *inside* `DispatcherServlet` (interceptors and controllers).** Servlet Filters (including Spring Security's filter chain) execute *before* `DispatcherServlet` is ever entered, so exceptions thrown in a Filter bubble straight back out to the Servlet container.

**DETAILED ANSWER**

To return consistent RFC 9457 `ProblemDetail` JSON for filter/security failures, either use Spring Security's built-in `.oauth2ResourceServer()` with a custom `AuthenticationEntryPoint` / `AccessDeniedHandler`, or inject `@Qualifier("handlerExceptionResolver") HandlerExceptionResolver` into your filter/entry-point and call `resolver.resolveException(request, response, null, ex)` to delegate rendering directly to your `@RestControllerAdvice`!

**See also:** [SP3.1](#sp3-1) · [SP3.2](#sp3-2)

---

<a id="spq-5"></a>
#### SPQ.5 · ★★ · Scenario: Your microservice's Kubernetes Liveness Probe points to `/actuator/health`, which includes `DataSourceHealthIndicator`. Your PostgreSQL primary has a 15-second failover during maintenance. What happens to your 30 microservice pods?

> **SHORT ANSWER**
>
> **Kubernetes detects Liveness failure across all 30 pods and kills/restarts the entire fleet simultaneously (`CrashLoopBackOff` / thundering herd), turning a brief 15-second DB failover into a multi-minute total service outage!**

**DETAILED ANSWER**

Restarting your JVM cannot heal an external PostgreSQL server! Point Kubernetes `livenessProbe` strictly to `/actuator/health/liveness` (which checks only internal JVM liveness state) and `readinessProbe` to `/actuator/health/readiness`. If DB connectivity belongs in readiness, pods temporarily stop receiving traffic during the 15-second failover and immediately resume serving at full JIT-warmed speed the second PostgreSQL comes back online—with zero container restarts.

**See also:** [SP2.3](#sp2-3)

---

<a id="spq-6"></a>
#### SPQ.6 · ★★★ · Scenario: Your 35 `@SpringBootTest` classes take 11 minutes to run in CI, even though each individual test executes in 80ms. Looking at the logs, you see the Spring Boot ASCII banner printed 28 times. What is the most likely culprit?

> **SHORT ANSWER**
>
> **Varying `@MockBean` / `@MockitoBean` declarations, per-class `@TestPropertySource` overrides, `@ActiveProfiles` differences, or `@DirtiesContext` across test classes are mutating the `TestContext` cache key, forcing Spring to boot 28 separate full `ApplicationContext` instances!**

**DETAILED ANSWER**

Inspect the cache hit/miss metrics (or use `spring-test`'s `ContextCache` debug logging). Consolidate unit-level mocking into fast plain JUnit + Mockito tests, move controller/repository tests to `@WebMvcTest` / `@DataJpaTest` slices, and standardize remaining full integration tests onto a single `AbstractIntegrationTest` base class (with a Singleton Testcontainer) so the entire test suite boots the full Spring context **once**.

**See also:** [SP5.1](#sp5-1) · [SP5.3](#sp5-3)

---

<a id="spq-7"></a>
#### SPQ.7 · ★★ · Scenario: You annotate an `@Entity` class with Lombok `@Data` and `@Builder`, create two unsaved `OrderItem` instances (`id == null`), add both to `order.getItems()` (a `HashSet<OrderItem>`), and call `orderRepository.save(order)`. Only 1 `OrderItem` is in the `Set`! Why?

> **SHORT ANSWER**
>
> **Lombok `@Data` generates `equals()` and `hashCode()` across all fields: if two unsaved transient items have identical product/quantity and `id == null`, `equals()` considers them duplicates and `HashSet.add()` silently drops the second item!** Worse still, once saved, `id` mutates from `null` to a sequence number, corrupting the `HashSet` hash bucket!

**DETAILED ANSWER**

Furthermore, if the `@Entity` has bidirectional relationships (`Order` $\leftrightarrow$ `OrderItem`), `@Data`'s `toString()` and `hashCode()` infinitely recurse until crashing with `StackOverflowError`. Never put `@Data` on JPA entities: write explicit getters/controlled domain methods, treat transient entities with `id == null` as unequal unless `this == o`, and return a stable class-based `hashCode()` (or compare on a non-null immutable `@NaturalId`).

**See also:** [SP4.3](#sp4-3)

---

<a id="spq-8"></a>
#### SPQ.8 · ★★ · Scenario: You scale a service containing `@Scheduled(cron = "0 0 8 * * *", zone = "UTC")` from 1 replica to 5 replicas in Kubernetes. Customers suddenly complain they received 5 identical morning invoice emails. How do you fix this cleanly?

> **SHORT ANSWER**
>
> **Every pod runs its own independent JVM `ScheduledExecutorService`, so all 5 pods trigger at 08:00:00 UTC.** Add distributed locking via **ShedLock (`@SchedulerLock`)** with `lockAtLeastFor` (to guard against node clock skew) and `lockAtMostFor` (to release locks if a pod crashes)—or move the scheduled trigger out of the web app into a Kubernetes `CronJob` (`concurrencyPolicy: Forbid`) or Spring Batch job.

**DETAILED ANSWER**

Even after adding ShedLock or a K8s `CronJob`, add a second layer of defense in your database (**business idempotency**, e.g., unique constraint on `(customer_id, invoice_date)` in `sent_invoices`) so that even if a pod crashes mid-run after sending half the emails and another run retries, no customer can ever be billed or emailed twice.

**See also:** [SP7.1](#sp7-1) · [SP8.2](#sp8-2)

---