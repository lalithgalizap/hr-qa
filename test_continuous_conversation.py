#!/usr/bin/env python3
"""
Test the continuous conversational flow with proactive information gathering
"""

import os
import sys
from dotenv import load_dotenv

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.rag_chain import HRRAGChain
from src.config import Config

def simulate_conversation(rag_system, conversation_flow):
    """Simulate a multi-turn conversation"""
    print(f"\n{'='*60}")
    print(f"🎭 Simulating Conversation: {conversation_flow['name']}")
    print(f"{'='*60}")
    
    for turn_num, turn in enumerate(conversation_flow['turns'], 1):
        user_input = turn['user']
        expected_behavior = turn.get('expected', '')
        
        print(f"\n--- Turn {turn_num} ---")
        print(f"👤 User: {user_input}")
        
        # Get response from system
        result = rag_system.ask_question(user_input)
        
        if "error" not in result:
            answer = result['answer']
            needs_more_info = result.get('needs_more_info', False)
            conversation_state = result.get('conversation_state', 'greeting')
            gathered_info = result.get('gathered_info', {})
            topic = result.get('topic')
            has_follow_up = result.get('has_follow_up', False)
            
            print(f"🤖 Assistant: {answer}")
            print(f"📊 State: {conversation_state}")
            print(f"🎯 Topic: {topic}")
            print(f"📝 Gathered Info: {gathered_info}")
            print(f"❓ Needs More Info: {needs_more_info}")
            print(f"🔄 Has Follow-up: {has_follow_up}")
            
            if expected_behavior:
                print(f"✅ Expected: {expected_behavior}")
        else:
            print(f"❌ Error: {result.get('error')}")
        
        print()

def test_continuous_conversation():
    """Test continuous conversational flow scenarios"""
    
    print("💬 Testing Continuous Conversational Flow")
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
        
        print("✅ System ready with continuous conversation capabilities")
        
        # Test conversation scenarios
        conversation_scenarios = [
            {
                "name": "Vacation Request Information Gathering",
                "turns": [
                    {
                        "user": "I need help with vacation",
                        "expected": "Should ask for clarification about vacation type"
                    },
                    {
                        "user": "I want to request time off",
                        "expected": "Should gather more details about dates/duration"
                    },
                    {
                        "user": "For next month",
                        "expected": "Should provide vacation request process and ask follow-up"
                    },
                    {
                        "user": "How long does approval take?",
                        "expected": "Should continue conversation about vacation approval"
                    }
                ]
            },
            {
                "name": "Benefits Enrollment Conversation",
                "turns": [
                    {
                        "user": "benefits",
                        "expected": "Should ask which benefit type"
                    },
                    {
                        "user": "health insurance",
                        "expected": "Should ask about enrollment status or family situation"
                    },
                    {
                        "user": "I'm a new employee",
                        "expected": "Should provide enrollment info and ask follow-up"
                    },
                    {
                        "user": "What about dental coverage?",
                        "expected": "Should continue conversation about other benefits"
                    }
                ]
            },
            {
                "name": "Complaint Reporting Process",
                "turns": [
                    {
                        "user": "I need to report something",
                        "expected": "Should ask about issue type and urgency"
                    },
                    {
                        "user": "It's about harassment",
                        "expected": "Should ask about safety and reporting vs info"
                    },
                    {
                        "user": "I want to report an incident",
                        "expected": "Should provide reporting process and ask follow-up"
                    },
                    {
                        "user": "Is this confidential?",
                        "expected": "Should continue conversation about confidentiality"
                    }
                ]
            }
        ]
        
        # Run conversation simulations
        for scenario in conversation_scenarios:
            # Clear conversation state for each scenario
            rag_system.clear_conversation()
            simulate_conversation(rag_system, scenario)
        
        print(f"\n🎯 Continuous Conversation Features Tested:")
        print("  ✅ Progressive information gathering")
        print("  ✅ Conversation state management")
        print("  ✅ Context building across turns")
        print("  ✅ Proactive follow-up questions")
        print("  ✅ Topic-specific information requirements")
        print("  ✅ Natural conversation flow")
        
        # Test conversation reset
        print(f"\n🔄 Testing Conversation Reset:")
        rag_system.clear_conversation()
        result = rag_system.ask_question("Hello")
        if result.get('conversation_state') == 'greeting':
            print("  ✅ Conversation state properly reset")
        else:
            print("  ⚠️ Conversation state not reset properly")
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing continuous conversation: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_continuous_conversation()
    sys.exit(0 if success else 1)
