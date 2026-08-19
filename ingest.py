import os
import subprocess
import tempfile
import shutil
from dotenv import load_dotenv
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma

load_dotenv()

WIKI_REPO_URL = os.getenv("WIKI_REPO_URL")
CHROMA_DB_DIR = os.getenv("CHROMA_DB_DIR", "./chroma_db")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    print("Error: OPENAI_API_KEY not found in environment.")
    exit(1)
if not WIKI_REPO_URL:
    print("Error: WIKI_REPO_URL not found in environment.")
    exit(1)

def ingest_wiki():
    # 1. Clone the wiki repository
    with tempfile.TemporaryDirectory() as temp_dir:
        print(f"Cloning {WIKI_REPO_URL} into temporary directory...")
        try:
            subprocess.run(["git", "clone", WIKI_REPO_URL, temp_dir], check=True, capture_output=True)
        except subprocess.CalledProcessError as e:
            print(f"Failed to clone repository: {e.stderr.decode()}")
            return

        # 2. Load Markdown files
        print("Loading markdown documents...")
        loader = DirectoryLoader(temp_dir, glob="**/*.md", loader_cls=TextLoader)
        documents = loader.load()
        print(f"Loaded {len(documents)} documents.")

        if not documents:
            print("No markdown documents found. Exiting.")
            return

        # 3. Chunk the documents
        print("Chunking documents...")
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            add_start_index=True,
        )
        chunks = text_splitter.split_documents(documents)
        print(f"Split documents into {len(chunks)} chunks.")

        # 4. Generate embeddings and store in Chroma
        print("Generating embeddings and saving to ChromaDB...")
        embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
        
        vectorstore = Chroma.from_documents(
            documents=chunks, 
            embedding=embeddings, 
            persist_directory=CHROMA_DB_DIR
        )
        print(f"Successfully ingested {len(chunks)} chunks into ChromaDB at {CHROMA_DB_DIR}")

if __name__ == "__main__":
    ingest_wiki()
