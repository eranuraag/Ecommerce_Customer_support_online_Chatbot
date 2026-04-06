import json
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from src.config import DATA_PROCESSED, VECTORSTORE_DIR

CHUNK_PATH = DATA_PROCESSED / "kb_chunks.jsonl"


def load_chunks():
    texts = []
    metadatas = []

    with open(CHUNK_PATH, "r", encoding="utf-8") as f:
        for line in f:
            chunk = json.loads(line)
            texts.append(chunk["text"])
            metadatas.append(
                {
                    "chunk_id": chunk["chunk_id"],
                    "source": chunk["source"],
                    "question": chunk["question"],
                }
            )

    return texts, metadatas


def main():
    texts, metadatas = load_chunks()

    embeddings = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

    db = FAISS.from_texts(
        texts=texts,
        embedding=embeddings,
        metadatas=metadatas,
    )

    VECTORSTORE_DIR.mkdir(parents=True, exist_ok=True)
    db.save_local(str(VECTORSTORE_DIR))

    print("FAISS index created successfully (FREE version)")


if __name__ == "__main__":
    main()