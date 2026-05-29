import streamlit as st

from file_reader import read_project
from search_engine import search_files
from ollama_client import ask_ollama
from history_manager import (
    init_db,
    save_chat,
    load_chat
)

# Initialize DB
init_db()

st.title("AI Assistant")

# Load Project
project_path = st.text_input(
    "Project Folder Path"
)

if st.button("Load Project"):

    st.session_state["files"] = read_project(
        project_path
    )

    st.success(
        f"Loaded {len(st.session_state['files'])} files"
    )

# Ask Question
question = st.text_area(
    "Ask Question"
)

if st.button("Ask"):

    files = st.session_state.get(
        "files",
        []
    )

    if not files:
        st.error(
            "Please load a project first."
        )
        st.stop()

    if not question.strip():
        st.error(
            "Please enter a question."
        )
        st.stop()

    with st.spinner("Thinking..."):

        matched_files = search_files(
            question,
            files
        )

        answer = ask_ollama(
            question,
            matched_files
        )

    # Save permanently
    save_chat(
        question,
        answer
    )

    st.subheader("Matched Files")

    for file in matched_files:

        st.code(
            file["path"],
            language="text"
        )

    st.subheader("Answer")

    st.write(answer)

# Chat History
history = load_chat()

if history:

    st.divider()

    st.subheader("Chat History")

    for idx, item in enumerate(
        history,
        start=1
    ):

        with st.expander(
            f"Question {idx}: {item['question']}"
        ):

            st.write(
                item["answer"]
            )