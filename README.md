# Product Help Bot

## Project Description
The **Product Help Bot** is an intelligent, automated customer support solution built using Retrieval-Augmented Generation (RAG). Its primary goal is to provide accurate, real-time answers to product-related queries, significantly enhancing customer support efficiency and user experience. 

Instead of searching through endless documentation, users can simply ask questions in a natural, conversational manner. The bot intelligently retrieves the most relevant information from your comprehensive product documentation (hosted on GitHub Wiki) and uses an advanced Large Language Model (LLM) to synthesize a direct, helpful, and context-aware answer. 

To ensure trustworthiness and prevent hallucinations, every answer provided by the bot is grounded entirely in the official documentation, and the bot explicitly cites the source documents it used to generate its response.

## System Architecture
The system is composed of three main layers:
1. **Data Ingestion Pipeline**: Automatically fetches Markdown documents from a GitHub Wiki, splits them into semantic chunks, generates vector embeddings using OpenAI, and indexes them into a local ChromaDB vector database.
2. **RAG Backend API**: A FastAPI service that receives user queries, performs semantic searches against ChromaDB to find the right context, and uses OpenAI's GPT models to generate the final response.
3. **Frontend Chat Interface**: A responsive, standalone React application providing a seamless chat experience where users can view both the bot's answers and the referenced source documents.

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
