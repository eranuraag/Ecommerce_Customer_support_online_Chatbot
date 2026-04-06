import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(PROJECT_ROOT))

import gradio as gr
from src.service import run_chat


def chat_fn(message, history):
    result = run_chat(message)

    source_lines = []
    seen = set()

    for source in result["sources"]:
        q = source.get("question", "N/A")
        if q not in seen:
            seen.add(q)
            source_lines.append(f"- {q}")

    sources_text = "\n".join(source_lines) if source_lines else "No sources found."

    confidence_text = f"Confidence: {result['confidence']:.2f}"
    fallback_text = "Fallback used: Yes" if result["fallback"] else "Fallback used: No"

    final_answer = (
        f"{result['answer']}\n\n"
        f"**{confidence_text}**\n"
        f"**{fallback_text}**\n\n"
        f"**Sources used:**\n{sources_text}"
    )

    return final_answer


with gr.Blocks(title="Customer Support AI Assistant") as demo:
    gr.Markdown(
        """
        # Customer Support AI Assistant
        Ask questions about returns, refunds, orders, account help, and support policies.

        This app uses:
        - FAISS for retrieval
        - Ollama (Llama 3) for answer generation
        - confidence scoring
        - fallback handling
        """
    )

    chatbot = gr.Chatbot(height=500)

    gr.ChatInterface(
        fn=chat_fn,
        chatbot=chatbot,
        examples=[
            "How can I return a product?",
            "How do I reset my password?",
            "Can I cancel my order?",
            "How long does shipping take?",
            "Can you tell me about Bitcoin mining?"
        ]
    )

if __name__ == "__main__":
    demo.launch(inbrowser=True)