# Data Engineering Knowledge Assistant

An intelligent Retrieval-Augmented Generation (RAG) assistant that answers questions about Data Engineering using a dedicated knowledge base.

Built with LangChain, Groq, ChromaDB, and Streamlit, the application retrieves relevant information from uploaded documents and generates context-grounded answers with source references.

## Project Overview

The Data Engineering Knowledge Assistant is designed to provide reliable answers to questions related to:

- Python Fundamentals
- SQL Fundamentals
- Data Engineering
- Data Warehousing
- ETL & ELT
- Apache Spark

The system uses Retrieval-Augmented Generation (RAG) to ensure that answers are based exclusively on the provided knowledge base rather than relying on the language model's general knowledge.

If the requested information is not available, the assistant responds:

`I couldn't find this information in the knowledge base.`

## Key Features

- **Document Loading:** Loads Markdown documents from a local knowledge base.
- **Text Splitting:** Uses Recursive Character Text Splitter to divide documents into manageable chunks.
- **Semantic Search:** Retrieves relevant information using vector embeddings.
- **Vector Database:** Stores and searches document embeddings using ChromaDB.
- **RAG Pipeline:** Generates answers grounded in retrieved context.
- **LLM Fallback:** Uses a fallback language model when the primary model is unavailable.
- **Conversation Memory:** Maintains conversation history across multiple questions.
- **Question Rewriting:** Converts follow-up questions into standalone questions using conversation history.
- **Source Attribution:** Displays the documents used to generate each answer.
- **Interactive Interface:** Provides a chat interface built with Streamlit.
- **Evaluation:** Measures answer correctness, faithfulness, source matching, response time, and out-of-scope rejection.

## Architecture

The application follows this RAG workflow:

1. **Document Loading:** Load Markdown documents from the knowledge base.
2. **Text Splitting:** Divide documents into chunks with controlled overlap.
3. **Embedding Generation:** Convert text chunks into numerical vector representations.
4. **Vector Storage:** Store embeddings in ChromaDB.
5. **Question Processing:** Rewrite follow-up questions using conversation history when necessary.
6. **Retrieval:** Retrieve the most relevant document chunks.
7. **Answer Generation:** Pass the retrieved context to the language model.
8. **Source Attribution:** Return the generated answer alongside its source documents.

## Technology Stack

| Technology                | Purpose                                            |
| ------------------------- | -------------------------------------------------- |
| Python                    | Core programming language                          |
| LangChain                 | RAG pipeline and LLM integration                   |
| Groq                      | Language model inference                           |
| ChromaDB                  | Vector database                                    |
| Sentence Transformers     | Text embeddings                                    |
| Streamlit                 | Interactive user interface                         |
| Hugging Face              | Provides the pretrained embedding model            |
| Streamlit                 | Interactive user interface and application hosting |

### Models

**Embedding Model:**

- `sentence-transformers/all-MiniLM-L6-v2`

**Primary LLM:**

- `openai/gpt-oss-120b`

**Fallback LLM:**

- `openai/gpt-oss-20b`

## Project Structure

```text
Data-Engineering-Knowledge-Assistant/
│
├── data_engineering_rag_dataset/
│   └── documents/
│       ├── apache_spark.md
│       ├── data_engineering.md
│       ├── data_warehousing.md
│       ├── etl_elt.md
│       ├── python_basics.md
│       └── sql_fundamentals.md
│
│
├── app.py
├── data_loader.py
├── text_splitter.py
├── embedding_test.py
├── vector_store.py
├── retrieval_test.py
├── model_test.py
├── rag_chain.py
├── rag_evaluator.py
├── evaluation_questions.py
├── evaluation.py
│
├── evaluation_results.csv
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation & Setup

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd Data-Engineering-Knowledge-Assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own Groq API key.

**Important:** Never upload your `.env` file or expose your API key publicly.

### 5. Build the Vector Database

The application automatically creates the ChromaDB vector database if it does not exist or is empty.

There is no need to manually build the database before running the application.

You can also create it manually by running:

```bash
python vector_store.py

### 6. Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal to start chatting with the assistant.

## Evaluation

The system was evaluated using 20 test questions across different categories:

- Direct Questions
- Follow-up Questions
- Specific Questions
- Out-of-scope Questions

An LLM-as-a-Judge approach was used to evaluate answer correctness and faithfulness against expected answers and retrieved context.

### Evaluation Results

| Metric                          |       Result |
| ------------------------------- | -----------: |
| Total Questions                 |           20 |
| In-scope Questions Answered     |      15 / 15 |
| Correct Out-of-scope Rejections |        5 / 5 |
| Correct Source Matches          |      15 / 15 |
| Average Response Time           | 4.39 seconds |
| Average Correctness Score       |     4.53 / 5 |
| Average Faithfulness Score      |     4.87 / 5 |

**Evaluation Summary:**

The system successfully answered all in-scope questions, correctly rejected all out-of-scope questions, and matched all expected sources.

The results demonstrate strong answer correctness and faithfulness to the retrieved knowledge base.

_Note: Correctness and faithfulness scores are based on LLM-as-a-Judge evaluation._

## Future Improvements

- Expand the knowledge base with additional Data Engineering topics.
- Improve retrieval quality through advanced retrieval strategies.
- Add document upload functionality.
- Introduce more comprehensive evaluation datasets.
- Improve response generation and retrieval efficiency.

## Deployment

The application is deployed using Streamlit Community Cloud.

To deploy your own instance:

1. Push the project to a GitHub repository.
2. Open [Streamlit Community Cloud](https://share.streamlit.io/).
3. Connect your GitHub account.
4. Select the project repository and `app.py` as the main file.
5. Add `GROQ_API_KEY` under App Settings → Secrets.
6. Deploy the application.

## License

This project was developed for educational and learning purposes.
