import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

CHROMA_DB_DIR = os.getenv("CHROMA_DB_DIR", "./chroma_db")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    print("Warning: OPENAI_API_KEY not found in environment.")

app = FastAPI(title="Product Help Bot API")

# Add CORS middleware to allow the React frontend to communicate with the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, replace with frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize models and vector store globally
embeddings = None
vectorstore = None
retriever = None
llm = None
rag_chain = None

@app.on_event("startup")
async def startup_event():
    global embeddings, vectorstore, retriever, llm, rag_chain
    if not os.path.exists(CHROMA_DB_DIR):
        print(f"Warning: Chroma DB directory '{CHROMA_DB_DIR}' not found. Did you run ingest.py?")
    else:
        print("Initializing RAG pipeline...")
        embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
        vectorstore = Chroma(persist_directory=CHROMA_DB_DIR, embedding_function=embeddings)
        retriever = vectorstore.as_retriever(search_kwargs={"k": 5})
        
        llm = ChatOpenAI(model="gpt-4o", temperature=0)
        
        system_prompt = (
            "You are an intelligent customer support bot for our product. "
            "Use the following pieces of retrieved context to answer the user's question. "
            "If you don't know the answer based on the context, just say that you don't know. "
            "Do not make up information. Be helpful, concise, and professional.\n\n"
            "Context: {context}"
        )
        prompt = ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            ("human", "{input}"),
        ])
        
        question_answer_chain = create_stuff_documents_chain(llm, prompt)
        rag_chain = create_retrieval_chain(retriever, question_answer_chain)
        print("RAG pipeline initialized.")

class ChatRequest(BaseModel):
    query: str

class ChatResponse(BaseModel):
    answer: str
    sources: list

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    if rag_chain is None:
        raise HTTPException(status_code=500, detail="RAG pipeline is not initialized. Please ensure Chroma DB exists and API keys are set.")
    
    try:
        response = rag_chain.invoke({"input": request.query})
        answer = response["answer"]
        # Extract sources from the retrieved context
        context_docs = response.get("context", [])
        sources = []
        for doc in context_docs:
            source = doc.metadata.get("source", "Unknown")
            if source not in sources:
                sources.append(source)
                
        return ChatResponse(answer=answer, sources=sources)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "healthy", "rag_initialized": rag_chain is not None}
