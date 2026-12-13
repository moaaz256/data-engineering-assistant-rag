
import streamlit as st
import uuid

from rag_chain import ask_question, get_session_history


# Page configuration
st.set_page_config(
    page_title="Data Engineering Assistant",
    page_icon="📚",
    layout="centered"
)


# Application title
st.title("📚 Data Engineering Knowledge Assistant")

st.caption(
    "Ask questions about Python, SQL, Data Warehousing, ETL, and Apache Spark."
)


# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())


# Sidebar
with st.sidebar:

    st.title("Chat Settings")

    if st.button("🗑️ Clear Chat", use_container_width=True):

        # Clear conversation memory
        history = get_session_history(st.session_state.session_id)
        history.clear()

        # Clear displayed messages
        st.session_state.messages = []

        # Create a new session
        st.session_state.session_id = str(uuid.uuid4())

        st.rerun()

    st.divider()

    st.caption("Data Engineering Knowledge Assistant")
    st.caption("Powered by LangChain, Groq, and ChromaDB")


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant" and message.get("sources"):

            with st.expander("📄 Sources"):

                for source in message["sources"]:
                    st.write(f"- {source}")


# Chat input
question = st.chat_input("Ask your question here...")


if question:

    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Generate assistant response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:

                result = ask_question(
                    question,
                    st.session_state.session_id
                )

                answer = result["answer"]
                sources = result["sources"]

                st.markdown(answer)

                if sources:

                    with st.expander("📄 Sources"):

                        for source in sources:
                            st.write(f"- {source}")

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except Exception as e:

                st.error(f"Something went wrong: {e}")
