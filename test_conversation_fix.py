#!/usr/bin/env python3
"""
Test the conversation manager fix
"""

import os
import sys
from dotenv import load_dotenv

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.conversation_manager import ConversationManager

def test_conversation_manager():
    """Test conversation manager directly"""
    
    print("🔧 Testing Conversation Manager Fix")
    print("=" * 50)
    
    # Load environment variables
    load_dotenv()
    
    try:
        # Initialize conversation manager
        conv_manager = ConversationManager("./config/hr_topics.json")
        
        test_questions = [
            "what details you want",
            "vacation",
            "I need help with benefits",
            "How do I request time off?",
            "complaint"
        ]
        
        for question in test_questions:
            print(f"\n📝 Testing: '{question}'")
            
            # Analyze question
            question_type, topic, _ = conv_manager.analyze_question(question)
            print(f"   Type: {question_type.value}, Topic: {topic}")
            
            # Generate response
            from src.conversation_manager import ConversationState
            context = {'gathered_info': {}, 'topic': None, 'state': ConversationState.GREETING}
            response = conv_manager.generate_conversational_response(question, context)
            
            response_text = response['response'] if response['response'] else "None (will be filled by RAG)"
            print(f"   Response: {response_text[:100]}...")
            print(f"   Needs More Info: {response['needs_more_info']}")
            print(f"   State: {response['context']['state'].value}")
            print(f"   Topic: {response['context'].get('topic')}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_conversation_manager()
    sys.exit(0 if success else 1)
