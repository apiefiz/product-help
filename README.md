# Product Help Bot

An intelligent bot using Retrieval-Augmented Generation (RAG) to provide accurate, real-time answers to product-related queries based on comprehensive product documentation (GitHub Wiki).

## Tech Stack
- **Backend**: Python, FastAPI, LangChain, ChromaDB
- **LLM/Embeddings**: OpenAI (GPT-4o, text-embedding-3-small)
- **Frontend**: React (Vite)

## Setup Instructions

### 1. Environment Setup
1. Copy `.env.example` to `.env`.
2. Add your `OPENAI_API_KEY` and the `WIKI_REPO_URL` (the GitHub URL to the Wiki repository, e.g., `https://github.com/org/repo.wiki.git`).

### 2. Backend Setup
1. Create a virtual environment and install dependencies:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
2. Run the data ingestion script to clone the wiki and populate the vector database:
   ```bash
   python ingest.py
   ```
3. Start the FastAPI backend server:
   ```bash
   uvicorn main:app --reload
   ```
   The API will run at `http://localhost:8000`.

### 3. Frontend Setup
1. Open a new terminal and navigate to the `frontend` folder:
   ```bash
   cd frontend
   ```
2. Install Node.js dependencies:
   ```bash
   npm install
   ```
3. Start the React development server:
   ```bash
   npm run dev
   ```
4. Open the application in your browser (usually `http://localhost:5173`).

## Usage
Type your question in the chat interface. The bot will search the ingested Markdown documentation for relevant context and provide an answer along with the source files.
