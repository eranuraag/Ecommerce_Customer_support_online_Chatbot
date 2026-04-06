from src.generator import generate_answer

chat_memory = []


def run_chat(message: str) -> dict:
    global chat_memory

    result = generate_answer(message, history=chat_memory)

    chat_memory.append(
        {
            "user": message,
            "assistant": result["answer"]
        }
    )

    if len(chat_memory) > 6:
        chat_memory = chat_memory[-6:]

    return result