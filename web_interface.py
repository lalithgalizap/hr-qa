#!/usr/bin/env python3
"""
Web interface for HR Q&A RAG system using Streamlit
"""

import os
import sys
import streamlit as st
from dotenv import load_dotenv

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.rag_chain import HRRAGChain
from src.config import Config

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="HR Q&A Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
.main-header {
    font-size: 2.5rem;
    color: #1f77b4;
    text-align: center;
    margin-bottom: 2rem;
}
.chat-message {
    padding: 1rem;
    border-radius: 0.5rem;
    margin: 1rem 0;
}
.user-message {
    background-color: #e3f2fd;
    border-left: 4px solid #2196f3;
}
.assistant-message {
    background-color: #f3e5f5;
    border-left: 4px solid #9c27b0;
}
.source-info {
    background-color: #f5f5f5;
    padding: 0.5rem;
    border-radius: 0.3rem;
    font-size: 0.9rem;
    margin-top: 0.5rem;
}
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def initialize_rag_system():
    """Initialize and cache the RAG system"""
    try:
        config = Config()
        rag_system = HRRAGChain(config)
        success = rag_system.setup()
        
        if success:
            return rag_system, None
        else:
            return None, "Failed to initialize RAG system"
    except Exception as e:
        return None, str(e)

def display_system_info(rag_system):
    """Display system information in sidebar"""
    info = rag_system.get_system_info()
    
    st.sidebar.markdown("### 📊 System Status")
    st.sidebar.success(f"Status: {info['status'].title()}")
    
    st.sidebar.markdown("### 📚 Document Store")
    st.sidebar.info(f"Documents: {info['vector_store']['document_count']}")
    st.sidebar.info(f"Vocabulary: {info['vector_store']['vocabulary_size']:,}")
    
    st.sidebar.markdown("### 🧠 AI Model")
    st.sidebar.info(f"Model: {info['llm']['model']}")
    st.sidebar.info(f"Provider: Ollama (Local)")
    
    st.sidebar.markdown("### 🔧 Technical Details")
    st.sidebar.info(f"Framework: {info['rag_framework']}")
    st.sidebar.info(f"Embeddings: {info['vector_store']['provider']}")

def display_sources(sources):
    """Display source documents"""
    if not sources:
        return
    
    with st.expander(f"📄 View {len(sources)} Source Document(s)", expanded=False):
        for i, source in enumerate(sources, 1):
            source_name = source.metadata.get('source', 'unknown')
            doc_type = source.metadata.get('document_type', 'unknown')
            score = source.metadata.get('similarity_score', 0)
            
            filename = os.path.basename(source_name) if source_name != 'unknown' else 'unknown'
            
            st.markdown(f"**{i}. {filename}**")
            col1, col2 = st.columns(2)
            with col1:
                st.caption(f"Type: {doc_type}")
            with col2:
                st.caption(f"Relevance: {score:.3f}")
            
            preview = source.page_content[:200] + "..." if len(source.page_content) > 200 else source.page_content
            st.text_area(f"Preview {i}", preview, height=100, disabled=True, key=f"preview_{i}")
            st.divider()

def main():
    """Main web interface"""
    
    # Header
    st.markdown('<h1 class="main-header">🤖 HR Q&A Assistant</h1>', unsafe_allow_html=True)
    st.markdown("Ask me anything about company policies, benefits, or HR procedures!")
    
    # Initialize RAG system
    rag_system, error = initialize_rag_system()
    
    if error:
        st.error(f"❌ System Error: {error}")
        st.markdown("### 🔧 Troubleshooting:")
        st.markdown("1. Make sure Ollama is running: `ollama serve`")
        st.markdown("2. Check if Llama 3.2 1B is installed: `ollama list`")
        st.markdown("3. Ensure HR documents are in `./data/` directory")
        return
    
    # Display system info in sidebar
    display_system_info(rag_system)
    
    # Sample questions in sidebar
    st.sidebar.markdown("### 💡 Sample Questions")
    sample_questions = [
        "What is the vacation policy?",
        "How do I request time off?",
        "What are the company benefits?",
        "What is the remote work policy?",
        "How do I report a workplace issue?"
    ]
    
    for question in sample_questions:
        if st.sidebar.button(question, key=f"sample_{hash(question)}"):
            st.session_state.current_question = question
    
    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if message["role"] == "assistant" and "sources" in message:
                display_sources(message["sources"])
    
    # Chat input
    if prompt := st.chat_input("Ask your HR question here..."):
        st.session_state.current_question = prompt
    
    # Handle current question
    if hasattr(st.session_state, 'current_question'):
        question = st.session_state.current_question
        
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.markdown(question)
        
        # Get AI response
        with st.chat_message("assistant"):
            with st.spinner("🤔 Thinking..."):
                result = rag_system.ask_question(question)
            
            if "error" in result:
                response = f"❌ I encountered an error: {result['error']}"
                st.error(response)
            else:
                answer = result.get('answer', 'No answer generated')
                sources = result.get('sources', [])
                source_count = result.get('source_count', 0)
                
                # Display answer
                st.markdown(answer)
                
                # Display source info
                if source_count > 0:
                    st.info(f"📚 Answer based on {source_count} company document(s)")
                    display_sources(sources)
                
                # Add assistant message to chat history
                st.session_state.messages.append({
                    "role": "assistant", 
                    "content": answer,
                    "sources": sources
                })
        
        # Clear current question
        del st.session_state.current_question
    
    # Footer
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🗑️ Clear Chat"):
            st.session_state.messages = []
            st.rerun()
    
    with col2:
        if st.button("🔄 Refresh System"):
            st.cache_resource.clear()
            st.rerun()
    
    with col3:
        st.markdown("**Local RAG System** - No data leaves your computer")

if __name__ == "__main__":
    main()
