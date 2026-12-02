import os

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

import tempfile
from pathlib import Path

import streamlit as st

from extractor import extract_text
from chunker import chunk_text
from vector_store import create_vector_store, search_vector_store
from rag import generate_answer


st.set_page_config(
    page_title="AI Document Q&A",
    page_icon="📄",
    layout="wide"
)


st.title("📄 AI Document Q&A")

st.write(
    "Upload documents and ask questions using "
    "Retrieval-Augmented Generation (RAG)."
)


uploaded_files = st.file_uploader(
    "Upload your documents",
    type=["pdf", "docx", "txt"],
    accept_multiple_files=True
)


if uploaded_files:

    all_chunks = []

    with st.spinner("Processing documents..."):

        for uploaded_file in uploaded_files:

            file_name = uploaded_file.name
            suffix = Path(file_name).suffix.lower()

            try:
                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=suffix
                ) as temp_file:

                    temp_file.write(
                        uploaded_file.getbuffer()
                    )

                    temp_path = temp_file.name

            except Exception as error:

                st.error(
                    f"Could not save {file_name}: {error}"
                )

                continue


            try:

                text = extract_text(temp_path)

                if not text.strip():

                    st.warning(
                        f"No readable text found in {file_name}"
                    )

                    continue

            except Exception as error:

                st.warning(
                    f"Could not extract text from "
                    f"{file_name}: {error}"
                )

                continue


            # Preview extracted text
            with st.expander(
                f"📄 Extracted Text — {file_name}"
            ):

                st.text(text)


            try:

                chunks = chunk_text(text)

                if not chunks:

                    st.warning(
                        f"No chunks created for {file_name}"
                    )

                    continue

            except Exception as error:

                st.warning(
                    f"Could not create chunks for "
                    f"{file_name}: {error}"
                )

                continue


            for number, chunk in enumerate(
                chunks,
                start=1
            ):

                all_chunks.append({
                    "chunk_id": number,
                    "file_name": file_name,
                    "file_path": temp_path,
                    "text": chunk
                })


            st.success(
                f"{file_name}: "
                f"{len(chunks)} chunks created"
            )


    if all_chunks:

        # Create FAISS vector store
        with st.spinner(
            "Creating semantic vector store..."
        ):

            try:

                index, stored_chunks = (
                    create_vector_store(all_chunks)
                )

            except Exception as error:

                st.error(
                    f"Failed to create vector store: "
                    f"{error}"
                )

                st.stop()


        st.success(
            f"Processed {len(uploaded_files)} document(s) "
            f"and created {len(stored_chunks)} chunks."
        )


        st.divider()


        # User question
        question = st.text_input(
            "🔎 Ask anything about your documents",
            placeholder=(
                "Example: What Python projects "
                "has Sri Harini worked on?"
            )
        )


        if question.strip():

            # Semantic retrieval
            with st.spinner(
                "Searching relevant document sections..."
            ):

                try:

                    results = search_vector_store(
                        index,
                        stored_chunks,
                        question,
                        top_k=5
                    )

                except Exception as error:

                    st.error(
                        f"Semantic search failed: {error}"
                    )

                    st.stop()


            # Gemini answer
            with st.spinner(
                "Generating answer with Gemini..."
            ):

                try:

                    answer = generate_answer(
                        results,
                        question
                    )

                except Exception as error:

                    st.error(
                        f"Answer generation failed: {error}"
                    )

                    st.stop()


            # Answer
            st.subheader("💡 Answer")

            st.write(answer)


            # Retrieved sources
            with st.expander(
                "📚 Retrieved Sources"
            ):

                unique_files = []

                for result in results:

                    file_name = result["chunk"]["file_name"]

                    if file_name not in unique_files:

                        unique_files.append(file_name)


                for file_name in unique_files:

                    st.write(
                        f"📄 {file_name}"
                    )


    else:

        st.error(
            "No readable document content was found."
        )