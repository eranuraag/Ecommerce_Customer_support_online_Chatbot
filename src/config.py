from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_RAW = PROJECT_ROOT / "data" / "raw"
DATA_PROCESSED = PROJECT_ROOT / "data" / "processed"
VECTORSTORE_DIR = PROJECT_ROOT / "data" / "vectorstore"

FAQ_CSV_PATH = DATA_RAW / "customer_support_faqs.csv"
DOCS_JSONL_PATH = DATA_PROCESSED / "kb_docs.jsonl"