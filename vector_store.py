from langchain_chroma import Chroma

from data_loader import load_documents
from text_splitter import split_documents
from embedding_test import embeddings


# Database storage location
BASE_DIR = __import__("pathlib").Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "chroma_db"


def create_vector_store():

    # Load documents
    documents = load_documents()

    # Split documents into chunks
    chunks = split_documents(documents)

    # Create ChromaDB vector store
    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=str(DB_PATH),
        collection_name="data_engineering_knowledge"
    )

    return vector_store


if __name__ == "__main__":

    vector_store = create_vector_store()

    print("\nVector database created successfully!")

    print("Stored chunks:", vector_store._collection.count())
