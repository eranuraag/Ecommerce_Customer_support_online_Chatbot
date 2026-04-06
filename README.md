# 🤖 Customer Support AI Assistant (RAG + Ollama + FAISS)

A production-style AI chatbot that answers customer support queries using Retrieval-Augmented Generation (RAG), built with a fully open-source stack.

---

## 🚀 Overview

This project demonstrates an end-to-end AI system that:

- Retrieves relevant support knowledge using FAISS vector search
- Generates grounded responses using a local LLM (Ollama - Llama 3)
- Applies confidence scoring and fallback handling
- Exposes both a web UI (Gradio) and REST API (FastAPI)

---

## 🧠 Problem Statement

Customer support systems often struggle with:

- repetitive queries
- slow response time
- inconsistent answers

This project solves that by building an AI assistant that:

- answers questions based on internal support knowledge
- avoids hallucinations using RAG
- provides confidence-aware responses

---

## 🏗️ Architecture
User Query
↓
FAISS Retriever (Top-K chunks)
↓
Context + Prompt
↓
Ollama (Llama 3)
↓
Final Answer + Confidence + Sources


---

## ⚙️ Tech Stack

- **LLM**: Ollama (Llama 3)
- **Embeddings**: Sentence Transformers
- **Vector DB**: FAISS
- **Backend**: FastAPI
- **UI**: Gradio
- **Framework**: LangChain

---

## ✨ Features

- 🔍 Retrieval-Augmented Generation (RAG)
- 📊 Confidence scoring system
- ⚠️ Fallback handling for low-confidence queries
- 💬 Chat memory (multi-turn conversation)
- 🌐 Web UI (Gradio)
- 🔗 REST API (FastAPI)
- 📦 Modular architecture

---

## 📁 Project Structure
customer-support-rag-chatbot/
│
├── app/
│ ├── gradio_app.py
│ └── api.py
│
├── src/
│ ├── config.py
│ ├── retriever.py
│ ├── generator.py
│ ├── confidence.py
│ ├── service.py
│
├── data/
│ ├── processed/
│ └── vectorstore/
│
├── requirements.txt
├── Dockerfile
└── README.md


---

## ▶️ How to Run

### 1. Clone repo

```bash
git clone https://github.com/YOUR_USERNAME/customer-support-rag-chatbot.git
cd customer-support-rag-chatbot

2 Setup Env 
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

3 Start Ollama
ollama serve

Pull model 
ollama pull llama3

4 Run Gradio UI
python -m app.gradio_app

5 RUN FAST API 
python -m uvicorn app.api:app --reload

Open 
http://127.0.0.1:8000/docs

