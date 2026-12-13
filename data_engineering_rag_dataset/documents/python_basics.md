# Python Fundamentals for Data Engineering

## Purpose
Python helps data engineers automate ingestion, validation, transformation, file handling, API calls, and pipeline orchestration. SQL is commonly used for transformations inside databases, while Python is useful for connecting systems and coordinating workflows.

## Core data structures
- **List**: ordered, mutable collection; useful for batches of records.
- **Tuple**: ordered, immutable collection.
- **Dictionary**: key-value mapping; useful for representing a row or JSON object.
- **Set**: collection of unique values; useful for membership checks and deduplication.

```python
record = {"customer_id": 101, "country": "Egypt", "active": True}
records = [record, {"customer_id": 102, "country": "Jordan", "active": False}]
```

## Files and formats
Python can process CSV, JSON, and text files. Use context managers (`with`) so files are closed reliably.

```python
import json

with open("config.json", "r", encoding="utf-8") as file:
    config = json.load(file)
```

For CSV files, use the standard `csv` module or pandas. For large files, process records in batches instead of loading everything into memory.

## Exceptions and data quality
Use exceptions to handle expected failures such as missing files, invalid values, or network errors. Avoid silently ignoring errors.

```python
try:
    quantity = int("25")
except ValueError as error:
    print(f"Invalid quantity: {error}")
```

Typical validation checks include required columns, null IDs, expected data types, duplicate business keys, valid date formats, and numeric ranges.

## APIs and ingestion
An API allows one application to request data from another. A typical ingestion script sends an HTTP request, checks the response status, parses JSON, validates the payload, and writes the result to storage. Production pipelines should use timeouts, safe retries, protected credentials, and logging.

## Batch processing and idempotency
Batch processing handles a group of records at scheduled intervals. A robust batch job should be repeatable and observable. **Idempotency** means repeating the same logical operation does not create unintended duplicate effects.

## Best practices
1. Keep credentials outside source code, such as in environment variables.
2. Log operational information without logging secrets.
3. Validate input data before loading it.
4. Separate ingestion, validation, transformation, and loading into functions.
5. Process large datasets incrementally or in chunks.
6. Make failures visible with useful error messages.

## Key terms
- **Ingestion**: bringing data from a source into a pipeline.
- **Transformation**: changing data structure, format, or values.
- **Validation**: checking that data meets defined rules.
- **Idempotency**: safe repetition of an operation.
- **Batch**: a group of records processed together.

## Source references
- Python Tutorial: https://docs.python.org/3/tutorial/
- Python `json` module: https://docs.python.org/3/library/json.html
- Python `csv` module: https://docs.python.org/3/library/csv.html
