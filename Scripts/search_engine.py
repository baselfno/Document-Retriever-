import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer
from preprocessing import preprocess_text

# Load Data
df = pd.read_parquet('../Data/embed_data.parquet')

# Initialize Models
model = SentenceTransformer("nomic-ai/nomic-embed-text-v1.5", trust_remote_code=True)

# BM25 Initialization
tokenized_corpus = df['bm25_array'].tolist()
bm25 = BM25Okapi(tokenized_corpus)

def search(query, alpha, top_k):
    """
    Perform a hybrid search using BM25 and SentenceTransformer embeddings.
    """
    # Preprocess Query
    query_tokens = preprocess_text(query)
    query_embedding = model.encode(query, convert_to_tensor=True)

    # Compute BM25 Scores
    bm25_scores = bm25.get_scores(query_tokens)

    # Compute Sentence Transformer Embeddings
    nomic_embeddings = np.vstack(df['text_embeddings'].values)
    query_embedding = query_embedding.unsqueeze(0).cpu().numpy()
    nomic_similarities = cosine_similarity(query_embedding, nomic_embeddings).flatten()

    # Normalize Scores
    bm25_normalized = (bm25_scores - np.min(bm25_scores)) / (np.max(bm25_scores) - np.min(bm25_scores))
    nomic_normalized = (nomic_similarities - np.min(nomic_similarities)) / (
        np.max(nomic_similarities) - np.min(nomic_similarities)
    )

    # Compute Hybrid Scores
    hybrid_scores = alpha * bm25_normalized + (1 - alpha) * nomic_normalized

    # Rank Results
    top_indices = np.argsort(hybrid_scores)[-top_k:][::-1]
    results = []

    for idx in top_indices:
        result = {
            "meta": df.iloc[idx]['Meta'],
            "section_title": df.iloc[idx]['Section Title'],
            "text": df.iloc[idx]['Text'],
            "url": df.iloc[idx]['Url'],
        }
        results.append(result)

    return results
