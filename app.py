
import os
import streamlit as st

from document_loader import load_document
from chunking import split_text
from embeddings import generate_embeddings
from vector_store import store_embeddings, collection
from rag_pipeline import generate_answer


st.set_page_config(
    page_title="DocuMind - RAG Assistant",
    page_icon="📚",
    layout="wide"
)

st.title("📚 DocuMind - RAG Assistant")
st.caption("Ask questions from your own documents using AI.")

st.divider()

# Document upload section
st.header("1. Upload Documents")

uploaded_file = st.file_uploader(
    "Choose a PDF or TXT file",
    type=["pdf", "txt"]
)

if uploaded_file is not None:

    if st.button("Process Document"):

        os.makedirs("documents", exist_ok=True)

        file_path = os.path.join(
            "documents",
            uploaded_file.name
        )

        with open(file_path, "wb") as file:
            file.write(uploaded_file.getbuffer())

        existing = collection.get(
            where={"source": uploaded_file.name}
        )

        if existing["ids"]:
            st.warning("This document is already stored.")

        else:
            with st.spinner("Processing document..."):

                text = load_document(file_path)
                chunks = split_text(text)
                embeddings = generate_embeddings(chunks)

                store_embeddings(
                    chunks,
                    embeddings,
                    uploaded_file.name
                )

            st.success("Document processed successfully!")
            st.write("Total chunks:", len(chunks))

st.divider()

# Question section
st.header("2. Ask Questions")

query = st.text_input(
    "Enter your question",
    placeholder="Example: What is Python?"
)

if st.button("Get Answer", type="primary"):

    if not query.strip():

        st.warning("Please enter a question.")

    elif collection.count() == 0:

        st.warning("Please upload a document first.")

    else:

        with st.spinner("Searching documents and generating answer..."):

            answer, sources = generate_answer(query)

        st.subheader("AI Answer")
        st.write(answer)

        st.subheader("Retrieved Passages")

        if sources:

            for i, source in enumerate(sources):

                with st.expander(
                    f"Source {i + 1}: {source['source']}"
                ):

                    st.write("**Retrieved text:**")
                    st.write(source["text"])

                    st.write("**Chunk:**", source["chunk"])

                    st.write(
                        "**Similarity:**",
                        round(source["similarity"], 3)
                    )

        else:

            st.info("No relevant passages were found.")

st.divider()

st.caption(
    "DocuMind | Retrieval-Augmented Generation Project"
)
