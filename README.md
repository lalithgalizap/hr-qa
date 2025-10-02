# HR Q&A Assistant

An intelligent HR Q&A assistant application that helps employees get answers to HR-related questions based on organizational policies and documents.

## Features

- **LangChain-powered workflow** for robust question-answering
- **Hugging Face LLM integration** for natural language processing
- **Document retrieval system** using vector embeddings
- **Policy-grounded responses** - answers only based on HR documents
- **Modular design** for easy addition of new policies
- **Web interface** using Streamlit
- **Professional response handling** with polite fallbacks

## Tech Stack

- Python 3.8+
- LangChain
- Hugging Face Transformers
- FAISS for vector storage
- Sentence Transformers for embeddings
- Streamlit for web UI

## Installation

1. Clone or download this project
2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up your environment variables (optional):
```bash
cp .env.example .env
# Edit .env with your configurations
```

## Project Structure

```
hr-qa-assistant/
├── src/
│   ├── __init__.py
│   ├── document_loader.py      # Load and process HR documents
│   ├── embeddings.py           # Create and manage embeddings
│   ├── llm_setup.py           # Hugging Face LLM configuration
│   ├── prompt_templates.py     # HR-specific prompt templates
│   ├── qa_chain.py            # Main Q&A chain logic
│   └── config.py              # Configuration management
├── data/
│   ├── policies/              # HR policy documents
│   ├── handbooks/             # Employee handbooks
│   └── faqs/                  # Frequently asked questions
├── app.py                     # Streamlit web interface
├── example_usage.py           # Example usage scripts
├── requirements.txt
└── README.md
```

## Usage

### Command Line
```python
from src.qa_chain import HRQAChain

# Initialize the Q&A system
qa_system = HRQAChain()
qa_system.setup()

# Ask a question
response = qa_system.ask("What is the vacation policy?")
print(response)
```

### Web Interface
```bash
streamlit run app.py
```

## Adding New Documents

1. Place new HR documents in the appropriate folder under `data/`
2. Run the document indexing:
```python
from src.qa_chain import HRQAChain
qa_system = HRQAChain()
qa_system.rebuild_index()
```

## Configuration

Edit `src/config.py` to customize:
- Model selection
- Embedding parameters
- Response templates
- Document processing settings
