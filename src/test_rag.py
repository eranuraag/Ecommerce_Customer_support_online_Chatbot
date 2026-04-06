from src.generator import generate_answer


def main():
    query = "How can I return a product?"

    result = generate_answer(query)

    print("\n=== FINAL ANSWER ===")
    print(result["answer"])

    print("\n=== SOURCES ===")
    for source in result["sources"]:
        print(source)

    print("\n=== RETRIEVED CONTEXT ===")
    print(result["retrieved_context"])


if __name__ == "__main__":
    main()