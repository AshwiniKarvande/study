# V14 · Shell Scripting and Linux Interview Guide

| Topic | Title | Rating | Questions | Status |
|---|---|---|---|---|
| [SH1](V14-shell.md#sh1) | Bash fundamentals | ★★ Should have | 15 | written *(external)* |
| [**SH2**](#sh2) | Text-processing toolkit | ★★★ Must have | 3 | Ready |
| [**SH3**](#sh3) | Files, redirects, processes, signals and cron | ★★ Should have | 3 | Ready |
| [**SH4**](#sh4) | Thirty practical scripts | ★★ Should have | 3 (30 scripts) | Ready |
| [**SH5**](#sh5) | Safe and portable scripting | ★★ Should have | 3 | Ready |
| [**SH6**](#sh6) | Linux troubleshooting playbook | ★★ Should have | 3 | Ready |
| [**SH7**](#sh7) | Bash vs Python | ★ Good to have | 2 | Ready |
| [**SH8**](#sh8) | Shell in CI and containers | ★ Good to have | 2 | Ready |
| [**SHQ**](#shq) | Self-check quiz | ★★ Should have | 6 | Ready |

---

<a id="sh2"></a>

## SH2 · Text-processing toolkit (★★★ Must have)

<a id="sh2-1"></a>

#### SH2.1 · ★★★ · Compare `grep`, `ripgrep` (`rg`), and `awk`—how do you extract fields, aggregate counters, and stream multi-GB logs without loading them into RAM?

> **SHORT ANSWER**
>
> **`grep` / `rg` filter matching lines using regex or fixed strings (`-F`), `cut` handles simple delimiter columns (but breaks on variable whitespace!), and `awk` is a streaming record processor (`BEGIN` $\rightarrow$ per-line pattern/action $\rightarrow$ `END`) that computes sums, averages, and histograms in **one single pass and $O(1)$ memory** over multi-GB logs!** Always use `LC_ALL=C` for ASCII-heavy log scans when speed matters, and prefer `rg` in developer workflows for `.gitignore` awareness and SIMD speed.

**DETAILED ANSWER**

`awk` shines whenever you need **column-aware filtering + grouping/aggregation** inside a shell pipeline without spawning Python or loading a 20 GB access log into memory.

```bash
# 1. Fixed-string fast match (avoids regex metacharacter escaping bugs like '[ERROR]')
grep -F -n '[ERROR]' app.log

# 2. Aggregate HTTP status codes & p95-style top paths in ONE streaming awk pass
awk '
  $9 ~ /^5/ { err[$7]++ }
  { total++; status[$9]++ }
  END {
    printf "total=%d\n", total
    for (s in status) printf "status %s: %d\n", s, status[s]
    for (p in err)    printf "5xx path %s: %d\n", p, err[p]
  }
' access.log | sort -t: -k2 -nr

# 3. Safe CSV-like / TSV handling vs cut: awk collapses repeated whitespace automatically;
#    for real RFC-4180 quoted CSVs with commas inside quotes, use Python csv or Miller (mlr).
awk -F'\t' '$3 > 1000 { print $1, $3 }' metrics.tsv
```

**Watch out.** `cut -d' ' -f2` breaks on double spaces or leading indentation; `awk` splits on runs of whitespace by default (`FS = " "`), and `LC_ALL=C` can speed up byte-oriented scans while changing sort order for accented characters.

**See also:** [SH2.2](#sh2-2) · [SH2.3](#sh2-3) · [SH5.1](#sh5-1)

---

<a id="sh2-2"></a>

#### SH2.2 · ★★★ · How do `sed` in-place edits, delimiter choices, and `sort` + `uniq` pipelines fail silently in production?

> **SHORT ANSWER**
>
> **Classic `uniq` only deduplicates *adjacent* identical lines (so you almost always need `sort | uniq -c | sort -nr`), and `sed -i` behaves differently across GNU (Linux) and BSD (macOS)—breaking CI scripts or **corrupting Kubernetes `ConfigMap` mounts** because `sed -i` tries to create a temp file in the read-only mount directory!** Use `awk` or temp-file atomic replacement for safe edits, and pick an unused `sed` delimiter (like `|` or `#`) when replacing URLs containing `/`.

**DETAILED ANSWER**

```bash
# Replace base URL safely without escaping every slash
sed 's|https://old.example.com/v1|https://new.example.com/v2|g' config.yaml > config.yaml.tmp
mv config.yaml.tmp config.yaml

# Numeric sort (NOT lexicographic! '10' < '2' under plain sort) + deduplicated frequency count
cut -f1 ips.txt | LC_ALL=C sort | uniq -c | sort -rn | head -n 10

# Keyed sort on 2nd column (numeric descending), tie-broken by 1st column ascending
sort -t',' -k2,2nr -k1,1 report.csv
```

**Watch out.** In Kubernetes, mounted `ConfigMap` and `Secret` directories are read-only (`EROFS`), so `sed -i` fails with `Permission denied`. Also remember `sort -k2nr` can misbehave on whitespace/column boundaries compared to explicit `-k2,2nr`.

**See also:** [SH2.1](#sh2-1) · [SH5.1](#sh5-1) · [SH8.1](#sh8-1)

---

<a id="sh2-3"></a>

#### SH2.3 · ★★★ · When should you use `jq` / `yq` instead of `grep`/`awk`/`sed` for JSON and YAML?

> **SHORT ANSWER**
>
> **Never parse or mutate JSON/YAML with regex, `grep`, or `sed`—key ordering, multiline blocks, escaped quotes, and nested arrays break immediately!** Use **`jq`** for deterministic JSON filtering, redaction, and exit-code checks (`-e`), and **`yq`** for YAML config updates in CI/CD.

**DETAILED ANSWER**

```bash
# Extract failed pod names and exit non-zero if any exist (-e)
kubectl get pods -o json | jq -e '[.items[] | select(.status.phase != "Running") | .metadata.name]'

# Redact sensitive keys while preserving structure
jq 'del(.auth.secret, .headers["Authorization"])' payload.json

# Bump container image tag in a Kubernetes manifest cleanly
yq -i '.spec.template.spec.containers[0].image = "ghcr.io/acme/api:v2.4.1"' deploy.yaml
```

**Watch out.** Always quote `jq` filters so the shell does not expand `$var` or `*` globs prematurely; pass shell variables explicitly via `--arg name "$val"`.

**See also:** [SH2.1](#sh2-1) · [SH8.1](#sh8-1)

---

<a id="sh3"></a>

## SH3 · Files, redirects, processes, signals and cron (★★ Should have)

<a id="sh3-1"></a>

#### SH3.1 · ★★★ · Explain file descriptors (`0`, `1`, `2`), redirection order (`> file 2>&1` vs `2>&1 > file`), and `xargs -0` vs command substitution.

> **SHORT ANSWER**
>
> **Redirections are evaluated left-to-right: `cmd >out.log 2>&1` points both `stdout` (FD 1) and `stderr` (FD 2) to `out.log`, whereas `cmd 2>&1 >out.log` sends `stderr` to the *original* terminal and only `stdout` to `out.log`!** Always pair `find ... -print0` with `xargs -0` (or `while IFS= read -r -d ''`) so filenames containing spaces, newlines, or quotes never split into broken arguments.

**DETAILED ANSWER**

```bash
# Capture both stdout and stderr in one file, while still printing to console
./deploy.sh 2>&1 | tee /var/log/deploy.log

# Safe null-delimited deletion of old heap dumps
find /var/log/app -name '*.hprof' -mtime +7 -print0 | xargs -0 -r rm -f

# Process substitution avoids subshell variable loss in 'while read' loops
count=0
while IFS= read -r line; do
  count=$((count + 1))
done < <(grep -F 'TIMEOUT' app.log)
printf 'matches=%d\n' "$count"
```

**Watch out.** Piping into `while read` (`grep ... | while read ...`) runs the loop in a **subshell** in Bash, so `count=$((count + 1))` disappears when the pipe finishes. Use `< <(...)` (process substitution) or `mapfile`.

**See also:** [SH3.2](#sh3-2) · [SH5.1](#sh5-1)

---

<a id="sh3-2"></a>

#### SH3.2 · ★★★ · How do `SIGTERM`, `SIGKILL`, `trap`, and `wait` work together for graceful shutdown in scripts and containers?

> **SHORT ANSWER**
>
> **`SIGTERM` (15) asks a process to exit cleanly (allowing `trap` handlers to flush buffers and close connections); `SIGKILL` (9) is kernel-enforced and **cannot be caught or trapped**.** When launching background child processes in a wrapper script, register a `trap` to forward `SIGTERM` to the child PID and call `wait` so you don't orphan processes or leak zombies.

**DETAILED ANSWER**

```bash
#!/usr/bin/env bash
set -euo pipefail

child_pid=""
cleanup() {
  if [[ -n "$child_pid" ]] && kill -0 "$child_pid" 2>/dev/null; then
    kill -TERM "$child_pid"
    wait "$child_pid" || true
  fi
}
trap cleanup SIGTERM SIGINT

java -XX:MaxRAMPercentage=70.0 -jar /app/service.jar &
child_pid=$!
wait "$child_pid"
```

**Watch out.** In `Dockerfile`, `ENTRYPOINT java -jar app.jar` (shell form) makes `/bin/sh` PID 1, which often drops `SIGTERM` to Java. Prefer `ENTRYPOINT ["java", ...]` or a signal-forwarding wrapper.

**See also:** [SH3.1](#sh3-1) · [SH8.1](#sh8-1)

---

<a id="sh3-3"></a>

#### SH3.3 · ★★ · What are the classic `cron` and `systemd` timer pitfalls (minimal `PATH`, timezone drift, overlapping runs, missing output)?

> **SHORT ANSWER**
>
> **`cron` runs with a stripped environment (often only `/usr/bin:/bin`), no interactive profile sourced, and no automatic overlap lock—so a slow job can pile up into dozens of concurrent copies!** Set an explicit `PATH` and `TZ` (or UTC), use `flock -n` to prevent overlap, and prefer **`systemd` timers** for logging (`journalctl`), dependency ordering, and failure alerting.

**DETAILED ANSWER**

```cron
SHELL=/bin/bash
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
TZ=UTC

# Skip run if previous instance still holds the lock file
*/5 * * * * flock -n /run/lock/reconcile.lock /opt/jobs/reconcile.sh >>/var/log/reconcile.log 2>&1
```

**Watch out.** Remember that `cron` uses 5 time fields (`min hour dom month dow`), whereas Spring `@Scheduled` cron expressions use 6 fields (leading seconds).

**See also:** [SH3.2](#sh3-2) · [SH6.1](#sh6-1)

---

<a id="sh4"></a>

## SH4 · Thirty practical scripts (★★ Should have)

<a id="sh4-1"></a>

#### SH4.1 · ★★ · Scripts 01–10: Files, Log Hygiene, and Text Pipelines

> **SHORT ANSWER**
>
> **Focus on atomic writes, idempotent directory setup, safe globbing (`nullglob`), and streaming filters** so scripts can be re-run safely after partial failures.

**DETAILED ANSWER**

1. **Ensure log dirs & permissions:** `install -d -m 0750 /var/log/app`
2. **Rotate/compress logs older than 14 days:** `find /var/log/app -name '*.log' -mtime +14 -exec gzip -- {} +`
3. **Find top 10 largest files/dirs:** `du -ahx /var/app | sort -rh | head -n 10`
4. **Tail with correlation filter:** `tail -n 200 -F /var/log/app/api.log | grep --line-buffered 'traceId=abc'`
5. **Count unique client IPs from Nginx combined log:** `awk '{print $1}' access.log | LC_ALL=C sort | uniq -c | sort -rn | head -n 20`
6. **Extract HTTP 5xx latency outliers (`>2s`):** `awk '$9 >= 500 || $NF > 2.0 {print $1, $7, $9, $NF}' access.log`
7. **Replace secrets/tokens before sharing logs:** `sed -E 's/(Bearer|Token)[[:space:]]+[A-Za-z0-9._-]+/\1 <REDACTED>/g' debug.log`
8. **Validate JSONL files line-by-line:** `while IFS= read -r line; do jq -e . >/dev/null <<<"$line"; done < events.jsonl`
9. **Atomic config render from template:** `envsubst < app.conf.tmpl > app.conf.new && mv app.conf.new app.conf`
10. **Checksum manifest verification:** `(cd /opt/artifacts && sha256sum -c SHA256SUMS --quiet)`

**See also:** [SH2.1](#sh2-1) · [SH3.1](#sh3-1)

---

<a id="sh4-2"></a>

#### SH4.2 · ★★ · Scripts 11–20: Networking, TLS, and API Smoke Checks

> **SHORT ANSWER**
>
> **Always set explicit connect and max-time timeouts on `curl`, verify TLS chains and SAN expiry dates rather than guessing from browser caches, and fail CI on non-2xx responses (`--fail-with-body`).**

**DETAILED ANSWER**

11. **Fail-fast HTTP health check:** `curl --fail-with-body --silent --show-error --connect-timeout 2 --max-time 5 https://api.internal/healthz`
12. **Measure DNS, TLS, and TTFB separately:** `curl -o /dev/null -s -w 'dns=%{time_namelookup}s tls=%{time_appconnect}s ttfb=%{time_starttransfer}s code=%{http_code}\n' https://api.internal/v1/ping`
13. **Inspect leaf + intermediate cert chain:** `openssl s_client -showcerts -servername api.internal -connect api.internal:443 </dev/null 2>/dev/null | openssl x509 -noout -subject -issuer -dates`
14. **Check listening ports & owning PIDs:** `ss -tulpn`
15. **Verify DNS resolution from specific resolver:** `dig +short +time=2 +tries=1 api.internal`
16. **Retry idempotent GET with backoff & jitter:** `for i in 1 2 4 8; do curl -sf --max-time 3 "$URL" && break || sleep "$((i + RANDOM % 2))"; done`
17. **Check open TCP connections by state:** `ss -tan | awk 'NR>1 {s[$1]++} END {for (k in s) printf "%-15s %d\n", k, s[k]}'`
18. **Test outbound egress IP & firewall:** `curl -sf --max-time 3 https://checkip.amazonaws.com`
19. **Compare two OpenAPI specs in CI:** `oasdiff breaking main.yaml pr.yaml`
20. **Send HMAC-SHA256 signed webhook test:** `sig=$(printf '%s' "$body" | openssl dgst -sha256 -hmac "$SECRET" -hex | awk '{print $2}')`

**See also:** [SH6.2](#sh6-2) · [SH8.1](#sh8-1)

---

<a id="sh4-3"></a>

#### SH4.3 · ★★ · Scripts 21–30: JVM, Containers, and Kubernetes Ops

> **SHORT ANSWER**
>
> **Capture diagnostics non-destructively (remove a pod from readiness before heap dumps), inspect `cgroups v2` memory pressure, and verify rollout health with explicit timeouts.**

**DETAILED ANSWER**

21. **List running JVMs & flags:** `jcmd -l`
22. **Capture thread dump without pausing for GC:** `jcmd <pid> Thread.print > /tmp/threads.txt`
23. **Check `cgroups v2` pod memory & OOM events:** `cat /sys/fs/cgroup/memory.current /sys/fs/cgroup/memory.max`
24. **Check container image layers & history:** `docker history --no-trunc ghcr.io/acme/api:latest`
25. **Prune dangling images safely (keep recent):** `docker image prune -f --filter "until=168h"`
26. **Watch rollout & fail CI if stuck:** `kubectl -n prod rollout status deploy/checkout --timeout=180s`
27. **Tail logs across matching pods with timestamps:** `kubectl -n prod logs -l app=checkout --since=15m --timestamps --tail=200`
28. **Find `CrashLoopBackOff` / `OOMKilled` pods:** `kubectl get pods -A -o json | jq -r '.items[] | select(.status.containerStatuses[]?.lastState.terminated.reason == "OOMKilled") | .metadata.name'`
29. **Check PDB / node drain blockers:** `kubectl -n prod get pdb`
30. **Run ephemeral debug container:** `kubectl -n prod debug -it <pod> --image=ghcr.io/nicolaka/netshoot --target=app`

**See also:** [SH6.1](#sh6-1) · [SH6.2](#sh6-2) · [SH8.2](#sh8-2)

---

<a id="sh5"></a>

## SH5 · Safe and portable scripting (★★ Should have)

<a id="sh5-1"></a>

#### SH5.1 · ★★★ · Explain `set -euo pipefail`, `IFS`, quoting rules, and why `set -e` still misses errors in pipelines or `if` conditions.

> **SHORT ANSWER**
>
> **`set -euo pipefail` fails on exit codes (`-e`), unset variables (`-u`), and any failed stage in a pipeline (`-o pipefail`); however, `set -e` is *suppressed* inside `if`, `&&`/`||` chains, and non-final commands of `&&`—and it does **not** catch failures inside `$(...)` command substitutions unless assigned/checked!** Always quote expansions (`"$var"`), use `"$@"` for argument forwarding, and run `shellcheck` in CI.

**DETAILED ANSWER**

```bash
#!/usr/bin/env bash
set -euo pipefail
IFS=$'\n\t'

require_env() {
  local name="$1"
  if [[ -z "${!name:-}" ]]; then
    printf 'ERROR: missing required env var %s\n' "$name" >&2
    exit 1
  fi
}

require_env "DATABASE_URL"
```

**Watch out.** Avoid `eval` on untrusted input, never rely on `set -e` as your sole error-handling mechanism, and remember `BASH_REMATCH` / `PIPESTATUS` are Bash-specific (not POSIX `sh`).

**See also:** [SH3.1](#sh3-1) · [SH5.2](#sh5-2)

---

<a id="sh5-2"></a>

#### SH5.2 · ★★ · POSIX `sh` vs Bash: when do you need portability (`#!/bin/sh`), and how do you avoid word-splitting and globbing bugs?

> **SHORT ANSWER**
>
> **Use `#!/usr/bin/env sh` for minimal Alpine/BusyBox containers or cross-OS tarballs where Bash may not exist; use `#!/usr/bin/env bash` when you need `[[ ]]`, arrays, `pipefail`, or process substitution.** In either dialect, unquoted `"$var"` triggers **word splitting** (on `$IFS`) and **pathname expansion (globbing)**—for example, `rm -rf /tmp/$dir/*` with an unset `$dir` turns into `rm -rf /tmp//*`!

**DETAILED ANSWER**

- Use `printf '%s\n' "$msg"` instead of `echo "$msg"` (portable across flags and backslashes).
- Use `command -v jq >/dev/null 2>&1` instead of `which` to check binary availability.
- Use `mktemp -d` for scratch directories and `trap 'rm -rf "$tmp_dir"' EXIT` to clean up.

**See also:** [SH5.1](#sh5-1) · [SH8.2](#sh8-2)

---

<a id="sh5-3"></a>

#### SH5.3 · ★★ · How do you make scripts idempotent and safe against race conditions (`flock`, temp-then-`mv`, `mkdir` locks)?

> **SHORT ANSWER**
>
> **A safe operational script can be interrupted at any line and re-run without duplicating side effects:** guard concurrent runs with **`flock -n`**, write outputs to a temp file on the same filesystem and commit atomically with **`mv`**, and guard state changes with idempotency keys or database checks.

**DETAILED ANSWER**

```bash
exec 9>/var/lock/nightly-sync.lock
flock -n 9 || { echo "Already running"; exit 0; }
```

**Watch out.** `mv` is atomic only within the **same filesystem**; moving across mount points falls back to copy-and-unlink and can expose partially written files.

**See also:** [SH3.3](#sh3-3) · [SH5.1](#sh5-1)

---

<a id="sh6"></a>

## SH6 · Linux troubleshooting playbook (★★ Should have)

<a id="sh6-1"></a>

#### SH6.1 · ★★★ · CPU is high, load average is 18 on 4 cores, or memory is climbing: what is your first 2-minute Linux triage sequence?

> **SHORT ANSWER**
>
> **Check `uptime` / `vmstat 1` / `pidstat -u 1` first to separate *runnable CPU saturation* from *uninterruptible `D`-state disk/NFS I/O wait* (high load average with low CPU usage means I/O stalls or lock contention, NOT a CPU bug!).** For memory, inspect `free -h`, `/proc/meminfo` (`MemAvailable`, reclaimable page cache), and `dmesg -T | grep -i oom` before restarting anything blindly.

**DETAILED ANSWER**

```bash
uptime && free -h
vmstat 1 5
pidstat -ur 1 3
dmesg -T | grep -iE 'oom|killed process|segfault' | tail -n 20
```

**Watch out.** `load average` includes tasks in `TASK_UNINTERRUPTIBLE` (`D` state), so a saturated storage array or hung NFS mount can push load to 20 while user CPU sits near 5%.

**See also:** [SH6.2](#sh6-2) · [SH6.3](#sh6-3)

---

<a id="sh6-2"></a>

#### SH6.2 · ★★★ · Disk is 100% full (`ENOSPC`) yet `du` shows plenty of free space—how do you diagnose **deleted-but-open files** and **inode exhaustion**?

> **SHORT ANSWER**
>
> **Two classic Linux traps cause `No space left on device`: (1) *Deleted open file descriptors* (a process still holds an unlinked `.log` or `.hprof` open, so `df` stays 100% while `du` looks small—fix by truncating `: > file.log` or restarting/reloading the process), and (2) *Inode exhaustion* (`df -i` at 100% from millions of tiny files).**

**DETAILED ANSWER**

```bash
df -h && df -i
# Locate large unlinked files still held open by processes
lsof +L1 2>/dev/null | awk '$7 > 100000000 {print $2, $1, $7, $9}' | sort -k3 -nr

# Find directories with the most files (inode consumers)
find /var -xdev -printf '%h\n' | sort | uniq -c | sort -rn | head -n 15
```

**Watch out.** Deleting a live log file via `rm` frees the *name*, not the blocks, until the last file descriptor closes; if you need immediate space without a restart, truncate carefully (knowing active writers may leave NUL gaps).

**See also:** [SH6.1](#sh6-1)

---

<a id="sh6-3"></a>

#### SH6.3 · ★★ · How do you diagnose DNS failures, ephemeral port exhaustion, and TLS handshake errors from the command line?

> **SHORT ANSWER**
>
> **Walk the network stack bottom-up: IP routing/ARP $\rightarrow$ TCP reachability & ephemeral port states (`TIME_WAIT` spikes in `ss -tan`) $\rightarrow$ DNS resolution (`resolv.conf` / `ndots` / CoreDNS) $\rightarrow$ TLS certificate chain & SNI.**

**DETAILED ANSWER**

```bash
cat /etc/resolv.conf
ss -tan state time-wait | wc -l
curl -vI --connect-timeout 3 https://example.com 2>&1 | sed -n '1,35p'
```

**Watch out.** In Kubernetes, high `ndots` (default `5`) causes every external domain lookup to try internal search domains first, adding latency and occasional UDP `conntrack` drops.

**See also:** [SH4.2](#sh4-2) · [SH6.1](#sh6-1)

---

<a id="sh7"></a>

## SH7 · Bash vs Python (★ Good to have)

<a id="sh7-1"></a>

#### SH7.1 · ★ · When should you write a Bash pipeline vs promoting a script to Python (or Go/Java)?

> **SHORT ANSWER**
>
> **Keep Bash for *glue, process orchestration, and short pipelines* (`< 100` lines calling `curl`, `kubectl`, `git`, `jq`).** Promote to **Python** as soon as you need structured JSON/CSV parsing, retry policies, unit tests, error types, or nested data structures—and to **Go/Java** for long-lived daemons, strict typing, or high-concurrency services.

**DETAILED ANSWER**

| Criterion | Bash / Shell | Python |
|---|---|---|
| Best fit | CLI wrappers, CI steps, log one-liners | ETL glue, API clients, fixtures, scripts |
| Weaknesses | Quoting/escaping, error handling, tests | Startup/venv packaging overhead |
| Rule of thumb | `> ~100` lines or 2+ dicts $\rightarrow$ refactor | Needs concurrency/SLO/SDK $\rightarrow$ service |

**See also:** [SH5.1](#sh5-1) · [SH7.2](#sh7-2)

---

<a id="sh7-2"></a>

#### SH7.2 · ★ · How do you safely pass structured data between Bash and Python without temp-file races or quoting bugs?

> **SHORT ANSWER**
>
> **Stream JSON/JSONL over `stdin`/`stdout` (or `sys.argv` for small scalars)—never interpolate untrusted shell variables inside `python3 -c "print('$var')"`!**

**DETAILED ANSWER**

```bash
# Safe: pass untrusted value via argv (sys.argv[1]), not string interpolation
python3 -c 'import json, sys; data = json.load(sys.stdin); print(data.get(sys.argv[1], ""))' "user_id" < payload.json
```

**Watch out.** Interpolating `$var` inside `python3 -c "..."` enables code injection if `$var` contains quotes or newlines.

**See also:** [SH2.3](#sh2-3) · [SH7.1](#sh7-1)

---

<a id="sh8"></a>

## SH8 · Shell in CI and containers (★ Good to have)

<a id="sh8-1"></a>

#### SH8.1 · ★ · How do you harden shell scripts in CI/CD (linting, secret hygiene, pinned actions, artifact checks)?

> **SHORT ANSWER**
>
> **Gate every shell script in CI with `shellcheck` and `shfmt`, mask/avoid printing secrets (`set +x` around any debug toggles), verify checksums/signatures on downloaded binaries, and keep pipeline steps declarative where possible.**

**DETAILED ANSWER**

```bash
shellcheck -S warning scripts/*.sh
shfmt -d -i 2 -ci scripts/
```

**Watch out.** Avoid `curl -fsSL https://... | sh` in production CI; download, verify `sha256sum`, and execute explicitly.

**See also:** [SH5.1](#sh5-1) · [SH8.2](#sh8-2)

---

<a id="sh8-2"></a>

#### SH8.2 · ★ · Why use distroless/scratch images in production, and how do you debug them without a shell?

> **SHORT ANSWER**
>
> **Distroless and scratch images shrink CVE surface and remove shells that attackers can abuse after RCE.** Debug them via **ephemeral debug containers** (`kubectl debug --target=...`), sidecars, or JVM/OTel telemetry rather than baking `bash` and `curl` into production images.

**DETAILED ANSWER**

- Keep production `Dockerfile`s multi-stage with non-root UIDs and read-only root filesystems (`readOnlyRootFilesystem: true`, mounting `/tmp` as `emptyDir` for heap dumps if needed).
- Use `jcmd` / JFR / Micrometer metrics for runtime diagnostics instead of interactive shell access.

**See also:** [SH3.2](#sh3-2) · [SH4.3](#sh4-3)

---

<a id="shq"></a>

## SHQ · Self-check quiz (★★ Should have)

<a id="shq-1"></a>

#### SHQ.1 · ★★★ · A CI job runs `grep -rn 'TODO' src | wc -l` under `set -euo pipefail` and fails when no `TODO`s exist. Why?

> **SHORT ANSWER**
>
> **`grep` exits with code `1` when zero lines match, and `-o pipefail` propagates that non-zero exit code across the pipe even though `wc -l` succeeded.**

**DETAILED ANSWER**

Use `rg -c 'TODO' src` handling exit code `1` intentionally, or `mapfile` / `awk` so "0 matches" is not treated as a crash.

**See also:** [SH2.1](#sh2-1) · [SH5.1](#sh5-1)

---

<a id="shq-2"></a>

#### SHQ.2 · ★★★ · Why does `rm /var/log/app/huge.log` not free disk space on `df -h`?

> **SHORT ANSWER**
>
> **An active process still holds an open file descriptor to the unlinked inode; space is reclaimed only when all handles close.**

**DETAILED ANSWER**

Verify with `lsof +L1`, then reload/restart the writer (or coordinate log rotation via `copytruncate` / `logrotate` signals).

**See also:** [SH6.2](#sh6-2)

---

<a id="shq-3"></a>

#### SHQ.3 · ★★★ · What is the difference between `cmd >out 2>&1` and `cmd 2>&1 >out`?

> **SHORT ANSWER**
>
> **`>out 2>&1` redirects both `stdout` and `stderr` to `out`; `2>&1 >out` points `stderr` to the original `stdout` target and only redirects `stdout` to `out`.**

**DETAILED ANSWER**

Redirections apply sequentially from left to right on the file descriptor table.

**See also:** [SH3.1](#sh3-1)

---

<a id="shq-4"></a>

#### SHQ.4 · ★★ · Why does `grep ... | while read -r x; do ...; done` lose variables updated inside the loop?

> **SHORT ANSWER**
>
> **In Bash, each pipeline stage runs in its own subshell, so assignments inside the loop vanish when the pipeline exits.**

**DETAILED ANSWER**

Use process substitution (`done < <(grep ...)`) or `readarray` / `mapfile` when the result is small.

**See also:** [SH3.1](#sh3-1)

---

<a id="shq-5"></a>

#### SHQ.5 · ★★ · Load average is `12.0` on a 4-core VM, yet CPU idle is `70%`. What should you check next?

> **SHORT ANSWER**
>
> **Investigate I/O wait and kernel locks (`iowait`, disk latency, blocked `D`-state tasks via `vmstat`/`pidstat`/`dmesg`), not just CPU utilization.**

**DETAILED ANSWER**

High load with low CPU typically indicates storage stalls, NFS hangs, or heavy lock contention.

**See also:** [SH6.1](#sh6-1)

---

<a id="shq-6"></a>

#### SHQ.6 · ★★ · A `cron` job works interactively in your terminal but fails in production with `jq: command not found`. Why?

> **SHORT ANSWER**
>
> **`cron` starts with a minimal default `PATH` and does not source your interactive shell profile.**

**DETAILED ANSWER**

Set an explicit `PATH` at the top of the crontab (or inside the script) and validate binaries with `command -v`.

**See also:** [SH3.3](#sh3-3) · [SH5.2](#sh5-2)