from datasets import load_dataset
from src.config import DATA_RAW, FAQ_CSV_PATH

def main() -> None:
    DATA_RAW.mkdir(parents=True, exist_ok=True)

    dataset = load_dataset("MakTek/Customer_support_faqs_dataset")
    df = dataset["train"].to_pandas()

    df.to_csv(FAQ_CSV_PATH, index=False)
    print(f"Saved dataset to: {FAQ_CSV_PATH}")
    print(df.head())

if __name__ == "__main__":
    main()