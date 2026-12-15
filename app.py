import streamlit as st
import hashlib

from pdf_reader import extract_text_from_pdf
from text_chunker import split_text_into_chunks
from vector_store import store_chunks
from rag_pipeline import ask_question, summarize_document



# Page configuration
st.set_page_config(
    page_title="Personal Study Coach",
    page_icon="📚",
    layout="wide"
)

# Application title
st.title("📚 Personal Study Coach")
st.subheader("Your AI-powered learning assistant")

st.write(
    "Upload your study PDF and ask questions "
    "to learn from your own notes."
)


# Initialize session state
if "document_id" not in st.session_state:
    st.session_state.document_id = None

if "messages" not in st.session_state:
    st.session_state.messages = []


# PDF upload section
st.sidebar.header("Upload Study Material")

uploaded_file = st.sidebar.file_uploader(
    "Choose your PDF",
    type=["pdf"]
)


if uploaded_file is not None:

    pdf_bytes = uploaded_file.getvalue()

    document_id = hashlib.sha256(
        pdf_bytes
    ).hexdigest()

    if document_id != st.session_state.document_id:

        with st.spinner("Processing PDF..."):

            pages = extract_text_from_pdf(pdf_bytes)

            if not pages:
                st.error("No readable text found in PDF.")
                st.stop()

            chunks = split_text_into_chunks(pages)

            store_chunks(chunks, document_id)
            if isinstance(pages, list):
                    study_text = "\n\n".join(
                        p.get("text", "") if isinstance(p, dict) else str(p)
                        for p in pages
                    )
            else:
                    study_text = str(pages)

            st.session_state.study_text = study_text
            st.session_state.document_id = document_id
            st.session_state.messages = []
            st.session_state.document_id = document_id
            st.session_state.messages = []

        st.sidebar.success("PDF uploaded successfully!")

    else:
        st.sidebar.success("PDF already processed!")


# Main application
if st.session_state.document_id:

    document_id = st.session_state.document_id

    st.header("💬 Ask Your Study Coach")

    # Display previous messages
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # User question
    question = st.chat_input(
        "Ask a question about your PDF..."
    )

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant"):

            with st.spinner("AI is thinking..."):

                try:

                    answer = ask_question(
                        question,
                        document_id
                    )

                    st.markdown(answer)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as e:
                    st.error(f"Error: {e}")


    # Extra AI features
    st.divider()

    st.header("🎯 AI Learning Tools")

    col1, col2 = st.columns(2)

    with col1:

        if st.button("Generate Summary"):

            with st.spinner("Generating summary..."):

                summary = summarize_document(document_id)

                st.subheader("PDF Summary")
                st.write(summary)

else:

    st.info("👈 Please upload a PDF to get started.")

st.markdown("""
    ### What can this AI assistant do?

    1. Answer questions from your notes.
    2. Summarize PDF documents.
    3. Explain difficult concepts using your study material.
    """)