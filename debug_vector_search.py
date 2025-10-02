#!/usr/bin/env python3
"""
Debug script to test vector search functionality
"""

import os
import sys
from dotenv import load_dotenv

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.embeddings_local import LocalVectorStore
from src.config import Config

def debug_vector_search():
    """Debug the vector search functionality"""
    
    print("🔍 Debugging Vector Search")
    print("=" * 40)
    
    # Load environment variables
    load_dotenv()
    
    try:
        # Initialize vector store
        config = Config()
        vector_store = LocalVectorStore(config)
        
        # Build vector store
        print("📚 Building vector store...")
        success = vector_store.build_vector_store_from_documents(force_rebuild=True)
        
        if not success:
            print("❌ Failed to build vector store")
            return
        
        # Get vector store info
        info = vector_store.get_vector_store_info()
        print(f"✅ Vector store built:")
        print(f"   Documents: {info['document_count']}")
        print(f"   Vocabulary: {info['vocabulary_size']}")
        print(f"   Dimensions: {info['vector_dimensions']}")
        
        # Test queries with different similarity thresholds
        test_queries = [
            "complaint",
            "file complaint", 
            "report issue",
            "workplace problem",
            "HR contact",
            "supervisor",
            "harassment"
        ]
        
        print(f"\n🧪 Testing queries:")
        print("-" * 30)
        
        for query in test_queries:
            print(f"\nQuery: '{query}'")
            
            # Get raw similarities before filtering
            if vector_store.vectorizer and vector_store.document_vectors is not None:
                from sklearn.metrics.pairwise import cosine_similarity
                import numpy as np
                
                query_vector = vector_store.vectorizer.transform([query])
                similarities = cosine_similarity(query_vector, vector_store.document_vectors).flatten()
                
                print(f"Raw similarities: {similarities}")
                print(f"Max similarity: {np.max(similarities):.4f}")
                print(f"Above 0.1 threshold: {np.sum(similarities > 0.1)}")
                print(f"Above 0.05 threshold: {np.sum(similarities > 0.05)}")
                
                # Test with lower threshold
                results = vector_store.similarity_search(query, k=3)
                print(f"Results found: {len(results)}")
                
                if results:
                    for i, doc in enumerate(results, 1):
                        score = doc.metadata.get('similarity_score', 0)
                        source = doc.metadata.get('source', 'unknown')
                        preview = doc.page_content[:100] + "..." if len(doc.page_content) > 100 else doc.page_content
                        print(f"  {i}. Score: {score:.4f} | Source: {os.path.basename(source)}")
                        print(f"     Preview: {preview}")
        
        # Test with manual threshold adjustment
        print(f"\n🔧 Testing with lower similarity threshold...")
        
        # Temporarily lower the threshold
        original_search = vector_store.similarity_search
        
        def low_threshold_search(query: str, k: int = None):
            from sklearn.metrics.pairwise import cosine_similarity
            import numpy as np
            from langchain_core.documents import Document
            
            k = k or config.TOP_K
            
            if vector_store.vectorizer is None or vector_store.document_vectors is None:
                return []
            
            query_vector = vector_store.vectorizer.transform([query])
            similarities = cosine_similarity(query_vector, vector_store.document_vectors).flatten()
            top_indices = np.argsort(similarities)[::-1][:k]
            
            # Use much lower threshold
            min_similarity = 0.01
            filtered_indices = [i for i in top_indices if similarities[i] > min_similarity]
            
            results = []
            for idx in filtered_indices:
                doc = vector_store.documents[idx]
                result_doc = Document(
                    page_content=doc.page_content,
                    metadata={
                        **doc.metadata,
                        "similarity_score": float(similarities[idx])
                    }
                )
                results.append(result_doc)
            
            return results
        
        print(f"\nTesting 'complaint' with threshold 0.01:")
        results = low_threshold_search("complaint", k=5)
        print(f"Results: {len(results)}")
        
        for i, doc in enumerate(results, 1):
            score = doc.metadata.get('similarity_score', 0)
            source = doc.metadata.get('source', 'unknown')
            preview = doc.page_content[:150] + "..." if len(doc.page_content) > 150 else doc.page_content
            print(f"  {i}. Score: {score:.4f} | Source: {os.path.basename(source)}")
            print(f"     Preview: {preview}")
            print()
        
    except Exception as e:
        print(f"❌ Error during debug: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    debug_vector_search()
