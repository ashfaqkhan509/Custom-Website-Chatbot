# 🤖 Chat with URLs – RAG-Powered QA System

This project allows you to **ask questions about the content of any website** using a **Retrieval-Augmented Generation (RAG)** system powered by **LangChain**, **FAISS**, and **Groq LLMs**.
It automatically **scrapes website content, creates embeddings**, and uses a **Groq LLM** to answer your questions **based only on the retrieved context**.

---

## 🔹 Features

* Load and process multiple URLs
* Split website content into semantic chunks for better retrieval
* Create a FAISS vector store for semantic search
* Ask questions via a **chat interface**
* Answers are **grounded in the website content**
* No hallucinations: answers strictly follow the retrieved content

---

## 🛠 Tech Stack

* **Frontend**: Streamlit
* **Backend**: Python, LangChain Classic & Community modules
* **Vector Store**: FAISS
* **Embeddings**: `sentence-transformers/all-MiniLM-L6-v2`
* **LLM**: Groq Llama-3.3-70b-versatile

---

## 📦 Installation

1. **Clone the repository**

```bash
git clone https://github.com/yourusername/chat-with-urls.git
cd chat-with-urls
```

2. **Create a virtual environment**

```bash
python -m venv .venv
source .venv/bin/activate  # Linux / Mac
.venv\Scripts\activate     # Windows
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

4. **Set up `.env` file**

```bash
touch .env
```

Add your **GROQ API key**:

```env
GROQ_API_KEY=your_groq_api_key_here
```

---

## ⚡ Usage

1. **Run Streamlit app**

```bash
streamlit run app.py
```

2. **In the Sidebar:**

* Enter one or more URLs (one per line)
* Click **“Process URLs”** to build the knowledge base

3. **Ask Questions**

* Type a question in the chat input
* Receive answers grounded in the website content

---

## 🧩 Example URLs for Testing

```
https://www.python.org/about/
https://simple.wikipedia.org/wiki/Artificial_intelligence
https://www.nasa.gov/about/
https://fastapi.tiangolo.com/
https://cloud.google.com/learn/what-is-machine-learning
```

**Sample Questions:**

* "What is Python used for?"
* "Who created Python?"
* "What is AI?"
* "What is NASA’s mission?"

---

## 🔧 Project Structure

```
chat-with-urls/
├─ app.py                   # Streamlit frontend
├─ chatbot_backend.py       # Backend RAG pipeline
├─ requirements.txt         # Python dependencies
├─ .env                     # GROQ API key (not tracked in Git)
├─ README.md
```
