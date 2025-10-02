#!/usr/bin/env python3
"""
Test the complete RAG system with Pinecone + Ollama
"""

import os
import sys
from dotenv import load_dotenv

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.qa_chain import HRQAChain
from src.config import Config

def test_rag_system():
    """Test the complete RAG system"""
    
    print("🤖 Testing HR Q&A RAG System")
    print("=" * 50)
    
    # Load environment variables
    load_dotenv()
    
    # Check if we have the required API keys
    pinecone_key = os.getenv("PINECONE_API_KEY")
    openai_key = os.getenv("OPENAI_API_KEY")
    
    if not pinecone_key or not openai_key:
        print("❌ Missing API keys. Please set up your .env file first:")
        print("   PINECONE_API_KEY=your_key")
        print("   OPENAI_API_KEY=your_key")
        print("\nRun: python setup_pinecone.py")
        return False
    
    try:
        # Initialize the RAG system
        print("🔧 Initializing RAG system...")
        config = Config()
        qa_system = HRQAChain(config)
        
        # Setup the system (this builds the vector store and initializes LLM)
        print("📚 Setting up vector store and LLM...")
        success = qa_system.setup()
        
        if not success:
            print("❌ Failed to setup RAG system")
            return False
        
        print("✅ RAG system initialized successfully!")
        
        # Test queries
        test_queries = [
            "What is the vacation policy?",
            "How do I request time off?",
            "What are the company benefits?",
            "What is the remote work policy?",
            "How do I report a workplace issue?"
        ]
        
        print("\n🔍 Testing RAG queries...")
        print("-" * 30)
        
        for i, query in enumerate(test_queries, 1):
            print(f"\n{i}. Query: '{query}'")
            print("   Thinking...")
            
            # Get answer from RAG system
            result = qa_system.ask_question(query)
            
            if result and result.get('answer'):
                answer = result['answer']
                sources = result.get('sources', [])
                
                print(f"   ✅ Answer: {answer[:200]}...")
                if sources:
                    print(f"   📄 Sources: {len(sources)} documents used")
                    for j, source in enumerate(sources[:2], 1):
                        source_name = source.metadata.get('source', 'unknown')
                        print(f"      {j}. {source_name}")
            else:
                print("   ❌ No answer generated")
        
        print("\n🎉 RAG System Test Complete!")
        print("\n📋 System Components:")
        print("   🔍 Retrieval: Pinecone vector database")
        print("   🧠 Generation: Ollama Llama 3.2 1B")
        print("   📊 Embeddings: OpenAI text-embedding-3-small")
        print("   🔗 Framework: LangChain RAG pipeline")
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing RAG system: {e}")
        print("\n🔧 Troubleshooting:")
        print("1. Make sure Ollama is running: ollama serve")
        print("2. Check if Llama 3.2 1B is installed: ollama list")
        print("3. Verify API keys in .env file")
        print("4. Run setup script: python setup_pinecone.py")
        return False

if __name__ == "__main__":
    success = test_rag_system()
    sys.exit(0 if success else 1)
