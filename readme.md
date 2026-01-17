
📌 Project Title

Multimodal RAG for E-Commerce Product Assistant
(ChatGPT + Google Lens + Amazon Search in one app)

🚀 Overview

This project is a web-based AI shopping assistant that understands both product images and text queries.

Users can:

Upload a product image (ex: sneakers, laptop, phone, watch)

Ask natural language questions like:

“What specs does this model have?”

“Show me similar products under $500.”

Get responses that include:

Product details/specs

Similar product recommendations

Price-based alternatives

Context-aware answers using retrieval

This system combines Vision + Vector Search + LLM Answering to produce accurate and helpful shopping responses.

🎯 Problem Statement

Traditional shopping searches require typing keywords. But users often have only an image of the product.

So this project solves the real-world e-commerce problem:

✅ “Search products using an image + ask questions like a human.”

🧠 Key Concepts Used

This project demonstrates industry-level GenAI concepts:

Multimodal RAG (Retrieval Augmented Generation)

Vision Language Models (Image → Text understanding)

Vector Database Search (FAISS)

Embeddings-based product similarity search

Cross-modal retrieval fusion

Streamlit Web Deployment

🏗️ How the System Works (Architecture)
Step-by-step Flow

User uploads an image

A Vision model generates a text description of the product

The description is converted to an embedding vector

The system searches a vector database (FAISS) to find similar products

Top matching products are retrieved with their details/specs

A Text LLM (ChatGPT / Gemini) generates the final answer using:

user query

image description

retrieved product context

Results are displayed on the web UI

🔄 RAG Pipeline (Simplified)

✅ Image → Description → Embedding → Retrieve → Answer

This makes the assistant both:

visual-aware

data-grounded

interactive

budget-aware
