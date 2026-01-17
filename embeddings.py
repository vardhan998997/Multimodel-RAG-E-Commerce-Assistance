
import faiss
import json
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

def load_products():
    with open("products.json") as f:
        return json.load(f)

def build_faiss_index():
    products = load_products()
    texts = [p["description"] for p in products]

    vectors = model.encode(texts)

    index = faiss.IndexFlatL2(vectors.shape[1])
    index.add(vectors)

    return index, products

def search_similar(query, index, products, top_k=3):
    q_vec = model.encode([query])
    distances, ids = index.search(q_vec, top_k)

    return [products[i] for i in ids[0]]

