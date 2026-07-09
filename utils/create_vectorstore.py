import os

from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS

from embeddings import get_embedding_model

# ----------------------------
# Paths
# ----------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

POLICY_DIR = os.path.join(BASE_DIR, "data", "hospital_policies")

VECTOR_DB_PATH = os.path.join(BASE_DIR, "vectorstore", "faiss_index")

# ----------------------------
# Load Documents
# ----------------------------

loader = DirectoryLoader(
    POLICY_DIR,
    glob="*.txt",
    loader_cls=TextLoader
)

documents = loader.load()

print(f"Loaded {len(documents)} policy documents")

# ----------------------------
# Split Documents
# ----------------------------

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = splitter.split_documents(documents)

print(f"Generated {len(chunks)} chunks")

# ----------------------------
# Embeddings
# ----------------------------

embedding_model = get_embedding_model()

# ----------------------------
# Create Vector DB
# ----------------------------

vector_db = FAISS.from_documents(
    chunks,
    embedding_model
)

vector_db.save_local(VECTOR_DB_PATH)

print("=" * 50)
print("FAISS Vector Store Created Successfully")
print("=" * 50)