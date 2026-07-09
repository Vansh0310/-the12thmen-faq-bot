# The 12th Men — FAQ Chatbot

A conversational FAQ assistant for [The 12th Men](https://www.the12thmen.com/), a sports tournament management platform. Ask questions in natural language and get accurate answers grounded in the platform's actual FAQ content.

Built as a Retrieval-Augmented Generation (RAG) pipeline: incoming questions are matched against FAQ content using semantic search, and the most relevant context is passed to an LLM to generate a natural-language answer.

## How It Works

1. **Chunking** — the FAQ content (`faq.md`) is split into individual Q&A entries.
2. **Embedding** — each chunk is converted into a vector using `sentence-transformers` (`all-MiniLM-L6-v2`), capturing its meaning as numbers rather than exact words.
3. **Retrieval** — when a question comes in, it's embedded the same way, and compared against all FAQ chunks using cosine similarity. The top 3 most relevant chunks are selected.
4. **Generation** — those chunks, plus the original question, are sent to Groq's `llama-3.3-70b-versatile` model, which generates a natural, accurate answer grounded in the retrieved content (not the model's general knowledge).

This means answers stay accurate to the actual FAQ, and the FAQ can be updated any time without retraining anything — just edit `faq.md` and regenerate embeddings.

## Tech Stack

- **Backend:** Python, Flask
- **Embeddings:** `sentence-transformers` (`all-MiniLM-L6-v2`), runs locally, no API cost
- **LLM:** Groq API (`llama-3.3-70b-versatile`)
- **Vector storage:** Python `pickle` file (`faq_embeddings.pkl`)
- **Frontend:** HTML, CSS, vanilla JavaScript

## Project Structure

The12thmen_FAQ/
├── app.py                  # Flask app: serves the UI + /ask API endpoint
├── embed_faq.py             # Generates embeddings from faq.md
├── faq.md                   # Source FAQ content (editable)
├── faq_embeddings.pkl        # Generated: chunks + their embeddings
├── requirements.txt
├── templates/
│   └── index.html            # Chat UI
└── static/                   # (unused — leftover from an earlier 3D prototype)

## Setup & Running Locally

### 1. Clone and set up a virtual environment

```bash
git clone https://github.com/YOUR_USERNAME/the12thmen-faq-bot.git
cd the12thmen-faq-bot
python3 -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip3 install -r requirements.txt
```

### 2. Add your Groq API key

Create a `.env` file in the project root:
GROQ_API_KEY=your_groq_api_key_here

Get a free key at [console.groq.com/keys](https://console.groq.com/keys).

### 3. Generate embeddings

```bash
python3 embed_faq.py
```

Run this any time `faq.md` changes — the chatbot answers based on the pre-computed `faq_embeddings.pkl`, not live from the FAQ file.

### 4. Run the app

```bash
python3 app.py
```

Visit `http://127.0.0.1:5000` in your browser.

## Updating the FAQ Content

1. Edit `faq.md` — keep the `### Question` heading format so chunking works correctly.
2. Re-run `python3 embed_faq.py` to regenerate embeddings.
3. Restart the Flask app.

## Notes

- Retrieval returns the top 3 matching FAQ entries per question (not just the single best match) to make the bot more robust to typos and imperfect phrasing.
- The `static/` folder contains unused files from an earlier 3D avatar prototype and can be safely ignored or removed.