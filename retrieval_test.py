# # from pathlib import Path
# # from langchain_chroma import Chroma

# # from embedding_test import embeddings


# # # Get database path
# # BASE_DIR = Path(__file__).resolve().parent
# # DB_PATH = BASE_DIR / "chroma_db"


# # # Load existing vector database
# # vector_store = Chroma(
# #     persist_directory=str(DB_PATH),
# #     embedding_function=embeddings,
# #     collection_name="data_engineering_knowledge"
# # )


# # # Create a search query
# # query = "What is Apache Spark and how does it work?"


# # # Retrieve the 3 most relevant chunks
# # results = vector_store.similarity_search(
# #     query,
# #     k=3
# # )


# # # Display retrieved results
# # print("User Question:", query)

# # print("\nRetrieved Chunks:")

# # for i, document in enumerate(results, start=1):

# #     print(f"\nResult {i}")

# #     print("Source:", document.metadata["source"])

# #     print("Content:")
# #     print(document.page_content)


# # from vector_store import vector_store

# query = "What is data engineering?"

# results = vector_store.similarity_search_with_relevance_scores(
#     query,
#     k=5
# )

# for i, (document, score) in enumerate(results, 1):

#     print(f"\nResult {i}")
#     print("Source:", document.metadata.get("source"))
#     print("Relevance Score:", round(score, 4))
#     print("Content:")
#     print(document.page_content[:500])
#     print("-" * 60)


from langchain_chroma import Chroma
from embedding_test import embeddings

from pathlib import Path

# Database path
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "chroma_db"

# Load existing vector database
vector_store = Chroma(
    persist_directory=str(DB_PATH),
    embedding_function=embeddings,
    collection_name="data_engineering_knowledge"
)

# Search query
query = "What is data engineering?"

results = vector_store.similarity_search_with_relevance_scores(
    query,
    k=5
)

for i, (document, score) in enumerate(results, 1):

    print(f"\nResult {i}")
    print("Source:", document.metadata.get("source"))
    print("Relevance Score:", round(score, 4))
    print("Content:")
    print(document.page_content[:500])
    print("-" * 60)
