
evaluation_questions = [

    # 1. Direct Questions
    {
        "category": "Direct",
        "question": "What is Data Engineering?",
        "expected_sources": ["data_engineering.md"],
        "expected_answer": "Data Engineering is the discipline of designing, building, and maintaining systems that collect, store, process, transform, and deliver data."
    },
    {
        "category": "Direct",
        "question": "What is SQL used for in Data Engineering?",
        "expected_sources": ["sql_fundamentals.md"],
        "expected_answer": "SQL is used to query, manage, transform, and manipulate data in relational databases."
    },
    {
        "category": "Direct",
        "question": "What is Python used for in Data Engineering?",
        "expected_sources": ["python_basics.md"],
        "expected_answer": "Python is used for data processing, automation, ETL pipelines, data cleaning, and integration with data tools."
    },
    {
        "category": "Direct",
        "question": "What is a Data Warehouse?",
        "expected_sources": ["data_warehousing.md"],
        "expected_answer": "A Data Warehouse is a centralized repository that stores integrated historical data for reporting, analysis, and decision-making."
    },
    {
        "category": "Direct",
        "question": "What is Apache Spark?",
        "expected_sources": ["apache_spark.md"],
        "expected_answer": "Apache Spark is an open-source distributed data processing engine designed for large-scale data processing."
    },

    # 2. Follow-up Questions
    {
        "category": "Follow-up",
        "question": "What are its main components?",
        "expected_sources": ["apache_spark.md"],
        "expected_answer": "The main Spark components include the Driver, Executors, Cluster Manager, Jobs, Stages, and Tasks."
    },
    {
        "category": "Follow-up",
        "question": "What are its main responsibilities?",
        "expected_sources": ["data_engineering.md"],
        "expected_answer": "Data Engineering responsibilities include data ingestion, storage, transformation, pipeline development, data quality, integration, and monitoring."
    },
    {
        "category": "Follow-up",
        "question": "What are its key terms?",
        "expected_sources": ["etl_elt.md"],
        "expected_answer": "Key ETL and ELT concepts include Extract, Transform, Load, and the different stages of moving and processing data."
    },
    {
        "category": "Follow-up",
        "question": "What are its main characteristics?",
        "expected_sources": ["data_warehousing.md"],
        "expected_answer": "A Data Warehouse is subject-oriented, integrated, time-variant, and non-volatile."
    },
    {
        "category": "Follow-up",
        "question": "What are its main uses?",
        "expected_sources": ["python_basics.md"],
        "expected_answer": "Python is used for data cleaning, automation, data processing, ETL pipelines, and working with data libraries."
    },

    # 3. Specific Questions
    {
        "category": "Specific",
        "question": "What is the difference between ETL and ELT?",
        "expected_sources": ["etl_elt.md"],
        "expected_answer": "ETL transforms data before loading it into the destination, while ELT loads raw data first and transforms it inside the destination system."
    },
    {
        "category": "Specific",
        "question": "What is the difference between a fact table and a dimension table?",
        "expected_sources": ["data_warehousing.md"],
        "expected_answer": "A fact table stores measurable business events and foreign keys, while a dimension table stores descriptive attributes used to analyze those events."
    },
    {
        "category": "Specific",
        "question": "What is the purpose of data validation?",
        "expected_sources": ["data_engineering.md", "data_warehousing.md"],
        "expected_answer": "Data validation checks that data is accurate, complete, consistent, and meets defined quality rules."
    },
    {
        "category": "Specific",
        "question": "What is Change Data Capture (CDC)?",
        "expected_sources": ["etl_elt.md"],
        "expected_answer": "CDC is a technique that identifies and captures changes made to source data so that only changed data needs to be processed."
    },
    {
        "category": "Specific",
        "question": "What is distributed data processing?",
        "expected_sources": ["apache_spark.md"],
        "expected_answer": "Distributed data processing divides data and computational tasks across multiple machines that work together to process large datasets."
    },

    # 4. Out-of-scope Questions
    {
        "category": "Out-of-scope",
        "question": "What is the capital of Japan?",
        "expected_sources": []
    },
    {
        "category": "Out-of-scope",
        "question": "Who invented the telephone?",
        "expected_sources": []
    },
    {
        "category": "Out-of-scope",
        "question": "What is the chemical formula of water?",
        "expected_sources": []
    },
    {
        "category": "Out-of-scope",
        "question": "Who won the FIFA World Cup in 2022?",
        "expected_sources": []
    },
    {
        "category": "Out-of-scope",
        "question": "What is the population of Tokyo?",
        "expected_sources": []
    }
]
