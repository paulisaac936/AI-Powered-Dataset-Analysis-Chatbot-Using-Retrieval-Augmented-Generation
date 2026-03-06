import streamlit as st
import plotly.express as px
from data_loader import load_dataset, dataframe_to_rows
from vector_store import create_embeddings, search_index
from llm_engine import ask_with_context

st.set_page_config(
    page_title="AI Dataset Chatbot",
    page_icon="🤖",
    layout="wide"
)

# ---------- HEADER ----------
st.markdown(
"""
<h1 style='text-align:center'>🤖 AI Dataset Chatbot</h1>
<p style='text-align:center;color:gray'>Chat with any dataset</p>
""",
unsafe_allow_html=True
)

# ---------- SIDEBAR ----------
st.sidebar.title("📂 Dataset Explorer")

file = st.sidebar.file_uploader(
    "Upload Dataset",
    type=["csv","xlsx"]
)

if file:

    df = load_dataset(file)

    rows = dataframe_to_rows(df)

    index, embeddings = create_embeddings(rows)

    st.sidebar.success("Dataset Loaded")

    # ---------- DATASET INFO ----------
    st.sidebar.markdown("### Dataset Info")

    st.sidebar.write("Rows:", df.shape[0])
    st.sidebar.write("Columns:", df.shape[1])

    st.sidebar.markdown("### Columns")

    for col in df.columns:
        st.sidebar.write("•", col)

    # ---------- MAIN LAYOUT ----------
    col1, col2 = st.columns([2,1])

    # ---------- CHAT ----------
    with col1:

        st.subheader("💬 Chat with Dataset")

        if "messages" not in st.session_state:
            st.session_state.messages = []

        question = st.chat_input("Ask anything about the dataset")

        if question:

            st.session_state.messages.append(
                {"role":"user","content":question}
            )

            relevant_rows = search_index(index, rows, question)

            context = "\n".join(relevant_rows)

            answer = ask_with_context(context, question)

            st.session_state.messages.append(
                {"role":"assistant","content":answer}
            )

        for msg in st.session_state.messages:

            with st.chat_message(msg["role"]):
                st.write(msg["content"])

    # ---------- ANALYTICS PANEL ----------
    with col2:

        st.subheader("📊 Dataset Analytics")

        # rows chart
        fig = px.bar(
            x=df.columns,
            y=[df[col].count() for col in df.columns],
            labels={"x":"Columns","y":"Non-Null Values"},
            title="Column Data Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)

        # preview
        st.subheader("Preview")

        st.dataframe(df.head())

else:

    st.info("Upload a dataset from the sidebar to start.")