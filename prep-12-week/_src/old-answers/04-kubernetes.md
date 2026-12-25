# 8.4 Kubernetes and cloud

## 1. What happens between `kubectl apply` and a running pod?

> `kubectl` sends the manifest to the **API server**, which authenticates, authorises, runs admission, and stores it in **etcd**. The **Deployment controller** creates a ReplicaSet, which creates Pod objects. The **scheduler** picks a node for each unscheduled pod. The **kubelet** on that node pulls the image, sets up networking and volumes through the container runtime and CNI, starts the containers, and runs the probes. When the pod is Ready, it is added to the Service's **EndpointSlices** and starts receiving traffic.

**Step by step**
1. **API server:** authentication, authorisation (RBAC), mutating then validating admission, schema validation, then the object is persisted in etcd.
2. **Controllers (kube-controller-manager):** the Deployment controller creates or updates a ReplicaSet. The ReplicaSet controller creates Pods with no node assigned.
3. **Scheduler:** filters nodes (resource requests, taints and tolerations, node selectors, affinity) and scores the rest. It binds the pod by setting `spec.nodeName`.
4. **Kubelet** (watching for pods on its node): asks the container runtime (containerd, through the CRI) to create the pod sandbox. The **CNI plugin** gives it an IP address. Volumes, Secrets and ConfigMaps are mounted. Init containers run in order. Then the app containers start.
5. **Probes:** startup, then readiness and liveness. The kubelet reports pod status to the API server.
6. **Service routing:** once the pod is Ready, the EndpointSlice controller adds its IP. `kube-proxy` (or an eBPF data plane such as Cilium) updates the routing rules, so traffic to the Service reaches the new pod.

**Why this matters when debugging:** each stage leaves a trace in `kubectl describe pod` events. `Pending` points to scheduling, `ImagePullBackOff` to the kubelet pulling, `CrashLoopBackOff` to the container itself, and a Running pod that gets no traffic points to readiness or Service selectors.

## 2. How do liveness, readiness and startup probes differ, and how can a liveness probe cause an outage?

> **Liveness:** "is the process stuck?" On failure, the kubelet **restarts** the container.
> **Readiness:** "can it serve traffic now?" On failure, the pod is **removed from Service endpoints** (not restarted).
> **Startup:** "has it finished starting?" It **holds off the other two** until it passes, which protects slow JVM starts.
> **A liveness probe causes outages** when it checks dependencies (a DB blip restarts every pod at once) or is too strict (a GC pause or CPU throttling kills healthy pods, which raises the load on the rest).

**Good practice**
- **Liveness** checks only the process's own health, such as Spring's `/actuator/health/liveness`, not the database or other services.
- **Readiness** can include dependencies the pod truly needs, but be careful: if all pods fail readiness together, the Service has no endpoints.
- **Startup** probe with `failureThreshold * periodSeconds` above the worst-case start time. Without it, a slow JVM start is killed by liveness and ends in `CrashLoopBackOff`.
- Use generous timeouts and thresholds so a short pause does not look like a failure.
- Spring Boot exposes liveness and readiness health groups (`management.endpoint.health.probes.enabled=true`, enabled automatically on Kubernetes).

**Outage scenario:** the database slows down, so a liveness probe that calls it times out. Kubernetes restarts all pods. They start together, hit the recovering database with a burst of connections, and fail again.

EXAMPLE:

```yaml
startupProbe:
  httpGet: { path: /actuator/health/liveness, port: 8080 }
  periodSeconds: 5
  failureThreshold: 36          # up to 3 minutes to start
livenessProbe:
  httpGet: { path: /actuator/health/liveness, port: 8080 }
  periodSeconds: 10
  timeoutSeconds: 3
  failureThreshold: 3
readinessProbe:
  httpGet: { path: /actuator/health/readiness, port: 8080 }
  periodSeconds: 5
  failureThreshold: 3
```

## 3. What do requests and limits do, and what do throttling and OOMKilled look like for a JVM?

> **Requests** are what the scheduler reserves for the pod. They set its QoS class and its share of CPU under contention. **Limits** are hard caps: exceeding the **CPU limit** gets the container **throttled** (paused until the next 100 ms period), and exceeding the **memory limit** gets it **killed** (`OOMKilled`, exit code 137).
> **JVM symptoms:** throttling shows as latency spikes and slow warm-up with low average CPU. OOMKilled shows as a restart with no Java stack trace, because total memory (heap + non-heap) went over the limit.

**Details**
- **QoS classes:** requests equal to limits for all containers gives *Guaranteed*. Requests lower than limits gives *Burstable*. Nothing set gives *BestEffort*, the first to be evicted.
- **CPU is compressible.** The container is slowed, not killed. All threads share one quota, so GC and JIT threads can use it up early in a period and freeze the request threads.
- **Memory is not compressible.** Over the limit means the kernel kills the process.

**Spotting each**
| Event | How you see it | Usual fix |
|---|---|---|
| CPU throttling | `container_cpu_cfs_throttled_periods_total` rising, high p99 latency, slow startup | Raise or remove the CPU limit (keep the request), check GC threads |
| OOMKilled | `kubectl describe pod`: `Last State: Terminated, Reason: OOMKilled, Exit Code: 137` | Lower `MaxRAMPercentage` or raise the limit, look for a native memory leak |
| Java heap OOM | `java.lang.OutOfMemoryError: Java heap space` in the logs | Heap too small or a leak. This is the JVM's own error, not a kernel kill |

**Typical setting for a Java service:** memory request equal to limit, `-XX:MaxRAMPercentage=75`, a CPU request, and either a generous CPU limit or none.

EXAMPLE:

```yaml
resources:
  requests: { cpu: "500m", memory: "1Gi" }
  limits:   { memory: "1Gi" }           # no CPU limit: avoids throttling, request still guarantees a share
env:
  - name: JAVA_TOOL_OPTIONS
    value: "-XX:MaxRAMPercentage=75 -XX:+ExitOnOutOfMemoryError"
```

## 4. How do you deploy with no downtime?

> Use a **rolling update** with `maxUnavailable: 0` and a **readiness probe**, so new pods take traffic only when ready. Add **graceful shutdown** (the app drains in-flight requests on SIGTERM, with a short `preStop` sleep so endpoints update first), a **PodDisruptionBudget**, several replicas spread across nodes, and **backward-compatible** database and API changes.

**Checklist**
- **Strategy:** `RollingUpdate` with `maxSurge: 1` and `maxUnavailable: 0`, so capacity never drops.
- **Readiness probe:** traffic reaches a new pod only after it can serve.
- **Graceful shutdown:** when a pod is deleted, it is removed from endpoints and gets SIGTERM at about the same time. Some requests still arrive for a moment. So: a `preStop` sleep of 5 to 10 seconds, Spring's `server.shutdown=graceful`, and `terminationGracePeriodSeconds` longer than both combined.
- **PodDisruptionBudget:** limits how many pods a node drain can remove at once.
- **Spread:** at least 2 or 3 replicas, with topology spread constraints across nodes and zones.
- **Compatibility:** old and new versions run together for a while. Use expand-and-contract schema changes and tolerant message formats.
- **Rollback:** `kubectl rollout undo` or `helm rollback`. For more caution, use canary or blue-green releases (Argo Rollouts or Gateway API traffic weights).

EXAMPLE:

```yaml
strategy:
  type: RollingUpdate
  rollingUpdate: { maxSurge: 1, maxUnavailable: 0 }
template:
  spec:
    terminationGracePeriodSeconds: 60
    containers:
      - name: app
        lifecycle:
          preStop: { exec: { command: ["sleep", "8"] } }
---
apiVersion: policy/v1
kind: PodDisruptionBudget
spec: { minAvailable: 2, selector: { matchLabels: { app: order-service } } }
```

```properties
server.shutdown=graceful
spring.lifecycle.timeout-per-shutdown-phase=30s
```

## 5. How do Services, DNS and the Gateway API route a request to a pod?

> A **Service** gives a stable virtual IP and DNS name (`orders.shop.svc.cluster.local`, resolved by CoreDNS). Its selector finds the ready pods listed in **EndpointSlices**, and `kube-proxy` (or an eBPF data plane) sends each connection to one of them. For outside traffic, a **Gateway** (listeners, TLS, a load balancer) and **HTTPRoutes** (host, path and header rules pointing to Services) send requests into the cluster.

**Inside the cluster**
1. A client resolves `orders` (or the full name) through CoreDNS to the Service's ClusterIP.
2. The packet to the ClusterIP is rewritten (DNAT) by `kube-proxy` rules or eBPF to one ready pod IP.
3. Load balancing is per **connection**. Long-lived HTTP/2 or gRPC connections stick to one pod, so use client-side balancing, a headless Service or a mesh for those.
4. A headless Service (`clusterIP: None`) returns the pod IPs directly. StatefulSets use it for stable names.

**From outside, with the Gateway API**
- `GatewayClass` names the implementation (Envoy Gateway, Istio, Cilium, NGINX Gateway Fabric and others).
- `Gateway` defines ports, hostnames and TLS, and gets an external load balancer. The platform team usually owns it.
- `HTTPRoute` matches host, path and headers and points to backend Services, with weights for canaries. The application team owns it.
- The request path: client, DNS, cloud load balancer, gateway proxy (TLS ends here), route match, Service or pod endpoints, pod.
- Your plan notes that the community ingress-nginx controller was retired in 2026, so new work should use the Gateway API.

EXAMPLE:

```yaml
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata: { name: orders }
spec:
  parentRefs: [{ name: shop-gateway }]
  hostnames: ["api.shop.example"]
  rules:
    - matches: [{ path: { type: PathPrefix, value: /orders } }]
      backendRefs:
        - { name: order-service, port: 8080, weight: 90 }
        - { name: order-service-canary, port: 8080, weight: 10 }
```

## 6. How should secrets be managed, and how does a workload get an identity?

> **Secrets:** Kubernetes Secrets are only base64-encoded, so enable **encryption at rest**, restrict access with RBAC, and keep them **out of Git**. Pull them from a real secret store (Key Vault, Secrets Manager, Vault) with the **External Secrets Operator** or the **Secrets Store CSI driver**, and prefer short-lived credentials.
> **Identity:** give each workload its own **ServiceAccount** and use **workload identity**, where the pod's short-lived signed token is exchanged for cloud credentials. No static cloud keys in the pod.

**Secrets**
- Base64 is encoding, not encryption. Anyone who can read the Secret, or etcd, can read the value.
- Turn on **etcd encryption** (ideally with a KMS provider). Limit `get` and `list` on Secrets in RBAC.
- Do not commit them. For GitOps, use Sealed Secrets or SOPS (encrypted in Git), or sync from a vault at runtime.
- Mounting as files is usually preferred over environment variables, which show up in crash dumps and child processes, and files can be rotated without restart.
- Rotate regularly, and prefer dynamic secrets (for example short-lived database credentials).

**Workload identity**
- Each pod runs as a ServiceAccount. Kubernetes issues a **projected, audience-bound, short-lived token**.
- A federation trust maps that token to a cloud role: **Azure Workload Identity** (to a managed identity), **EKS Pod Identity or IRSA** (AWS), **GKE Workload Identity Federation**.
- The SDK exchanges the token for temporary credentials. Grant **least privilege** (this service can read this one secret and this one bucket).
- Between services, use mTLS with SPIFFE identities or a service mesh when you need strong service-to-service identity.

EXAMPLE: The shape of the answer. "The order service runs as its own ServiceAccount, federated to a managed identity that can read exactly one Key Vault secret. The External Secrets Operator syncs that value into a Secret that the pod mounts as a file. Nothing sensitive is in Git or in the image."

## 7. Which metrics should drive autoscaling for a JVM service?

> Don't scale on **memory** (the heap rarely shrinks, which causes flapping). CPU is a workable default but misleading around **JVM warm-up**. Better signals are **request rate or concurrency per pod**, **latency**, or **queue lag** for consumers (Kafka consumer lag, for example with KEDA), chosen to match what the service is actually limited by.

**Guidance**
- **CPU utilisation (the HPA default)** works for CPU-bound services. Startup and JIT spikes can trigger extra scale-up, so use a readiness or startup probe and HPA `behavior` stabilisation windows.
- **Requests per second per pod or in-flight requests** (custom metric through Prometheus Adapter or KEDA) tracks load directly for I/O-bound services.
- **Latency (p95)** reflects user experience but is harder to control, because adding pods may not help if the database is the bottleneck.
- **Consumer lag** is the right signal for Kafka consumers. The maximum useful replica count is the number of partitions.
- **Memory** is a poor trigger for a JVM because the heap grows to its limit and stays there.

**Also remember**
- Set `minReplicas` for availability and scale down slowly.
- More pods mean more database connections (replicas x pool size must stay below `max_connections`).
- Use the Vertical Pod Autoscaler in recommendation mode to right-size requests.

EXAMPLE:

```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
spec:
  minReplicas: 3
  maxReplicas: 12
  metrics:
    - type: Pods
      pods:
        metric: { name: http_requests_in_flight }
        target: { type: AverageValue, averageValue: "40" }
  behavior:
    scaleDown: { stabilizationWindowSeconds: 300 }
```

## 8. How do you debug Pending, CrashLoopBackOff, ImagePullBackOff, and a Service that does not answer?

> Start with **`kubectl describe pod`** (look at Events), **`kubectl logs --previous`** and **`kubectl get events`**.
> **Pending:** scheduling failure (resources, taints, affinity, unbound volume, quota).
> **ImagePullBackOff:** bad image name or tag, or registry credentials.
> **CrashLoopBackOff:** the container starts and exits. Read the previous logs, the exit code and the probes.
> **Service silent:** check the Service's **endpoints**, selector and ports, then test pod by pod.

| Symptom | What to check | Typical causes |
|---|---|---|
| **Pending** | `describe pod`, event `FailedScheduling` | Not enough CPU or memory on any node (requests too high), taints without tolerations, node selector or affinity, PVC not bound, namespace quota |
| **ImagePullBackOff / ErrImagePull** | Events show the pull error | Wrong image name or tag, private registry without `imagePullSecrets`, registry unreachable or rate-limited |
| **CrashLoopBackOff** | `kubectl logs <pod> --previous`, exit code in `describe` | App error on startup (config, missing secret, DB unreachable), exit 137 (OOMKilled), exit 143 (SIGTERM), a liveness probe killing a slow start, wrong command |
| **CreateContainerConfigError** | Events | Referenced Secret or ConfigMap missing |
| **Service does not answer** | `kubectl get endpointslices`, `describe svc` | Empty endpoints (selector does not match pod labels, pods not Ready), `port` vs `targetPort` mismatch, app listening on 127.0.0.1 only, NetworkPolicy blocking, Gateway or HTTPRoute not accepted |

**A method for "the Service does not answer"**
1. `kubectl get svc,endpointslices -l ...`: are there endpoints? If empty, compare the Service selector with `kubectl get pods --show-labels` and check readiness.
2. `kubectl port-forward pod/<name> 8080` and call the pod directly. If it works, the app is fine and the problem is the Service or network.
3. From a debug pod (`kubectl run -it --rm curl --image=curlimages/curl -- sh`) call the pod IP, then the ClusterIP, then the DNS name. The step that fails tells you the layer (app, Service, DNS).
4. For outside access, check the Gateway and HTTPRoute status conditions (`Accepted`, `ResolvedRefs`) and the load balancer health.

EXAMPLE:

```
kubectl describe pod order-service-7d9f-abcde      # Events at the bottom
kubectl logs order-service-7d9f-abcde --previous   # logs of the crashed container
kubectl get events --sort-by=.lastTimestamp
kubectl get endpointslices -l kubernetes.io/service-name=order-service
```

## 9. When do you use a StatefulSet, and why is running databases on Kubernetes debated?

> Use a **StatefulSet** when each replica needs a **stable identity** (`db-0`, `db-1`, with stable DNS through a headless Service), **its own persistent volume**, and **ordered** startup and updates: Kafka brokers, etcd, Elasticsearch, databases.
> **The debate:** Kubernetes gives you the primitives, not the database operations (backup and point-in-time recovery, failover, upgrades, tuning). Storage performance and zone-bound volumes add risk. A **mature operator** or a **managed database service** is usually the better default.

**StatefulSet features**
- Stable pod names and network identities.
- `volumeClaimTemplates` give each pod its own PersistentVolumeClaim, which follows the pod when it restarts.
- Pods are created, scaled and updated one at a time in order.

**Why people are cautious with databases**
- Data safety depends on backups you have actually restored, correct failover without split brain, and careful upgrades.
- Network-attached storage latency, noisy neighbours, and volumes tied to a single availability zone.
- A node drain or an eviction becomes a database event.

**When it is fine:** use an operator that encodes the operational knowledge (CloudNativePG for PostgreSQL, Strimzi for Kafka), test restores regularly, and have the platform skills to run it. For development and test environments it is an easy choice.

**When to avoid it:** you have no one to own database operations, or you can buy it as a managed service (Azure Database for PostgreSQL, RDS or Aurora, Cloud SQL).

SAY: "Stateless services on Kubernetes, yes. For the database I would use the managed service, unless there is a reason to self-host, and then I would run it through a proven operator with restore drills."

## 10. How do you run a scheduled job exactly once in a multi-pod deployment?

> Strictly **exactly once is not achievable**, so aim for **at most one runner at a time plus an idempotent job**. Either use a Kubernetes **CronJob** (`concurrencyPolicy: Forbid`), which runs the job outside your app pods, or keep the schedule in the app with a **distributed lock or leader election** (ShedLock, Quartz in clustered mode with a JDBC store) so only one pod fires it.

**Options**
| Option | How | Notes |
|---|---|---|
| Kubernetes **CronJob** | A separate Job per schedule tick, with `concurrencyPolicy: Forbid` and `startingDeadlineSeconds` | Clean separation, the job gets its own resources. The documentation says a run may occasionally be skipped or started twice, so keep jobs idempotent |
| **Quartz clustered** | Shared JDBC job store. Nodes compete through row locks, and one node fires each trigger | Rich features (misfire handling, persistence), needs the Quartz tables |
| **ShedLock** or similar | Each pod runs the `@Scheduled` method but takes a lock row in the database or Redis first (`lockAtMostFor`, `lockAtLeastFor`) | Lightweight. The lock is a lease, so a pause can allow two runs |
| **Leader election** (Lease API) | One pod is leader and runs the schedule | Needs failover logic |

**Make the work safe even if it runs twice**
- Give each run an id such as `jobName + scheduledTime` and record it with a unique constraint.
- Use conditional updates and idempotent writes.
- Add a fencing check if the job writes to shared state (see the Redis lock question).

EXAMPLE:

```java
@Scheduled(cron = "0 0 2 * * *")
@SchedulerLock(name = "nightlyReconcile", lockAtMostFor = "30m", lockAtLeastFor = "1m")
public void nightlyReconcile() {
    String runId = "reconcile-" + LocalDate.now();
    if (!runs.tryStart(runId)) return;        // unique constraint: someone already ran today
    reconcile();
}
```

## 11. Map your current system to Azure or AWS managed services.

> Map by **need**, not by product name: compute, database, cache, messaging, secrets and keys, identity, networking, observability, CI/CD. For a Spring Boot service on Kubernetes with PostgreSQL, Redis and Kafka, the usual mapping is **AKS or EKS**, **Azure Database for PostgreSQL or RDS/Aurora**, **Azure Managed Redis or ElastiCache**, **Event Hubs (Kafka API) or MSK**, **Key Vault or Secrets Manager with KMS**, **Entra ID or IAM** with workload identity, and **Azure Monitor or CloudWatch** plus managed Prometheus and Grafana.

| Need | What you run today (fill in) | Azure | AWS |
|---|---|---|---|
| Kubernetes | Helm-deployed service with replicas, probes, limits | AKS | EKS |
| Container registry | | ACR | ECR |
| PostgreSQL | PostgreSQL | Azure Database for PostgreSQL (flexible server) | RDS or Aurora PostgreSQL |
| Oracle | Oracle | Oracle Database@Azure or a VM | RDS for Oracle |
| Cache | Redis | Azure Managed Redis | ElastiCache |
| Messaging | Kafka (a little) | Event Hubs (Kafka protocol), Service Bus | MSK, SQS and SNS |
| Secrets and signing keys | Signing and PKI work | Key Vault, Managed HSM | Secrets Manager, KMS, CloudHSM |
| Identity | | Entra ID, workload identity | IAM, EKS Pod Identity |
| Network and ingress | | VNet, private endpoints, Application Gateway for Containers | VPC, PrivateLink, ALB |
| Logs, metrics, traces | Micrometer, Prometheus, Splunk | Azure Monitor, managed Prometheus and Grafana | CloudWatch, managed Prometheus and Grafana |
| CI/CD | Jenkins, TeamCity | Azure DevOps, GitHub Actions | CodePipeline, GitHub Actions |

SAY: "Today my service runs on [what you run]. On Azure I would use AKS with workload identity, managed PostgreSQL behind a private endpoint, Key Vault for secrets and signing keys, and Event Hubs if we need Kafka. I used AWS at Incedo, and the mapping is the same shape: EKS, RDS, Secrets Manager and MSK."

WATCH: Fill in the "today" column with facts that are true for you, and be ready to say which of these you operated and which you only know from reading.

## 12. How do you isolate tenants at the cluster and at the data layer?

> **Cluster:** one **namespace per tenant** with ResourceQuota, default-deny NetworkPolicies, RBAC and Pod Security Standards. For stronger isolation use separate node pools, sandboxed runtimes, or a **cluster per tenant**.
> **Data:** database per tenant (strongest isolation), schema per tenant, or a **shared schema with `tenant_id`** enforced by **Row-Level Security**. Most SaaS products mix them: large tenants get their own database and small ones share.

**Cluster level**
- **Soft multi-tenancy** (namespaces): quotas to stop noisy neighbours, NetworkPolicy to block cross-tenant traffic, restricted pod security, no shared secrets, and per-tenant ServiceAccounts.
- **Harder isolation:** dedicated node pools with taints, gVisor or Kata sandboxes, or a separate cluster. Cost and operational effort grow with each step.
- Most SaaS apps do not run a workload per tenant. They run one application that serves many tenants, so the isolation is mainly in the application and the data layer.

**Data level**
| Model | Isolation | Cost and effort | Notes |
|---|---|---|---|
| Database per tenant | Strongest. Easy per-tenant backup, restore, migration and deletion | Highest. Many connection pools and migrations | Good for large or regulated tenants |
| Schema per tenant | Good | Medium. Migrations run once per schema | Common with Postgres |
| Shared tables with `tenant_id` | Logical only | Lowest | Add **Row-Level Security** and composite indexes that start with `tenant_id` |

**Making the shared model safe**
- Postgres RLS policy: `USING (tenant_id = current_setting('app.tenant_id')::uuid)`. Set the value with `SET LOCAL` inside each transaction, which is safe with pooled connections. Use `FORCE ROW LEVEL SECURITY` because table owners bypass RLS otherwise.
- Derive the tenant from the authenticated token, never from request input.
- Include the tenant in cache keys, object-storage paths, logs and metrics labels.
- Per-tenant rate limits and quotas. Test isolation with automated cross-tenant access tests.

EXAMPLE:

```sql
ALTER TABLE orders ENABLE ROW LEVEL SECURITY;
ALTER TABLE orders FORCE ROW LEVEL SECURITY;
CREATE POLICY tenant_isolation ON orders
  USING (tenant_id = current_setting('app.tenant_id')::uuid);

-- per transaction:  SET LOCAL app.tenant_id = '8c1f...';
```

## 13. How is your current service deployed, and what would you change about it?

> **Answer in two parts.** First, describe what exists in a fixed order: workload type and replicas, image and JVM settings, probes, resources, configuration and secrets, ingress, logs and metrics, release process. Then give **two or three specific improvements with the reason and the trade-off.**

**Part 1: what exists** (use the one-page description from your Day 9 lab, with no internal names). From your résumé material, your service builds on Spring Boot 4.2 with a JDK 25 image, is deployed with Helm as several replicas, with probes and resource limits. Add the facts you know: how config and secrets arrive, how traffic enters, where logs and metrics go (Micrometer, Prometheus, Splunk), and how releases happen (Jenkins or TeamCity, quality gates).

**Part 2: what you would change** (choose those that are true and that you can defend)
- **Graceful shutdown and a `preStop` hook**, to remove errors during rollouts.
- **PodDisruptionBudget and topology spread**, so a node drain or zone problem does not take the service down.
- **Autoscaling on a workload metric** instead of CPU alone.
- **Migrations as a pre-upgrade job**, not at application startup in every replica.
- **GitOps** (Argo CD) for auditable, repeatable releases and easy rollback.
- **Gateway API, OpenTelemetry tracing, non-root read-only containers, NetworkPolicies**, and secrets from a vault operator.
- **An outbox** for events, if the service publishes after commit (your résumé already names it as a future option).

SAY: "It runs as [N] replicas from a Helm chart with startup, liveness and readiness probes and resource limits. If I could change one thing, I would [change], because [reason], at the cost of [trade-off]."

WATCH: Do not claim features that your service does not have. Interviewers ask about every word.
