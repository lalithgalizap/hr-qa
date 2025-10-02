#!/usr/bin/env python3
"""
Interactive chat interface for HR Q&A RAG system
"""

import os
import sys
from dotenv import load_dotenv

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.rag_chain import HRRAGChain
from src.config import Config

def print_banner():
    """Print welcome banner"""
    print("\n" + "="*60)
    print("🤖 HR Q&A Assistant - Local RAG System")
    print("="*60)
    print("Ask me anything about company policies, benefits, or HR procedures!")
    print("Type 'quit', 'exit', or 'bye' to end the conversation.")
    print("Type 'help' for available commands.")
    print("="*60 + "\n")

def print_help():
    """Print help information"""
    print("\n📋 Available Commands:")
    print("  help     - Show this help message")
    print("  info     - Show system information")
    print("  sources  - Show document sources for last answer")
    print("  clear    - Clear the screen")
    print("  quit     - Exit the application")
    print("\n💡 Tips:")
    print("  - Ask specific questions about company policies")
    print("  - Try questions like 'What is the vacation policy?'")
    print("  - The system uses your local HR documents for answers")
    print()

def print_system_info(rag_system):
    """Print system information"""
    info = rag_system.get_system_info()
    print("\n📊 System Information:")
    print(f"  Status: {info['status']}")
    print(f"  Documents: {info['vector_store']['document_count']}")
    print(f"  Vocabulary: {info['vector_store']['vocabulary_size']}")
    print(f"  LLM Model: {info['llm']['model']}")
    print(f"  Framework: {info['rag_framework']}")
    print(f"  Provider: {info['vector_store']['provider']}")
    print()

def format_answer(result):
    """Format the answer for display"""
    if "error" in result:
        return f"❌ Error: {result['error']}"
    
    answer = result.get('answer', 'No answer generated')
    source_count = result.get('source_count', 0)
    
    formatted = f"💬 Answer:\n{answer}\n"
    
    if source_count > 0:
        formatted += f"\n📚 Based on {source_count} company document(s)"
        formatted += "\n   (Type 'sources' to see document details)"
    
    return formatted

def show_sources(result):
    """Show source documents used for the answer"""
    sources = result.get('sources', [])
    
    if not sources:
        print("📄 No source documents available for the last answer.\n")
        return
    
    print(f"\n📄 Source Documents ({len(sources)}):")
    print("-" * 40)
    
    for i, source in enumerate(sources, 1):
        source_name = source.metadata.get('source', 'unknown')
        doc_type = source.metadata.get('document_type', 'unknown')
        score = source.metadata.get('similarity_score', 0)
        
        # Get filename from path
        filename = os.path.basename(source_name) if source_name != 'unknown' else 'unknown'
        
        print(f"{i}. {filename}")
        print(f"   Type: {doc_type}")
        print(f"   Relevance: {score:.3f}")
        
        # Show preview of content
        preview = source.page_content[:150] + "..." if len(source.page_content) > 150 else source.page_content
        print(f"   Preview: {preview}")
        print()

def main():
    """Main chat interface"""
    
    # Load environment variables
    load_dotenv()
    
    print_banner()
    
    try:
        # Initialize RAG system
        print("🔧 Initializing HR RAG system...")
        config = Config()
        rag_system = HRRAGChain(config)
        
        # Setup the system
        print("📚 Loading documents and setting up AI model...")
        success = rag_system.setup()
        
        if not success:
            print("❌ Failed to initialize the system. Please check your setup.")
            return
        
        print("✅ System ready! You can now ask HR questions.\n")
        
        conversation_history = []
        
        while True:
            try:
                # Get user input
                user_input = input("🙋 You: ").strip()
                
                if not user_input:
                    continue
                
                # Handle commands
                if user_input.lower() in ['quit', 'exit', 'bye']:
                    print("\n👋 Goodbye! Have a great day!")
                    break
                
                elif user_input.lower() == 'help':
                    print_help()
                    continue
                
                elif user_input.lower() == 'info':
                    print_system_info(rag_system)
                    continue
                
                elif user_input.lower() == 'sources':
                    if conversation_history:
                        last_answer = [item for item in conversation_history if item['role'] == 'assistant'][-1]
                        last_answer_sources = rag_system.get_sources(last_answer['content'])
                        show_sources(last_answer_sources)
                    else:
                        print("📄 No previous answer to show sources for.\n")
                    continue
                
                elif user_input.lower() == 'clear':
                    os.system('clear' if os.name == 'posix' else 'cls')
                    print_banner()
                    continue
                
                # Process the question
                print("\n🤔 Thinking...")
                result = rag_system.ask_question(user_input, conversation_history)
                last_result = result
                
                if "error" not in result:
                    answer = result['answer']
                    sources = result.get('sources', [])
                    source_count = result.get('source_count', 0)
                    needs_more_info = result.get('needs_more_info', False)
                    conversation_state = result.get('conversation_state', 'greeting')
                    gathered_info = result.get('gathered_info', {})
                    topic = result.get('topic')
                    has_follow_up = result.get('has_follow_up', False)
                    
                    # Show conversation state
                    if conversation_state == 'gathering_info':
                        print(f"\n🔍 Gathering information about: {topic}")
                        if gathered_info:
                            print(f"📝 What I know so far: {', '.join([f'{k}: {v}' for k, v in gathered_info.items()])}")
                    elif conversation_state == 'following_up':
                        print(f"\n💬 Continuing our conversation about: {topic}")
                    
                    print(f"\n🤖 Assistant: {answer}")
                    
                    # Show information gathering indicator
                    if needs_more_info:
                        print(f"\n💡 I'm asking for more details to give you the best answer.")
                    
                    # Show sources only when we have a complete answer
                    if sources and source_count > 0 and not needs_more_info:
                        print(f"\n📚 Sources ({source_count} documents):")
                        for i, source in enumerate(sources[:3], 1):  # Show max 3 sources
                            source_info = source.metadata.get('source', 'Unknown')
                            content_preview = source.page_content[:100] + "..." if len(source.page_content) > 100 else source.page_content
                            print(f"  {i}. {source_info}")
                            print(f"     {content_preview}")
                    elif not needs_more_info and source_count == 0:
                        print("\n📚 No specific sources found for this query.")
                    
                    # Show follow-up indicator
                    if has_follow_up and not needs_more_info:
                        print(f"\n🔄 I'm here to help with more questions about {topic or 'this topic'}!")
                        
                else:
                    print(f"\n❌ Error: {result.get('error', 'Unknown error')}")
                    print(f"🤖 Assistant: {result.get('answer', 'Sorry, I could not process your question.')}")
                
                print("\n" + "-"*60 + "\n")
                
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye! Have a great day!")
                break
            except Exception as e:
                print(f"\n❌ An error occurred: {e}")
                print("Please try again or type 'help' for assistance.\n")
    
    except Exception as e:
        print(f"❌ Failed to start the system: {e}")
        print("\n🔧 Troubleshooting:")
        print("1. Make sure Ollama is running: ollama serve")
        print("2. Check if Llama 3.2 1B is installed: ollama list")
        print("3. Ensure HR documents are in ./data/ directory")

if __name__ == "__main__":
    main()
