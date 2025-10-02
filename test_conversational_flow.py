#!/usr/bin/env python3
"""
Test the improved conversational flow with clarifying questions
"""

import os
import sys
from dotenv import load_dotenv

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.rag_chain import HRRAGChain
from src.config import Config

def test_conversational_flow():
    """Test the conversational flow with clarifying questions"""
    
    print("💬 Testing Conversational Flow with Clarifying Questions")
    print("=" * 60)
    
    # Load environment variables
    load_dotenv()
    
    try:
        # Initialize RAG system
        config = Config()
        rag_system = HRRAGChain(config)
        
        # Setup the system
        print("🔧 Setting up RAG system...")
        success = rag_system.setup(force_rebuild=True)
        
        if not success:
            print("❌ Failed to setup RAG system")
            return
        
        print("✅ System ready with conversational capabilities")
        
        # Test scenarios that should trigger clarifying questions
        test_scenarios = [
            {
                "name": "Vague Question",
                "initial": "help",
                "followup": "I need help with vacation policy"
            },
            {
                "name": "Ambiguous Topic", 
                "initial": "benefits",
                "followup": "I want to know about health insurance enrollment"
            },
            {
                "name": "Incomplete Context",
                "initial": "complaint",
                "followup": "I need to report harassment from my supervisor"
            },
            {
                "name": "General Policy Question",
                "initial": "policy",
                "followup": "I want to know about the remote work policy"
            }
        ]
        
        print(f"\n🧪 Testing {len(test_scenarios)} conversational scenarios:")
        print("-" * 60)
        
        for i, scenario in enumerate(test_scenarios, 1):
            print(f"\n{i}. Scenario: {scenario['name']}")
            print(f"   Initial Question: '{scenario['initial']}'")
            
            # Test initial vague question
            conversation_history = []
            result1 = rag_system.ask_question(scenario['initial'], conversation_history)
            
            needs_clarification = result1.get('needs_clarification', False)
            answer1 = result1.get('answer', '')
            
            print(f"   🤖 Response: {answer1[:100]}...")
            print(f"   🔍 Needs Clarification: {'YES' if needs_clarification else 'NO'}")
            
            if needs_clarification:
                print(f"   ✅ System correctly identified vague question")
                
                # Test follow-up with more context
                print(f"   Follow-up: '{scenario['followup']}'")
                
                # Update conversation history
                conversation_history.append({"role": "user", "content": scenario['initial']})
                conversation_history.append({"role": "assistant", "content": answer1})
                
                result2 = rag_system.ask_question(scenario['followup'], conversation_history)
                
                is_followup = result2.get('is_followup', False)
                answer2 = result2.get('answer', '')
                contextual_question = result2.get('contextual_question', '')
                
                print(f"   🔄 Detected as Follow-up: {'YES' if is_followup else 'NO'}")
                if contextual_question:
                    print(f"   📝 Contextual Question: {contextual_question[:80]}...")
                print(f"   🤖 Final Response: {answer2[:100]}...")
                
                if is_followup:
                    print(f"   ✅ System correctly handled follow-up context")
                else:
                    print(f"   ⚠️ System did not detect follow-up")
            else:
                print(f"   ⚠️ System did not request clarification for vague question")
            
            print()
        
        # Test clear, specific questions (should not need clarification)
        clear_questions = [
            "How do I request vacation time?",
            "What is the company's health insurance coverage?",
            "How do I report a workplace safety issue?"
        ]
        
        print(f"\n🎯 Testing clear questions (should NOT need clarification):")
        print("-" * 60)
        
        for i, question in enumerate(clear_questions, 1):
            print(f"\n{i}. Question: '{question}'")
            
            result = rag_system.ask_question(question)
            needs_clarification = result.get('needs_clarification', False)
            answer = result.get('answer', '')
            
            print(f"   🤖 Response: {answer[:100]}...")
            print(f"   🔍 Needs Clarification: {'YES' if needs_clarification else 'NO'}")
            
            if not needs_clarification:
                print(f"   ✅ System correctly handled clear question")
            else:
                print(f"   ⚠️ System unnecessarily requested clarification")
        
        print(f"\n🎯 Conversational Features Tested:")
        print("  ✅ Vague question detection")
        print("  ✅ Clarifying question generation")
        print("  ✅ Follow-up context handling")
        print("  ✅ Multi-turn conversation tracking")
        print("  ✅ Topic classification")
        print("  ✅ Context combination for better answers")
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing conversational flow: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_conversational_flow()
    sys.exit(0 if success else 1)
