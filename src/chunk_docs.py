import json
from langchain_text_splitters import RecursiveCharacterTextSplitter

from src.config import DOCS_JSONL_PATH, DATA_PROCESSED

CHUNK_PATH = DATA_PROCESSED / "kb_chunks.jsonl"


def load_docs():
    docs = []
    with open(DOCS_JSONL_PATH, "r", encoding="utf-8") as f:
        for line in f:
            docs.append(json.loads(line))
    return docs


def main():
    docs = load_docs()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=50
    )

    all_chunks = []

    for doc in docs:
        chunks = splitter.split_text(doc["content"])

        for i, chunk in enumerate(chunks):
            all_chunks.append(
                {
                    "chunk_id": f"{doc['doc_id']}_chunk_{i}",
                    "text": chunk,
                    "source": doc["doc_id"],
                    "question": doc["question"],
                }
            )

    with open(CHUNK_PATH, "w", encoding="utf-8") as f:
        for chunk in all_chunks:
            f.write(json.dumps(chunk, ensure_ascii=False) + "\n")

    print(f"Saved {len(all_chunks)} chunks to {CHUNK_PATH}")


if __name__ == "__main__":
    main()  