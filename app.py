
import streamlit as st
from backend import answer_query

st.title("🛍️ Multimodal RAG E-Commerce Assistant")

uploaded = st.file_uploader("Upload product image", type=["jpg","png"])
user_question = st.text_input("Ask a question about product")

if uploaded and user_question:

    with open("temp.jpg", "wb") as f:
        f.write(uploaded.read())

    desc, retrieved, answer = answer_query("temp.jpg", user_question)

    st.subheader("🖼️ Image Description")
    st.write(desc)

    st.subheader("🔎 Retrieved Products")
    for r in retrieved:
        st.write(r)

    st.subheader("🤖 AI Answer")
    st.write(answer)
