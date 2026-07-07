"""
Embeddings and vector search using sentence-transformers
"""

import os
import json
import numpy as np
from typing import List, Dict, Any
from sentence_transformers import SentenceTransformer
import pickle

class EmbeddingManager:
    """Manages embeddings and semantic search"""
    
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)
        self.embeddings_dir = "./data/embeddings"
        os.makedirs(self.embeddings_dir, exist_ok=True)
    
    def encode(self, texts: List[str]) -> np.ndarray:
        """Convert texts to embeddings"""
        return self.model.encode(texts, convert_to_numpy=True)
    
    def similarity_search(self, query: str, documents: List[str], top_k: int = 5) -> List[Dict]:
        """Search for most similar documents"""
        if not documents:
            return []
        
        # Encode query and documents
        query_embedding = self.encode([query])[0]
        doc_embeddings = self.encode(documents)
        
        # Calculate similarities
        similarities = np.dot(doc_embeddings, query_embedding) / (
            np.linalg.norm(doc_embeddings, axis=1) * np.linalg.norm(query_embedding)
        )
        
        # Get top-k results
        top_indices = np.argsort(similarities)[-top_k:][::-1]
        
        results = []
        for idx in top_indices:
            results.append({
                "document": documents[idx],
                "similarity": float(similarities[idx])
            })
        
        return results
    
    def save_embeddings(self, name: str, embeddings: np.ndarray, texts: List[str]):
        """Save embeddings to disk"""
        data = {
            "embeddings": embeddings,
            "texts": texts
        }
        with open(f"{self.embeddings_dir}/{name}.pkl", "wb") as f:
            pickle.dump(data, f)
    
    def load_embeddings(self, name: str) -> Dict:
        """Load embeddings from disk"""
        try:
            with open(f"{self.embeddings_dir}/{name}.pkl", "rb") as f:
                return pickle.load(f)
        except:
            return None

embedding_manager = EmbeddingManager()