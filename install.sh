#!/bin/bash

echo "🚀 HR Q&A Assistant Installation Script"
echo "======================================="

# Check Python version
python3 --version
if [ $? -ne 0 ]; then
    echo "❌ Python 3 is required but not found"
    exit 1
fi

echo "📦 Installing PyTorch (CPU version)..."
pip3 install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

echo "📦 Installing other requirements..."
pip3 install -r requirements.txt

echo "📁 Creating directories..."
mkdir -p data/policies data/handbooks data/faqs vector_store

echo "⚙️ Setting up environment..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo "✅ Environment file created from template"
else
    echo "✅ Environment file already exists"
fi

echo "🧪 Testing installation..."
python3 -c "
import sys
sys.path.append('src')
try:
    from src.config import Config
    from src.document_loader import HRDocumentLoader
    print('✅ Core modules imported successfully!')
    
    config = Config()
    loader = HRDocumentLoader(config)
    documents = loader.load_all_hr_documents()
    print(f'✅ Found {len(documents)} sample documents')
    print('🎉 Installation completed successfully!')
except Exception as e:
    print(f'❌ Installation test failed: {e}')
    exit(1)
"

echo ""
echo "🎉 Setup completed successfully!"
echo ""
echo "Next steps:"
echo "1. Edit .env file with your configurations (optional)"
echo "2. Add your HR documents to the data/ folders"
echo "3. Run the web interface: streamlit run app.py"
echo "4. Or try the examples: python3 example_usage.py"
echo ""
echo "For help, see README.md"
