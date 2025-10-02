#!/usr/bin/env python3
"""
Test the local RAG system with LangChain
"""

import os
import sys
from dotenv import load_dotenv

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.rag_chain import HRRAGChain
from src.config import Config

def test_local_rag():
    """Test the complete local RAG system"""
    
    print("🤖 Testing Local HR RAG System")
    print("=" * 50)
    
    # Load environment variables
    load_dotenv()
    
    try:
        # Initialize the RAG system
        print("🔧 Initializing local RAG system...")
        config = Config()
        rag_system = HRRAGChain(config)
        
        # Setup the system
        print("📚 Setting up vector store and LLM...")
        success = rag_system.setup()
        
        if not success:
            print("❌ Failed to setup RAG system")
            return False
        
        print("✅ Local RAG system initialized successfully!")
        
        # Get system info
        info = rag_system.get_system_info()
        print(f"\n📊 System Information:")
        print(f"   Status: {info['status']}")
        print(f"   Documents: {info['vector_store']['document_count']}")
        print(f"   Vocabulary: {info['vector_store']['vocabulary_size']}")
        print(f"   LLM Model: {info['llm']['model']}")
        print(f"   Framework: {info['rag_framework']}")
        
        # Test individual components
        print("\n🔍 Testing document retrieval...")
        test_query = "vacation policy"
        docs = rag_system.get_relevant_documents(test_query, k=3)
        print(f"   Retrieved {len(docs)} documents for '{test_query}'")
        
        for i, doc in enumerate(docs[:2], 1):
            score = doc.metadata.get('similarity_score', 0)
            source = doc.metadata.get('source', 'unknown')
            preview = doc.page_content[:100] + "..." if len(doc.page_content) > 100 else doc.page_content
            print(f"   {i}. Score: {score:.3f} | Source: {source}")
            print(f"      Preview: {preview}")
        
        # Test RAG questions
        test_questions = [
            "What is the vacation policy?",
            "How do I request time off?",
            "What are the company benefits?",
            "What is the remote work policy?",
            "How do I report a workplace issue?"
        ]
        
        print("\n🔍 Testing RAG Q&A...")
        print("-" * 30)
        
        for i, question in enumerate(test_questions, 1):
            print(f"\n{i}. Question: '{question}'")
            print("   Processing...")
            
            # Get answer from RAG system
            result = rag_system.ask_question(question)
            
            if "error" not in result:
                answer = result['answer']
                source_count = result.get('source_count', 0)
                
                print(f"   ✅ Answer: {answer[:200]}...")
                print(f"   📄 Used {source_count} source documents")
                
                # Show source details
                if result.get('sources'):
                    for j, source in enumerate(result['sources'][:2], 1):
                        source_name = source.metadata.get('source', 'unknown')
                        score = source.metadata.get('similarity_score', 0)
                        print(f"      Source {j}: {source_name} (score: {score:.3f})")
            else:
                print(f"   ❌ Error: {result.get('error', 'Unknown error')}")
        
        # Run built-in test
        print("\n🧪 Running pipeline test...")
        test_results = rag_system.test_rag_pipeline()
        passed = test_results['passed_tests']
        total = test_results['total_tests']
        print(f"   Tests passed: {passed}/{total}")
        
        print("\n🎉 Local RAG System Test Complete!")
        print("\n📋 System Architecture:")
        print("   🔍 Retrieval: Local TF-IDF vector store")
        print("   🧠 Generation: Ollama Llama 3.2 1B")
        print("   🔗 Framework: LangChain RAG pipeline")
        print("   💾 Storage: Local files (no external APIs)")
        
        print("\n🚀 Ready to use! Run: python app.py")
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing RAG system: {e}")
        print("\n🔧 Troubleshooting:")
        print("1. Make sure Ollama is running: ollama serve")
        print("2. Check if Llama 3.2 1B is installed: ollama list")
        print("3. Ensure HR documents are in ./data/ directory")
        return False

if __name__ == "__main__":
    success = test_local_rag()
    sys.exit(0 if success else 1)
