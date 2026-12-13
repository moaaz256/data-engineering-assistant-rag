from langchain_huggingface import HuggingFaceEmbeddings


# Initialize the embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# Convert text into a vector
text = "What is a Data Warehouse?"

vector = embeddings.embed_query(text)


# Display the results
print("Original Text:", text)

print("Vector Dimensions:", len(vector))

print("First 10 Values:", vector[:10])
