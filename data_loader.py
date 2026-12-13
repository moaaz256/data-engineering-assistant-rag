
from pathlib import Path
from langchain_community.document_loaders import DirectoryLoader, TextLoader


# Get the project directory
BASE_DIR = Path(__file__).resolve().parent

# Define documents folder
DATA_PATH = BASE_DIR / "data_engineering_rag_dataset" / "documents"


def load_documents():
    """Load all Markdown documents from the documents folder."""

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Documents folder not found: {DATA_PATH}"
        )

    loader = DirectoryLoader(
        str(DATA_PATH),
        glob="**/*.md",
        loader_cls=TextLoader,
        loader_kwargs={"encoding": "utf-8"},
        show_progress=True
    )

    documents = loader.load()

    if not documents:
        raise ValueError("No Markdown documents found!")

    # Keep a clean source filename in metadata
    for document in documents:
        document.metadata["source"] = Path(
            document.metadata["source"]
        ).name

    return documents


if __name__ == "__main__":
    docs = load_documents()

    print(f"\nTotal documents loaded: {len(docs)}")

    for i, doc in enumerate(docs, start=1):
        print(f"\nDocument {i}")
        print(f"Source: {doc.metadata['source']}")
        print(f"Characters: {len(doc.page_content)}")
        print(f"Preview: {doc.page_content[:150]}...")
