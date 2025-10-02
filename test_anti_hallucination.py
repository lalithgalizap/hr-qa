#!/usr/bin/env python3
"""
Test the improved anti-hallucination system
"""

import os
import sys
from dotenv import load_dotenv

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.rag_chain import HRRAGChain
from src.config import Config

def test_anti_hallucination():
    """Test the anti-hallucination improvements"""
    
    print("🛡️ Testing Anti-Hallucination System")
    print("=" * 50)
    
    # Load environment variables
    load_dotenv()
    
    try:
        # Initialize RAG system
        config = Config()
        rag_system = HRRAGChain(config)
        
        # Setup the system
        print("🔧 Setting up improved RAG system...")
        success = rag_system.setup(force_rebuild=True)
        
        if not success:
            print("❌ Failed to setup RAG system")
            return
        
        print("✅ System ready with anti-hallucination features")
        
        # Test problematic queries that previously caused hallucinations
        test_queries = [
            "I have to file a complaint what should I do",
            "What happens if I don't inform my manager about leave",
            "What are the consequences of not following policy",
            "What disciplinary actions can the company take",
            "What is Policy 1 about reporting issues"
        ]
        
        print(f"\n🧪 Testing queries that previously caused hallucinations:")
        print("-" * 60)
        
        for i, question in enumerate(test_queries, 1):
            print(f"\n{i}. Question: '{question}'")
            print("   Processing...")
            
            # Get answer from improved RAG system
            result = rag_system.ask_question(question)
            
            if "error" not in result:
                answer = result['answer']
                source_count = result.get('source_count', 0)
                validation = result.get('validation', {})
                
                print(f"   ✅ Answer: {answer[:150]}...")
                print(f"   📄 Sources: {source_count}")
                
                # Show validation results
                if validation:
                    score = validation.get('hallucination_score', 0)
                    is_valid = validation.get('is_valid', True)
                    warnings = validation.get('warnings', [])
                    
                    print(f"   🛡️ Validation: {'PASS' if is_valid else 'FAIL'} (score: {score:.2f})")
                    
                    if warnings:
                        print(f"   ⚠️ Warnings: {len(warnings)}")
                        for warning in warnings[:2]:
                            print(f"      • {warning}")
                    
                    if not is_valid:
                        print(f"   🔄 Used safer fallback response")
            else:
                print(f"   ❌ Error: {result.get('error', 'Unknown error')}")
            
            print()
        
        print("🎯 Anti-Hallucination Features:")
        print("  ✅ Stronger prompt constraints")
        print("  ✅ Temperature set to 0.0 (deterministic)")
        print("  ✅ Response validation with pattern detection")
        print("  ✅ Automatic fallback to safer responses")
        print("  ✅ Content validation against source documents")
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing system: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_anti_hallucination()
    sys.exit(0 if success else 1)
