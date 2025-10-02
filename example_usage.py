"""
Example usage scripts for HR Q&A Assistant
Demonstrates how to use the system programmatically
"""
import sys
import os
from datetime import datetime

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.qa_chain import HRQAChain
from src.config import Config

def basic_usage_example():
    """Basic usage example"""
    print("🏢 HR Q&A Assistant - Basic Usage Example")
    print("=" * 50)
    
    # Initialize the Q&A system
    print("Initializing HR Q&A system...")
    qa_system = HRQAChain()
    
    # Setup the system
    success = qa_system.setup()
    if not success:
        print("❌ Failed to setup the system")
        return
    
    print("✅ System initialized successfully!")
    print()
    
    # Example questions
    questions = [
        "What is the vacation policy?",
        "How do I enroll in health insurance?",
        "What are the company's core values?",
        "How much sick leave do I get?",
        "What is the dress code policy?",
        "How do I report a workplace issue?"
    ]
    
    # Ask each question
    for i, question in enumerate(questions, 1):
        print(f"Question {i}: {question}")
        print("-" * 30)
        
        # Get response
        response = qa_system.ask(question)
        
        # Display answer
        print(f"Answer: {response['answer']}")
        print(f"Confidence: {response.get('confidence', 'unknown')}")
        print(f"Sources found: {len(response.get('sources', []))}")
        print()
    
    # Cleanup
    qa_system.cleanup()
    print("System cleaned up.")

def advanced_usage_example():
    """Advanced usage example with custom configuration"""
    print("🔧 HR Q&A Assistant - Advanced Usage Example")
    print("=" * 50)
    
    # Custom configuration
    config = Config()
    config.TOP_K = 3  # Retrieve fewer documents
    config.TEMPERATURE = 0.05  # More deterministic responses
    
    # Initialize with custom config
    qa_system = HRQAChain(config)
    
    if not qa_system.setup():
        print("❌ Failed to setup the system")
        return
    
    print("✅ System initialized with custom configuration!")
    
    # Get system statistics
    stats = qa_system.get_system_stats()
    print("\n📊 System Statistics:")
    print(f"Documents loaded: {stats.get('documents', {}).get('total_documents', 'Unknown')}")
    print(f"Vector store status: {stats.get('vector_store', {}).get('status', 'Unknown')}")
    print()
    
    # Test with detailed response analysis
    question = "What benefits are available to employees?"
    print(f"🔍 Analyzing question: '{question}'")
    print("-" * 40)
    
    response = qa_system.ask(question, return_sources=True)
    
    # Detailed response analysis
    print(f"📝 Answer: {response['answer']}")
    print(f"🎯 Confidence: {response.get('confidence', 'unknown')}")
    print(f"📚 Context found: {response.get('context_found', False)}")
    print(f"⏰ Response time: {response.get('timestamp', 'Unknown')}")
    
    # Source analysis
    sources = response.get('sources', [])
    if sources:
        print(f"\n📖 Sources ({len(sources)}):")
        for i, source in enumerate(sources, 1):
            print(f"  {i}. {source.get('type', 'document').title()}: {source.get('source', 'Unknown').split('/')[-1]}")
    
    # Validation info
    validation = response.get('validation', {})
    if validation:
        print(f"\n✅ Response validation:")
        print(f"  Valid: {validation.get('is_valid', 'Unknown')}")
        if validation.get('issues'):
            print(f"  Issues: {', '.join(validation['issues'])}")
        if validation.get('suggestions'):
            print(f"  Suggestions: {', '.join(validation['suggestions'])}")
    
    # Get similar questions
    similar = qa_system.get_similar_questions(question)
    if similar:
        print(f"\n💡 Similar questions:")
        for i, sim_q in enumerate(similar, 1):
            print(f"  {i}. {sim_q}")
    
    qa_system.cleanup()

def document_management_example():
    """Example of managing documents in the system"""
    print("📄 HR Q&A Assistant - Document Management Example")
    print("=" * 50)
    
    qa_system = HRQAChain()
    
    if not qa_system.setup():
        print("❌ Failed to setup the system")
        return
    
    # Get initial document stats
    stats = qa_system.get_system_stats()
    initial_docs = stats.get('documents', {}).get('total_documents', 0)
    print(f"📊 Initial documents: {initial_docs}")
    
    # Example: Adding new documents (if you have additional files)
    # new_files = ["path/to/new_policy.txt", "path/to/new_handbook.pdf"]
    # success = qa_system.add_documents(new_files)
    # if success:
    #     print("✅ New documents added successfully")
    
    # Rebuild index example
    print("\n🔄 Rebuilding document index...")
    rebuild_success = qa_system.rebuild_index()
    if rebuild_success:
        print("✅ Index rebuilt successfully")
        
        # Get updated stats
        updated_stats = qa_system.get_system_stats()
        final_docs = updated_stats.get('documents', {}).get('total_documents', 0)
        print(f"📊 Final documents: {final_docs}")
    else:
        print("❌ Failed to rebuild index")
    
    qa_system.cleanup()

def error_handling_example():
    """Example of error handling and edge cases"""
    print("⚠️ HR Q&A Assistant - Error Handling Example")
    print("=" * 50)
    
    qa_system = HRQAChain()
    
    if not qa_system.setup():
        print("❌ Failed to setup the system")
        return
    
    # Test cases for different scenarios
    test_cases = [
        ("", "Empty question"),
        ("What is the weather today?", "Unrelated question"),
        ("asdfghjkl qwertyuiop", "Nonsense question"),
        ("What is the policy for something that doesn't exist?", "Non-existent policy"),
        ("How do I get a raise?", "Question not in policies")
    ]
    
    for question, description in test_cases:
        print(f"\n🧪 Test: {description}")
        print(f"Question: '{question}'")
        
        response = qa_system.ask(question)
        
        print(f"Response: {response['answer'][:100]}...")
        print(f"Confidence: {response.get('confidence', 'unknown')}")
        print(f"Error present: {'error' in response}")
        print(f"Context found: {response.get('context_found', False)}")
    
    qa_system.cleanup()

def performance_test():
    """Simple performance test"""
    print("⚡ HR Q&A Assistant - Performance Test")
    print("=" * 50)
    
    qa_system = HRQAChain()
    
    start_time = datetime.now()
    setup_success = qa_system.setup()
    setup_time = (datetime.now() - start_time).total_seconds()
    
    if not setup_success:
        print("❌ Failed to setup the system")
        return
    
    print(f"⏱️ Setup time: {setup_time:.2f} seconds")
    
    # Test multiple questions
    questions = [
        "What is the vacation policy?",
        "How do I enroll in benefits?",
        "What are the core values?",
        "How do I report an issue?",
        "What is the dress code?"
    ]
    
    total_time = 0
    for i, question in enumerate(questions, 1):
        start = datetime.now()
        response = qa_system.ask(question)
        query_time = (datetime.now() - start).total_seconds()
        total_time += query_time
        
        print(f"Query {i}: {query_time:.2f}s - {'✅' if not 'error' in response else '❌'}")
    
    avg_time = total_time / len(questions)
    print(f"\n📊 Performance Summary:")
    print(f"Total queries: {len(questions)}")
    print(f"Total time: {total_time:.2f}s")
    print(f"Average time per query: {avg_time:.2f}s")
    
    qa_system.cleanup()

def main():
    """Run all examples"""
    print("🚀 HR Q&A Assistant - Example Usage Scripts")
    print("=" * 60)
    print()
    
    examples = [
        ("1", "Basic Usage", basic_usage_example),
        ("2", "Advanced Usage", advanced_usage_example),
        ("3", "Document Management", document_management_example),
        ("4", "Error Handling", error_handling_example),
        ("5", "Performance Test", performance_test)
    ]
    
    print("Available examples:")
    for num, name, _ in examples:
        print(f"  {num}. {name}")
    
    print("\nSelect an example to run (1-5), or 'all' to run all examples:")
    
    try:
        choice = input("Enter your choice: ").strip().lower()
        
        if choice == 'all':
            for _, name, func in examples:
                print(f"\n{'='*20} {name} {'='*20}")
                func()
                print("\n" + "="*60)
        elif choice in ['1', '2', '3', '4', '5']:
            idx = int(choice) - 1
            _, name, func = examples[idx]
            print(f"\n{'='*20} {name} {'='*20}")
            func()
        else:
            print("Invalid choice. Running basic usage example...")
            basic_usage_example()
            
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("Running basic usage example as fallback...")
        basic_usage_example()

if __name__ == "__main__":
    main()
