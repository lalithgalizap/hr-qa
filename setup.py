"""
Setup script for HR Q&A Assistant
"""
import os
import subprocess
import sys

def install_requirements():
    """Install required packages"""
    print("📦 Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Requirements installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing requirements: {e}")
        return False

def create_directories():
    """Create necessary directories"""
    print("📁 Creating directories...")
    directories = [
        "data/policies",
        "data/handbooks", 
        "data/faqs",
        "vector_store"
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"  ✓ Created {directory}")
    
    print("✅ Directories created successfully!")

def setup_environment():
    """Setup environment file"""
    print("⚙️ Setting up environment...")
    
    if not os.path.exists(".env"):
        # Copy example env file
        if os.path.exists(".env.example"):
            import shutil
            shutil.copy(".env.example", ".env")
            print("✅ Environment file created from template")
            print("📝 Please edit .env file with your configurations")
        else:
            print("⚠️ .env.example not found, skipping environment setup")
    else:
        print("✅ Environment file already exists")

def test_installation():
    """Test the installation"""
    print("🧪 Testing installation...")
    
    try:
        # Add src to path
        sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))
        
        from src.config import Config
        from src.document_loader import HRDocumentLoader
        
        config = Config()
        loader = HRDocumentLoader(config)
        
        print("✅ Core modules imported successfully!")
        
        # Test document loading
        documents = loader.load_all_hr_documents()
        print(f"✅ Found {len(documents)} sample documents")
        
        return True
        
    except Exception as e:
        print(f"❌ Installation test failed: {e}")
        return False

def main():
    """Main setup function"""
    print("🚀 HR Q&A Assistant Setup")
    print("=" * 40)
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        return False
    
    print(f"✅ Python version: {sys.version}")
    
    # Setup steps
    steps = [
        ("Installing requirements", install_requirements),
        ("Creating directories", create_directories),
        ("Setting up environment", setup_environment),
        ("Testing installation", test_installation)
    ]
    
    for step_name, step_func in steps:
        print(f"\n{step_name}...")
        if not step_func():
            print(f"❌ Setup failed at: {step_name}")
            return False
    
    print("\n" + "=" * 40)
    print("🎉 Setup completed successfully!")
    print("\nNext steps:")
    print("1. Edit .env file with your configurations (optional)")
    print("2. Add your HR documents to the data/ folders")
    print("3. Run the web interface: streamlit run app.py")
    print("4. Or try the examples: python example_usage.py")
    print("\nFor help, see README.md")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
