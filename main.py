import streamlit as st
import pandas as pd
import asyncio

from langgraph_workflow import run_agent
from services.dataset_register import dataset_registry


st.header("CSV AGENT 🗃️", text_alignment="center")

st.markdown("""
<style>
    [data-testid="stChatMessageContent"] {
        overflow-x: auto;
        max-width: 100%;
    }
    [data-testid="stChatMessageContent"] table {
        width: 100% !important;
        table-layout: fixed;
        display: table;
    }
    [data-testid="stChatMessageContent"] th,
    [data-testid="stChatMessageContent"] td {
        word-break: break-word;
        white-space: normal !important;
        font-size: 0.9rem;
    }
</style>
""", unsafe_allow_html=True)

name = st.text_input("Enter your name")

if "upload_key" not in st.session_state:
    st.session_state.upload_key = 0

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

s = st.file_uploader(
    "Upload your CSV files",
    type=["csv"],
    accept_multiple_files=True,
    key=f"csv_uploader_{st.session_state.upload_key}"
)

if s:

    col1, col2 = st.columns([0.4, 0.6])

    with col1:

        for file in s:

            if file.name not in dataset_registry.list_datasets():

                df = pd.read_csv(file)

                dataset_registry.add_dataset(file.name, df)

                st.success(f"{file.name} added successfully!")

            else:

                df = dataset_registry.get_dataset(file.name)

            st.write(f"Dataset: {file.name}")
            st.dataframe(df.head())

        if st.button(
            "ReUpload files",
            type="secondary",
            width="stretch"
        ):

            dataset_registry.clear()
            st.session_state.chat_history = []
            st.session_state.upload_key += 1
            st.rerun()

    with col2:

        with st.container(width="stretch", border=True):

            st.subheader("Chat with your data 🤖")

            for message in st.session_state.chat_history:

                with st.chat_message(message["role"]):
                    st.markdown(message["content"], unsafe_allow_html=True)

            query = st.chat_input(
                "Ask something about your CSV..."
            )

            if query:

                st.session_state.chat_history.append({
                    "role": "user",
                    "content": query
                })

                with st.chat_message("user"):
                    st.markdown(query)

                with st.chat_message("assistant"):

                    try:

                        with st.spinner("Analyzing your data..."):

                            output = asyncio.run(run_agent(query))

                        st.markdown(output, unsafe_allow_html=True)

                        st.session_state.chat_history.append({
                            "role": "assistant",
                            "content": output
                        })

                        st.toast("Analysis completed!")

                    except Exception as e:

                        st.error(f"Error: {e}")