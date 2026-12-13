# Apache Spark and PySpark Fundamentals

## What is Apache Spark?

Apache Spark is a distributed data processing engine used for large-scale data workloads. It processes data across multiple machines and provides APIs for SQL, DataFrames, streaming, and machine learning.

**PySpark** is the Python API for Apache Spark.

## Core concepts

- **Driver**: coordinates the Spark application and creates the execution plan.
- **Executor**: process that runs tasks and stores data for an application.
- **Cluster manager**: allocates resources to applications.
- **Job**: computation triggered by an action.
- **Stage**: group of tasks that can run without a shuffle boundary.
- **Task**: unit of work sent to an executor, often operating on a partition.

## DataFrames

A Spark DataFrame is a distributed collection of data organized into named columns. It resembles a relational table and supports selecting, filtering, joining, and aggregating.

```python
from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder.appName("SalesExample").getOrCreate()
sales = spark.read.option("header", True).option("inferSchema", True).csv("sales.csv")
filtered = sales.filter(col("amount") > 100)
filtered.show()
```

For production data, explicitly defining a schema is often preferable to relying on schema inference.

## Transformations and actions

- **Transformations** define a new DataFrame or RDD from an existing one. Examples include `select`, `filter`, and `join`.
- **Actions** trigger execution and return a result or write output. Examples include `count`, `collect`, `show`, and writing a DataFrame.

Spark evaluates many transformations lazily. It builds a plan and executes work when an action requires a result.

## Lazy evaluation

Lazy evaluation delays execution until an action is called. This allows Spark to optimize a sequence of transformations, but an error may appear only when an action triggers execution.

## Partitions and shuffles

A partition is a logical chunk of distributed data. Tasks generally process partitions in parallel. A **shuffle** redistributes data across partitions, often during large joins, `groupBy`, or repartitioning. Shuffles can be expensive because they involve network and disk activity.

## Narrow and wide transformations

- **Narrow transformation**: each output partition depends on a limited number of input partitions. Examples often include `map` and `filter`.
- **Wide transformation**: output partitions may depend on many input partitions and commonly require a shuffle. Examples include many `groupBy` and join operations.

## Performance practices

1. Select only the columns needed.
2. Filter early when it reduces the amount of data processed.
3. Avoid collecting large datasets to the driver.
4. Use appropriate partitioning for workload size and data distribution.
5. Inspect execution plans with `explain()`.
6. Cache only DataFrames reused enough to justify the memory cost.
7. Watch for data skew, where a small number of keys account for many records.

## Spark SQL

Spark SQL provides SQL support for structured data. A DataFrame can be registered as a temporary view and queried with SQL.

```python
sales.createOrReplaceTempView("sales")
result = spark.sql("""
    SELECT region, SUM(amount) AS total_amount
    FROM sales
    GROUP BY region
""")
```

## Distributed Data Processing

Distributed Data Processing is a computing approach that divides large datasets and computational tasks into smaller parts and processes them across multiple machines.

Instead of relying on a single computer, distributed processing uses multiple computers working together to process data efficiently.

Apache Spark supports distributed data processing by dividing data into partitions and executing tasks across multiple worker nodes.

### Benefits of Distributed Data Processing

- Scalability: Processing capacity can increase by adding more machines.
- Performance: Multiple machines can process different parts of the data simultaneously.
- Fault Tolerance: Distributed systems can recover from certain failures.
- Large-scale Processing: Enables processing datasets that are too large for a single machine.

## Key terms

- **RDD**: Resilient Distributed Dataset, a lower-level distributed collection abstraction.
- **DataFrame**: distributed data organized into named columns.
- **Lazy evaluation**: delaying execution until an action is called.
- **Shuffle**: redistribution of data across partitions.
- **Data skew**: uneven distribution of data that can create slow tasks.

## Source references

- Apache Spark / PySpark overview: https://spark.apache.org/docs/latest/api/python/
- PySpark DataFrame guide: https://spark.apache.org/docs/latest/api/python/user_guide/dataframes.html
- PySpark tutorials: https://spark.apache.org/docs/latest/api/python/tutorial/index.html
