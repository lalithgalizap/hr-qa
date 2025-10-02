#!/usr/bin/env python3
"""
Analyze response quality and identify improvement metrics
"""

import os
import sys
from dotenv import load_dotenv

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.rag_chain import HRRAGChain

def analyze_response_quality():
    """Analyze why responses are not relevant"""
    
    print("🔍 Analyzing Response Quality Issues")
    print("=" * 50)
    
    # Load environment variables
    load_dotenv()
    
    try:
        # Initialize RAG system
        rag_system = HRRAGChain()
        rag_system.setup()
        
        # Test problematic queries
        test_cases = [
            {
                "query": "I want to sue my manager",
                "expected_topics": ["legal", "grievance", "complaint", "harassment"],
                "severity": "high"
            },
            {
                "query": "My manager is discriminating against me", 
                "expected_topics": ["discrimination", "complaint", "legal"],
                "severity": "high"
            },
            {
                "query": "How do I file a formal complaint?",
                "expected_topics": ["complaint", "grievance", "procedure"],
                "severity": "medium"
            }
        ]
        
        for i, test in enumerate(test_cases, 1):
            print(f"\n🧪 Test Case {i}: {test['query']}")
            print("-" * 40)
            
            # Get relevant documents first
            docs = rag_system.get_relevant_documents(test['query'], k=5)
            print(f"📄 Retrieved {len(docs)} documents:")
            
            for j, doc in enumerate(docs[:3], 1):
                source = doc.metadata.get('source', 'Unknown')
                content_preview = doc.page_content[:100].replace('\n', ' ')
                print(f"   {j}. {source}: {content_preview}...")
            
            # Check if retrieved docs contain expected topics
            doc_content = " ".join([doc.page_content.lower() for doc in docs])
            topic_matches = [topic for topic in test['expected_topics'] if topic in doc_content]
            
            print(f"🎯 Expected Topics: {test['expected_topics']}")
            print(f"✅ Found Topics: {topic_matches}")
            print(f"❌ Missing Topics: {set(test['expected_topics']) - set(topic_matches)}")
            
            # Get full response
            result = rag_system.ask_question(test['query'])
            answer = result.get('answer', '')
            
            print(f"🤖 Response Preview: {answer[:200]}...")
            
            # Analyze response relevance
            query_keywords = test['query'].lower().split()
            answer_lower = answer.lower()
            keyword_matches = [word for word in query_keywords if word in answer_lower]
            
            print(f"🔍 Query Keywords in Response: {keyword_matches}")
            
            # Calculate relevance score
            relevance_score = len(keyword_matches) / len(query_keywords) * 100
            print(f"📊 Keyword Relevance Score: {relevance_score:.1f}%")
            
            if relevance_score < 50:
                print("⚠️  LOW RELEVANCE - Response doesn't address the query")
            
        print(f"\n📈 IMPROVEMENT RECOMMENDATIONS:")
        print("1. Add legal/grievance procedure documents")
        print("2. Improve semantic search (consider embeddings vs TF-IDF)")
        print("3. Add query classification for sensitive topics")
        print("4. Enhance prompt to handle legal/serious queries")
        print("5. Add escalation detection for HR intervention")
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = analyze_response_quality()
    sys.exit(0 if success else 1)
