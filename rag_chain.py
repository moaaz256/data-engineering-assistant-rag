
import os
from pathlib import Path

from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from langchain_chroma import Chroma

from embedding_test import embeddings

from langchain_core.chat_history import InMemoryChatMessageHistory

from vector_store import create_vector_store
import streamlit as st

# Load environment variables
load_dotenv()

# Get Groq API Key
groq_api_key = os.getenv("GROQ_API_KEY")

if not groq_api_key:
    try:
        groq_api_key = st.secrets["GROQ_API_KEY"]
    except Exception:
        raise ValueError(
            "GROQ_API_KEY is missing. Please configure it in .env or Streamlit Secrets."
        )


# Define database path
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "chroma_db"


# Load or create vector database
vector_store = Chroma(
    persist_directory=str(DB_PATH),
    embedding_function=embeddings,
    collection_name="data_engineering_knowledge"
)

# Create vector database if it is empty
if vector_store._collection.count() == 0:
    print("Vector database is empty. Creating it...")
    vector_store = create_vector_store()


# Create Retriever
retriever = vector_store.as_retriever(
    search_kwargs={"k": 3}
)

# Initialize Groq LLM
primary_llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    api_key=groq_api_key
)

fallback_llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0,
    api_key=groq_api_key
)

llm = primary_llm.with_fallbacks(
    [fallback_llm]
)

# Rewrite follow-up questions using conversation history
rewrite_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        Rewrite the user's question into a standalone question
        using the conversation history.

        Keep the original meaning.
        If the question is already clear, return it unchanged.

        Return only the rewritten question.
        """
    ),
    (
        "human",
        """
        Conversation History:
        {history}

        Current Question:
        {question}
        """
    )
])

question_rewriter = rewrite_prompt | primary_llm | StrOutputParser()


# Define Answer Prompt

answer_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are a Data Engineering Knowledge Assistant.

        Answer using ONLY the provided context.

        Rules:
        1. Do not use external knowledge.
        2. If the answer is unavailable, say:
           "I couldn't find this information in the knowledge base."
        3. Never invent facts or sources.
        4. Give clear and structured answers.
        5. Use bullet points when appropriate.
        6. Answer in the same language as the user's question.
        7. When asked about characteristics, responsibilities, components, or lists, include all relevant points available in the context.
        8. Do not skip important details that are directly related to the question.
        9. If a specific detail is not available in the context, do not guess or complete it using external knowledge.

        Conversation History:
        {history}

        Context:
        {context}
        """
    ),
    ("human", "{question}")
])


# Build Answer Chain
answer_chain = answer_prompt | llm | StrOutputParser()

# Format retrieved documents


def format_docs(documents):

    formatted_docs = []

    for document in documents:

        source = document.metadata.get(
            "source",
            "Unknown"
        )

        content = document.page_content

        formatted_docs.append(
            f"Source: {source}\nContent: {content}"
        )

    return "\n\n".join(formatted_docs)


# Store conversation history
store = {}


def get_session_history(session_id: str):

    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()

    return store[session_id]


# Function to ask questions


def ask_question(question, session_id="default"):

    # 1. Get previous conversation history
    history = get_session_history(session_id)

    chat_history = history.messages

    history_text = "\n".join(
        f"{message.type}: {message.content}"
        for message in chat_history
    )

    # 2. Rewrite follow-up questions
    if chat_history:

        rewritten_question = question_rewriter.invoke({
            "history": history_text,
            "question": question
        })

    else:
        rewritten_question = question

    print("\nOriginal Question:", question)
    print("Rewritten Question:", rewritten_question)

    # 3. Retrieve documents using rewritten question
    documents = retriever.invoke(rewritten_question)

    # 4. Format retrieved documents
    context = format_docs(documents)

    # 5. Generate answer using the same retrieved documents
    answer = answer_chain.invoke({
        "question": question,
        "history": history_text,
        "context": context
    })

    # 6. Extract sources
    sources = list(dict.fromkeys(
        document.metadata.get("source", "Unknown")
        for document in documents
    ))

    # 7. Update conversation history
    history.add_user_message(question)
    history.add_ai_message(answer)

    return {
        "answer": answer,
        "sources": sources,
        "context": context,
        "rewritten_question": rewritten_question
    }


# Test the RAG system
if __name__ == "__main__":

    session_id = "test_session"

    result1 = ask_question(
        "What is Apache Spark?",
        # "Explain the main concepts of Apache Spark.",
        session_id
    )

    print("\nQuestion 1:")
    print("What is Apache Spark?")

    print("\nAnswer 1:")
    print(result1["answer"])

    result2 = ask_question(
        "What are its main components?",
        session_id
    )

    print("\nQuestion 2:")
    print("What are its main components?")

    print("\nAnswer 2:")
    print(result2["answer"])
