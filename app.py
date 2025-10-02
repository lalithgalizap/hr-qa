import streamlit as st
import sys
import os

# Add src directory to path to allow for absolute imports
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from rag_chain import HRRAGChain

st.set_page_config(page_title="HR Q&A Assistant", page_icon="🏢", layout="wide")

# --- Initialization ---
@st.cache_resource
def initialize_rag_chain():
    """Initializes the RAG chain and caches it."""
    chain = HRRAGChain()
    chain.setup(force_rebuild=False) # Set to True to force rebuild on first load
    return chain

# --- UI Components ---
def render_chat_history():
    """Renders the chat history from session state."""
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

            # Display sources for assistant messages
            if message["role"] == "assistant" and "sources" in message:
                with st.expander("View Sources"):
                    for source in message["sources"]:
                        st.info(f"Source: {source.metadata.get('source', 'Unknown')}")

# --- Main App Logic ---
def main():
    st.title("🏢 HR Q&A Assistant")
    st.caption(f"Powered by {st.session_state.rag_chain.config.MODEL_NAME}")

    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []

    render_chat_history()

    # Handle user input
    if prompt := st.chat_input("Ask a question about HR policies..."):
        # Add user message to history and display it
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Get assistant response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = st.session_state.rag_chain.ask_question(prompt)
                answer = response.get("answer", "Sorry, I encountered an error.")
                sources = response.get("sources", [])
                
                st.markdown(answer)

                # Display sources in an expander
                if sources:
                    with st.expander("View Sources"):
                        for source in sources:
                            st.info(f"Source: {source.metadata.get('source', 'Unknown')}")

        # Add assistant response to history
        st.session_state.messages.append({
            "role": "assistant", 
            "content": answer,
            "sources": sources
        })

if __name__ == "__main__":
    # Initialize the RAG chain
    st.session_state.rag_chain = initialize_rag_chain()
    main()
