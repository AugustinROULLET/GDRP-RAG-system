# GDPR RAG System

A simple **Retrieval-Augmented Generation (RAG)** system implemented in Python.
It allows users to query a collection of documents by combining **vector retrieval** and **large language models (LLMs)**.

The system performs the following steps:

* Document **chunking**
* **Embedding generation**
* **Vector similarity search**
* Prompt construction and response generation using an LLM

---

# Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Configuration

This project uses a `.env` file to store API keys and sensitive configuration.

Create a `.env` file at the root of the project:

```bash
cp .env.example .env
```

Then add your API key inside the file:

```
OPENAI_API_KEY=your_api_key_here
```
You can get a key on [OpenAI's platform](https://platform.openai.com/api-keys)
---

# Usage

Run the main program:

```bash
python main.py
```

The system will:

1. Load documents
2. Generate embeddings
3. Perform retrieval
4. Use the retrieved context to generate answers


---

# Author

Augustin Roullet
