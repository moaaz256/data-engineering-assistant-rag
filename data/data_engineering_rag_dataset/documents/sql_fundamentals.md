# SQL Fundamentals for Data Engineering

## What is SQL?
Structured Query Language (SQL) is used to define, query, and manipulate data in relational database systems. Data engineers use SQL to inspect source data, validate loads, transform datasets, and build analytical tables.

## Basic query structure
```sql
SELECT customer_id, city
FROM customers
WHERE country = 'Egypt'
ORDER BY customer_id;
```
- `SELECT` chooses columns or expressions.
- `FROM` identifies the source table.
- `WHERE` filters rows.
- `ORDER BY` sorts the result.

## Aggregation
Aggregate functions summarize multiple rows. Common examples include `COUNT`, `SUM`, `AVG`, `MIN`, and `MAX`.

```sql
SELECT country, COUNT(*) AS customer_count
FROM customers
GROUP BY country
HAVING COUNT(*) >= 10;
```
`GROUP BY` creates groups. `HAVING` filters groups after aggregation, while `WHERE` filters rows before grouping.

## Joins
- **INNER JOIN** returns rows with matching values in both tables.
- **LEFT JOIN** returns every row from the left table and matching rows from the right; unmatched right-side columns are NULL.
- **RIGHT JOIN** is the reverse of LEFT JOIN.
- **FULL OUTER JOIN** returns matched rows and unmatched rows from both sides, where supported.
- **CROSS JOIN** returns combinations of every row from both tables.

```sql
SELECT o.order_id, c.customer_name
FROM orders AS o
INNER JOIN customers AS c
    ON o.customer_id = c.customer_id;
```

## NULL handling
`NULL` represents missing or unknown information. It is not equal to zero or an empty string. Use `IS NULL` or `IS NOT NULL` to test it. `COALESCE` returns the first non-NULL expression.

## Common Table Expressions
A Common Table Expression (CTE) names a query result temporarily within a statement.

```sql
WITH customer_totals AS (
    SELECT customer_id, SUM(amount) AS total_amount
    FROM orders
    GROUP BY customer_id
)
SELECT *
FROM customer_totals
WHERE total_amount > 1000;
```

## Window functions
Window functions calculate values across related rows without collapsing them into one row per group. Common examples include `ROW_NUMBER`, `RANK`, `DENSE_RANK`, `LAG`, and `LEAD`.

```sql
SELECT customer_id, order_date, amount,
       ROW_NUMBER() OVER (
           PARTITION BY customer_id
           ORDER BY order_date DESC
       ) AS order_number
FROM orders;
```
`PARTITION BY` defines groups. `ORDER BY` defines order within each group. `ROW_NUMBER` assigns a unique sequential number within each partition.

## Deduplication pattern
A common data-cleaning pattern ranks rows by a business key and retains the preferred record.

```sql
WITH ranked AS (
    SELECT *,
           ROW_NUMBER() OVER (
               PARTITION BY customer_id
               ORDER BY updated_at DESC
           ) AS rn
    FROM staging_customers
)
SELECT *
FROM ranked
WHERE rn = 1;
```
This keeps the latest row per customer, assuming `updated_at` identifies the newest record. Add a deterministic tie-breaker if timestamps can tie.

## Transactions and quality checks
A transaction groups operations into a unit. `COMMIT` saves changes; `ROLLBACK` reverses uncommitted changes. Syntax and behavior vary by database.

Useful checks include source/target row counts, business-key uniqueness, required fields, referential integrity, date ranges, and query performance.

## Key terms
- **Primary key**: uniquely identifies a row.
- **Foreign key**: references a key in another table.
- **CTE**: named temporary result within a SQL statement.
- **Window function**: calculation across related rows while preserving row-level output.
- **Deduplication**: identifying and handling repeated records.

## Source references
- Microsoft SQL Server documentation: https://learn.microsoft.com/en-us/sql/sql-server/
- SQL Server query data documentation: https://learn.microsoft.com/en-us/sql/t-sql/queries/queries
