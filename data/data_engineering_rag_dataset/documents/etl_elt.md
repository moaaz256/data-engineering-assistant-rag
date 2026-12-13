# ETL and ELT for Data Engineering

## ETL definition
ETL stands for Extract, Transform, Load:
1. **Extract** data from source systems.
2. **Transform** it before loading into the target.
3. **Load** the transformed data into the destination.

ETL is often used when transformation and validation are performed in an integration layer before data reaches the target warehouse.

## ELT definition
ELT stands for Extract, Load, Transform:
1. **Extract** data from source systems.
2. **Load** raw or lightly processed data into the target platform.
3. **Transform** it inside the target platform.

ELT is common in cloud data platforms that can scale storage and compute for transformations. Both patterns can coexist in one architecture.

## ETL vs. ELT
| Aspect | ETL | ELT |
|---|---|---|
| Transformation timing | Before target loading | After initial target loading |
| Raw data in target | May not be retained | Commonly retained |
| Compute location | Integration/ETL environment | Target data platform |
| Typical benefit | Control before loading | Flexible reprocessing using landed data |
| Consideration | May add an intermediate processing step | Requires governance of raw and transformed layers |

Neither approach is universally better. Choose based on data volume, latency, platform capabilities, governance, security, and operational requirements.

## Typical pipeline stages
A production pipeline often includes source extraction, schema validation, landing/staging, cleaning, standardization, deduplication, business-rule transformations, loading, reconciliation, monitoring, and failure recovery.

## Batch and streaming
- **Batch processing** processes a bounded collection of records at intervals or on a schedule.
- **Stream processing** processes continuously arriving events, often with low-latency requirements.

A system can combine both patterns. The choice depends on freshness requirements, event volume, complexity, and cost.

## Incremental loading
An incremental pipeline processes only new or changed data rather than reprocessing the full dataset every run. Common approaches include a reliable `updated_at` timestamp, increasing sequence IDs, Change Data Capture (CDC), or source-provided change logs.

Incremental loading requires careful handling of late-arriving updates, deleted records, duplicate delivery, and the initial full load.

## Idempotency and retries
A pipeline is idempotent when rerunning the same logical input does not create unintended duplicate effects. Common techniques include upserts using stable business keys, deduplication before merging, tracking processed batches, and publishing only after validation.

Retries should target transient failures. Repeating a non-idempotent operation without safeguards can duplicate data.

## Orchestration and observability
An orchestrator schedules tasks and manages dependencies, retries, and execution state. Observability includes logs, metrics, lineage, freshness checks, and alerts. A successful pipeline should be measurable, not merely executable.

## Key terms
- **CDC**: Change Data Capture; a method for identifying source data changes.
- **Incremental load**: loading only new or changed records.
- **Orchestration**: coordinating tasks and dependencies.
- **Data lineage**: tracking where data came from and how it changed.
- **Data freshness**: how up-to-date a dataset is.

## Source references
- Microsoft Fabric dimensional modeling: https://learn.microsoft.com/en-us/fabric/data-warehouse/dimensional-modeling-overview
- Snowflake tutorials for data loading: https://docs.snowflake.com/en/tutorials
