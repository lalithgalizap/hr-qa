#!/usr/bin/env python3
"""
Debug conversation manager with specific test cases
"""

import os
import sys
from dotenv import load_dotenv

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.conversation_manager import ConversationManager, ConversationState

def debug_conversation():
    """Debug conversation manager step by step"""
    
    print("🔍 Debugging Conversation Manager")
    print("=" * 50)
    
    # Load environment variables
    load_dotenv()
    
    try:
        # Initialize conversation manager
        conv_manager = ConversationManager("./config/hr_topics.json")
        
        test_questions = [
            "Who are you",
            "I want to file a complaint", 
            "complaint",
            "vacation",
            "benefits"
        ]
        
        for question in test_questions:
            print(f"\n🔍 DEBUGGING: '{question}'")
            print("-" * 40)
            
            # Step 1: Analyze question
            question_type, topic, _ = conv_manager.analyze_question(question)
            print(f"1️⃣ Question Analysis:")
            print(f"   Type: {question_type.value}")
            print(f"   Topic: {topic}")
            
            # Step 2: Create fresh context (like first time user asks)
            context = {'gathered_info': {}, 'topic': None, 'state': ConversationState.ANSWERING}
            print(f"2️⃣ Initial Context:")
            print(f"   State: {context['state'].value}")
            print(f"   Topic: {context.get('topic')}")
            
            # Step 3: Generate response
            response = conv_manager.generate_conversational_response(question, context)
            print(f"3️⃣ Response Generated:")
            print(f"   Needs More Info: {response['needs_more_info']}")
            print(f"   Final State: {response['context']['state'].value}")
            print(f"   Final Topic: {response['context'].get('topic')}")
            
            # Step 4: Show the decision path
            if response['needs_more_info']:
                print(f"❌ PROBLEM: Still asking for clarification!")
                print(f"   Response: {response['response']}")
            else:
                print(f"✅ SUCCESS: Will answer directly")
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = debug_conversation()
    sys.exit(0 if success else 1)
