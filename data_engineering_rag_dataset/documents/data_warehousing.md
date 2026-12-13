# Data Warehousing Fundamentals

## What is a data warehouse?
A data warehouse integrates data from multiple sources and supports reporting, analytics, and decision-making. It commonly stores historical, structured data prepared for analytical queries.

- **OLTP systems** support day-to-day transactions, such as inserting an order or updating an account.
- **OLAP systems** support analytical workloads, such as summarizing sales by month, product, and region.

This is a general distinction; modern platforms may support mixed workloads.

## Common warehouse architecture
1. **Source systems**: applications, operational databases, files, and APIs.
2. **Ingestion**: extracts or receives source data.
3. **Landing or staging area**: stores incoming data before full transformation.
4. **Transformation layer**: cleans, standardizes, and combines records.
5. **Serving layer**: exposes trusted tables for analytics and reporting.

## Fact and dimension tables
A dimensional model commonly separates facts from dimensions.

### Fact table
A fact table stores measurable business events or observations, such as sales, shipments, or payments. It usually contains foreign keys to dimensions and numeric measures.

**Grain** describes exactly what one row represents. For example, one row per order line differs from one row per complete order.

### Dimension table
A dimension table stores descriptive context used to filter and group facts. Examples include customer, product, store, and date dimensions.

## Star schema
A star schema places a fact table at the center and connects it directly to dimension tables. It is commonly used for analytical workloads because its structure is understandable and supports filtering, grouping, and summarization.

Example:
- `fact_sales`: date_key, product_key, customer_key, quantity, sales_amount
- `dim_date`: date_key, full_date, month, year
- `dim_product`: product_key, product_name, category
- `dim_customer`: customer_key, customer_name, city

Dimension tables provide descriptive attributes. Fact tables provide events and measures.

## Snowflake schema
A snowflake schema normalizes some dimensions into additional related tables. For example, product category details may be separated from the product dimension. This can reduce repeated attributes but introduces more joins and complexity.

## Slowly Changing Dimensions
Slowly Changing Dimensions (SCDs) manage changes to dimension attributes over time.
- **Type 1** overwrites the old attribute value; historical values are not preserved.
- **Type 2** creates a new dimension row for a changed entity version, often with effective dates and a current-row indicator. This preserves history.

Choose an SCD approach based on whether historical analysis must reflect old attribute values.

## Medallion architecture
A common lakehouse organization uses three logical layers:
- **Bronze**: raw or minimally changed source data.
- **Silver**: cleaned, standardized, deduplicated, and conformed data.
- **Gold**: business-ready datasets, often aggregated or modeled for reporting.

These are logical organization patterns, not mandatory physical technologies.

## Data quality checks
Check uniqueness of dimension keys, valid foreign-key relationships, consistent fact-table grain, completeness of required attributes, valid measures and dates, and reconciliation between source and loaded totals.

## Key terms
- **OLTP**: Online Transaction Processing.
- **OLAP**: Online Analytical Processing.
- **Fact**: measurable event or observation.
- **Dimension**: descriptive context for analysis.
- **Grain**: meaning of one row in a fact table.
- **SCD**: method for managing changes to dimension attributes.

## Source references
- Microsoft Fabric dimensional modeling: https://learn.microsoft.com/en-us/fabric/data-warehouse/dimensional-modeling-overview
- Microsoft Power BI star schema guidance: https://learn.microsoft.com/en-us/power-bi/guidance/star-schema
