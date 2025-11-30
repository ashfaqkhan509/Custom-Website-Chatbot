import os
from dotenv import load_dotenv
from langchain_community.document_loaders import UnstructuredURLLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_groq import ChatGroq
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate


# --- Load ENV File ---
load_dotenv()

# --- Load GROQ API Key Automatically ---
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("❌ GROQ_API_KEY not found in .env file")

# Set environment for ChatGroq internally
os.environ["GROQ_API_KEY"] = GROQ_API_KEY


def create_knowledge_base(urls: list):
    """
    Loads data from URLs, splits it, and creates a FAISS vector store.
    """

    # 1. Load Data
    loaders = UnstructuredURLLoader(urls=urls)
    data = loaders.load()

    # 2. Split Text
    text_splitter = RecursiveCharacterTextSplitter(
        separators=["\n\n", "\n", ".", " ", ""],
        chunk_size=1000,
        chunk_overlap=200
    )
    text_chunks = text_splitter.split_documents(data)

    # 3. Create Embeddings & Vector Store
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    vectorstore = FAISS.from_documents(text_chunks, embeddings)
    
    return vectorstore


def get_answer(vectorstore, query: str) -> str:
    """
    Creates the retrieval chain and returns the answer for a given query.
    """

    # 1. Setup LLM
    llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

    # 2. Setup Retriever
    # Retriever
    retriever = vectorstore.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 4}
    )

    # 3. Create Prompt
    prompt = ChatPromptTemplate.from_template("""
    You are an AI assistant answering a question using ONLY the provided context.

    Follow these rules strictly:
    - If the answer is not in the context, respond with: "I don't know".
    - Do NOT add any information not found in the context.
    - Be concise and factual.

    <context>
    {context}
    </context>

    Question: {input}
    """)

    # 4. Create Chains
    document_chain = create_stuff_documents_chain(llm, prompt)
    retrieval_chain = create_retrieval_chain(retriever, document_chain)

    # 5. Get Response
    response = retrieval_chain.invoke({"input": query})
    return response['answer']