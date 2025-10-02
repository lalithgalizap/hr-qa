#!/usr/bin/env python3
"""
Fix vector store initialization issues
"""

import os
import sys
import traceback
from dotenv import load_dotenv

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

def fix_vector_store():
    """Fix vector store initialization"""
    
    print("🔧 Fixing Vector Store Issues")
    print("=" * 50)
    
    load_dotenv()
    
    try:
        # Test document loading first
        from src.document_loader import HRDocumentLoader
        from src.config import Config
        
        config = Config()
        loader = HRDocumentLoader(config)
        
        print(f"📁 Data directory: {config.DATA_DIR}")
        print(f"📁 Vector store directory: {config.VECTOR_STORE_DIR}")
        
        # Check if data directory exists
        if not os.path.exists(config.DATA_DIR):
            print(f"❌ Data directory not found: {config.DATA_DIR}")
            return False
        
        # Load documents
        print("📄 Loading documents...")
        documents = loader.load_all_hr_documents()
        
        if not documents:
            print("❌ No documents loaded")
            return False
        
        print(f"✅ Loaded {len(documents)} documents:")
        for doc in documents:
            source = doc.metadata.get('source', 'Unknown')
            print(f"   - {source} ({len(doc.page_content)} chars)")
        
        # Test vector store creation
        from src.embeddings_local import LocalVectorStore
        
        print("\n🔧 Creating vector store...")
        vector_store = LocalVectorStore(config)
        
        # Force rebuild
        success = vector_store.build_vector_store_from_documents(force_rebuild=True)
        
        if success:
            print("✅ Vector store created successfully")
            
            # Test similarity search
            print("\n🔍 Testing similarity search...")
            results = vector_store.similarity_search("complaint manager", k=3)
            
            print(f"Found {len(results)} results:")
            for i, doc in enumerate(results, 1):
                source = doc.metadata.get('source', 'Unknown')
                score = doc.metadata.get('similarity_score', 0)
                preview = doc.page_content[:100].replace('\n', ' ')
                print(f"   {i}. {source} (score: {score:.3f})")
                print(f"      {preview}...")
            
            return True
        else:
            print("❌ Failed to create vector store")
            return False
            
    except Exception as e:
        print(f"❌ Error: {e}")
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = fix_vector_store()
    sys.exit(0 if success else 1)
