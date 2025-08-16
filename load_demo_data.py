"""
Demo script without Azure Cosmos DB for testing the RAG chain locally.
Uses in-memory vector store instead.
"""

from langchain_text_splitters import MarkdownTextSplitter
from langchain_community.document_loaders import WebBaseLoader
from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaEmbeddings
import logging
from typing import List

# Set up logging
logging.basicConfig(level=logging.WARNING)
logger = logging.getLogger(__name__)


def load_demo_data() -> FAISS:
    """Load documents and create FAISS vector store for demo."""
    
    print("Loading demo data without Azure Cosmos DB...")
    
    doc_urls = [
        "https://raw.githubusercontent.com/MicrosoftDocs/azure-databases-docs/refs/heads/main/articles/cosmos-db/nosql/vector-search.md",
        "https://raw.githubusercontent.com/MicrosoftDocs/azure-databases-docs/refs/heads/main/articles/cosmos-db/nosql/multi-tenancy-vector-search.md",
    ]
    
    try:
        # Load documents from web
        loader = WebBaseLoader(doc_urls)
        documents = loader.load()

        if not documents:
            raise ValueError("No documents were loaded from the provided URLs")

        print(f"Loaded {len(documents)} documents")

        # Split documents into chunks
        markdown_splitter = MarkdownTextSplitter(chunk_size=1500, chunk_overlap=200)
        split_docs = markdown_splitter.split_documents(documents)

        if not split_docs:
            raise ValueError("No document chunks were created after splitting")

        print(f"Created {len(split_docs)} document chunks")

        # Create FAISS vector store
        embeddings = OllamaEmbeddings(model="mxbai-embed-large")
        vector_store = FAISS.from_documents(split_docs, embeddings)
        
        print("Successfully created FAISS vector store")
        return vector_store

    except Exception as e:
        logger.error(f"Error during data loading: {str(e)}")
        raise


if __name__ == "__main__":
    vector_store = load_demo_data()
    
    # Save the vector store for later use
    vector_store.save_local("demo_vectorstore")
    print("Vector store saved to 'demo_vectorstore' directory")
