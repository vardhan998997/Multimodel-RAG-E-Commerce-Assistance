
from vision import image_to_description
from embeddings import build_faiss_index, search_similar
from llm import chat_llm

index, products = build_faiss_index()

def answer_query(image_path, user_question):

    img_desc = image_to_description(image_path)

    retrieved = search_similar(img_desc, index, products)

    context = ""
    for p in retrieved:
        context += f"{p['name']} | {p['price']} | {p['description']}\n"

    messages = [
        {"role": "system", "content": "You are an AI shopping assistant."},
        {"role": "user", "content": f"""
Image description: {img_desc}

User question: {user_question}

Relevant products:
{context}

Answer concisely. Include specs and cheaper alternatives.
"""}
    ]

    final_answer = chat_llm(messages)

    return img_desc, retrieved, final_answer

