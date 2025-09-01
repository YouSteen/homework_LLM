#!/usr/bin/env python3
"""
Test script for Smart Librarian chatbot system.
This script tests the core functionality without requiring user interaction.
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_imports():
    """Test that all modules can be imported."""
    print("🔍 Testing imports...")
    
    try:
        from config import OPENAI_API_KEY, OPENAI_MODEL, EMBEDDING_MODEL
        print("✅ Config module imported successfully")
    except ImportError as e:
        print(f"❌ Error importing config: {e}")
        return False
    
    try:
        from book_summaries_dict import book_summaries_dict, get_summary_by_title
        print("✅ Book summaries module imported successfully")
    except ImportError as e:
        print(f"❌ Error importing book summaries: {e}")
        return False
    
    try:
        from vector_store import vector_store
        print("✅ Vector store module imported successfully")
    except ImportError as e:
        print(f"❌ Error importing vector store: {e}")
        return False
    
    try:
        from chatbot import chatbot
        print("✅ Chatbot module imported successfully")
    except ImportError as e:
        print(f"❌ Error importing chatbot: {e}")
        return False
    
    return True

def test_environment():
    """Test environment configuration."""
    print("\n🔍 Testing environment...")
    
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("❌ OPENAI_API_KEY not found in environment variables")
        print("   Please create a .env file with your OpenAI API key")
        return False
    else:
        print("✅ OpenAI API key found")
        return True

def test_book_summaries():
    """Test book summaries functionality."""
    print("\n🔍 Testing book summaries...")
    
    try:
        from book_summaries_dict import book_summaries_dict, get_summary_by_title
        
        # Test dictionary
        if len(book_summaries_dict) >= 10:
            print(f"✅ Book summaries dictionary contains {len(book_summaries_dict)} books")
        else:
            print(f"❌ Expected at least 10 books, found {len(book_summaries_dict)}")
            return False
        
        # Test get_summary_by_title function
        test_title = "1984"
        summary = get_summary_by_title(test_title)
        if summary and "dystopian" in summary.lower():
            print(f"✅ get_summary_by_title function works for '{test_title}'")
        else:
            print(f"❌ get_summary_by_title function failed for '{test_title}'")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing book summaries: {e}")
        return False

def test_vector_store():
    """Test vector store functionality."""
    print("\n🔍 Testing vector store...")
    
    try:
        from vector_store import vector_store
        
        # Test initialization
        vector_store.initialize_vector_store()
        print("✅ Vector store initialized successfully")
        
        # Test collection info
        info = vector_store.get_collection_info()
        print(f"✅ {info}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing vector store: {e}")
        return False

def test_chatbot():
    """Test chatbot functionality."""
    print("\n🔍 Testing chatbot...")
    
    try:
        from chatbot import chatbot
        
        # Test available books
        books = chatbot.get_available_books()
        if books and len(books) >= 10:
            print(f"✅ Chatbot found {len(books)} available books")
        else:
            print(f"❌ Expected at least 10 books, found {len(books) if books else 0}")
            return False
        
        # Test conversation reset
        reset_response = chatbot.reset_conversation()
        if "reset" in reset_response.lower():
            print("✅ Chatbot reset functionality works")
        else:
            print("❌ Chatbot reset functionality failed")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing chatbot: {e}")
        return False

def run_all_tests():
    """Run all tests and provide summary."""
    print("🚀 Starting Smart Librarian System Tests")
    print("=" * 50)
    
    tests = [
        ("Imports", test_imports),
        ("Environment", test_environment),
        ("Book Summaries", test_book_summaries),
        ("Vector Store", test_vector_store),
        ("Chatbot", test_chatbot)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
            else:
                print(f"❌ {test_name} test failed")
        except Exception as e:
            print(f"❌ {test_name} test failed with exception: {e}")
    
    print("\n" + "=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The system is ready to use.")
        print("\n📝 Next steps:")
        print("1. Run 'python cli_interface.py' for command-line interface")
        print("2. Run 'streamlit run streamlit_app.py' for web interface")
        return True
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        return False

if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
