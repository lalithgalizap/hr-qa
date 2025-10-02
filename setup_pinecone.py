#!/usr/bin/env python3
"""
Setup script for Pinecone vector database
This script will help you configure and test your Pinecone integration
"""

import os
import sys
from dotenv import load_dotenv

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.embeddings_pinecone import PineconeVectorStore
from src.config import Config

def main():
    """Setup and test Pinecone integration"""
    
    print("🚀 HR Q&A Assistant - Pinecone Setup")
    print("=" * 50)
    
    # Load environment variables
    load_dotenv()
    
    # Check required API keys
    pinecone_key = os.getenv("PINECONE_API_KEY")
    openai_key = os.getenv("OPENAI_API_KEY")
    
    if not pinecone_key:
        print("❌ PINECONE_API_KEY not found in .env file")
        print("\n📝 To get your Pinecone API key:")
        print("1. Go to https://app.pinecone.io/")
        print("2. Sign up or log in")
        print("3. Create a new project (if needed)")
        print("4. Go to API Keys section")
        print("5. Copy your API key")
        print("6. Add it to your .env file: PINECONE_API_KEY=your_key_here")
        return False
    
    if not openai_key:
        print("❌ OPENAI_API_KEY not found in .env file")
        print("\n📝 To get your OpenAI API key:")
        print("1. Go to https://platform.openai.com/api-keys")
        print("2. Sign up or log in")
        print("3. Create a new API key")
        print("4. Copy your API key")
        print("5. Add it to your .env file: OPENAI_API_KEY=your_key_here")
        return False
    
    print("✅ API keys found")
    
    try:
        # Initialize Pinecone vector store
        print("\n🔧 Initializing Pinecone vector store...")
        config = Config()
        vector_store = PineconeVectorStore(config)
        
        # Test connection and create index
        print("🔗 Testing Pinecone connection...")
        vector_store.initialize_clients()
        vector_store.create_index_if_not_exists()
        
        # Get vector store info
        info = vector_store.get_vector_store_info()
        print(f"✅ Connected to Pinecone index: {info['index_name']}")
        print(f"📊 Current vector count: {info['vector_count']}")
        
        # Build vector store from documents
        print("\n📚 Building vector store from HR documents...")
        success = vector_store.build_vector_store_from_documents()
        
        if success:
            # Get updated info
            info = vector_store.get_vector_store_info()
            print(f"✅ Vector store built successfully!")
            print(f"📊 Total vectors: {info['vector_count']}")
            print(f"🔍 Embedding model: {info['embedding_model']}")
            
            # Test search
            print("\n🔍 Testing semantic search...")
            test_query = "What is the vacation policy?"
            results = vector_store.similarity_search(test_query, k=3)
            
            print(f"Query: '{test_query}'")
            print(f"Found {len(results)} relevant documents:")
            
            for i, doc in enumerate(results, 1):
                score = doc.metadata.get('score', 0)
                source = doc.metadata.get('source', 'unknown')
                content_preview = doc.page_content[:100] + "..." if len(doc.page_content) > 100 else doc.page_content
                print(f"  {i}. Score: {score:.3f} | Source: {source}")
                print(f"     Preview: {content_preview}")
                print()
            
            print("🎉 Pinecone setup completed successfully!")
            print("\n📋 Next steps:")
            print("1. Run the main application: python app.py")
            print("2. Test HR queries through the web interface")
            print("3. Monitor vector search performance")
            
            return True
            
        else:
            print("❌ Failed to build vector store")
            return False
            
    except Exception as e:
        print(f"❌ Error during setup: {e}")
        print("\n🔧 Troubleshooting:")
        print("1. Verify your API keys are correct")
        print("2. Check your internet connection")
        print("3. Ensure you have credits in your OpenAI account")
        print("4. Make sure Pinecone service is available")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
