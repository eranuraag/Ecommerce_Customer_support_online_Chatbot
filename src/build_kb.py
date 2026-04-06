#This converts the raw FAQ data into RAG-ready documents.
import json
import pandas as pd
from src.config import FAQ_CSV_PATH, DATA_PROCESSED, DOCS_JSONL_PATH

def build_documents(df: pd.DataFrame) -> list[dict]:
    docs = []

    for idx, row in df.iterrows():
        question = str(row["question"]).strip()
        answer = str(row["answer"]).strip()

        content = f"""FAQ Entry
Question: {question}
Answer: {answer}
"""

        docs.append(
            {
                "doc_id": f"faq_{idx}",
                "source": "MakTek/Customer_support_faqs_dataset",
                "question": question,
                "answer": answer,
                "content": content,
            }
        )

    return docs

def main() -> None:
    DATA_PROCESSED.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(FAQ_CSV_PATH)
    docs = build_documents(df)

    with open(DOCS_JSONL_PATH, "w", encoding="utf-8") as f:
        for doc in docs:
            f.write(json.dumps(doc, ensure_ascii=False) + "\n")

    print(f"Saved {len(docs)} documents to: {DOCS_JSONL_PATH}")

if __name__ == "__main__":
    main()