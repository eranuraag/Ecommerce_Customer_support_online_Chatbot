from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from src.config import VECTORSTORE_DIR


def main():
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    db = FAISS.load_local(
        str(VECTORSTORE_DIR),
        embeddings,
        allow_dangerous_deserialization=True
    )

    query = "How can I return a product?"
    results = db.similarity_search(query, k=3)

    for i, res in enumerate(results, start=1):
        print(f"\n--- Result {i} ---")
        print("Metadata:", res.metadata)
        print("Content:", res.page_content)


if __name__ == "__main__":
    main()