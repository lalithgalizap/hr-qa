"""
Quick demo of HR Q&A Assistant without heavy dependencies
This version uses a simplified approach for demonstration
"""
import os
import sys
import json
from datetime import datetime

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

class SimplifiedHRDemo:
    """Simplified HR Q&A demo using basic text matching"""
    
    def __init__(self):
        self.documents = {}
        self.load_sample_documents()
    
    def load_sample_documents(self):
        """Load sample documents from data directory"""
        data_dir = "data"
        
        # Define document paths
        doc_files = [
            ("policies/vacation_policy.txt", "policy"),
            ("policies/benefits_policy.txt", "policy"),
            ("handbooks/employee_handbook.txt", "handbook"),
            ("faqs/common_questions.txt", "faq")
        ]
        
        for file_path, doc_type in doc_files:
            full_path = os.path.join(data_dir, file_path)
            if os.path.exists(full_path):
                try:
                    with open(full_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                        self.documents[file_path] = {
                            'content': content,
                            'type': doc_type,
                            'source': file_path
                        }
                except Exception as e:
                    print(f"Error loading {file_path}: {e}")
    
    def simple_search(self, query):
        """Simple keyword-based search through documents"""
        query_lower = query.lower()
        results = []
        
        # Keywords for different topics
        keywords = {
            'vacation': ['vacation', 'time off', 'pto', 'leave', 'holiday'],
            'benefits': ['benefit', 'insurance', 'health', 'dental', '401k', 'retirement'],
            'sick': ['sick', 'illness', 'medical'],
            'dress': ['dress', 'attire', 'clothing'],
            'harassment': ['harassment', 'report', 'complaint'],
            'remote': ['remote', 'work from home', 'telecommute'],
            'values': ['values', 'mission', 'culture']
        }
        
        # Find relevant documents
        for doc_path, doc_data in self.documents.items():
            content_lower = doc_data['content'].lower()
            
            # Check for direct keyword matches
            for topic, topic_keywords in keywords.items():
                if any(keyword in query_lower for keyword in topic_keywords):
                    if any(keyword in content_lower for keyword in topic_keywords):
                        results.append((doc_data, topic))
                        break
            
            # Also check for direct text matches
            if any(word in content_lower for word in query_lower.split() if len(word) > 3):
                results.append((doc_data, 'general'))
        
        return results[:3]  # Return top 3 results
    
    def generate_answer(self, query, search_results):
        """Generate answer based on search results"""
        if not search_results:
            return {
                'answer': ("I'm sorry, but I couldn't find information about your question in our HR policy documents. "
                          "Please contact HR directly at hr@company.com or call (555) 123-4567 for assistance."),
                'confidence': 'low',
                'sources': []
            }
        
        # Extract relevant content
        relevant_content = []
        sources = []
        
        for doc_data, topic in search_results:
            content = doc_data['content']
            source = doc_data['source']
            
            # Extract relevant sections (simplified)
            lines = content.split('\n')
            relevant_lines = []
            
            query_words = query.lower().split()
            for line in lines:
                if any(word in line.lower() for word in query_words if len(word) > 3):
                    # Add context around the matching line
                    line_idx = lines.index(line)
                    start = max(0, line_idx - 2)
                    end = min(len(lines), line_idx + 3)
                    context = '\n'.join(lines[start:end])
                    relevant_lines.append(context)
                    break
            
            if relevant_lines:
                relevant_content.extend(relevant_lines)
                sources.append({
                    'source': source,
                    'type': doc_data['type']
                })
        
        # Generate response based on query type
        if 'vacation' in query.lower() or 'time off' in query.lower():
            answer = self._generate_vacation_answer(relevant_content)
        elif 'benefit' in query.lower() or 'insurance' in query.lower():
            answer = self._generate_benefits_answer(relevant_content)
        elif 'sick' in query.lower():
            answer = self._generate_sick_leave_answer(relevant_content)
        else:
            answer = self._generate_general_answer(query, relevant_content)
        
        return {
            'answer': answer,
            'confidence': 'high' if len(sources) > 0 else 'medium',
            'sources': sources,
            'context_found': len(sources) > 0
        }
    
    def _generate_vacation_answer(self, content):
        """Generate vacation-specific answer"""
        return ("Based on our vacation policy:\n\n"
                "• Full-time employees are eligible after 90 days\n"
                "• Vacation accrual: Years 1-2 (10 days), Years 3-5 (15 days), Years 6+ (20 days)\n"
                "• Submit requests 2 weeks in advance for 3+ days\n"
                "• Maximum 5 days can be carried over to next year\n"
                "• Use HR portal or email hr@company.com to request\n\n"
                "For specific questions about your vacation balance, please contact HR directly.")
    
    def _generate_benefits_answer(self, content):
        """Generate benefits-specific answer"""
        return ("Our employee benefits include:\n\n"
                "• Health Insurance: Company pays 80% employee, 60% family coverage\n"
                "• Dental: 100% employee, 75% family coverage\n"
                "• 401(k): 50% match up to 6% of salary (eligible after 6 months)\n"
                "• Life Insurance: 1x annual salary (company paid)\n"
                "• Enrollment: 30 days from start date or during open enrollment (Nov 1-30)\n\n"
                "Contact benefits@company.com for enrollment assistance.")
    
    def _generate_sick_leave_answer(self, content):
        """Generate sick leave answer"""
        return ("Sick leave policy:\n\n"
                "• Accrue 1 sick day per month (up to 12 days per year)\n"
                "• Use for personal illness, medical appointments, or family care\n"
                "• No advance notice required for illness\n"
                "• Contact your supervisor as soon as possible\n\n"
                "For extended illness, contact HR about FMLA options.")
    
    def _generate_general_answer(self, query, content):
        """Generate general answer"""
        if content:
            return ("Based on our HR policies:\n\n" + 
                   content[0][:300] + "...\n\n" +
                   "For more detailed information, please refer to the employee handbook or contact HR at hr@company.com.")
        else:
            return ("I found some information related to your question in our policies. "
                   "For specific details, please contact HR at hr@company.com or (555) 123-4567.")
    
    def ask(self, question):
        """Main method to ask a question"""
        print(f"\n❓ Question: {question}")
        print("-" * 50)
        
        # Search for relevant documents
        results = self.simple_search(question)
        
        # Generate answer
        response = self.generate_answer(question, results)
        
        # Display response
        print(f"🤖 Answer: {response['answer']}")
        print(f"📊 Confidence: {response['confidence']}")
        print(f"📚 Sources: {len(response['sources'])}")
        
        if response['sources']:
            print("📖 Source documents:")
            for i, source in enumerate(response['sources'], 1):
                print(f"   {i}. {source['type'].title()}: {source['source']}")
        
        print()
        return response

def main():
    """Run the simplified demo"""
    print("🏢 HR Q&A Assistant - Simplified Demo")
    print("=" * 50)
    print("This is a simplified version that works without heavy ML dependencies.")
    print("It uses basic text matching to demonstrate the concept.\n")
    
    # Initialize demo
    demo = SimplifiedHRDemo()
    
    print(f"📚 Loaded {len(demo.documents)} sample documents")
    
    # Sample questions
    questions = [
        "What is the vacation policy?",
        "How do I enroll in health insurance?", 
        "How much sick leave do I get?",
        "What are the company's core values?",
        "What is the dress code?",
        "How do I report harassment?"
    ]
    
    print("\n🧪 Testing with sample questions:")
    print("=" * 40)
    
    for question in questions:
        demo.ask(question)
    
    print("🎯 Interactive Mode:")
    print("Type your questions (or 'quit' to exit):")
    
    while True:
        try:
            user_question = input("\n❓ Your question: ").strip()
            if user_question.lower() in ['quit', 'exit', 'q']:
                break
            if user_question:
                demo.ask(user_question)
        except KeyboardInterrupt:
            break
    
    print("\n👋 Thank you for trying the HR Q&A Assistant demo!")
    print("For the full version with ML capabilities, install the requirements and run app.py")

if __name__ == "__main__":
    main()
