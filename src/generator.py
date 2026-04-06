from langchain_ollama import ChatOllama
from src.retriever import retrieve_docs_with_scores
from src.confidence import compute_confidence

LOW_CONFIDENCE_THRESHOLD = 0.35


def format_context(results) -> str:
    context_blocks = []
    for i, (doc, score) in enumerate(results, start=1):
        block = f"""Source {i}
Question: {doc.metadata.get("question", "N/A")}
Content: {doc.page_content}
"""
        context_blocks.append(block)

    return "\n\n".join(context_blocks)


def build_prompt(query: str, context: str, history_text: str = "") -> str:
    prompt = f"""
You are a customer support AI assistant.

Use ONLY the provided context to answer the user.
If the answer is not clearly supported by the context, say:
"I’m not fully confident based on the available support documents."

Keep the answer concise, practical, and user-friendly.

Recent conversation:
{history_text}

Context:
{context}

User question:
{query}

Answer:
"""
    return prompt.strip()


def format_history(history, max_turns: int = 3) -> str:
    if not history:
        return ""

    recent = history[-max_turns:]
    lines = []

    for turn in recent:
        user_msg = turn.get("user", "")
        assistant_msg = turn.get("assistant", "")
        lines.append(f"User: {user_msg}")
        lines.append(f"Assistant: {assistant_msg}")

    return "\n".join(lines)


def generate_answer(query: str, history=None) -> dict:
    if history is None:
        history = []

    results = retrieve_docs_with_scores(query, k=3)
    confidence = compute_confidence(results)

    sources = []
    for doc, score in results:
        sources.append(
            {
                "source": doc.metadata.get("source"),
                "question": doc.metadata.get("question"),
                "score": float(round(score, 3)),
            }
        )

    if confidence < LOW_CONFIDENCE_THRESHOLD:
        return {
            "answer": (
                "I’m not fully confident based on the available support documents. "
                "Please rephrase your question or contact human support for help."
            ),
            "sources": sources,
            "confidence": float(confidence),
            "fallback": True,
        }

    context = format_context(results)
    history_text = format_history(history)
    prompt = build_prompt(query, context, history_text)

    llm = ChatOllama(
        model="llama3",
        temperature=0
    )

    response = llm.invoke(prompt)

    return {
        "answer": response.content,
        "sources": sources,
        "confidence": float(confidence),
        "fallback": False,
    }