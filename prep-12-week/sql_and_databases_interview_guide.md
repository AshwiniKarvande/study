# V04 · SQL and Databases Interview Preparation Guide

| Topic | Title | Rating | Questions | Status |
|---|---|---|---|---|
| [**SQ1**](#sq1) | Core SQL | ★★★ Must have | 4 | Ready |
| [**SQ2**](#sq2) | Advanced SQL | ★★★ Must have | 4 | Ready |
| [**SQ3**](#sq3) | Indexes and query plans | ★★★ Must have | 4 | Ready |
| [**SQ4**](#sq4) | Transactions and isolation | ★★★ Must have | 3 | Ready |
| [**SQ5**](#sq5) | Schema design and migrations | ★★★ Must have | 3 | Ready |
| [**SQ6**](#sq6) | Fifty practice problems | ★★★ Must have | 50 (in 5 sets) | Ready |
| [**SQ7**](#sq7) | NoSQL and caches | ★★ Should have | 2 | Ready |
| [**SQ8**](#sq8) | PostgreSQL vs Oracle | ★ Good to have | 2 | Ready |
| [**SQQ**](#sqq) | Self-check quiz | ★★ Should have | 8 | Ready |

---

<a id="sq1"></a>

## SQ1 · Core SQL (★★★ Must have)

<a id="sq1-1"></a>

#### SQ1.1 · ★★★ · What is the logical query execution order of SQL, and why can't `WHERE` reference a `SELECT` column alias (whereas `ORDER BY` can)?

> **SHORT ANSWER**
>
> **SQL is parsed and evaluated logically in the order `FROM / JOIN` $\rightarrow$ `WHERE` $\rightarrow$ `GROUP BY` $\rightarrow$ `HAVING` $\rightarrow$ `WINDOW` $\rightarrow$ `SELECT` $\rightarrow$ `DISTINCT` $\rightarrow$ `UNION` $\rightarrow$ `ORDER BY` $\rightarrow$ `OFFSET / FETCH (LIMIT)`.** Because `WHERE`, `GROUP BY`, and `HAVING` execute logically *before* the `SELECT` projection runs, aliases defined in `SELECT` do not exist yet—whereas `ORDER BY` runs *after* `SELECT` and sees every alias.

**DETAILED ANSWER**

Memorizing the logical processing pipeline makes 90% of "weird" SQL syntax errors and subtle filtering bugs completely obvious:

```text
1. FROM / ON / JOIN   ──► Builds base virtual table & evaluates ON join predicates
2. WHERE              ──► Filters individual base rows (aggregates & window fns forbidden!)
3. GROUP BY           ──► Collapses remaining rows into 1 summary row per group bucket
4. HAVING             ──► Filters grouped buckets (aggregates like COUNT(*) > 5 allowed!)
5. WINDOW             ──► Evaluates OVER (...) window functions across surviving rows/groups
6. SELECT             ──► Evaluates expressions and assigns column aliases
7. DISTINCT           ──► Deduplicates projected rows
8. UNION / INTERSECT  ──► Combines result sets (must share column arity & compatible types)
9. ORDER BY           ──► Sorts projected rows (SELECT aliases ARE visible here!)
10. OFFSET / FETCH    ──► Slices the final sorted output window (LIMIT / FETCH FIRST N ROWS)
```

**Three high-frequency interview traps explained by execution order**

1. **Filtering a `LEFT JOIN` in `ON` vs `WHERE`:**
   - Putting `AND o.status = 'PAID'` inside the **`ON`** clause (`LEFT JOIN orders o ON o.customer_id = c.id AND o.status = 'PAID'`) filters *before* outer-null padding: customers with zero paid orders **still appear** in the output with `NULL` order columns!
   - Putting `WHERE o.status = 'PAID'` filters *after* the join: for customers with zero orders, `o.status` is `NULL`, `NULL = 'PAID'` evaluates to `UNKNOWN`, and **`WHERE` discards them—silently turning your `LEFT JOIN` into an `INNER JOIN`!**
2. **Filtering Window Function outputs (`ROW_NUMBER() = 1`):**
   Because `WINDOW` (Step 5) runs *after* `WHERE` (Step 2) and `HAVING` (Step 4), you cannot write `WHERE ROW_NUMBER() OVER (...) = 1` in standard SQL (PostgreSQL/Oracle). Wrap it in a CTE or subquery! *(Note: Snowflake/DuckDB add a non-standard `QUALIFY` clause right after Step 5).*
3. **`DISTINCT` + `ORDER BY` constraint:**
   In standard SQL, if `SELECT DISTINCT dept_id` runs at Step 7, sorting by `ORDER BY salary` at Step 9 fails (`ERROR: for SELECT DISTINCT, ORDER BY expressions must appear in select list`) because multiple collapsed rows had different `salary` values!

```sql
-- Demonstration: ON predicate preserves unmatched customers; WHERE predicate destroys LEFT JOIN!
SELECT c.id, c.name, COUNT(o.id) AS paid_order_count
FROM customers c
LEFT JOIN orders o
       ON o.customer_id = c.id
      AND o.status = 'PAID'   -- Keeps customers with 0 paid orders (paid_order_count = 0)
GROUP BY c.id, c.name
ORDER BY paid_order_count DESC; -- Alias 'paid_order_count' works cleanly in Step 9!
```
*tested: PostgreSQL 17*

**Watch out.** Distinguish **logical** execution order from **physical** execution order! Logically `WHERE` runs after `JOIN`, but the database query optimizer physically pushes selective `WHERE` predicates down *before* executing the join (predicate pushdown) whenever doing so preserves identical logical results.

**See also:** [SQ1.2](#sq1-2) · [SQ2.1](#sq2-1) · [SQ3.2](#sq3-2)

**Read more:** [SELECT Query Processing (PostgreSQL 17 Documentation)](https://www.postgresql.org/docs/current/queries-table-expressions.html)

---

<a id="sq1-2"></a>

#### SQ1.2 · ★★★ · Explain SQL's Three-Valued Logic (`TRUE`, `FALSE`, `UNKNOWN`) and why `NOT IN` with a `NULL` returns zero rows!

> **SHORT ANSWER**
>
> **In SQL, `NULL` means "unknown/missing value," so any equality or inequality comparison with `NULL` (`x = NULL`, `x <> NULL`, `NULL = NULL`) evaluates to `UNKNOWN` rather than `TRUE` or `FALSE`—and `WHERE` keeps *only* rows where the predicate is strictly `TRUE`!** Consequently, `x NOT IN (1, 2, NULL)` expands to `x <> 1 AND x <> 2 AND x <> NULL` $\rightarrow$ `TRUE AND TRUE AND UNKNOWN` $\rightarrow$ **`UNKNOWN` for every row**, returning **0 rows**! Always prefer `NOT EXISTS` (or `IS DISTINCT FROM` for null-safe inequality).

**DETAILED ANSWER**

Examine the truth table trap that breaks production reporting queries every week:

```sql
-- Suppose blocked_users has rows: (10), (20), (NULL)
-- Goal: Find all users NOT in blocked_users

-- BUGGY QUERY: Returns 0 ROWS!
SELECT u.id
FROM users u
WHERE u.id NOT IN (SELECT b.user_id FROM blocked_users b);
-- Why? For u.id = 99:
--   99 NOT IN (10, 20, NULL)
-- = NOT (99 = 10 OR 99 = 20 OR 99 = NULL)
-- = (99 <> 10) AND (99 <> 20) AND (99 <> NULL)
-- = TRUE       AND TRUE       AND UNKNOWN
-- = UNKNOWN  --> WHERE discards UNKNOWN!

-- SAFE QUERY: Always use NOT EXISTS!
SELECT u.id
FROM users u
WHERE NOT EXISTS (
    SELECT 1
    FROM blocked_users b
    WHERE b.user_id = u.id
);
-- Why? Inside EXISTS, only row existence matters: 99 = NULL is UNKNOWN (no match returned),
-- so the subquery returns 0 rows, and NOT EXISTS(empty) evaluates cleanly to TRUE!
```

**Five Essential `NULL` Rules Every Engineer Must Know**

1. **Null-safe equality (`IS NOT DISTINCT FROM`):** Standard `a = b` misses cases where both `a` and `b` are `NULL`. Standard SQL `a IS NOT DISTINCT FROM b` (or `DECODE(a, b, 1, 0) = 1` in Oracle) treats `NULL` as equal to `NULL` without ugly `(a = b OR (a IS NULL AND b IS NULL))` boilerplate (and note `OR` conditions often defeat index joins unless rewritten!).
2. **Aggregates ignore `NULL`s—except `COUNT(*)`!**
   - `COUNT(*)` counts **all rows** (including all-`NULL` rows).
   - `COUNT(col)` counts **non-`NULL` values** of `col`.
   - `AVG(bonus)` averages **only non-`NULL` rows** (`SUM(bonus) / COUNT(bonus)`), *not* dividing by total employees! Use `AVG(COALESCE(bonus, 0))` if missing bonus means `$0`.
   - `SUM(col)` over zero matching rows (or all-`NULL` rows) returns **`NULL`, NOT `0`**! Wrap sums in `COALESCE(SUM(amount), 0)` when returning numbers to application code.
3. **`GROUP BY` and `UNIQUE` treat `NULL` differently!**
   - `GROUP BY status` groups **all `NULL`s together into 1 single bucket**.
   - Standard `UNIQUE(email)` in PostgreSQL/Oracle allows **multiple `NULL`s** (because `NULL <> NULL` is `UNKNOWN`, no duplicate is proven; PostgreSQL 15+ adds `UNIQUE NULLS NOT DISTINCT` when you want at most one `NULL`!).
4. **`CASE WHEN` fallthrough:** A `CASE` without `ELSE` implicitly defaults to `ELSE NULL`.
5. **String concatenation:** In standard SQL / PostgreSQL (`'Hi ' || NULL`), concatenating `NULL` yields **`NULL`** (use `CONCAT('Hi ', col)` to treat `NULL` as `''`; note Oracle is an exception where `''` *is* `NULL` and `'Hi ' || NULL` yields `'Hi '`—see [SQ8.1](#sq8-1)!).

**Watch out.** In an interview, whenever you write an anti-join ("find all X that have no Y"), reflexively write **`NOT EXISTS`** (or `LEFT JOIN ... WHERE y.id IS NULL`) instead of `NOT IN`, and state in one sentence: *"I avoid `NOT IN` on subqueries because a single `NULL` in the subquery empties the entire result set."*

**See also:** [SQ1.1](#sq1-1) · [SQ1.3](#sq1-3) · [SQ8.1](#sq8-1)

**Read more:** [Comparison Functions and IS DISTINCT FROM (PostgreSQL Documentation)](https://www.postgresql.org/docs/current/functions-comparison.html)

---

<a id="sq1-3"></a>

#### SQ1.3 · ★★★ · Compare `INNER`, `LEFT/RIGHT/FULL OUTER`, `CROSS`, and `SEMI` / `ANTI` Joins—and when does a join unintentionally multiply rows ("fan-out trap")?

> **SHORT ANSWER**
>
> **`INNER JOIN` keeps only matching pairs; `LEFT JOIN` keeps all left rows (padding unmatched right columns with `NULL`); `FULL OUTER JOIN` pads unmatched rows from both sides; `CROSS JOIN` computes the $M \times N$ Cartesian product; and `EXISTS` / `NOT EXISTS` implement `SEMI JOIN` / `ANTI JOIN`—checking for existence *without ever duplicating left rows*!** Joining a parent table (`orders`) to two child tables (`order_items` and `payments`) in one query causes a **join fan-out ($I \times P$ rows)** that corrupts `SUM(o.total)` and `SUM(p.amount)`!

**DETAILED ANSWER**

One of the highest-signal SQL interview questions tests whether you recognize **fan-out inflation** on `SUM` / `COUNT`:

**The Multi-Child Fan-Out Trap**
Suppose Order `#1` (`total = 100`) has **3 `order_items`** and **2 `payments`** (`60` and `40`):

```sql
-- BROKEN QUERY: Inflates sums by Cartesian fan-out across children!
SELECT o.id,
       SUM(i.line_amount) AS items_sum,   -- Multiplied by 2 payments  -> 200 (WRONG!)
       SUM(p.paid_amount) AS paid_sum,    -- Multiplied by 3 items     -> 300 (WRONG!)
       COUNT(i.id)        AS item_count   -- 3 * 2 = 6                 -> 6   (WRONG!)
FROM orders o
LEFT JOIN order_items i ON i.order_id = o.id
LEFT JOIN payments    p ON p.order_id = o.id
WHERE o.id = 1
GROUP BY o.id;

-- CORRECT FIX: Pre-aggregate each 1-to-many child table BEFORE joining to the parent!
WITH item_totals AS (
    SELECT order_id, COUNT(*) AS item_count, SUM(line_amount) AS items_sum
    FROM order_items
    GROUP BY order_id
),
payment_totals AS (
    SELECT order_id, SUM(paid_amount) AS paid_sum
    FROM payments
    GROUP BY order_id
)
SELECT o.id,
       COALESCE(it.items_sum, 0)  AS items_sum,   -- Exact: 100
       COALESCE(pt.paid_sum, 0)   AS paid_sum,    -- Exact: 100
       COALESCE(it.item_count, 0) AS item_count   -- Exact: 3
FROM orders o
LEFT JOIN item_totals    it ON it.order_id = o.id
LEFT JOIN payment_totals pt ON pt.order_id = o.id
WHERE o.id = 1;
```

**Why `EXISTS` (Semi-Join) Beats `INNER JOIN + DISTINCT`**
Suppose you want *"all customers who placed at least one order in 2026"*:
- Writing `SELECT DISTINCT c.id, c.name FROM customers c JOIN orders o ON o.customer_id = c.id WHERE ...` joins a customer with 5,000 orders into **5,000 intermediate rows** and then forces an expensive hash/sort deduplication step!
- Writing `SELECT c.id, c.name FROM customers c WHERE EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.id AND ...)` executes a **Semi-Join**: the moment the database engine finds the **very first** matching 2026 order for Customer `#1`, it stops scanning Customer `#1`'s remaining 4,999 orders and emits Customer `#1` once with zero deduplication needed!

**Watch out.** Never slap `SELECT DISTINCT` onto a query just because a join unexpectedly returned duplicate rows! Unexpected duplicates mean your join cardinality is $1:N$ or $M:N$ instead of $1:1$; slapping `DISTINCT` hides the modeling mistake (and completely fails to fix inflated `SUM()` aggregates).

**See also:** [SQ1.1](#sq1-1) · [SQ1.2](#sq1-2) · [SQ3.2](#sq3-2)

**Read more:** [Table Expressions & Joins (PostgreSQL Documentation)](https://www.postgresql.org/docs/current/queries-table-expressions.html#QUERIES-FROM)

---

<a id="sq1-4"></a>

#### SQ1.4 · ★★ · Compare `UNION` vs `UNION ALL`, `HAVING` vs `WHERE`, and `COUNT(*) FILTER (WHERE ...)` conditional aggregation.

> **SHORT ANSWER**
>
> **`UNION ALL` concatenates two result sets in $O(N)$ streaming time without touching duplicates, whereas `UNION` runs an expensive global sort/hash deduplication step across every column—always default to `UNION ALL` unless deduplication is explicitly required!** Filter raw rows early in `WHERE` (so indexes apply and fewer rows enter aggregation) rather than `HAVING`, and compute multiple conditional metrics in a **single table scan** using `COUNT(*) FILTER (WHERE ...)` (or `SUM(CASE WHEN ... THEN 1 ELSE 0 END)`).

**DETAILED ANSWER**

Clean conditional aggregation replaces slow 4-way self-joins on dashboard/reporting queries with a single linear scan:

```sql
-- Pivot / Multi-metric dashboard in ONE single pass over 'orders'!
SELECT
    DATE_TRUNC('month', created_at)::date                        AS order_month,
    COUNT(*)                                                     AS total_orders,
    -- Standard SQL:2003 FILTER (Supported natively in PostgreSQL, SQLite, DuckDB)
    COUNT(*) FILTER (WHERE status = 'COMPLETED')                 AS completed_orders,
    -- Portable CASE WHEN equivalent (Works identically in Oracle, MySQL, SQL Server, Postgres)
    SUM(CASE WHEN status = 'REFUNDED' THEN amount ELSE 0 END)    AS refunded_volume,
    ROUND(
        100.0 * COUNT(*) FILTER (WHERE status = 'COMPLETED')
              / NULLIF(COUNT(*), 0),                             -- NULLIF prevents division-by-zero!
        2
    )                                                            AS completion_rate_pct
FROM orders
WHERE created_at >= DATE '2026-01-01'                            -- Push non-aggregate filter into WHERE, NEVER HAVING!
GROUP BY DATE_TRUNC('month', created_at)::date
HAVING COUNT(*) >= 10                                            -- Filter post-aggregation bucket counts in HAVING
ORDER BY order_month;
```
*tested: PostgreSQL 17*

**Set Operations Quick Reference (`UNION [ALL]`, `INTERSECT`, `EXCEPT` / Oracle `MINUS`)**
- **`UNION ALL`:** Keeps all rows including duplicates. Zero sort/hash memory overhead!
- **`UNION`:** Deduplicates across both inputs *and* deduplicates rows *within* each single input table!
- **`INTERSECT`:** Rows present in both queries (null-safe: treats `NULL` values in corresponding columns as equal!).
- **`EXCEPT` (`MINUS` in legacy Oracle; Oracle 21c+ supports standard `EXCEPT` too!):** Rows in Query 1 absent from Query 2 (also null-safe!).

**Watch out.** Notice **`NULLIF(denominator, 0)`** in percentage/ratio calculations! Whenever dividing in SQL, wrapping the denominator in `NULLIF(expr, 0)` turns `x / 0` from a fatal query crash (`ERROR: division by zero`) into a clean `NULL` (which you can leave as `NULL` or wrap in `COALESCE(..., 0)`).

**See also:** [SQ1.1](#sq1-1) · [SQ1.2](#sq1-2) · [SQ8.1](#sq8-1)

**Read more:** [Aggregate Expressions & FILTER (PostgreSQL Documentation)](https://www.postgresql.org/docs/current/sql-expressions.html#SYNTAX-AGGREGATES)

---

<a id="sq2"></a>

## SQ2 · Advanced SQL (★★★ Must have)

<a id="sq2-1"></a>

#### SQ2.1 · ★★★ · Master Window Functions: `ROW_NUMBER` vs `RANK` vs `DENSE_RANK`, `LAG`/`LEAD`, and why default Window Frames silently break `LAST_VALUE()`!

> **SHORT ANSWER**
>
> **Unlike `GROUP BY`, Window Functions (`OVER (PARTITION BY ... ORDER BY ...)`) compute aggregates or rankings across related rows *without collapsing individual rows*.** On tied values (`100, 100, 90`), `ROW_NUMBER` assigns arbitrary unique integers (`1, 2, 3`), `RANK` leaves gaps (`1, 1, 3`), and `DENSE_RANK` leaves no gaps (`1, 1, 2`). Crucially, whenever you add `ORDER BY` inside `OVER(...)`, the **default window frame becomes `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`**—meaning `LAST_VALUE(col)` only sees up to the current row (returning itself!), and `RANGE` groups tied peers together in running sums unless you specify `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`!

**DETAILED ANSWER**

Window functions appear in virtually every mid-to-senior SQL coding round. Two frame details separate experts from memorizers:

**1. `ROWS` vs `RANGE` vs `GROUPS` Frame Semantics**
When you write `SUM(amount) OVER (ORDER BY tx_date)` without an explicit frame clause, SQL expands it to:
`RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`!
- **`RANGE` (Value/Peer-based):** Includes **all tied rows with the exact same `tx_date`** in the current step! If three transactions on `'2026-03-01'` have amounts `10, 20, 30`, **all three rows display running total `60`** instead of `10, 30, 60`!
- **`ROWS` (Physical row-based):** `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` steps strictly one physical row at a time (`10, 30, 60`, provided `ORDER BY tx_date, id` is deterministic!).
- **Rolling Time Window (`RANGE` superpower!):** `RANGE BETWEEN INTERVAL '7 days' PRECEDING AND CURRENT ROW` computes a true calendar 7-day rolling window even when days have missing gaps or variable transaction counts!

**2. Why `LAST_VALUE()` Returns the Current Row Unless Framed Explicitly**
Because the default frame ends at `CURRENT ROW`, `LAST_VALUE(salary) OVER (PARTITION BY dept_id ORDER BY salary)` always evaluates the "last row between start and current row"—which is just the current row itself!
- **Fix:** Explicitly extend the frame:
  `LAST_VALUE(salary) OVER (PARTITION BY dept_id ORDER BY salary ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING)` (or use `FIRST_VALUE(salary) OVER (PARTITION BY dept_id ORDER BY salary DESC)`!).

```sql
SELECT
    emp_id,
    dept_id,
    salary,
    ROW_NUMBER() OVER w_rank                                                    AS rn,
    RANK()       OVER w_rank                                                    AS rnk,
    DENSE_RANK() OVER w_rank                                                    AS dense_rnk,
    salary - LAG(salary, 1, salary) OVER w_rank                                 AS diff_from_higher,
    -- Deterministic row-by-row running total
    SUM(salary)  OVER (PARTITION BY dept_id ORDER BY salary DESC, emp_id
                       ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)        AS running_payroll,
    -- Safe LAST_VALUE using full partition frame
    LAST_VALUE(salary) OVER (PARTITION BY dept_id ORDER BY salary DESC, emp_id
                             ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) AS lowest_dept_salary
FROM employees
WINDOW w_rank AS (PARTITION BY dept_id ORDER BY salary DESC); -- Named WINDOW avoids repeating OVER(...)!
```
*tested: PostgreSQL 17*

**Watch out.** Always add a unique tie-breaker column (like `, id`) to `ORDER BY` when using `ROW_NUMBER()` or `ROWS BETWEEN ...` running totals! Without a tie-breaker, order among tied dates/timestamps is non-deterministic across query runs.

**See also:** [SQ1.1](#sq1-1) · [SQ2.2](#sq2-2) · [SQ6.2](#sq6-2)

**Read more:** [Window Functions & Frame Clauses (PostgreSQL Documentation)](https://www.postgresql.org/docs/current/sql-expressions.html#SYNTAX-WINDOW-FUNCTIONS)

---

<a id="sq2-2"></a>

#### SQ2.2 · ★★★ · How do Recursive CTEs (`WITH RECURSIVE`) traverse hierarchies and graphs without infinite loops, and how does `MATERIALIZED` vs `NOT MATERIALIZED` affect query plans?

> **SHORT ANSWER**
>
> **A Recursive CTE combines a non-recursive anchor query with `UNION ALL` and a recursive term referencing the CTE's own working table from the *previous iteration only*, repeating until an iteration produces 0 new rows.** Prevent infinite cycles on cyclic graphs using standard SQL:2023 `CYCLE id SET is_cycle USING path` (PostgreSQL 14+ / Oracle) or tracking `ARRAY[id]` visited paths manually (`WHERE NOT id = ANY(visited)`). Since PostgreSQL 12, non-recursive CTEs referenced once are **inlined (`NOT MATERIALIZED`) by default** so outer `WHERE` filters push down into indexes, whereas `WITH cte AS MATERIALIZED (...)` forces single-evaluation temporary storage!

**DETAILED ANSWER**

Understanding both **graph cycle safety** and **CTE optimization fences** covers every CTE question an interviewer can ask.

**1. Hierarchical Traversal + Cycle Protection**
Suppose `employees(id, name, manager_id)` represents an org chart (or `categories`, `bill_of_materials`, `flight_routes`). If dirty data accidentally makes A manage B and B manage A, an unguarded `WITH RECURSIVE` loops forever until statement timeout or disk exhaustion!

```sql
-- Traverse org chart downwards from CEO (manager_id IS NULL), tracking depth, breadcrumb path, and guarding cycles!
WITH RECURSIVE org_tree AS (
    -- 1. Anchor member (Base case: depth 1)
    SELECT
        e.id,
        e.name,
        e.manager_id,
        1                  AS depth,
        e.name::text       AS org_path
    FROM employees e
    WHERE e.manager_id IS NULL

    UNION ALL

    -- 2. Recursive member (Joins against ONLY the newly discovered rows from previous step!)
    SELECT
        sub.id,
        sub.name,
        sub.manager_id,
        t.depth + 1,
        t.org_path || ' -> ' || sub.name
    FROM employees sub
    JOIN org_tree t ON sub.manager_id = t.id
    WHERE t.depth < 25 -- Hard depth circuit-breaker
)
CYCLE id SET is_cycle USING visited_ids -- SQL standard cycle detection (PostgreSQL 14+)
SELECT id, name, depth, org_path
FROM org_tree
WHERE NOT is_cycle
ORDER BY visited_ids;
```
*tested: PostgreSQL 17 (on older engines without `CYCLE`, track `ARRAY[e.id] AS visited` in anchor, `t.visited || sub.id` in recursive term, and filter `WHERE NOT (sub.id = ANY(t.visited))`)*

**2. CTE Optimization Fence (`MATERIALIZED` vs `NOT MATERIALIZED`)**
- Prior to PostgreSQL 12, **every CTE acted as a hard "optimization fence"**: `WITH all_orders AS (SELECT * FROM orders) SELECT * FROM all_orders WHERE id = 42` scanned **all 50 million rows of `orders`** into a temp buffer before filtering `id = 42`!
- In PostgreSQL 12+, a non-recursive CTE without side effects that is referenced **once** defaults to **`NOT MATERIALIZED`** (folded directly into the main query like a view/subquery so `WHERE id = 42` uses the primary key index!). If referenced **2+ times**, PostgreSQL defaults to **`MATERIALIZED`** (evaluates once and shares the buffer).
- Override explicitly when needed:
  - `WITH heavy_calc AS MATERIALIZED (...)`: Force single evaluation (e.g., expensive JSON parsing or calling a volatile/UDF function once per row).
  - `WITH shared_view AS NOT MATERIALIZED (...)`: Force predicate pushdown into two different indexed branches even when referenced twice!

**Watch out.** Inside a `WITH RECURSIVE` query, almost always use **`UNION ALL`** rather than `UNION` unless you explicitly want duplicate output rows discarded across steps (and never rely on `UNION` alone to break cycles if your SELECT includes an ever-incrementing `depth` or `path` column, because `(id=1, depth=1)` and `(id=1, depth=3)` are distinct tuples so `UNION` still loops infinitely!).

**See also:** [SQ2.1](#sq2-1) · [SQ2.3](#sq2-3) · [SQ6.3](#sq6-3)

**Read more:** [WITH Queries & Cycle Detection (PostgreSQL 17 Documentation)](https://www.postgresql.org/docs/current/queries-with.html)

---

<a id="sq2-3"></a>

#### SQ2.3 · ★★★ · When is `CROSS/LEFT JOIN LATERAL` (`CROSS/OUTER APPLY` in Oracle/SQL Server) faster and cleaner than `ROW_NUMBER()` Window Functions?

> **SHORT ANSWER**
>
> **A `LATERAL` join works like a correlated `for-each` loop in SQL, allowing the right-hand subquery to reference columns from preceding `FROM` tables *and* return multiple rows and multiple columns (`ORDER BY ... LIMIT K`) per left row!** For "Top-$K$ per Group" queries when the number of groups $G$ is small (e.g., 50 active categories) and each group has millions of events indexed on `(category_id, created_at DESC)`, `JOIN LATERAL (... LIMIT 3)` performs **$50$ tiny B-Tree index probes ($O(G \log N)$)** instead of `ROW_NUMBER() OVER (PARTITION BY category_id ...)` scanning and sorting **all millions of rows ($O(N \log N)$)**!

**DETAILED ANSWER**

Compare both shapes for *"Fetch the 3 most recent orders (id, amount, created_at) for each VIP customer"*:

```sql
-- Requires composite index: CREATE INDEX idx_orders_cust_created ON orders (customer_id, created_at DESC);

-- APPROACH A: LEFT JOIN LATERAL (Oracle 12c+ / Postgres 9.3+ / MySQL 8.0.14+; 'OUTER APPLY' in Oracle/MSSQL)
-- Wins massively when VIP customers are few (e.g., 200 VIPs) and total orders table has 100M rows!
SELECT
    c.id         AS customer_id,
    c.name,
    recent.id    AS order_id,
    recent.total,
    recent.created_at
FROM customers c
LEFT JOIN LATERAL (
    SELECT o.id, o.total, o.created_at
    FROM orders o
    WHERE o.customer_id = c.id
    ORDER BY o.created_at DESC, o.id DESC
    FETCH FIRST 3 ROWS ONLY -- Stops index scan immediately after reading 3 entries for c.id!
) recent ON TRUE
WHERE c.tier = 'VIP';

-- APPROACH B: ROW_NUMBER() Window Function
-- Wins when scanning a huge fraction of all customers anyway (sequential scan + hash/sort beats millions of random index probes)
WITH ranked AS (
    SELECT
        c.id AS customer_id, c.name, o.id AS order_id, o.total, o.created_at,
        ROW_NUMBER() OVER (PARTITION BY c.id ORDER BY o.created_at DESC, o.id DESC) AS rn
    FROM customers c
    LEFT JOIN orders o ON o.customer_id = c.id
    WHERE c.tier = 'VIP'
)
SELECT customer_id, name, order_id, total, created_at
FROM ranked
WHERE rn <= 3;
```
*tested: PostgreSQL 17*

**Other Superpowers of `LATERAL`**
1. **Unnesting arrays / JSON arrays per row:** `FROM orders o CROSS JOIN LATERAL jsonb_to_recordset(o.payload->'items') AS item(sku text, qty int)`.
2. **DRY expression reuse in `SELECT`:** Chaining complex calculated intermediate columns without copy-pasting formulas three times (`CROSS JOIN LATERAL (SELECT price * (1 - discount) AS net_price) calc` lets the outer `SELECT` and `WHERE` use `calc.net_price` directly!).
3. **Fast Index Skip-Scan emulation in PostgreSQL:** Finding distinct values of a low-cardinality column (`SELECT DISTINCT status`) by jumping directly from `'ACTIVE'` to `'CANCELLED'` to `'PAID'` across a B-Tree index via a recursive CTE + `LATERAL (... LIMIT 1)` in microseconds instead of scanning 50M rows!

**Watch out.** In an interview, naming **both** `ROW_NUMBER()` and `JOIN LATERAL` for Top-$K$-per-group—and stating the crossover rule (*"I prefer `LATERAL` + `(group_id, sort_col DESC)` index when group count is small and per-group history is deep; I prefer `ROW_NUMBER()` when aggregating across the majority of the table"*)—is a guaranteed senior-level standout answer.

**See also:** [SQ2.1](#sq2-1) · [SQ3.1](#sq3-1) · [SQ6.2](#sq6-2)

**Read more:** [LATERAL Subqueries (PostgreSQL Documentation)](https://www.postgresql.org/docs/current/queries-table-expressions.html#QUERIES-LATERAL)

---

<a id="sq2-4"></a>

#### SQ2.4 · ★★ · Explain `GROUPING SETS`, `ROLLUP`, `CUBE`, and Idempotent Upserts (`INSERT ... ON CONFLICT` vs SQL Standard `MERGE`).

> **SHORT ANSWER**
>
> **`GROUPING SETS` computes multiple `GROUP BY` granularities (subtotals and grand totals) in a *single table scan* instead of running 4 separate `UNION ALL` queries: `ROLLUP(a, b)` generates hierarchical subtotals `(a, b), (a), ()`, while `CUBE(a, b)` generates all $2^k$ combinations `(a, b), (a), (b), ()` (use `GROUPING(col)` to distinguish subtotal `NULL`s from actual data `NULL`s!).** For atomic idempotent writes, PostgreSQL's `INSERT ... ON CONFLICT DO UPDATE` (and SQL:2003 `MERGE`, supported in PostgreSQL 15+ and Oracle) relies on a **unique index** to guarantee concurrency safety—because a naive application-level `SELECT` followed by `INSERT` suffers race-condition `UniqueConstraint` crashes under `READ COMMITTED`!

**DETAILED ANSWER**

Both multi-level rollups and concurrency-safe upserts solve everyday backend problems cleanly:

**1. Multi-Dimensional Subtotals in One Pass (`ROLLUP` + `GROUPING()`)**
```sql
SELECT
    CASE WHEN GROUPING(region)  = 1 THEN 'ALL REGIONS'  ELSE COALESCE(region, '(Unknown)')  END AS region_label,
    CASE WHEN GROUPING(channel) = 1 THEN 'ALL CHANNELS' ELSE COALESCE(channel, '(Unknown)') END AS channel_label,
    SUM(amount) AS revenue
FROM sales
GROUP BY ROLLUP (region, channel) -- Evaluates (region, channel), (region), and () grand total in 1 scan!
ORDER BY GROUPING(region), region, GROUPING(channel), channel;
```
Notice why `GROUPING(region) = 1` is critical: if a real row in `sales` has `region IS NULL`, `GROUPING(region)` returns `0` for that real data bucket and `1` only for the synthetic subtotal row created by `ROLLUP`!

**2. Concurrency-Safe Upserts (`ON CONFLICT` vs `MERGE`)**
- **`INSERT ... ON CONFLICT (key) DO UPDATE` (PostgreSQL):** Atomic at the storage/index layer! Even if 50 threads simultaneously upsert a brand-new `sku = 'SKU-99'` that didn't exist 1 millisecond ago, PostgreSQL's speculative B-Tree insertion guarantees **zero duplicate key errors**—1 thread inserts and 49 threads atomically switch to updating!
  - *Hidden sequence/bloat trap:* Add **`WHERE` inside `DO UPDATE`** (`WHERE inventory.qty IS DISTINCT FROM EXCLUDED.qty`) so identical no-op replays skip unnecessary MVCC dead-tuple row writes and WAL churn!
- **`MERGE INTO target USING source ON (...)` (Oracle / SQL Server / PostgreSQL 15+, enhanced with `RETURNING` in PG 17!):** Can conditionally `INSERT`, `UPDATE`, **and `DELETE`** in a single multi-action batch statement!
  - *Concurrency warning:* Standard `MERGE` in **PostgreSQL (and SQL Server without `HOLDLOCK`)** is **NOT immune to concurrent `INSERT` race conditions** under `READ COMMITTED` if two transactions simultaneously see `WHEN NOT MATCHED` for the exact same new primary key—one can still fail with a `duplicate key` error! Therefore, **for high-concurrency single-row OLTP upserts in PostgreSQL, prefer `INSERT ... ON CONFLICT`; for batch ETL syncs (`INSERT` + `UPDATE` + `DELETE` from a staging table), use `MERGE`!**

```sql
-- High-concurrency idempotent OLTP Upsert in PostgreSQL with no-op write suppression!
INSERT INTO daily_metrics (metric_date, service_name, error_count, updated_at)
VALUES (CURRENT_DATE, 'checkout-api', 1, NOW())
ON CONFLICT (metric_date, service_name)
DO UPDATE SET
    error_count = daily_metrics.error_count + EXCLUDED.error_count,
    updated_at  = NOW()
RETURNING metric_date, service_name, error_count;
```
*tested: PostgreSQL 17*

**Watch out.** Mentioning that **`ON CONFLICT DO NOTHING / DO UPDATE` still consumes `SERIAL`/`SEQUENCE` values on conflict paths** (leaving harmless gaps in auto-increment IDs) and that **standard `MERGE` can still hit race-condition unique violations on concurrent brand-new keys unlike `ON CONFLICT`** shows deep production experience.

**See also:** [SQ4.1](#sq4-1) · [SQ4.3](#sq4-3) · [SQ8.1](#sq8-1)

**Read more:** [GROUPING SETS, ROLLUP, and CUBE (PostgreSQL Documentation)](https://www.postgresql.org/docs/current/queries-table-expressions.html#QUERIES-GROUPING-SETS)

---

<a id="sq3"></a>

## SQ3 · Indexes and query plans (★★★ Must have)

<a id="sq3-1"></a>

#### SQ3.1 · ★★★ · How do B-Tree indexes work internally, what is the Composite Index Leftmost-Prefix Rule, and when should you use Covering (`INCLUDE`), Partial, Expression, GIN, or BRIN indexes?

> **SHORT ANSWER**
>
> **A B-Tree (`B+Tree`) index stores sorted keys in balanced pages ($O(\log_B N)$ height, usually 3–4 page reads for 100M rows) with doubly-linked leaf pages for fast range scans and `ORDER BY`.** A composite index on `(a, b, c)` sorts first by `a`, then `b`, then `c`: it accelerates predicates on `(a)`, `(a, b)`, and `(a, b, c)`, **stops range/order narrow-down after the first range predicate** (e.g., `WHERE a = 1 AND b > 10 AND c = 5` uses the index order for `a` and `b`, then filters `c = 5` across scanned index entries), and is **useless for `WHERE b = 10` alone** (unless an Index Skip Scan triggers).

**DETAILED ANSWER**

Choosing the exact right index shape—and column ordering—is the single highest-leverage database skill.

**1. Ordering Columns in a Composite B-Tree Index: Equality $\rightarrow$ Sort / Range $\rightarrow$ `INCLUDE`**
Suppose your hot query is:
```sql
SELECT id, amount, recipient_name
FROM transfers
WHERE account_id = $1
  AND status = 'COMPLETED'
  AND created_at >= $2
ORDER BY created_at DESC
LIMIT 20;
```
- **Wrong order `(created_at, account_id, status)`:** Scans *every* user's transfers since `$2` across the entire bank looking for `account_id = $1`!
- **Optimal Covering Index:**
  ```sql
  CREATE INDEX CONCURRENTLY idx_transfers_acct_status_created
  ON transfers (account_id, status, created_at DESC)
  INCLUDE (id, amount, recipient_name);
  ```
  1. **Equality columns first (`account_id, status`):** Jumps straight to the exact slice for `($1, 'COMPLETED')`.
  2. **Range / `ORDER BY` column next (`created_at DESC`):** Entries inside that slice are *already physically sorted* by `created_at DESC`—reads the top 20 entries and **stops immediately** with zero sort step!
  3. **Payload columns in `INCLUDE (...)`:** Stores `id, amount, recipient_name` only in leaf nodes (keeping internal B-Tree branch nodes slim and high fan-out!), enabling an **Index-Only Scan** with **zero random heap table reads**! *(Note: in PostgreSQL, you still need healthy autovacuum maintaining the **Visibility Map** for true 0-heap-fetch Index-Only Scans!)*

**2. Specialized Index Types**
- **Partial Index (`WHERE ...`):** `CREATE INDEX idx_jobs_pending ON jobs (next_run_at) WHERE status = 'PENDING';` If 99.8% of 50M rows are `'DONE'`, this index stays **500x smaller** in RAM, incurs zero write amplification when completed rows update, and stays blazingly fast!
- **Expression / Functional Index:** Wrapping an indexed column in a function (`WHERE LOWER(email) = 'a@b.com'` or `WHERE EXTRACT(YEAR FROM created_at) = 2026`) **breaks sargability** and bypasses a plain `(email)` or `(created_at)` index! Either rewrite the query sargably (`created_at >= '2026-01-01' AND created_at < '2027-01-01'`) or build an expression index `CREATE INDEX idx_users_lower_email ON users (LOWER(email));`.
- **GIN (Generalized Inverted Index):** Maps individual elements inside composite values (`JSONB` keys/paths, `ARRAY` elements, `tsvector` full-text search tokens, `pg_trgm` trigram `ILIKE '%foo%'` substrings!) to posting lists of row TIDs. Slower to update than B-Tree, unbeatable for containment (`payload @> '{"vip":true}'` or `name ILIKE '%kumar%'`).
- **BRIN (Block Range Index):** Stores only `{min, max}` summary metadata per contiguous physical block range (e.g., 128 heap pages). **1,000x smaller than a B-Tree** (~kilobytes instead of gigabytes!) for massive append-only time-series/audit log tables where `created_at` correlates tightly with physical insertion order!

**Watch out.** Every extra index slows down `INSERT`/`DELETE`, blocks **PostgreSQL HOT (Heap-Only Tuple) updates** if any indexed column changes, and consumes precious shared buffer-pool RAM! Periodically audit `pg_stat_user_indexes` (`idx_scan = 0` across full billing cycles across primary *and* read replicas!) and drop unused indexes.

**See also:** [SQ3.2](#sq3-2) · [SQ3.3](#sq3-3) · [SQ4.2](#sq4-2)

**Read more:** [Index Types & Multicolumn Indexes (PostgreSQL 17 Documentation)](https://www.postgresql.org/docs/current/indexes.html)

---

<a id="sq3-2"></a>

#### SQ3.2 · ★★★ · How do you read `EXPLAIN (ANALYZE, BUFFERS)` output, and compare Scan types (`Seq`, `Index`, `Index Only`, `Bitmap`) and Join algorithms (`Nested Loop`, `Hash Join`, `Merge Join`)?

> **SHORT ANSWER**
>
> **Plain `EXPLAIN` only prints the planner's *estimated* cost tree without running the query; `EXPLAIN (ANALYZE, BUFFERS)` *actually executes* the query (wrap write queries in `BEGIN; EXPLAIN ANALYZE ...; ROLLBACK;`!) and compares `estimated rows` vs `actual rows`, loops, memory/disk sorts, and `shared hit` (RAM cache) vs `shared read` (disk/OS I/O) 8KB pages.** Look first for **row-estimate mismatches off by $10\times$–$1000\times$** (which trick the planner into picking a catastrophic `Nested Loop` over 50,000 rows instead of a `Hash Join`), `Rows Removed by Filter` ratios, and `Sort Method: external merge Disk` spills!

**DETAILED ANSWER**

Mastering the 4 Scan nodes and 3 Join algorithms turns slow-query debugging into a systematic science:

**1. The Four Access / Scan Paths**
- **`Seq Scan` (Full Table Scan):** Reads heap pages sequentially. **Not always bad!** If a query fetches `>10–15%` of a table (or a tiny 200-row lookup table), sequential I/O in 1 pass is *much faster* than jumping randomly back and forth between index and heap pages!
- **`Index Scan`:** Traverses B-Tree leaf nodes in key order, fetching each matching row's physical heap page via `ctid` (fast for low row counts `<1–5%` or pre-sorted `LIMIT` queries; suffers random heap I/O if matching rows are scattered across thousands of pages).
- **`Bitmap Index Scan` + `Bitmap Heap Scan`:** The best bridge for medium selectivity (`1%–15%` of rows) or combining **two separate single-column indexes** via `BitmapAnd` / `BitmapOr`! First collects matching page/tuple bits into an in-memory bitmap, **sorts physical page numbers sequentially**, and visits each heap page once in sequential disk order! *(Watch out for `Heap Blocks: exact=1200 lossy=8500`—`lossy` means the bitmap exceeded `work_mem`, degraded to page-level granularity, and had to recheck every row on those pages!)*
- **`Index Only Scan`:** Answers the query completely from index leaf pages (`Heap Fetches: 0` when all touched pages are marked all-visible in PostgreSQL's Visibility Map!).

**2. The Three Physical Join Algorithms**

| Algorithm | Mechanics & Complexity | When the Optimizer Picks It | Red Flag in `EXPLAIN ANALYZE` |
|---|---|---|---|
| **`Nested Loop`** | `for outer_row in A: probe B` ($O(N \cdot \log M)$ with inner index; $O(N \cdot M)$ without!) | Outer input `A` is **tiny** (e.g., 1–100 rows) and inner `B` has an index on the join key! | Planner estimated `rows=2` on outer `A`, actual was `rows=80,000` (`loops=80000` taking 45 seconds!). |
| **`Hash Join`** | Builds in-memory hash table of smaller input `B`, streams larger input `A` probing hash ($O(N + M)$). | Large equi-joins (`a.id = b.a_id`) with unsorted inputs. Workhorse of big analytical joins. | `Batches: 16` (hash table exceeded `work_mem` and spilled temporary batch files to disk!). |
| **`Merge Join`** | Zips two **sorted** streams in lockstep ($O(N + M)$ once sorted). | Both inputs are huge *and already sorted* on the join key via B-Tree indexes (or cheap sort), or non-equi range joins. | Massive external disk `Sort` step immediately below the Merge Join. |

```sql
-- Safe diagnostic workflow in psql / DBeaver:
BEGIN;
EXPLAIN (ANALYZE, BUFFERS, SETTINGS)
SELECT c.name, COUNT(o.id)
FROM customers c
JOIN orders o ON o.customer_id = c.id
WHERE c.country = 'IN' AND o.created_at >= NOW() - INTERVAL '30 days'
GROUP BY c.id, c.name;
ROLLBACK;
```
**Why row estimates go wildly wrong (and how to fix them):**
1. **Stale table statistics** after a massive bulk load/delete $\rightarrow$ Run `ANALYZE table_name;`.
2. **Correlated columns:** Planner multiplies independent probabilities (`P(country='IN') * P(currency='INR') = 0.05 * 0.05 = 0.0025`, underestimating actual `0.05` by $20\times$!) $\rightarrow$ Run `CREATE STATISTICS stats_country_curr (dependencies, ndistinct) ON country, currency FROM orders; ANALYZE orders;`.
3. **Opaque expressions / UDFs** (`WHERE my_func(col) = 1`).

**Watch out.** Never judge query performance purely on wall-clock milliseconds on a warm developer laptop! Always check **`Buffers: shared hit=... read=...`** in `EXPLAIN (ANALYZE, BUFFERS)`: a query touching `shared hit=450,000` (~3.6 GB of 8KB buffer pages!) might run in `300ms` from warm RAM in staging, then take `45 seconds` of disk thrashing under concurrent production cache pressure! Reducing total buffer pages touched is the true metric of query tuning.

**See also:** [SQ3.1](#sq3-1) · [SQ3.3](#sq3-3) · [SQ3.4](#sq3-4)

**Read more:** [Using EXPLAIN (PostgreSQL 17 Documentation)](https://www.postgresql.org/docs/current/using-explain.html)

---

<a id="sq3-3"></a>

#### SQ3.3 · ★★★ · Why does `OFFSET 100000 LIMIT 20` degrade linearly to a crawl, and how does Keyset (Seek / Cursor) Pagination keep page #5,000 sub-millisecond?

> **SHORT ANSWER**
>
> **With `OFFSET 100000 LIMIT 20`, the database still has to fetch, visibility-check, and sort/traverse *all 100,020 rows*, throw away the first 100,000, and return 20 ($O(\text{OFFSET} + \text{LIMIT})$ time)—plus concurrent inserts/deletes cause duplicate or skipped items across pages!** **Keyset (Seek) Pagination** replaces `OFFSET` with a deterministic indexed `WHERE` cursor (`WHERE (created_at, id) < ($last_created_at, $last_id) ORDER BY created_at DESC, id DESC LIMIT 20`), jumping directly into the B-Tree leaf node in **$O(\log N + \text{LIMIT})$ constant sub-millisecond latency** whether on page 1 or page 50,000!

**DETAILED ANSWER**

Every infinite-scroll feed, API export endpoint, and background batch sweep must use Keyset Pagination. Notice the **two non-negotiable correctness rules** for Keyset Pagination:
1. **Deterministic unique tie-breaker (`id`):** Many rows can share the exact same `created_at` microsecond! Sorting only by `ORDER BY created_at DESC` with `WHERE created_at < $last_ts` silently **skips** sibling rows that shared `$last_ts` across the page boundary! Always include a unique column (`id`) in both `ORDER BY` and the tuple predicate.
2. **Matching B-Tree sort direction:** Both columns in the index **must match the exact `ORDER BY` directions** (both `DESC` or both `ASC`) so standard row-value tuple comparison `(a, b) < ($a, $b)` walks a single contiguous index scan!

```sql
-- 1. Create matching composite B-Tree index
CREATE INDEX CONCURRENTLY idx_events_created_id_desc
ON ledger_events (created_at DESC, id DESC);

-- 2. Page 1 (No cursor yet): takes < 0.5 ms
SELECT id, created_at, amount, description
FROM ledger_events
ORDER BY created_at DESC, id DESC
FETCH FIRST 20 ROWS ONLY;
-- Suppose row #20 returned: created_at = '2026-12-24 10:15:00Z', id = 884120

-- 3. Page 2 .. Page 500,000 (Using SQL row-value constructor tuple comparison!): STILL < 0.5 ms!
SELECT id, created_at, amount, description
FROM ledger_events
WHERE (created_at, id) < (TIMESTAMPTZ '2026-12-24 10:15:00Z', 884120)
-- Expands cleanly to: created_at < $ts OR (created_at = $ts AND id < $id), AND uses the B-Tree natively!
ORDER BY created_at DESC, id DESC
FETCH FIRST 20 ROWS ONLY;
```
*tested: PostgreSQL 17 (Note: if sorting mixed directions like `created_at DESC, id ASC`, tuple `<` doesn't match mixed order—write explicit `(created_at < $ts) OR (created_at = $ts AND id > $id)` with index `(created_at DESC, id ASC)`!)*

**Trade-offs of Keyset vs Offset Pagination**
- **Pros of Keyset:** Constant $O(\log N)$ latency at any depth; zero skipped/duplicated rows when new items arrive at the top of the feed; opaque base64 cursor token (`eyJ0cyI6...`) hides raw count scraping.
- **Cons of Keyset:** Cannot jump directly to arbitrary `"Page 47"` (only Next / Previous / First); doesn't display `"Showing Page 3 of 14,892"` (note: running `SELECT COUNT(*)` on 50M rows on every paginated API request is itself an anti-pattern—omit exact total counts or cap at `"1,000+ results"`!).
- **What if Product insists on jumping to Page 47 ("Deferred Join" optimization)?** Paginate **only the indexed `id`s** inside a tight covering-index subquery first, then join back to the wide heap table for just those 20 IDs:
  ```sql
  SELECT e.*
  FROM (
      SELECT id FROM ledger_events ORDER BY created_at DESC, id DESC OFFSET 10000 LIMIT 20
  ) page_ids
  JOIN ledger_events e ON e.id = page_ids.id
  ORDER BY e.created_at DESC, e.id DESC;
  ```

**Watch out.** Mentioning the **Deferred Join optimization** as your pragmatic fallback when UI designs genuinely require arbitrary page-number jumps shows you don't just recite textbook answers—you solve real product constraints.

**See also:** [SQ3.1](#sq3-1) · [SQ3.2](#sq3-2) · [SQ6.5](#sq6-5)

**Read more:** [Row Constructors & Index Ordering (PostgreSQL Documentation)](https://www.postgresql.org/docs/current/sql-expressions.html#SQL-SYNTAX-ROW-CONSTRUCTORS)

---

<a id="sq3-4"></a>

#### SQ3.4 · ★★ · List the classic "Index Killers" (non-sargable predicates) that silently force Full Table Scans even when an index exists.

> **SHORT ANSWER**
>
> **A predicate is SARGable (*Search ARGument ABLE*) only when the indexed column stands bare on one side of a range/equality operator (`col = $1`, `col >= $1`) so the engine can binary-search the B-Tree directly.** Wrapping the column in functions/arithmetic (`DATE(created_at) = ...`, `amount * 1.18 > 100`), leading wildcards (`LIKE '%foo%'`), implicit type-conversion mismatches (`varchar_col = 12345`), unindexed `OR` across different columns, or `<>` / `NOT IN` forces evaluating every row sequentially!

**DETAILED ANSWER**

Keep this checklist in your head whenever reviewing a slow SQL query or PR:

| Anti-Pattern (Breaks Standard B-Tree Index) | Why It Fails | SARGable Rewrite / Fix |
|---|---|---|
| `WHERE DATE(created_at) = '2026-12-24'` | Function transforms `created_at`; B-Tree is sorted on raw timestamp, not `DATE(...)` output. | `WHERE created_at >= '2026-12-24' AND created_at < '2026-12-25'` |
| `WHERE LOWER(email) = 'a@b.com'` | Case folding hides raw character sort order. | Create functional index `ON users (LOWER(email))` or use `citext` / nondeterministic collation. |
| `WHERE price + tax > 500` *(when `tax` is constant `$20`)* | Arithmetic on indexed `price`. | Move math to the constant side: `WHERE price > 500 - 20`! |
| `WHERE phone_varchar = 9876543210` | **Implicit Type Cast Trap!** SQL casts *every row's* `VARCHAR` to numeric (`CAST(phone_varchar AS numeric) = ...`) in MySQL/Oracle (errors or casts in PG), killing the string index! | Always bind matching parameter types: `WHERE phone_varchar = '9876543210'`! |
| `WHERE code LIKE '%XYZ'` or `'%XYZ%'` | Leading `%` has no fixed prefix in alphabetical B-Tree order (`'ABC%'` *does* use a B-Tree under `C` / `varchar_pattern_ops`!). | Suffix `'...%XYZ'`: index `REVERSE(code)`. Substring `'%XYZ%'`: PostgreSQL **`pg_trgm` GIN index**! |
| `WHERE COALESCE(status, 'NEW') = 'NEW'` | Wraps `status` in `COALESCE(...)`. | `WHERE status = 'NEW' OR status IS NULL` (B-Tree indexes *do* store `NULL`s in PostgreSQL; Oracle skips all-`NULL` B-Tree keys!). |
| `WHERE a = 1 OR b = 2` *(with only `(a, b)` composite index)* | Second column `b = 2` cannot binary-search `(a, b)` without `a`. | Separate indexes `(a)` + `(b)` (triggers `BitmapOr`), or rewrite as `SELECT ... WHERE a = 1 UNION SELECT ... WHERE b = 2`! |

**Watch out.** Pay extra attention to the **`LIKE 'ABC%'` PostgreSQL collation gotcha**: in PostgreSQL databases initialized with non-`C` locale collations (like `en_US.UTF-8`), a standard B-Tree `CREATE INDEX ON users (username)` **cannot be used for `LIKE 'anc%'`** unless created with the **`varchar_pattern_ops` / `text_pattern_ops`** operator class (`CREATE INDEX ON users (username text_pattern_ops)`)! Dropping that subtle Postgres detail wows DBA-minded interviewers.

**See also:** [SQ3.1](#sq3-1) · [SQ3.2](#sq3-2) · [SQ8.1](#sq8-1)

**Read more:** [Operator Classes and Pattern Matching Indexes (PostgreSQL Documentation)](https://www.postgresql.org/docs/current/indexes-opclass.html)

---

<a id="sq4"></a>

## SQ4 · Transactions and isolation (★★★ Must have)

<a id="sq4-1"></a>

#### SQ4.1 · ★★★ · Contrast ANSI SQL Isolation Levels with real MVCC implementations—including Lost Update, Write Skew, and Read-Only Anomaly!

> **SHORT ANSWER**
>
> **The 1992 ANSI SQL standard defined isolation levels only via three lock-era phenomena (Dirty Read, Non-Repeatable Read, Phantom Read), completely overlooking modern MVCC Snapshot Isolation anomalies like *Lost Update* and *Write Skew*!** Under **MVCC (*Multi-Version Concurrency Control*)**, readers never block writers and writers never block readers because readers inspect an immutable historical tuple version (`xmin`/`xmax` snapshot in Postgres; Undo Log chain in Oracle/InnoDB). However, under `READ COMMITTED` (and MySQL's `REPEATABLE READ`), two concurrent read-modify-write transactions suffer **Lost Updates**, and even under PostgreSQL's `REPEATABLE READ` (Snapshot Isolation), two transactions updating *disjoint rows* while checking a shared cross-row constraint suffer **Write Skew** unless protected by `SELECT ... FOR UPDATE`, materializing a conflict row, or **`SERIALIZABLE`** (*Serializable Snapshot Isolation — SSI*).

**DETAILED ANSWER**

Walk through **Write Skew** cleanly—it is the single favorite concurrency whiteboard question at top-tier tech and fintech firms:

**The Classic On-Call Doctor Write Skew Scenario**
Invariant: *"At least 1 doctor must remain `on_call = true` for Shift `#50` at all times."* Currently Alice and Bob are both `on_call = true` (`count = 2`).
- **Tx 1 (Alice clicks "Leave Shift")** and **Tx 2 (Bob clicks "Leave Shift")** both run concurrently at **`REPEATABLE READ` (Snapshot Isolation)**:
  1. Tx 1 runs `SELECT COUNT(*) FROM shift_doctors WHERE shift_id = 50 AND on_call = true` $\rightarrow$ sees **`2`** (`>= 2`, safe to leave!).
  2. Tx 2 runs `SELECT COUNT(*) FROM shift_doctors WHERE shift_id = 50 AND on_call = true` $\rightarrow$ also sees **`2`** from its snapshot!
  3. Tx 1 runs `UPDATE shift_doctors SET on_call = false WHERE shift_id = 50 AND doctor = 'Alice'` and **commits**!
  4. Tx 2 runs `UPDATE shift_doctors SET on_call = false WHERE shift_id = 50 AND doctor = 'Bob'` and **commits cleanly without conflict** (because Tx 1 modified *Alice's* row while Tx 2 modified *Bob's* row—zero write-write overlap on the same row!).
- **Result:** **Zero doctors remain on call!** Invariant broken silently!

**Three Ways to Prevent Write Skew**
1. **Lock the read set (`SELECT ... FOR UPDATE`):**
   `SELECT doctor FROM shift_doctors WHERE shift_id = 50 AND on_call = true FOR UPDATE;` locks *both* Alice's and Bob's rows (or lock the parent `shifts` row `WHERE id = 50 FOR UPDATE`—essential when checking emptiness where 0 child rows exist yet to lock!).
2. **Materialize the conflict:** Maintain `on_call_count` with `CHECK (on_call_count >= 1)` directly on the parent `shifts` row so both transactions contend on the single parent row!
3. **`ISOLATION LEVEL SERIALIZABLE` (PostgreSQL SSI):** PostgreSQL tracks `SIReadLock` predicate read dependencies in memory without blocking readers; when Tx 2 tries to commit a `rw-antidependency` cycle against Tx 1, PostgreSQL aborts Tx 2 with **`SQLState 40001 (serialization_failure)`**, which the application retries cleanly! *(Note: Oracle's `ISOLATION LEVEL SERIALIZABLE` is actually pure **Snapshot Isolation**, NOT true serializable—Oracle does NOT detect Write Skew automatically without `FOR UPDATE`! See [SQ8.2](#sq8-2)).*

**Watch out.** Whenever you enable `REPEATABLE READ` (in PostgreSQL) or `SERIALIZABLE`, **your application MUST implement an automatic transaction retry loop on `SQLState 40001`**! Without retries, concurrent contention turns directly into user-facing 500 errors.

**See also:** [SQ4.2](#sq4-2) · [SQ4.3](#sq4-3) · [SQ8.2](#sq8-2)

**Read more:** [Transaction Isolation & Serializable Snapshot Isolation (PostgreSQL 17 Documentation)](https://www.postgresql.org/docs/current/transaction-iso.html)

---

<a id="sq4-2"></a>

#### SQ4.2 · ★★★ · How does PostgreSQL MVCC tuple versioning (`xmin`/`xmax`, `VACUUM`, Table Bloat, Transaction ID Wraparound) differ from Oracle/MySQL Undo Logs?

> **SHORT ANSWER**
>
> **PostgreSQL uses *append-only heap MVCC*: an `UPDATE` physically marks the old row version expired (`xmax = current_xid`) and writes a *brand-new full copy of the row* (`xmin = current_xid`) right into the heap table (requiring every index to point to the new tuple unless a same-page HOT update applies!).** Once no active snapshot can see old dead tuples, background **`autovacuum`** reclaims that dead space for future reuse (*without* shrinking OS file size unless `VACUUM FULL` or `pg_repack` runs) and **freezes old 32-bit `xmin` transaction IDs** to prevent catastrophic **Transaction ID Wraparound shutdowns**! By contrast, **Oracle and MySQL InnoDB** overwrite rows *in-place* (or primary key index leaf) and write *before-image deltas* to a separate **Undo Tablespace / Rollback Segment**—avoiding heap table bloat and index write amplification on updates, at the cost of `ORA-01555: snapshot too old` if long-running analytical queries outlive recycled Undo segments!

**DETAILED ANSWER**

Understanding storage-engine MVCC mechanics explains *why* certain workloads choke PostgreSQL while others trip Oracle/MySQL:

| MVCC Aspect | PostgreSQL (`xmin`/`xmax` Heap Versions) | Oracle / MySQL InnoDB (In-Place + Undo Log) |
|---|---|---|
| **How `UPDATE` Works** | Appends full **new tuple** (`DELETE` + `INSERT` under the hood!). Updates **all indexes** unless **HOT** (*Heap-Only Tuple*) applies! | Modifies non-indexed columns in-place; writes old delta to separate **Undo Log** pointer chain. Secondary indexes untouched if their keys didn't change! |
| **`ROLLBACK` Cost** | **Instant $O(1)$!** Just marks `xid` aborted in `pg_xact` commit log; dead tuples cleaned lazily later! | **Proportional to rows changed!** Must replay Undo Log backwards to restore physical pages before transaction ends! |
| **Long-Running Idle Transaction (`idle in transaction`)** | Holds `OldestXmin` pinned back in time $\rightarrow$ **`autovacuum` cannot reclaim ANY dead tuples across the entire DB**, causing massive **Table & Index Bloat**! | Long-running query reconstructing old versions from overwritten Undo segments fails with **`ORA-01555: snapshot too old`**! |
| **HOT Update Conditions (Postgres superpower!)** | Zero index updates *only if*: **(1)** NO indexed column was modified, AND **(2)** free space exists on the **exact same 8KB heap page** (`fillfactor = 80` reserves 20% headroom on hot-update tables!). | Native behavior for any non-key column update. |

**Preventing PostgreSQL Autovacuum & XID Wraparound Disasters in Production**
1. **Never leave transactions `idle in transaction`:** Set `idle_in_transaction_session_timeout = '30s'` so a hung microservice thread holding an open transaction while waiting on a broken HTTP webhook gets killed before freezing autovacuum!
2. **Tune Autovacuum per hot table:** Default `autovacuum_vacuum_scale_factor = 0.2` waits until **20% of a table** is dead—on a 100M-row table, that waits for **20 million dead rows** before vacuuming! Override on large write-heavy tables:
   `ALTER TABLE orders SET (autovacuum_vacuum_scale_factor = 0.01, autovacuum_vacuum_cost_limit = 2000);`
3. **Avoid `VACUUM FULL` during live traffic:** Plain `VACUUM` runs **online without blocking reads or writes**; `VACUUM FULL` acquires an **`ACCESS EXCLUSIVE` lock** (blocking even `SELECT`s!) while rewriting the entire table. Use online **`pg_repack`** if emergency bloat compaction is ever needed.

**Watch out.** Explaining **HOT (Heap-Only Tuple) updates + `fillfactor`** and why **`autovacuum_vacuum_scale_factor = 0.2` starves 100M-row tables** proves genuine production PostgreSQL operational maturity.

**See also:** [SQ3.1](#sq3-1) · [SQ4.1](#sq4-1) · [SQ8.2](#sq8-2)

**Read more:** [Routine Vacuuming & MVCC Internals (PostgreSQL 17 Documentation)](https://www.postgresql.org/docs/current/routine-vacuuming.html)

---

<a id="sq4-3"></a>

#### SQ4.3 · ★★★ · Explain Row/Table Lock modes (`FOR UPDATE`, `FOR NO KEY UPDATE`, `SKIP LOCKED`), Advisory Locks, and Deadlock anatomy.

> **SHORT ANSWER**
>
> **Deadlocks occur when Tx 1 holds Lock A and waits for Lock B while Tx 2 holds Lock B and waits for Lock A; the DB lock manager detects the wait-for graph cycle (after `deadlock_timeout`, e.g., `1s` in Postgres) and aborts one victim transaction while letting the other proceed.** Prevent deadlocks by locking rows in deterministic sorted ID order, indexing all foreign keys, keeping transactions millisecond-short, and preferring weaker row locks (`FOR NO KEY UPDATE`) or `FOR UPDATE SKIP LOCKED` / application-level `pg_try_advisory_xact_lock` when coordinating work!

**DETAILED ANSWER**

Here are three lock nuances that frequently trip up production systems:

**1. Why Unindexed Foreign Keys Cause Surprise Deadlocks & Lock Contention**
Suppose `order_items.order_id REFERENCES orders(id)` has **no index on `order_items(order_id)`** (databases automatically index Primary/Unique keys, **NEVER Foreign Keys**!):
- **Delete/PK-update scan disaster:** Deleting 1 row from `orders` forces a **Full Table Scan of `order_items`** checking for child rows! (In Oracle, deleting or updating a parent PK with an unindexed child FK even escalates to a **full table lock on the child table**, causing instant deadlocks across concurrent threads!).
- **`FOR UPDATE` vs `FOR NO KEY UPDATE` in PostgreSQL:**
  - Inserting a child `order_items` row acquires a lightweight `FOR KEY SHARE` lock on the referenced parent `orders` row to ensure the parent isn't deleted mid-transaction.
  - If another thread runs `SELECT * FROM orders WHERE id = 10 FOR UPDATE`, **`FOR UPDATE` blocks concurrent child `order_items` inserts** because `FOR UPDATE` assumes you might change the primary key!
  - If you only plan to update non-key columns (`orders.status`), use **`FOR NO KEY UPDATE`** (which is also what plain `UPDATE orders SET status = ...` acquires automatically!)—allowing concurrent child inserts to proceed with **zero blocking**!

**2. PostgreSQL Transaction-Scoped Advisory Locks (`pg_advisory_xact_lock`)**
What if you want to serialize concurrent operations for User `#42` (e.g., preventing duplicate webhook creation when **zero rows exist yet in the table to `SELECT ... FOR UPDATE`**)?
```sql
BEGIN;
-- Acquires an ultra-fast in-memory mutex keyed by (namespace_int, user_id_int),
-- automatically released when COMMIT or ROLLBACK finishes (safe with PgBouncer transaction pooling!)
SELECT pg_advisory_xact_lock(1001, 42);

-- Now guaranteed serialized for user 42 even when 0 rows exist yet!
INSERT INTO subscriptions (user_id, plan)
SELECT 42, 'PRO'
WHERE NOT EXISTS (SELECT 1 FROM subscriptions WHERE user_id = 42 AND active = true);
COMMIT;
```
*(Critical rule: Always use transaction-scoped **`pg_advisory_xact_lock`**, NEVER session-scoped `pg_advisory_lock`, if your app sits behind connection poolers like HikariCP or PgBouncer—if an exception skips `pg_advisory_unlock`, a session lock stays leaked on the pooled connection forever!)*

**Watch out.** Immediately pointing out that **relational databases do NOT auto-index Foreign Key columns** (unlike Primary and `UNIQUE` keys) and explaining both the `DELETE` full-scan penalty and lock contention penalty is one of the highest-ROI database facts you can know.

**See also:** [SQ4.1](#sq4-1) · [SQ5.1](#sq5-1) · [SQ5.3](#sq5-3)

**Read more:** [Explicit Locking & Advisory Locks (PostgreSQL 17 Documentation)](https://www.postgresql.org/docs/current/explicit-locking.html)

---

<a id="sq5"></a>

## SQ5 · Schema design and migrations (★★★ Must have)

<a id="sq5-1"></a>

#### SQ5.1 · ★★★ · Walk through Normalization (`1NF` $\rightarrow$ `2NF` $\rightarrow$ `3NF` / `BCNF`), Strategic Denormalization, and Data Type pitfalls (`FLOAT` for money, `TIMESTAMP` vs `TIMESTAMPTZ`).

> **SHORT ANSWER**
>
> **Normalize OLTP schemas to `3NF`/`BCNF` ("every non-key attribute must provide a fact about the key (`1NF` atomic), the *whole* key (`2NF`), and *nothing but* the key (`3NF`)") so facts live in one place without update/insert/delete anomalies—then denormalize *deliberately* only for measured read bottlenecks or immutable point-in-time historical snapshots (like copying `unit_price_at_purchase` onto `order_items`!).** Never store money in IEEE-754 `FLOAT`/`DOUBLE PRECISION` (binary rounding makes `0.1 + 0.2 != 0.3`; use exact `NUMERIC(19, 4)` or `BIGINT` minor currency units), and always store event instants in **`TIMESTAMPTZ`** (`TIMESTAMP WITH TIME ZONE`, normalized to UTC)!

**DETAILED ANSWER**

**1. Practical `1NF` $\rightarrow$ `BCNF` Cheat Sheet + Legitimate Denormalization**
- **`1NF` Violation:** Storing `"SKU-1,SKU-2,SKU-3"` comma-separated in a `VARCHAR` column (impossible to enforce FKs, index individual items, or aggregate cleanly).
- **`2NF` Violation (Partial Dependency on Composite PK):** In `order_items(order_id, product_id, qty, product_name)`, `product_name` depends *only* on `product_id`, not on `(order_id, product_id)`. Renaming a product requires updating 50,000 `order_items` rows!
- **`3NF` Violation (Transitive Dependency):** In `orders(id, customer_id, customer_city)`, `customer_city` depends on `customer_id`, not `orders.id`. *(Wait—storing `shipping_city` on `orders` is **NOT** a 3NF violation! `shipping_city` is an immutable historical attribute of that specific order, even if the customer moves cities next year!)*
- **Deliberate Denormalization Tools:** **Materialized Views** (`REFRESH MATERIALIZED VIEW CONCURRENTLY mv_daily_sales`—requires a unique index on the MV so refreshes don't lock readers!), Postgres `GENERATED ALWAYS AS (...) STORED` computed columns, or read-model projections updated asynchronously via CDC/events.

**2. Production Data Type Traps**

| Domain Concept | Broken Type Choice | Production-Grade Choice & Why |
|---|---|---|
| **Money / Ledger Amounts** | `FLOAT` / `REAL` / `DOUBLE PRECISION` | **`NUMERIC(19, 4)`** or **`BIGINT` minor units (paise/cents)** + ISO `CHAR(3)`/`TEXT` currency column! Floating-point drift breaks balance reconciliation (`SUM(debits) <> SUM(credits)`). |
| **Event Timestamps** | `TIMESTAMP` (without time zone) | **`TIMESTAMPTZ`**! Stores compact 8-byte UTC epoch microseconds internally and converts cleanly on display; bare `TIMESTAMP` drops offset context and breaks across DST transitions or multi-region pods. *(Exception: future local calendar wall-time appointments like "9:00 AM local time in `Europe/Berlin`" if governments change future DST rules—store wall time + explicit IANA timezone string!)* |
| **Strings in Postgres** | `CHAR(50)` (pads trailing spaces, wastes CPU/RAM!) | **`TEXT`** (with `CHECK (char_length(col) <= 255)`) or `VARCHAR(255)`. In PostgreSQL, `TEXT` and `VARCHAR(n)` share identical storage (`varlena`); altering a `CHECK` constraint avoids strict catalog view dependency headaches! |
| **Primary Keys** | `INT` (32-bit overflows at `2,147,483,647`!) | **`BIGINT` (`GENERATED ALWAYS AS IDENTITY`)** or **UUIDv7** (16-byte binary `UUID` type, **never** `VARCHAR(36)` string which takes 2.3x more space and slower comparisons!). |

**Watch out.** Mentioning **`INT` primary key exhaustion at 2.14 billion rows** (including sequence numbers consumed by rolled-back transactions and `ON CONFLICT` retries!) and **`UUID` native 16-byte binary column vs `VARCHAR(36)`** immediately signals real high-scale schema design experience.

**See also:** [SQ3.1](#sq3-1) · [SQ5.2](#sq5-2) · [SQ5.3](#sq5-3)

**Read more:** [Data Types: Monetary, Numeric, Date/Time & UUID (PostgreSQL 17 Documentation)](https://www.postgresql.org/docs/current/datatype.html)

---

<a id="sq5-2"></a>

#### SQ5.2 · ★★★ · How do you execute Zero-Downtime Schema Migrations (Expand-and-Contract) without taking Down Production via DDL Lock Queues?

> **SHORT ANSWER**
>
> **In rolling Kubernetes deployments, old pods (`v1`) and new pods (`v2`) run simultaneously against the same database, so every schema change must be backwards-compatible using the *Expand $\rightarrow$ Dual-Write/Backfill $\rightarrow$ Switch Reads $\rightarrow$ Contract* pattern across separate deploys!** Even instant metadata `ALTER TABLE` commands acquire a brief **`ACCESS EXCLUSIVE` lock**: if a slow 20-second reporting query holds `ACCESS SHARE` on `orders`, `ALTER TABLE orders` waits in the lock queue—and **every new incoming `SELECT` or `INSERT` on `orders` piles up *behind* the waiting `ALTER TABLE`**, taking down the entire API in seconds unless you set a tight **`SET lock_timeout = '2s'`**!

**DETAILED ANSWER**

Memorize both the **Lock-Queue Pile-Up Trap** and the **PostgreSQL Safe DDL Playbook**—this is a staple Staff/Senior Backend interview topic:

**1. The Fatal DDL Lock-Queue Pile-Up**
```text
t=0s:  Long analytics SELECT starts on 'orders' (holds lightweight ACCESS SHARE lock for 25s)
t=2s:  Flyway runs 'ALTER TABLE orders ADD COLUMN notes TEXT;' (requests ACCESS EXCLUSIVE -> BLOCKED by t=0s!)
t=2.1s: 5,000 normal checkout SELECT/INSERT requests arrive -> QUEUED BEHIND waiting ACCESS EXCLUSIVE!
t=4s:  HikariCP connection pools saturate across all 40 pods -> Total 503 outage!
```
**Universal Guardrail:** Every production DDL migration script **must** begin with `SET LOCAL lock_timeout = '2s';` (with fast retry backoff)! Better for a deploy job to retry 3 times than to freeze 5,000 live customer transactions!

**2. Zero-Downtime PostgreSQL DDL Cheat Sheet**

| Migration Goal | Unsafe Command (Outage!) | Zero-Downtime Production Pattern |
|---|---|---|
| **Add an Index** | `CREATE INDEX ...` *(blocks all `INSERT`/`UPDATE`/`DELETE` for minutes!)* | **`CREATE INDEX CONCURRENTLY ...`** *(runs outside a transaction block; zero write blocking! Check `pg_index.indisvalid` afterwards in case it failed mid-build).* |
| **Add Column with Default** | *(Safe & instant metadata-only in **Postgres 11+** for non-volatile defaults like `'ACTIVE'` or `0`! Unsafe only for volatile expressions depending on old engines).* | `ALTER TABLE t ADD COLUMN status TEXT DEFAULT 'ACTIVE';` *(Instant in PG 11+ without rewriting table!).* |
| **Add `NOT NULL` Constraint** | `ALTER TABLE t ALTER COLUMN c SET NOT NULL;` *(Full table scan under `ACCESS EXCLUSIVE` lock!)* | **1)** `ALTER TABLE t ADD CONSTRAINT ck_c_nn CHECK (c IS NOT NULL) NOT VALID;` *(Instant! Enforces on new writes immediately without scanning existing rows!)*<br>**2)** Backfill existing `NULL`s in small throttled batches (`LIMIT 5000` + `COMMIT`).<br>**3)** `ALTER TABLE t VALIDATE CONSTRAINT ck_c_nn;` *(Scans online under `SHARE UPDATE EXCLUSIVE`—does NOT block reads or writes!)*<br>**4)** In PG 12+, `SET NOT NULL` now skips the scan instantly because a validated `CHECK (c IS NOT NULL)` already proves it! |
| **Add Foreign Key** | `ALTER TABLE child ADD CONSTRAINT fk ...;` *(Locks both tables during validation scan!)* | **`ADD CONSTRAINT fk ... NOT VALID;`** followed by **`VALIDATE CONSTRAINT fk;`**! |
| **Rename / Drop Column** | `ALTER TABLE t RENAME COLUMN a TO b;` *(Instantly breaks running `v1` pods during rolling deploy!)* | **Expand-Contract across 3 deploys:**<br>1. Add new column `b` + trigger/app dual-write (`a` and `b`) + chunked backfill.<br>2. Deploy `v2` reading only `b` (stop referencing `a`; never use `SELECT *` in app code!).<br>3. Drop column `a` in a later cleanup deploy. |

**Watch out.** Note that Flyway wraps migrations in a single SQL transaction by default, whereas PostgreSQL's `CREATE INDEX CONCURRENTLY` **cannot run inside a transaction block** (`ERROR: CREATE INDEX CONCURRENTLY cannot run inside a transaction block`). In Flyway, configure `executeInTransaction=false` in the script's `.sql.conf` file for concurrent index builds!

**See also:** [SQ4.2](#sq4-2) · [SQ4.3](#sq4-3) · [SQ5.3](#sq5-3)

**Read more:** [ALTER TABLE Locking & NOT VALID Constraints (PostgreSQL 17 Documentation)](https://www.postgresql.org/docs/current/sql-altertable.html)

---

<a id="sq5-3"></a>

#### SQ5.3 · ★★ · When should you Partition a table (Range, List, Hash) vs Shard across nodes—and why doesn't Partitioning automatically speed up queries?

> **SHORT ANSWER**
>
> **Declarative Table Partitioning splits one logical table into smaller physical child tables *on the same database server* (`PARTITION BY RANGE (created_at)`), primarily solving lifecycle/operational bottlenecks: dropping 90-day-old data via `DETACH / DROP PARTITION` takes **milliseconds with zero dead-tuple bloat** instead of a 4-hour `DELETE` + `VACUUM`, and keeps active working-set B-Tree indexes small enough to fit in RAM!** Partitioning *slows down* queries that forget the **partition key** in their `WHERE` clause (forcing the engine to probe all 365 partition indexes instead of 1!). **Horizontal Sharding** splits data across *independent physical database servers* when write IOPS, CPU, or storage exceeds a single vertical primary—trading massive scale for lost cross-shard ACID joins and foreign keys.

**DETAILED ANSWER**

Many candidates jump prematurely to "let's shard the database!" at 50 million rows—when a single modern PostgreSQL instance easily handles **billions of rows and 20,000+ TPS** with proper indexing, connection pooling (PgBouncer), read replicas, and range partitioning!

**1. Declarative Time-Series Range Partitioning Example**
```sql
CREATE TABLE audit_events (
    id          BIGINT GENERATED ALWAYS AS IDENTITY,
    tenant_id   TEXT        NOT NULL,
    created_at  TIMESTAMPTZ NOT NULL,
    payload     JSONB       NOT NULL,
    -- RULE: Every PRIMARY KEY or UNIQUE constraint on a partitioned table MUST include the partition key!
    PRIMARY KEY (created_at, id)
) PARTITION BY RANGE (created_at);

CREATE TABLE audit_events_2026_12 PARTITION OF audit_events
    FOR VALUES FROM ('2026-12-01 00:00:00+00') TO ('2027-01-01 00:00:00+00');

-- Fast instant retention purge (Zero WAL storm, zero dead tuples, zero autovacuum spike!):
ALTER TABLE audit_events DETACH PARTITION audit_events_2025_12 CONCURRENTLY;
DROP TABLE audit_events_2025_12;
```

**Crucial Partitioning Constraints & Pitfalls**
1. **Unique constraints must include the partition key:** PostgreSQL does not maintain a single global B-Tree across partitions (each partition owns its local index). Therefore, you cannot enforce global `UNIQUE(id)` alone across `RANGE(created_at)` partitions—only `UNIQUE(created_at, id)`!
2. **Partition Pruning requirement:** Always include `WHERE created_at >= ... AND created_at < ...` so **Partition Pruning** touches 1–2 partitions. A query filtering *only* `WHERE id = 99412` without `created_at` must probe the index of **every single partition**!
3. **Keep partition count sane (`10s` to low `100s`, NOT `20,000`):** Over-partitioning (e.g., partitioning by day across 15 years $\times$ sub-partitioning by 50 regions = 270,000 partitions!) explodes query planning time, catalog memory per connection, and file descriptors! Monthly or weekly partitions hit the sweet spot.

**2. Progression Ladder Before Horizontal Sharding**
1. Query & Index optimization + DTO projections + Keyset pagination.
2. Connection pooling (`PgBouncer` in transaction mode so 2,000 app threads share 80 DB backend processes cleanly) + Read Replicas + Caching (`Redis`/`Caffeine`).
3. Vertical scaling (NVMe SSDs, RAM big enough to hold active indexes) + Declarative Partitioning / cold archival to S3 Parquet.
4. Functional Domain Split (extracting high-volume `telemetry` DB out of core `billing` DB).
5. **Horizontal Sharding** (`Citus`, `Vitess`, or application-routed consistent-hashed tenant shards—always pick a **Shard Key** like `tenant_id` or `customer_id` that co-locates 99% of joins inside a single shard and avoids hot-spot monotonic keys!).

**Watch out.** Giving that **5-rung scaling ladder before proposing Sharding**—and noting the PostgreSQL rule that **`PRIMARY KEY` / `UNIQUE` constraints must include the partition key**—demonstrates grounded, battle-tested architectural judgment.

**See also:** [SQ3.1](#sq3-1) · [SQ4.2](#sq4-2) · [SQ7.1](#sq7-1)

**Read more:** [Table Partitioning Best Practices (PostgreSQL 17 Documentation)](https://www.postgresql.org/docs/current/ddl-partitioning.html)

---

<a id="sq6"></a>

## SQ6 · Fifty practice problems (★★★ Must have)

All **50 classic SQL interview coding problems** below run against the unified 5-table e-commerce & HR schema right below (`departments`, `employees`, `customers`, `orders`, `order_items`) in PostgreSQL 17 (with standard ANSI SQL compatible across modern engines). Try writing each query before reading the short strategy and detailed SQL solution!

```sql
-- Reference Schema for Problems #1 through #50:
CREATE TABLE departments (
    id      BIGINT PRIMARY KEY,
    name    TEXT NOT NULL
);
CREATE TABLE employees (
    id          BIGINT PRIMARY KEY,
    name        TEXT NOT NULL,
    dept_id     BIGINT REFERENCES departments(id),
    manager_id  BIGINT REFERENCES employees(id),
    salary      NUMERIC(12,2) NOT NULL,
    hire_date   DATE NOT NULL
);
CREATE TABLE customers (
    id          BIGINT PRIMARY KEY,
    name        TEXT NOT NULL,
    email       TEXT,
    country     TEXT NOT NULL,
    signup_date DATE NOT NULL
);
CREATE TABLE orders (
    id          BIGINT PRIMARY KEY,
    customer_id BIGINT NOT NULL REFERENCES customers(id),
    status      TEXT NOT NULL, -- 'PAID', 'PENDING', 'REFUNDED', 'CANCELLED'
    total       NUMERIC(12,2) NOT NULL,
    created_at  TIMESTAMPTZ NOT NULL
);
CREATE TABLE order_items (
    id          BIGINT PRIMARY KEY,
    order_id    BIGINT NOT NULL REFERENCES orders(id),
    sku         TEXT NOT NULL,
    category    TEXT NOT NULL,
    qty         INT NOT NULL,
    unit_price  NUMERIC(12,2) NOT NULL
);
```

---

<a id="sq6-1"></a>

#### SQ6.1 · ★★★ · Problems #01–#10: Joins, Anti-Joins, Self-Joins, and Conditional Aggregations

> **SHORT ANSWER**
>
> **Core patterns for #01–#10:** Use `NOT EXISTS` for null-safe anti-joins ("never ordered"), self-joins on `employees e JOIN employees m ON e.manager_id = m.id` for employee-vs-manager comparisons, `HAVING COUNT(DISTINCT ...) = (...)` for relational division ("bought every category"), and `FILTER (WHERE ...)` / `CASE WHEN` for single-pass conditional pivots and ratios.

**DETAILED ANSWER**

```sql
-- #01. Second highest distinct salary across the company (return NULL if < 2 distinct salaries exist!)
SELECT (
    SELECT DISTINCT salary
    FROM employees
    ORDER BY salary DESC
    OFFSET 1 FETCH FIRST 1 ROW ONLY
) AS second_highest_salary;

-- #02. Employees who earn strictly MORE than their direct manager
SELECT e.id, e.name AS employee, e.salary, m.name AS manager, m.salary AS manager_salary
FROM employees e
JOIN employees m ON e.manager_id = m.id
WHERE e.salary > m.salary;

-- #03. Customers who have NEVER placed any order (Null-safe Anti-Join)
SELECT c.id, c.name
FROM customers c
WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.id);

-- #04. Customers who placed orders in 2025, ONLY to churn completely in 2026 (0 orders in 2026)
SELECT c.id, c.name
FROM customers c
WHERE EXISTS (
    SELECT 1 FROM orders o
    WHERE o.customer_id = c.id
      AND o.created_at >= '2025-01-01' AND o.created_at < '2026-01-01'
)
AND NOT EXISTS (
    SELECT 1 FROM orders o
    WHERE o.customer_id = c.id
      AND o.created_at >= '2026-01-01' AND o.created_at < '2027-01-01'
);

-- #05. Duplicate customer emails (case-insensitive) and how many accounts share each
SELECT LOWER(email) AS norm_email, COUNT(*) AS account_count, ARRAY_AGG(id ORDER BY id) AS customer_ids
FROM customers
WHERE email IS NOT NULL
GROUP BY LOWER(email)
HAVING COUNT(*) > 1;

-- #06. Departments including empty ones, showing employee count and total payroll (0 instead of NULL!)
SELECT d.id, d.name, COUNT(e.id) AS headcount, COALESCE(SUM(e.salary), 0) AS total_payroll
FROM departments d
LEFT JOIN employees e ON e.dept_id = d.id
GROUP BY d.id, d.name;

-- #07. Managers with at least 5 direct reports
SELECT m.id, m.name, COUNT(e.id) AS direct_reports
FROM employees m
JOIN employees e ON e.manager_id = m.id
GROUP BY m.id, m.name
HAVING COUNT(e.id) >= 5;

-- #08. Relational Division: Customers who bought items from EVERY distinct product category in order_items!
SELECT o.customer_id
FROM orders o
JOIN order_items oi ON oi.order_id = o.id
WHERE o.status = 'PAID'
GROUP BY o.customer_id
HAVING COUNT(DISTINCT oi.category) = (SELECT COUNT(DISTINCT category) FROM order_items);

-- #09. Customers who bought 'SKU-LAPTOP' AND 'SKU-MOUSE', but NEVER bought 'SKU-WARRANTY'
SELECT o.customer_id
FROM orders o
JOIN order_items oi ON oi.order_id = o.id
WHERE o.status = 'PAID'
GROUP BY o.customer_id
HAVING COUNT(*) FILTER (WHERE oi.sku = 'SKU-LAPTOP')   > 0
   AND COUNT(*) FILTER (WHERE oi.sku = 'SKU-MOUSE')    > 0
   AND COUNT(*) FILTER (WHERE oi.sku = 'SKU-WARRANTY') = 0;

-- #10. Monthly order status pivot + Refund Rate % (safe against 0-order division!)
SELECT
    DATE_TRUNC('month', created_at)::date AS month,
    COUNT(*) FILTER (WHERE status = 'PAID')     AS paid_cnt,
    COUNT(*) FILTER (WHERE status = 'REFUNDED') AS refunded_cnt,
    ROUND(100.0 * COUNT(*) FILTER (WHERE status = 'REFUNDED') / NULLIF(COUNT(*), 0), 2) AS refund_pct
FROM orders
GROUP BY 1
ORDER BY 1;
```
*tested: PostgreSQL 17*

**Watch out.** In **Problem #01**, wrapping the inner `SELECT DISTINCT ...` inside an outer scalar `SELECT (...)` guarantees the query returns a **1-row `NULL`** instead of an **empty 0-row result set** when the `employees` table has only 1 unique salary—a classic LeetCode / HackerRank edge case (`#176 Second Highest Salary`)!

**See also:** [SQ1.2](#sq1-2) · [SQ1.3](#sq1-3) · [SQ1.4](#sq1-4)

---

<a id="sq6-2"></a>

#### SQ6.2 · ★★★ · Problems #11–#20: Ranking, Top-N per Group, Percentiles, Medians, and Pareto Cumulative Sums

> **SHORT ANSWER**
>
> **Core patterns for #11–#20:** Use `DENSE_RANK()` when ties for Top-$N$ distinct values must all be returned (vs `ROW_NUMBER()` when picking exactly $N$ rows), `ROWS BETWEEN ...` for deterministic moving averages and cumulative sums, `PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY ...)` for exact medians, and `SUM(rev) OVER (ORDER BY rev DESC) / SUM(rev) OVER ()` for 80/20 Pareto curves.

**DETAILED ANSWER**

```sql
-- #11. Top 3 highest DISTINCT salaries per department (keeps all tied employees at ranks 1..3!)
WITH ranked AS (
    SELECT d.name AS dept, e.name AS employee, e.salary,
           DENSE_RANK() OVER (PARTITION BY e.dept_id ORDER BY e.salary DESC) AS rnk
    FROM employees e
    JOIN departments d ON d.id = e.dept_id
)
SELECT dept, employee, salary, rnk
FROM ranked
WHERE rnk <= 3
ORDER BY dept, rnk, employee;

-- #12. Latest single order (id, total, created_at) per customer (deterministic tie-break on id DESC)
WITH latest AS (
    SELECT o.*,
           ROW_NUMBER() OVER (PARTITION BY o.customer_id ORDER BY o.created_at DESC, o.id DESC) AS rn
    FROM orders o
)
SELECT customer_id, id AS latest_order_id, total, created_at
FROM latest
WHERE rn = 1;

-- #13. Running cumulative revenue per customer ordered chronologically
SELECT
    customer_id, id AS order_id, created_at, total,
    SUM(total) OVER (
        PARTITION BY customer_id
        ORDER BY created_at, id
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS lifetime_spend_to_date
FROM orders
WHERE status = 'PAID';

-- #14. 7-day rolling average daily revenue (including zero-order calendar days via generate_series!)
WITH daily AS (
    SELECT d::date AS day, COALESCE(SUM(o.total), 0) AS rev
    FROM generate_series(DATE '2026-01-01', DATE '2026-03-31', INTERVAL '1 day') AS g(d)
    LEFT JOIN orders o
           ON o.created_at >= g.d AND o.created_at < g.d + INTERVAL '1 day'
          AND o.status = 'PAID'
    GROUP BY d::date
)
SELECT day, rev,
       ROUND(AVG(rev) OVER (ORDER BY day ROWS BETWEEN 6 PRECEDING AND CURRENT ROW), 2) AS rolling_7d_avg
FROM daily
ORDER BY day;

-- #15. Month-over-Month (MoM) revenue growth %
WITH monthly AS (
    SELECT DATE_TRUNC('month', created_at)::date AS m, SUM(total) AS rev
    FROM orders
    WHERE status = 'PAID'
    GROUP BY 1
)
SELECT m, rev,
       LAG(rev) OVER (ORDER BY m) AS prev_month_rev,
       ROUND(100.0 * (rev - LAG(rev) OVER (ORDER BY m)) / NULLIF(LAG(rev) OVER (ORDER BY m), 0), 2) AS mom_pct
FROM monthly
ORDER BY m;

-- #16. Exact Median salary per department (Standard SQL ordered-set aggregate)
SELECT dept_id,
       PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY salary) AS median_salary
FROM employees
GROUP BY dept_id;

-- #17. Median salary per department WITHOUT PERCENTILE_CONT (Pure Window Function trick!)
WITH numbered AS (
    SELECT dept_id, salary,
           ROW_NUMBER() OVER (PARTITION BY dept_id ORDER BY salary, id) AS rn,
           COUNT(*)     OVER (PARTITION BY dept_id)                     AS cnt
    FROM employees
)
SELECT dept_id, AVG(salary) AS median_salary
FROM numbered
WHERE rn IN ((cnt + 1) / 2, (cnt + 2) / 2) -- Works identically for odd (cnt=5 -> 3,3) and even (cnt=6 -> 3,4)!
GROUP BY dept_id;

-- #18. Salary quartiles / deciles across the company + % of department payroll each employee represents
SELECT id, name, dept_id, salary,
       NTILE(4) OVER (ORDER BY salary DESC) AS salary_quartile,
       ROUND(100.0 * salary / SUM(salary) OVER (PARTITION BY dept_id), 2) AS pct_of_dept_payroll
FROM employees;

-- #19. Pareto 80/20 Rule: Minimal set of top SKUs generating up to/crossing the first 80% of total revenue!
WITH sku_rev AS (
    SELECT oi.sku, SUM(oi.qty * oi.unit_price) AS rev
    FROM order_items oi
    JOIN orders o ON o.id = oi.order_id
    WHERE o.status = 'PAID'
    GROUP BY oi.sku
),
pareto AS (
    SELECT sku, rev,
           SUM(rev) OVER (ORDER BY rev DESC, sku ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING) AS prev_cum_rev,
           SUM(rev) OVER () AS grand_total
    FROM sku_rev
)
SELECT sku, rev
FROM pareto
WHERE COALESCE(prev_cum_rev, 0) < 0.80 * grand_total
ORDER BY rev DESC;

-- #20. Difference between each customer's FIRST order amount and MOST RECENT order amount
SELECT DISTINCT
    customer_id,
    FIRST_VALUE(total) OVER w_asc  AS first_order_total,
    FIRST_VALUE(total) OVER w_desc AS latest_order_total,
    FIRST_VALUE(total) OVER w_desc - FIRST_VALUE(total) OVER w_asc AS delta
FROM orders
WHERE status = 'PAID'
WINDOW w_asc  AS (PARTITION BY customer_id ORDER BY created_at ASC,  id ASC),
       w_desc AS (PARTITION BY customer_id ORDER BY created_at DESC, id DESC);
```
*tested: PostgreSQL 17*

**Watch out.** Look closely at **Problem #14** (`generate_series` calendar spine) and **Problem #19** (`1 PRECEDING` Pareto boundary):
1. Without joining against a calendar date spine (`generate_series`), a day with 0 orders is completely missing from `daily`, causing `ROWS BETWEEN 6 PRECEDING AND CURRENT ROW` to average across *9 or 12 calendar days* instead of 7!
2. In Pareto 80% queries, filtering `prev_cum_rev < 0.80 * grand_total` ensures you include the boundary item that *crosses* the 80% mark (filtering `cum_rev <= 0.80` returns 0 rows if the #1 item alone accounts for 85% of revenue!).

**See also:** [SQ2.1](#sq2-1) · [SQ2.3](#sq2-3)

---

<a id="sq6-3"></a>

#### SQ6.3 · ★★★ · Problems #21–#30: Gaps-and-Islands, Streaks, Sessionization, Peak Concurrency, and Hierarchies

> **SHORT ANSWER**
>
> **Core patterns for #21–#30:** Solve **consecutive streaks ("Gaps and Islands")** in $O(N \log N)$ using the **Difference-of-Row-Numbers invariance trick** (`event_date - ROW_NUMBER() OVER (ORDER BY event_date) * INTERVAL '1 day'` stays constant across every contiguous streak!); solve **time-window sessionization** via `LAG()` + cumulative `SUM(is_new_session) OVER (...)`; and solve **peak concurrent overlapping intervals** by splitting each `[start, end)` interval into `(+1 at start)` and `(-1 at end)` events sorted with `-1` before `+1` on ties!

**DETAILED ANSWER**

These 10 problems represent the upper tier of algorithmic SQL interviews (Meta, Uber, Stripe, Amazon, Bloomberg):

```sql
-- #21. Consecutive Daily Login / Order Streaks ("Gaps & Islands" classic): Find customers with >= 3 consecutive order days!
WITH distinct_days AS (
    SELECT DISTINCT customer_id, (created_at AT TIME ZONE 'UTC')::date AS order_day
    FROM orders
    WHERE status = 'PAID'
),
islands AS (
    SELECT customer_id, order_day,
           -- Invariant: advancing +1 calendar day AND +1 row_number keeps (order_day - rn) IDENTICAL inside a streak!
           order_day - (ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_day))::int AS island_grp
    FROM distinct_days
)
SELECT customer_id,
       MIN(order_day) AS streak_start,
       MAX(order_day) AS streak_end,
       COUNT(*)       AS streak_days
FROM islands
GROUP BY customer_id, island_grp
HAVING COUNT(*) >= 3;

-- #22. Find missing Order ID gaps in a sequence (e.g., IDs jumped from 104 to 109 -> gap 105..108)
WITH next_ids AS (
    SELECT id AS curr_id, LEAD(id) OVER (ORDER BY id) AS next_id
    FROM orders
)
SELECT curr_id + 1 AS gap_start, next_id - 1 AS gap_end
FROM next_ids
WHERE next_id > curr_id + 1;

-- #23. Sessionization: Group customer clicks/orders into sessions where > 30 minutes of inactivity starts a new session!
WITH flagged AS (
    SELECT id, customer_id, created_at,
           CASE
               WHEN created_at - LAG(created_at) OVER (PARTITION BY customer_id ORDER BY created_at, id)
                    <= INTERVAL '30 minutes'
               THEN 0
               ELSE 1 -- First event or gap > 30m starts a new session!
           END AS is_new_session
    FROM orders
)
SELECT id, customer_id, created_at,
       SUM(is_new_session) OVER (
           PARTITION BY customer_id ORDER BY created_at, id
           ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
       ) AS session_number
FROM flagged;

-- #24. Merge overlapping date/time intervals per customer (Interval Coalescing!)
-- Given temporary view subscription_windows(customer_id, start_date, end_date):
WITH sample_windows(customer_id, start_date, end_date) AS (
    VALUES (1, DATE '2026-01-01', DATE '2026-01-15'),
           (1, DATE '2026-01-10', DATE '2026-01-25'),
           (1, DATE '2026-02-05', DATE '2026-02-10')
),
running_max AS (
    SELECT customer_id, start_date, end_date,
           MAX(end_date) OVER (
               PARTITION BY customer_id
               ORDER BY start_date, end_date
               ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING
           ) AS prev_max_end
    FROM sample_windows
),
tagged AS (
    SELECT *, CASE WHEN prev_max_end IS NULL OR start_date > prev_max_end THEN 1 ELSE 0 END AS is_new_island
    FROM running_max
),
grouped AS (
    SELECT *, SUM(is_new_island) OVER (PARTITION BY customer_id ORDER BY start_date, end_date) AS island_id
    FROM tagged
)
SELECT customer_id, MIN(start_date) AS merged_start, MAX(end_date) AS merged_end
FROM grouped
GROUP BY customer_id, island_id
ORDER BY customer_id, merged_start;

-- #25. Peak Concurrent Active Sessions / Calls (Sweep-Line +1 / -1 Event Pattern!)
WITH call_logs(call_id, started_at, ended_at) AS (
    VALUES (1, TIMESTAMPTZ '2026-05-01 10:00Z', TIMESTAMPTZ '2026-05-01 10:30Z'),
           (2, TIMESTAMPTZ '2026-05-01 10:15Z', TIMESTAMPTZ '2026-05-01 10:45Z'),
           (3, TIMESTAMPTZ '2026-05-01 10:30Z', TIMESTAMPTZ '2026-05-01 11:00Z')
),
events AS (
    SELECT started_at AS ts, +1 AS delta FROM call_logs
    UNION ALL
    SELECT ended_at   AS ts, -1 AS delta FROM call_logs
),
sweep AS (
    -- ORDER BY ts, delta ASC processes '-1' ends BEFORE '+1' starts at exact same timestamp [start, end)!
    SELECT ts, SUM(delta) OVER (ORDER BY ts, delta ASC ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS concurrent
    FROM events
)
SELECT MAX(concurrent) AS peak_concurrency FROM sweep;

-- #26. Recursive Org Chart: Total direct + indirect subordinates AND total rolled-up team salary under every manager!
WITH RECURSIVE hierarchy AS (
    SELECT id AS root_mgr_id, id AS emp_id, salary
    FROM employees
    UNION ALL
    SELECT h.root_mgr_id, e.id, e.salary
    FROM hierarchy h
    JOIN employees e ON e.manager_id = h.emp_id
)
SELECT m.id, m.name,
       COUNT(h.emp_id) - 1 AS total_subordinates, -- Exclude manager themselves
       SUM(h.salary)       AS subtree_payroll
FROM employees m
JOIN hierarchy h ON h.root_mgr_id = m.id
GROUP BY m.id, m.name
ORDER BY total_subordinates DESC;

-- #27. Lowest Common Manager (LCA) of two employees (:empA = 7, :empB = 9)
WITH RECURSIVE ancestors AS (
    SELECT id AS origin_id, id AS ancestor_id, 0 AS distance
    FROM employees
    WHERE id IN (7, 9)
    UNION ALL
    SELECT a.origin_id, e.manager_id, a.distance + 1
    FROM ancestors a
    JOIN employees e ON e.id = a.ancestor_id
    WHERE e.manager_id IS NOT NULL
)
SELECT a1.ancestor_id AS common_manager_id
FROM ancestors a1
JOIN ancestors a2 ON a1.ancestor_id = a2.ancestor_id
WHERE a1.origin_id = 7 AND a2.origin_id = 9
ORDER BY a1.distance + a2.distance ASC
FETCH FIRST 1 ROW ONLY;

-- #28. Streak of strictly INCREASING consecutive order amounts per customer
WITH diffs AS (
    SELECT customer_id, id, created_at, total,
           CASE
               WHEN total > LAG(total) OVER (PARTITION BY customer_id ORDER BY created_at, id)
               THEN 0 ELSE 1
           END AS reset_flag
    FROM orders
    WHERE status = 'PAID'
),
runs AS (
    SELECT *, SUM(reset_flag) OVER (PARTITION BY customer_id ORDER BY created_at, id) AS run_id
    FROM diffs
)
SELECT customer_id, COUNT(*) AS increasing_order_streak, MIN(total) AS start_amt, MAX(total) AS peak_amt
FROM runs
GROUP BY customer_id, run_id
HAVING COUNT(*) >= 3;

-- #29. Status Transition Funnel: Time spent in each state before transitioning (from an order_audit(order_id, status, changed_at) stream)
WITH audit_sample(order_id, status, changed_at) AS (
    VALUES (101, 'PENDING', TIMESTAMPTZ '2026-06-01 09:00Z'),
           (101, 'PAID',    TIMESTAMPTZ '2026-06-01 09:04Z'),
           (101, 'SHIPPED', TIMESTAMPTZ '2026-06-01 14:20Z')
)
SELECT order_id,
       status AS from_status,
       LEAD(status)     OVER (PARTITION BY order_id ORDER BY changed_at) AS to_status,
       LEAD(changed_at) OVER (PARTITION BY order_id ORDER BY changed_at) - changed_at AS duration_in_state
FROM audit_sample;

-- #30. Market-Basket Pair Co-occurrence: Top 10 pairs of distinct SKUs most frequently bought together in the same order!
WITH order_skus AS (
    SELECT DISTINCT order_id, sku FROM order_items
)
SELECT a.sku AS sku_1, b.sku AS sku_2, COUNT(*) AS shared_orders
FROM order_skus a
JOIN order_skus b ON a.order_id = b.order_id AND a.sku < b.sku -- '<' avoids self-pairs (X,X) and mirror duplicates (B,A)!
GROUP BY a.sku, b.sku
ORDER BY shared_orders DESC
FETCH FIRST 10 ROWS ONLY;
```
*tested: PostgreSQL 17*

**Watch out.** Highlight two subtle invariants in **#25** and **#30**:
- In **#25 (Sweep-Line Concurrency)**, `ORDER BY ts, delta ASC` puts `-1` *before* `+1` when Call 1 ends at `10:30` and Call 3 starts at `10:30` (`[start, end)` half-open intervals = concurrency 2, not 3). If intervals are closed `[start, end]` where boundary overlap *counts*, flip to `ORDER BY ts, delta DESC`!
- In **#30 (Pair Co-occurrence)**, deduplicating `order_skus` first and joining with `a.sku < b.sku` cuts pairs in half and eliminates `(A, A)` self-matches cleanly!

**See also:** [SQ2.1](#sq2-1) · [SQ2.2](#sq2-2)

---

<a id="sq6-4"></a>

#### SQ6.4 · ★★★ · Problems #31–#40: Cohort Retention, Product Analytics, Ledgers, FIFO Matching, and JSONB

> **SHORT ANSWER**
>
> **Core patterns for #31–#40:** Compute **Monthly Cohort Retention** by anchoring each user's `cohort_month = DATE_TRUNC('month', MIN(created_at))` and counting distinct active users at `month_offset = 0, 1, 2...`; solve **Budget / Knapsack / FIFO Inventory allocation** using cumulative `SUM() OVER (ORDER BY priority)` range overlaps; and deduplicate duplicate rows in-place via `DELETE ... USING` or `ctid` / `ROW_NUMBER()`.

**DETAILED ANSWER**

```sql
-- #31. Monthly Signup/First-Order Cohort Retention Matrix (Month 0, Month 1, Month 2...)
WITH first_purchase AS (
    SELECT customer_id, DATE_TRUNC('month', MIN(created_at))::date AS cohort_month
    FROM orders
    WHERE status = 'PAID'
    GROUP BY customer_id
),
activity AS (
    SELECT DISTINCT
        fp.customer_id,
        fp.cohort_month,
        (EXTRACT(YEAR  FROM AGE(DATE_TRUNC('month', o.created_at)::date, fp.cohort_month))::int * 12 +
         EXTRACT(MONTH FROM AGE(DATE_TRUNC('month', o.created_at)::date, fp.cohort_month))::int) AS month_number
    FROM first_purchase fp
    JOIN orders o ON o.customer_id = fp.customer_id AND o.status = 'PAID'
),
cohort_sizes AS (
    SELECT cohort_month, COUNT(*) AS cohort_users FROM first_purchase GROUP BY cohort_month
)
SELECT
    a.cohort_month,
    cs.cohort_users,
    a.month_number,
    COUNT(a.customer_id) AS active_users,
    ROUND(100.0 * COUNT(a.customer_id) / cs.cohort_users, 2) AS retention_pct
FROM activity a
JOIN cohort_sizes cs ON cs.cohort_month = a.cohort_month
GROUP BY a.cohort_month, cs.cohort_users, a.month_number
ORDER BY a.cohort_month, a.month_number;

-- #32. DAU / MAU "Stickiness" Ratio per day (Daily Active Users / trailing 30-day Unique Active Users)
-- Clean correlated LATERAL count over indexed (created_at, customer_id):
WITH days AS (
    SELECT DISTINCT DATE_TRUNC('day', created_at)::date AS d FROM orders WHERE status = 'PAID'
)
SELECT
    days.d,
    dau.cnt AS dau,
    mau.cnt AS trailing_30d_mau,
    ROUND(100.0 * dau.cnt / NULLIF(mau.cnt, 0), 2) AS stickiness_pct
FROM days
CROSS JOIN LATERAL (
    SELECT COUNT(DISTINCT o.customer_id) AS cnt
    FROM orders o
    WHERE o.status = 'PAID' AND o.created_at >= days.d AND o.created_at < days.d + INTERVAL '1 day'
) dau
CROSS JOIN LATERAL (
    SELECT COUNT(DISTINCT o.customer_id) AS cnt
    FROM orders o
    WHERE o.status = 'PAID' AND o.created_at >= days.d - INTERVAL '29 days' AND o.created_at < days.d + INTERVAL '1 day'
) mau
ORDER BY days.d;

-- #33. Repeat Purchase Conversion within 30 days of first order (% of customers placing order #2 within 30d of order #1)
WITH first_two AS (
    SELECT customer_id, created_at,
           ROW_NUMBER()   OVER (PARTITION BY customer_id ORDER BY created_at, id) AS rn,
           LEAD(created_at) OVER (PARTITION BY customer_id ORDER BY created_at, id) AS second_order_at
    FROM orders
    WHERE status = 'PAID'
)
SELECT
    COUNT(*) AS total_first_time_buyers,
    COUNT(*) FILTER (WHERE second_order_at <= created_at + INTERVAL '30 days') AS converted_30d,
    ROUND(100.0 * COUNT(*) FILTER (WHERE second_order_at <= created_at + INTERVAL '30 days') / NULLIF(COUNT(*), 0), 2) AS conv_rate_pct
FROM first_two
WHERE rn = 1;

-- #34. Hiring Budget Cutoff (LeetCode "Last Person to Fit in the Elevator" pattern):
-- Hire cheapest candidates in ascending salary order until cumulative budget of $250,000 is reached!
WITH cumulative AS (
    SELECT id, name, salary,
           SUM(salary) OVER (ORDER BY salary ASC, id ASC ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_cost
    FROM employees
)
SELECT id, name, salary, running_cost
FROM cumulative
WHERE running_cost <= 250000
ORDER BY running_cost DESC;

-- #35. Double-Entry Wallet Balance from unidirectional transfers(from_acct, to_acct, amount)
WITH sample_transfers(from_acct, to_acct, amount) AS (
    VALUES (10, 20, 150.00), (20, 30, 40.00), (10, 30, 60.00)
),
ledger_entries AS (
    SELECT from_acct AS account_id, -amount AS signed_amt FROM sample_transfers
    UNION ALL
    SELECT to_acct   AS account_id, +amount AS signed_amt FROM sample_transfers
)
SELECT account_id, SUM(signed_amt) AS net_balance
FROM ledger_entries
GROUP BY account_id
ORDER BY account_id;

-- #36. FIFO Inventory Lot Allocation: Match total demanded quantity (e.g., 120 units of 'SKU-1') against oldest warehouse lots!
WITH warehouse_lots(lot_id, received_at, lot_qty) AS (
    VALUES (1, DATE '2026-01-05', 50),
           (2, DATE '2026-01-12', 45),
           (3, DATE '2026-01-20', 60)
),
cumulative_lots AS (
    SELECT lot_id, received_at, lot_qty,
           COALESCE(SUM(lot_qty) OVER (ORDER BY received_at, lot_id ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING), 0) AS prev_cum,
           SUM(lot_qty) OVER (ORDER BY received_at, lot_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)             AS curr_cum
    FROM warehouse_lots
)
SELECT lot_id, received_at,
       LEAST(lot_qty, GREATEST(0, 120 - prev_cum)) AS allocated_from_lot -- Allocates 50 from lot 1, 45 from lot 2, 25 from lot 3!
FROM cumulative_lots
WHERE prev_cum < 120;

-- #37. Symmetrical Friendship / Mutual Connections Count (Normalize undirected edges (u,v) + (v,u))
WITH friendships(user_a, user_b) AS (
    VALUES (1, 2), (1, 3), (2, 3), (2, 4)
),
edges AS (
    SELECT user_a AS u, user_b AS friend FROM friendships
    UNION
    SELECT user_b AS u, user_a AS friend FROM friendships
)
SELECT e1.u AS user_1, e2.u AS user_2, COUNT(*) AS mutual_friends
FROM edges e1
JOIN edges e2 ON e1.friend = e2.friend AND e1.u < e2.u
GROUP BY e1.u, e2.u;

-- #38. Delete duplicate customer rows in-place, keeping ONLY the lowest 'id' per normalized email!
-- (Wrapped in explanation query; change SELECT to DELETE FROM customers WHERE id IN (...) to execute!)
WITH ranked_dups AS (
    SELECT id,
           ROW_NUMBER() OVER (PARTITION BY LOWER(email) ORDER BY id ASC) AS rn
    FROM customers
    WHERE email IS NOT NULL
)
SELECT id AS duplicate_ids_to_delete
FROM ranked_dups
WHERE rn > 1;

-- #39. Slow-Changing Price Lookup ("As-Of Join"): Find each order_item's historical catalog price active AT order.created_at!
WITH price_history(sku, price, effective_from) AS (
    VALUES ('SKU-1', 99.00,  TIMESTAMPTZ '2026-01-01 00:00Z'),
           ('SKU-1', 119.00, TIMESTAMPTZ '2026-06-01 00:00Z')
)
SELECT o.id AS order_id, oi.sku, o.created_at, ph.price AS catalog_price_at_order_time
FROM orders o
JOIN order_items oi ON oi.order_id = o.id
LEFT JOIN LATERAL (
    SELECT p.price
    FROM price_history p
    WHERE p.sku = oi.sku AND p.effective_from <= o.created_at
    ORDER BY p.effective_from DESC
    FETCH FIRST 1 ROW ONLY
) ph ON TRUE;

-- #40. Unnest & Aggregate JSONB Event Payloads (PostgreSQL jsonb_to_recordset)
WITH raw_webhooks(event_id, payload) AS (
    VALUES (1, '{"tags":["urgent","vip"],"lines":[{"sku":"A","amt":40},{"sku":"B","amt":60}]}'::jsonb)
)
SELECT w.event_id, line.sku, line.amt
FROM raw_webhooks w
CROSS JOIN LATERAL jsonb_to_recordset(w.payload -> 'lines') AS line(sku text, amt numeric)
WHERE w.payload -> 'tags' ? 'vip';
```
*tested: PostgreSQL 17*

**Watch out.** Study **Problem #36 (FIFO Lot Allocation)** and **Problem #39 (As-Of Point-in-Time Join via `LATERAL ... LIMIT 1`)**—both show up constantly in fintech, trading, billing, and logistics take-home and live SQL interviews!

**See also:** [SQ2.1](#sq2-1) · [SQ2.3](#sq2-3) · [SQ3.1](#sq3-1)

---

<a id="sq6-5"></a>

#### SQ6.5 · ★★★ · Problems #41–#50: Concurrency-Safe Mutations, Queue Claiming, Anomaly Detection, and DBA Diagnostics

> **SHORT ANSWER**
>
> **Core patterns for #41–#50:** Combine `SELECT ... FOR UPDATE SKIP LOCKED` inside a CTE with `UPDATE ... FROM claimed RETURNING` for atomic multi-worker task claiming; use atomic conditional `UPDATE ... WHERE balance >= $amt` to prevent negative balances without read-modify-write races; compute **Z-Score / IQR outlier detection** using window `AVG()` and `STDDEV()`; and query `pg_stat_activity` / `pg_locks` to pinpoint live blocking PIDs in production!

**DETAILED ANSWER**

```sql
-- #41. Atomic Multi-Worker Job Queue Claim (Claim 10 oldest PENDING orders across 20 pods with ZERO lock contention!)
WITH claimed AS (
    SELECT id
    FROM orders
    WHERE status = 'PENDING'
    ORDER BY created_at ASC, id ASC
    FETCH FIRST 10 ROWS ONLY
    FOR UPDATE SKIP LOCKED
)
UPDATE orders o
SET status = 'PROCESSING'
FROM claimed c
WHERE o.id = c.id
RETURNING o.id, o.customer_id, o.total;

-- #42. Atomic Conditional Wallet Debit (Prevents negative balance & lost updates in 1 single statement without read-modify-write!)
-- Suppose wallets(id, balance):
-- UPDATE wallets SET balance = balance - 75.00 WHERE id = 42 AND balance >= 75.00 RETURNING balance;
-- (If 0 rows returned, distinguish 'insufficient funds' vs 'wallet not found' via a cheap follow-up check!)
SELECT 1 AS pattern_demo;

-- #43. Idempotent Batch Upsert of Product Metrics Using ON CONFLICT + Suppressing No-Op Writes
-- INSERT INTO sku_summary (sku, total_qty) VALUES ('SKU-1', 10)
-- ON CONFLICT (sku) DO UPDATE SET total_qty = EXCLUDED.total_qty
-- WHERE sku_summary.total_qty IS DISTINCT FROM EXCLUDED.total_qty;
SELECT 1 AS pattern_demo;

-- #44. Keyset (Seek) Paginated Order Feed with Composite Tie-Breaker
SELECT id, customer_id, total, created_at
FROM orders
WHERE status = 'PAID'
  AND (created_at, id) < (TIMESTAMPTZ '2026-12-01 00:00:00Z', 500000)
ORDER BY created_at DESC, id DESC
FETCH FIRST 25 ROWS ONLY;

-- #45. Statistical Anomaly Detection: Flag orders whose total exceeds 3 Standard Deviations (Z-Score > 3) above that customer's mean!
WITH stats AS (
    SELECT id, customer_id, total,
           AVG(total)         OVER (PARTITION BY customer_id) AS mean_total,
           STDDEV_SAMP(total) OVER (PARTITION BY customer_id) AS sd_total,
           COUNT(*)           OVER (PARTITION BY customer_id) AS order_cnt
    FROM orders
    WHERE status = 'PAID'
)
SELECT id, customer_id, total, ROUND(mean_total, 2) AS mean_total,
       ROUND((total - mean_total) / NULLIF(sd_total, 0), 2) AS z_score
FROM stats
WHERE order_cnt >= 5
  AND (total - mean_total) / NULLIF(sd_total, 0) > 3.0;

-- #46. Customer RFM Segmentation (Recency days, Frequency count, Monetary spend scored into 1..5 quintiles via NTILE)
WITH rfm_raw AS (
    SELECT customer_id,
           CURRENT_DATE - MAX(created_at)::date AS recency_days,
           COUNT(*)                             AS frequency,
           SUM(total)                           AS monetary
    FROM orders
    WHERE status = 'PAID'
    GROUP BY customer_id
)
SELECT customer_id, recency_days, frequency, monetary,
       NTILE(5) OVER (ORDER BY recency_days DESC) AS r_score, -- Smaller recency_days -> higher score 5!
       NTILE(5) OVER (ORDER BY frequency ASC)     AS f_score,
       NTILE(5) OVER (ORDER BY monetary ASC)      AS m_score
FROM rfm_raw;

-- #47. Swap Seats / Pairwise Adjacent ID Swap (Odd ID swaps with ID+1; trailing odd ID stays put!)
SELECT
    CASE
        WHEN id % 2 = 1 AND id = MAX(id) OVER () THEN id
        WHEN id % 2 = 1                          THEN id + 1
        ELSE id - 1
    END AS swapped_id,
    name
FROM employees
ORDER BY swapped_id;

-- #48. Data Integrity Audit: Detect Paid Orders whose 'orders.total' drifted out of sync with SUM(qty * unit_price) in 'order_items'!
SELECT o.id AS order_id,
       o.total AS header_total,
       COALESCE(SUM(oi.qty * oi.unit_price), 0) AS lines_total,
       o.total - COALESCE(SUM(oi.qty * oi.unit_price), 0) AS discrepancy
FROM orders o
LEFT JOIN order_items oi ON oi.order_id = o.id
WHERE o.status = 'PAID'
GROUP BY o.id, o.total
HAVING o.total IS DISTINCT FROM COALESCE(SUM(oi.qty * oi.unit_price), 0);

-- #49. Production DBA Diagnostic #1: Find EVERY Foreign Key column in PostgreSQL that is MISSING a supporting index!
SELECT
    c.conrelid::regclass AS table_name,
    c.conname            AS fk_constraint_name,
    ARRAY_AGG(a.attname ORDER BY x.ord) AS unindexed_fk_columns
FROM pg_constraint c
CROSS JOIN LATERAL unnest(c.conkey) WITH ORDINALITY AS x(attnum, ord)
JOIN pg_attribute a ON a.attrelid = c.conrelid AND a.attnum = x.attnum
WHERE c.contype = 'f'
  AND NOT EXISTS (
      SELECT 1
      FROM pg_index i
      WHERE i.indrelid = c.conrelid
        AND i.indisvalid
        -- Check whether the leading columns of index 'i' match the FK columns!
        AND (i.indkey::smallint[])[0 : cardinality(c.conkey) - 1] @> c.conkey
        AND c.conkey @> (i.indkey::smallint[])[0 : cardinality(c.conkey) - 1]
  )
GROUP BY c.conrelid, c.conname;

-- #50. Production DBA Diagnostic #2: Pinpoint live BLOCKING vs BLOCKED queries in PostgreSQL right now!
SELECT
    blocked.pid                                   AS blocked_pid,
    NOW() - blocked.query_start                   AS blocked_duration,
    blocked.query                                 AS blocked_query,
    unnest(pg_blocking_pids(blocked.pid))         AS blocking_pid,
    blocker.state                                 AS blocker_state,
    blocker.query                                 AS blocker_last_query
FROM pg_stat_activity blocked
LEFT JOIN LATERAL unnest(pg_blocking_pids(blocked.pid)) AS b(pid) ON TRUE
LEFT JOIN pg_stat_activity blocker ON blocker.pid = b.pid
WHERE cardinality(pg_blocking_pids(blocked.pid)) > 0;
```
*tested: PostgreSQL 17*

**Watch out.** Look at **#41 (`CTE + FOR UPDATE SKIP LOCKED + UPDATE ... RETURNING`)** and **#50 (`pg_blocking_pids()`)**: being able to write an atomic Postgres job-queue claim *and* immediately diagnose a production lock pile-up using `pg_blocking_pids()` in live troubleshooting rounds puts you in the top 1% of backend candidates.

**See also:** [SQ3.3](#sq3-3) · [SQ4.2](#sq4-2) · [SQ4.3](#sq4-3)

---

<a id="sq7"></a>

## SQ7 · NoSQL and caches (★★ Should have)

<a id="sq7-1"></a>

#### SQ7.1 · ★★ · When do you choose RDBMS vs Document (MongoDB), Wide-Column (Cassandra / ScyllaDB), Key-Value (DynamoDB / Redis), or Search (Elasticsearch)—and how do CAP & PACELC really apply?

> **SHORT ANSWER**
>
> **Default to a relational RDBMS (PostgreSQL + `JSONB`) until a concrete access-pattern, write-throughput, or multi-region requirement proves otherwise!** Because network partitions (`P`) inevitably occur in distributed clusters, **CAP** forces a trade-off *during a partition* between **Consistency (`CP`: reject writes/reads on minority side to prevent split-brain, e.g., Raft/Paxos, Spanner, MongoDB primary, HBase)** and **Availability (`AP`: accept divergent writes on both sides and reconcile via LWW/CRDTs, e.g., Cassandra, DynamoDB default)**. **PACELC** adds what matters 99.99% of the time *when no partition exists (`E`lse)*: trading **Latency (`L`)** against **Consistency (`C`)** across synchronous vs asynchronous replication!

**DETAILED ANSWER**

Match the storage engine's **internal data structure** (`B+Tree` vs `LSM-Tree` vs `Inverted Index`) to your workload shape:

| Store Family & Engine | Internal Storage Structure | Sweet Spot | Fatal Anti-Pattern |
|---|---|---|---|
| **RDBMS** *(PostgreSQL, MySQL, CockroachDB)* | **B+Tree** heap/clustered index + ACID WAL + `JSONB` | Financial ledgers, relational joins, evolving query patterns, strict ACID invariants. | Ultra-high-velocity IoT firehose (`500k writes/sec` across globe on 1 primary). |
| **Wide-Column** *(Cassandra, ScyllaDB)* | **LSM-Tree** (*MemTable + append-only immutable SSTables + Compaction*) | Massive write-heavy append workloads (`chat messages`, `time-series telemetry`) queried strictly by `(partition_key, clustering_key)`. | Ad-hoc `JOIN`s, secondary filters across unpartitioned columns (`ALLOW FILTERING`), heavy `DELETE`s (**Tombstone accumulation** kills read latency!). |
| **Key-Value / Single-Table** *(DynamoDB)* | Partitioned B-Tree / SSD storage keyed by `(PK, SK)` | Predictable single-digit-millisecond latency at any scale when **all access patterns are known upfront** (Single-Table Design). | Analytical ad-hoc aggregations (`GROUP BY`), hot partition keys exceeding per-partition RCUs/WCUs. |
| **Document** *(MongoDB)* | WiredTiger B-Tree storing binary BSON documents | Self-contained hierarchical aggregates (CMS catalogs, user profiles) read/written together as 1 document. | Deeply normalized relational schemas requiring 5-way `$lookup` joins across collections (PostgreSQL + `JSONB` wins there!). |
| **Search Engine** *(OpenSearch / Elasticsearch)* | Apache Lucene **Inverted Index** + DocValues | Multi-field fuzzy full-text search, relevance scoring (`BM25`), faceted aggregations, vector/hybrid search. | **Using Elasticsearch as your primary system-of-record DB!** (Near-real-time `1s` refresh lag, non-ACID multi-doc updates—keep Postgres as source of truth and sync via CDC/Outbox!). |

**B-Tree vs LSM-Tree Trade-Off in One Sentence:**
- **B-Tree** optimizes **reads** (1 key lives in 1 exact leaf page; updates rewrite 8KB pages in-place causing random write amplification).
- **LSM-Tree** optimizes **writes** (turns random writes into sequential append-only MemTable + WAL writes, at the cost of checking multiple SSTables on reads—mitigated by **Bloom Filters**—and background compaction CPU/I/O).

**Watch out.** Never say *"NoSQL is faster than SQL"* or *"Cassandra is CA"*! Say: *"LSM-Tree wide-column stores trade ad-hoc joins and cross-partition transactions for sequential append-only write throughput and tunable quorum consistency (`R + W > N`, e.g., `LOCAL_QUORUM` with `N=3, W=2, R=2`)."*

**See also:** [SQ5.3](#sq5-3) · [SQ7.2](#sq7-2)

**Read more:** [PACELC Theorem & Distributed Data Systems Overview](https://en.wikipedia.org/wiki/PACELC_theorem)

---

<a id="sq7-2"></a>

#### SQ7.2 · ★★ · Design a production Redis layer: Caching topologies (Cache-Aside, Write-Through, Write-Behind), Stampede/Penetration defenses, Data Structures, and Eviction policies.

> **SHORT ANSWER**
>
> **In 95% of microservices, *Cache-Aside* (read Redis $\rightarrow$ on miss, load from DB and populate Redis with TTL; on DB write, *invalidate/delete* the Redis key *after* DB commit rather than updating it in-place!) is safest against out-of-order concurrent write races.** Protect against **Cache Stampede** (single-flight lock / probabilistic early refresh), **Cache Avalanche** (randomized TTL jitter), and **Cache Penetration** (short-TTL negative caching or Bloom filter). Choose Redis `allkeys-lru` / `allkeys-lfu` when Redis acts purely as a disposable cache, and `noeviction` when Redis stores durable state (locks, queues, rate-limiters)!

**DETAILED ANSWER**

**1. Why Cache-Aside Deletes (Invalidates) Instead of Updating Redis on Writes**
Suppose Thread A updates DB `price = 100` and Thread B updates DB `price = 120` 1ms later:
- If both threads *overwrite* Redis (`SET product:1 ...`), a slight network pause on Thread A can cause Thread A's `SET price=100` to arrive at Redis **after** Thread B's `SET price=120`—leaving Redis **permanently out of sync (`100`) with the database (`120`)** until TTL expires!
- Deleting (`DEL product:1`) *after* the DB transaction commits avoids inverted overwrites lazily on the next read! *(For extreme read concurrency where a cold read could race a concurrent write, lease tokens or CDC-driven invalidation via Debezium guarantees strict ordering).*

**2. Picking the Right Redis Data Structure for System Design Interviews**

| Redis Structure | Internal Encoding & Complexity | Classic Backend Interview Use Case |
|---|---|---|
| **`STRING`** | SDS byte array ($O(1)$ `GET`/`SET`/`INCR`) | Serialized DTO caching, atomic counters, simple `SET key token NX PX 10000` mutexes. |
| **`HASH`** | Listpack (small) / Hashtable ($O(1)$ `HGET`/`HINCRBY`) | Shopping carts, multi-field user session attributes without re-serializing whole JSON blobs. |
| **`ZSET` (Sorted Set)** | **Skip List + Hash Table** ($O(\log N)$ `ZADD`/`ZRANK`) | **Real-time Leaderboards**, **Sliding-Window Rate Limiters** (`ZREMRANGEBYSCORE` + `ZCARD` inside an atomic **Lua script**!), delayed priority task schedulers. |
| **`BITMAP` / `HyperLogLog`** | Bit array / Probabilistic registers (`12 KB` fixed!) | `BITMAP`: Daily user login streaks (`SETBIT`/`BITCOUNT`). **`HyperLogLog` (`PFADD`/`PFCOUNT`)**: Count 100M unique daily page visitors in **12 KB of RAM** (~0.81% std error)! |
| **`STREAM`** | Radix tree of listpacks (`XADD` / `XREADGROUP`) | Lightweight consumer-group event streams with `XACK` pending-entry tracking. |

**3. Single-Threaded Event Loop Pitfalls in Redis**
Redis executes commands sequentially on **one primary command thread** (with multi-threaded network I/O parsing in Redis 6+):
- **Never run `KEYS *` in production!** Scanning 20 million keys blocks **every other client request on the entire Redis node** for seconds! Use cursor-based `SCAN 0 MATCH prefix:* COUNT 100` (or better, don't scan keyspaces dynamically on request paths).
- **Beware BigKeys & `DEL`:** Deleting a huge 5-million-element `HASH` or `ZSET` synchronously with `DEL` freezes the Redis event loop—use asynchronous **`UNLINK`** so memory deallocation happens on a background bio thread!

**Watch out.** In an interview, warning against **using `Redlock` / Redis locks for strict financial correctness without fencing tokens** (as analyzed by Martin Kleppmann—a JVM GC pause on Lock Holder 1 can outlast the Redis TTL `PX`, allowing Lock Holder 2 to enter concurrently!) while endorsing Redis + atomic Lua scripts for **rate limiting and best-effort deduplication** shows exceptional distributed-systems nuance.

**See also:** [SQ7.1](#sq7-1)

**Read more:** [Redis Data Types & LRU/LFU Eviction Policies (Redis Documentation)](https://redis.io/docs/latest/develop/data-types/)

---

<a id="sq8"></a>

## SQ8 · PostgreSQL vs Oracle (★ Good to have)

<a id="sq8-1"></a>

#### SQ8.1 · ★ · What SQL syntax, `NULL` empty-string semantics, and DDL transaction traps break when migrating between Oracle and PostgreSQL?

> **SHORT ANSWER**
>
> **The #1 silent data-corrupting difference is that Oracle treats an empty string `''` as **`NULL`** (`'' IS NULL` is `TRUE` and `'A' || NULL` yields `'A'`), whereas PostgreSQL follows ANSI SQL where `''` is a valid non-null zero-length string (`'' IS NULL` is `FALSE` and `'A' || NULL` yields `NULL`—use `CONCAT()`!)** Second, **PostgreSQL supports fully transactional DDL** (`BEGIN; ALTER TABLE ...; DROP TABLE ...; ROLLBACK;` cleanly undoes schema changes!), whereas **Oracle implicitly commits before and after *every* DDL statement**—making partial failed DDL migrations un-rollbackable in Oracle!

**DETAILED ANSWER**

Enterprise migrations from Oracle to PostgreSQL (and polyglot teams working across both) hit these 8 concrete differences immediately:

| Feature | Oracle Database | PostgreSQL |
|---|---|---|
| **Empty String `''` vs `NULL`** | **`''` IS `NULL`!** Inserting `''` into a `NOT NULL` column fails (`ORA-01400`); `'Hi' \|\| NULL` returns `'Hi'`. | **`''` is NOT `NULL`!** `LENGTH('') = 0`; `'Hi' \|\| NULL` returns **`NULL`** (use `CONCAT('Hi', col)` for Oracle behavior!). |
| **Transactional DDL** | **NO!** Every `CREATE` / `ALTER` / `DROP` issues an implicit `COMMIT` before & after! | **YES!** Almost all DDL (`CREATE TABLE`, `ALTER TABLE`, `DROP`) is 100% atomic & rollback-able inside `BEGIN ... COMMIT` (except `CONCURRENTLY` / `CREATE DATABASE`). |
| **`FROM DUAL` & Date Types** | `SELECT SYSDATE FROM DUAL` *(until Oracle 23ai finally made `FROM DUAL` optional!)*. Oracle `DATE` secretly includes **`HH:MI:SS` time**! | `SELECT NOW(), CURRENT_DATE;` (no `DUAL` needed). Postgres `DATE` is **strictly calendar date without time** (`TIMESTAMP`/`TIMESTAMPTZ` holds time!). |
| **Subquery Errors vs Exceptions inside Transaction** | Statement-level rollback: catching an `ORA-00001` unique violation in Java lets you **continue executing subsequent SQL statements in the same open transaction**! | **Transaction aborts completely on ANY SQL error!** Subsequent statements fail with `ERROR: current transaction is aborted` unless wrapped in a **`SAVEPOINT`** (or avoided via `ON CONFLICT`)! |
| **B-Tree Indexing of `NULL`s** | **Oracle B-Tree indexes DO NOT store all-`NULL` entries!** `WHERE col IS NULL` forces a **Full Table Scan** in Oracle unless indexed as `(col, 1)`! | **PostgreSQL B-Tree indexes DO store `NULL`s!** `WHERE col IS NULL` uses a normal B-Tree `Index Scan` out of the box! |
| **Pagination & Hierarchical Queries** | Legacy `ROWNUM <= 10` (evaluated *before* `ORDER BY` unless wrapped in subquery!) / modern `FETCH FIRST 10 ROWS ONLY`; legacy `CONNECT BY PRIOR` + `WITH`. | `LIMIT 10 OFFSET 0` or standard `FETCH FIRST 10 ROWS ONLY`; standard `WITH RECURSIVE`. |
| **Synonyms / Packages** | Heavy use of PL/SQL `PACKAGE`s and `SYNONYM`s. | Schemas + `search_path` + PL/pgSQL functions/procedures (no packages). |

**Watch out.** Highlight two massive real-world migration gotchas from that table:
1. **Oracle `DATE` $\rightarrow$ Postgres `TIMESTAMP` (NOT Postgres `DATE`!):** Migrating an Oracle `DATE` column into a PostgreSQL `DATE` column silently **truncates `HH:MM:SS` hours/minutes/seconds off every timestamp**!
2. **PostgreSQL Aborted Transaction State vs Oracle Statement Rollback:** Java apps ported from Oracle that catch `DataIntegrityViolationException` inside `@Transactional` and try running a fallback `UPDATE` on the same JDBC transaction crash immediately in PostgreSQL unless refactored to `INSERT ... ON CONFLICT` or explicit `SAVEPOINT`s!

**See also:** [SQ1.2](#sq1-2) · [SQ3.4](#sq3-4) · [SQ8.2](#sq8-2)

**Read more:** [Porting from Oracle PL/SQL (PostgreSQL 17 Documentation)](https://www.postgresql.org/docs/current/plpgsql-porting.html)

---

<a id="sq8-2"></a>

#### SQ8.2 · ★ · Compare PostgreSQL and Oracle Architecture: Process vs Thread/SGA, MVCC Undo vs Vacuum, Partition Global Indexes, and `SERIALIZABLE` Behavior.

> **SHORT ANSWER**
>
> **Architecturally, PostgreSQL spawns one OS process per client connection (making external connection pooling via PgBouncer/HikariCP mandatory above a few hundred connections) and uses append-only heap MVCC requiring background `autovacuum`, whereas Oracle uses SGA/PGA shared architecture (with Dedicated/Shared Server or DRCP), Undo tablespaces for in-place updates (zero heap bloat, risk of `ORA-01555`), supports *Global Partitioned Indexes* across partitions, and implements `ISOLATION LEVEL SERIALIZABLE` as pure Snapshot Isolation (which *allows* Write Skew, unlike PostgreSQL's true SSI)!**

**DETAILED ANSWER**

When interviewing for Principal/Staff roles at banks, telcos, or enterprises running both Oracle and PostgreSQL, these four architectural trade-offs define operational design:

1. **Connection Architecture (`1 OS Process per Connection` in Postgres):**
   - Each active/idle PostgreSQL backend process consumes `~5–15 MB` of private RAM plus OS context-switching overhead across `ProcArray` snapshot scans. Opening 3,000 direct microservice connections degrades Postgres throughput even if 2,900 sit idle! Always keep HikariCP pools small (`pool_size = 10–25` per pod) or place **`PgBouncer` in Transaction Pooling mode** in front of Postgres.
2. **Global Indexes on Partitioned Tables:**
   - **Oracle** supports **Global B-Tree Indexes** spanning all partitions (allowing `PRIMARY KEY (order_id)` even when partitioned by `RANGE (created_at)`—though dropping an old partition invalidates global indexes unless `UPDATE GLOBAL INDEXES` runs).
   - **PostgreSQL** uses strictly **Local Partitioned Indexes** (making `DETACH / DROP PARTITION` instant $O(1)$ metadata operations with zero index rebuilds, at the constraint that unique keys must include the partition key!).
3. **`SERIALIZABLE` Isolation Truth:**
   - Setting `SET TRANSACTION ISOLATION LEVEL SERIALIZABLE` in **Oracle** actually provides **Snapshot Isolation** (`ORA-08177: can't serialize access` fires *only* on direct write-write conflicts to the *same* row—**Write Skew across two different rows commits undetected in Oracle!**).
   - Setting `SERIALIZABLE` in **PostgreSQL** activates true **Serializable Snapshot Isolation (SSI)**, tracking predicate `SIReadLock`s to detect and abort Write Skew cycles!
4. **Execution Plan Stability (Hints & Plan Baselines):**
   - Oracle includes built-in SQL Plan Management (SPM Baselines) and optimizer hints (`/*+ INDEX(o idx_ord) */`) in core SQL.
   - Core PostgreSQL intentionally omits optimizer hints from standard SQL syntax (relying on cost settings like `random_page_cost = 1.1` for SSDs and extended statistics, while cloud Postgres distributions offer the `pg_hint_plan` extension when emergency plan pinning is unavoidable).

**Watch out.** Tuning **`random_page_cost = 1.1`** (down from PostgreSQL's legacy spinning-HDD default of `4.0`!) and **`effective_cache_size`** (~75% of RAM) is one of the first configuration checks on any modern NVMe-backed PostgreSQL server—leaving `random_page_cost = 4.0` makes the planner overestimate index scan I/O by nearly $4\times$ and choose slow Sequential Scans prematurely!

**See also:** [SQ3.2](#sq3-2) · [SQ4.1](#sq4-1) · [SQ4.2](#sq4-2) · [SQ5.3](#sq5-3)

**Read more:** [Resource Consumption & Planner Cost Constants (PostgreSQL 17 Documentation)](https://www.postgresql.org/docs/current/runtime-config-query.html)

---

<a id="sqq"></a>

## SQQ · Self-check quiz (★★ Should have)

Test your instincts on 8 classic production SQL incidents and interview curveballs. Formulate your answer before reading the solution!

---

<a id="sqq-1"></a>

#### SQQ.1 · ★★★ · Scenario: You wrote `SELECT c.id, COUNT(o.id) FROM customers c LEFT JOIN orders o ON o.customer_id = c.id WHERE o.status = 'PAID' GROUP BY c.id` expecting to see `0` for new customers with no orders—yet new customers completely vanished from the output! Why?

> **SHORT ANSWER**
>
> **Putting `WHERE o.status = 'PAID'` evaluates *after* the `LEFT JOIN`: for unmatched customers, `o.status` is `NULL`, `NULL = 'PAID'` evaluates to `UNKNOWN`, and `WHERE` discards every unmatched row—turning your `LEFT JOIN` into an `INNER JOIN`!**

**DETAILED ANSWER**

Move right-table filtering conditions into the **`ON`** clause (`LEFT JOIN orders o ON o.customer_id = c.id AND o.status = 'PAID'`) so non-paid orders are excluded *during* join matching while still preserving unmatched customers padded with `NULL`s (`COUNT(o.id)` = `0`).

**See also:** [SQ1.1](#sq1-1) · [SQ1.3](#sq1-3)

---

<a id="sqq-2"></a>

#### SQQ.2 · ★★★ · Scenario: `SELECT id FROM products WHERE category_id NOT IN (SELECT id FROM archived_categories)` worked fine for 2 years, then suddenly returned **0 products** right after a data import inserted one malformed row into `archived_categories` with `id = NULL`! Explain the exact boolean algebra.

> **SHORT ANSWER**
>
> **`x NOT IN (1, 2, NULL)` expands to `x <> 1 AND x <> 2 AND x <> NULL` $\rightarrow$ `TRUE AND TRUE AND UNKNOWN` $\rightarrow$ `UNKNOWN` for every product row, and `WHERE` filters out `UNKNOWN`!**

**DETAILED ANSWER**

Note why `IN` doesn't suffer the total wipeout: `1 IN (1, 2, NULL)` expands with `OR` (`TRUE OR FALSE OR UNKNOWN` = **`TRUE`**!). Always enforce `NOT NULL` constraints on foreign/reference columns AND write anti-joins using **`WHERE NOT EXISTS (SELECT 1 FROM archived_categories a WHERE a.id = products.category_id)`**.

**See also:** [SQ1.2](#sq1-2) · [SQ6.1](#sq6-1)

---

<a id="sqq-3"></a>

#### SQQ.3 · ★★★ · Scenario: You have a composite B-Tree index `idx_orders_a_b_c` on `(tenant_id, created_at, status)`. Your query runs `WHERE tenant_id = 'T1' AND status = 'FAILED'` (no `created_at` filter). Why is `EXPLAIN ANALYZE` scanning 800,000 index entries for `'T1'` instead of jumping straight to `'FAILED'`?

> **SHORT ANSWER**
>
> **Because of the B-Tree Leftmost-Prefix sort order!** Within `'T1'`, entries are physically sorted by `created_at` first, scattering `'FAILED'` rows randomly across every timestamp of `'T1'`!

**DETAILED ANSWER**

Skipping the middle column `created_at` prevents binary-searching on the third column `status` (though `status = 'FAILED'` can still filter inside the index leaf scan without visiting the heap for non-matching rows!). If most queries filter `tenant_id = $1 AND status = $2` *and* range/sort on `created_at`, define the composite index with **equality columns first and range column last**: **`(tenant_id, status, created_at DESC)`**!

**See also:** [SQ3.1](#sq3-1) · [SQ3.2](#sq3-2)

---

<a id="sqq-4"></a>

#### SQQ.4 · ★★★ · Scenario: During peak traffic, a developer deploys a "tiny instant metadata migration" `ALTER TABLE payments ADD COLUMN gateway_ref TEXT;` with no `lock_timeout`. The migration hangs, and 3 seconds later **every `SELECT` and `INSERT` endpoint touching `payments` times out across the entire site**! What happened?

> **SHORT ANSWER**
>
> **`ALTER TABLE` requests an `ACCESS EXCLUSIVE` lock, queuing behind an already-running 30-second analytics `SELECT` (`ACCESS SHARE`); PostgreSQL's fair lock queue then blocks *all new incoming `SELECT` and `INSERT` queries* behind the waiting `ALTER TABLE`!**

**DETAILED ANSWER**

Even though executing `ADD COLUMN gateway_ref TEXT` itself takes `< 2 milliseconds` once acquired, **waiting in the lock queue** acts as a total traffic barrier on that table! Always set **`SET LOCAL lock_timeout = '2s';`** (with retry loops) before any production `ALTER TABLE`, route long analytical queries to Read Replicas, and set `statement_timeout` on application roles.

**See also:** [SQ4.3](#sq4-3) · [SQ5.2](#sq5-2)

---

<a id="sqq-5"></a>

#### SQQ.5 · ★★ · Scenario: You wrote `SELECT emp_id, dept_id, salary, LAST_VALUE(salary) OVER (PARTITION BY dept_id ORDER BY salary DESC) AS min_dept_salary FROM employees`, expecting `min_dept_salary` to show the lowest salary in each department—but on every single row, `min_dept_salary` just equals that employee's own `salary`! Why?

> **SHORT ANSWER**
>
> **Adding `ORDER BY` inside `OVER(...)` sets the default window frame to `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`—so the "last value" of a frame ending at `CURRENT ROW` is just the current row (or last peer tied with current row)!**

**DETAILED ANSWER**

Either specify the full partition frame explicitly—`ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING`—or rewrite cleanly using **`FIRST_VALUE(salary) OVER (PARTITION BY dept_id ORDER BY salary ASC)`** (whose default frame starting at `UNBOUNDED PRECEDING` always sees row #1!).

**See also:** [SQ2.1](#sq2-1)

---

<a id="sqq-6"></a>

#### SQQ.6 · ★★★ · Scenario: Two concurrent requests hit your PostgreSQL microservice (`READ COMMITTED` default isolation) to claim a promotional reward (`max 1 per user`). Both run `SELECT COUNT(*) FROM claims WHERE user_id = 55` (both get `0`!) and both `INSERT INTO claims(user_id, reward) VALUES (55, 'BONUS')`. There is no unique constraint on `claims(user_id)`. Both succeed, paying the bonus twice! Would switching the transaction to `REPEATABLE READ` alone fix this?

> **SHORT ANSWER**
>
> **NO! Even under PostgreSQL `REPEATABLE READ` (Snapshot Isolation), both transactions read empty snapshots (`count = 0`) and insert two *distinct new physical rows*—zero write-write row overlap occurs, so both commit (a classic Phantom / Write Skew anomaly)!**

**DETAILED ANSWER**

The **#1 defense** for business uniqueness invariants is **always a database `UNIQUE (user_id)` constraint** (paired with `INSERT ... ON CONFLICT DO NOTHING`)! When the invariant isn't simple column uniqueness (e.g., *"max 3 active devices per user"*), either lock the parent `users` row (`SELECT 1 FROM users WHERE id = 55 FOR NO KEY UPDATE`), acquire `pg_advisory_xact_lock(55)`, or run at **`SERIALIZABLE`** with `40001` retry handling.

**See also:** [SQ2.4](#sq2-4) · [SQ4.1](#sq4-1) · [SQ4.3](#sq4-3)

---

<a id="sqq-7"></a>

#### SQQ.7 · ★★ · Scenario: Your PostgreSQL `sessions` table only holds 200,000 active rows (`~40 MB` of actual data), yet disk usage for `sessions` bloated to `38 GB` and simple indexed queries slowed down by $15\times$! Checking `pg_stat_activity`, you spot a forgotten BI script sitting in state `idle in transaction` since Tuesday. How did that single idle connection cause 38 GB of bloat?

> **SHORT ANSWER**
>
> **An open `idle in transaction` connection (if it acquired an `xid` or repeatable snapshot) pins PostgreSQL's global `OldestXmin` horizon back to Tuesday—preventing `autovacuum` from reclaiming *any* dead row versions created by millions of `UPDATE`/`DELETE` statements across the database since Tuesday!**

**DETAILED ANSWER**

Because every `UPDATE` in PostgreSQL appends a new tuple copy, high-churn tables like `sessions` generate millions of dead tuples per day that bloat both heap and B-Tree pages when `autovacuum` is blocked from cleaning past `OldestXmin`. Terminate the stuck session (`pg_terminate_backend(pid)`), enforce **`idle_in_transaction_session_timeout = '30s'`**, and reclaim disk space online via `pg_repack` if needed.

**See also:** [SQ4.2](#sq4-2) · [SQ6.5](#sq6-5)

---

<a id="sqq-8"></a>

#### SQQ.8 · ★★ · Scenario: You migrate an application from Oracle to PostgreSQL. A report concatenating customer names `SELECT first_name || ' ' || middle_name || ' ' || last_name AS full_name FROM customers` suddenly returns `NULL` for 70% of customers who don't have a `middle_name`! Why did it work in Oracle and fail in PostgreSQL?

> **SHORT ANSWER**
>
> **In Oracle, concatenating `NULL` with `||` treats `NULL` like an empty string (`'Rahul' || ' ' || NULL || ' ' || 'Sharma'` $\rightarrow$ `'Rahul  Sharma'`), whereas in ANSI SQL and PostgreSQL, `'text' || NULL` evaluates to `NULL`!**

**DETAILED ANSWER**

Replace raw `||` chains on nullable columns with **`CONCAT_WS(' ', first_name, middle_name, last_name)`** (*Concatenate With Separator*), which cleanly skips `NULL` arguments without leaving double spaces (`'Rahul Sharma'`) and works reliably across PostgreSQL!

**See also:** [SQ1.2](#sq1-2) · [SQ8.1](#sq8-1)

---