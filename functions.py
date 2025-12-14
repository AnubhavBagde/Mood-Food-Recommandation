import re
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import requests
model = SentenceTransformer("models/miniLM_model")
def get_cuisine_image(cuisine_name, access_key):
    url = "https://api.unsplash.com/search/photos"
    
    params = {
        "query": cuisine_name + " indian food",
        "per_page": 1
    }
    
    headers = {
        "Authorization": f"Client-ID {access_key}"
    }
    
    response = requests.get(url, headers=headers, params=params)
    
    if response.status_code == 200:
        results = response.json()["results"]
        if results:
            return results[0]["urls"]["regular"]
    
    return None
def clean_for_embedding(text):
    """Minimal cleaning to preserve semantic meaning."""
    if not isinstance(text, str):
        return ""

    text = text.lower()
    text = re.sub(r"http\S+|www\.\S+", "", text)
    text = text.encode("ascii", "ignore").decode()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()

    return text


def user_text_embed(text):
    clean_text = clean_for_embedding(text)
    user_embed  = model.encode(clean_text)
    return user_embed

def recommend_cuisines(user_text, df, model=SentenceTransformer("models/miniLM_model"), embedding_col="new_embeddings", top_k=5):
    """
    Generate recommendations based on user input using cosine similarity.
    
    Parameters:
        user_text (str): Input text like "I want something spicy and non veg"
        df (DataFrame): DataFrame containing dishes + embeddings
        model (SentenceTransformer): Loaded embedding model
        embedding_col (str): Column name that stores embeddings
        top_k (int): Number of results to return
    
    Returns:
        DataFrame: Top-k recommended dishes with similarity scores
    """
    
    # 1. Convert user text → embedding
    query_embedding = model.encode(user_text).reshape(1, -1)
    
    # 2. Prepare embedding matrix from DataFrame column
    emb_matrix = np.vstack(df[embedding_col].values)
    
    # 3. Compute cosine similarity
    similarity_scores = cosine_similarity(query_embedding, emb_matrix)[0]
    
    # 4. Attach similarity to DataFrame
    df = df.copy()
    df["similarity"] = similarity_scores
    
    # 5. Sort and return top results
    top_results = df.sort_values("similarity", ascending=False).head(top_k)
    
    return top_results[["name", "similarity"]]
