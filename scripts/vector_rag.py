# Fix sqlite3 version for ChromaDB
__import__('pysqlite3')
import sys
sys.modules['sqlite3'] = sys.modules.pop('pysqlite3')

import os
import shutil
import pandas as pd
from sentence_transformers import SentenceTransformer
import chromadb
from chromadb.utils import embedding_functions

# Delete old chroma_db to avoid schema/state issues between runs
chroma_path = "./output/chroma_db"
if os.path.exists(chroma_path):
    shutil.rmtree(chroma_path)

# Load data
df = pd.read_csv("data/gdpr_cases.csv")
print(f"Loaded {len(df)} cases")

# Setup ChromaDB with explicit embedding function
client = chromadb.PersistentClient(path=chroma_path)

# Use sentence-transformers embedding function explicitly
ef = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

# Create fresh collection with explicit embedding function
collection = client.create_collection(
    name="gdpr_cases",
    embedding_function=ef,
    metadata={"hnsw:space": "cosine"}
)

# Add documents in batches to avoid memory issues
batch_size = 50
ids_batch = []
docs_batch = []
meta_batch = []

for idx, row in df.iterrows():
    text_to_embed = f"Case {row['case_id']}: {row['violation_type']}. {row['text_content']}"
    ids_batch.append(str(row['case_id']))
    docs_batch.append(text_to_embed)
    meta_batch.append({
        "country": str(row['country']),
        "fine_amount": int(row['fine_amount'])
    })

    # Flush batch
    if len(ids_batch) >= batch_size:
        collection.add(ids=ids_batch, documents=docs_batch, metadatas=meta_batch)
        print(f"Processed {idx + 1} cases...")
        ids_batch, docs_batch, meta_batch = [], [], []

# Add remaining
if ids_batch:
    collection.add(ids=ids_batch, documents=docs_batch, metadatas=meta_batch)

print(f"✅ Stored {len(df)} vectors in ChromaDB")
print(f"   Collection count: {collection.count()}")