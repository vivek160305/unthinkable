#!/usr/bin/env python3
"""
Test script to verify Google Gemini integration is working correctly.
Run this script to test the Gemini API connection before running the main application.
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_gemini_connection():
    """Test the Google Gemini API connection"""
    try:
        import google.generativeai as genai
        
        # Get API key from environment
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            print("❌ Error: GEMINI_API_KEY not found in environment variables")
            print("Please set your Gemini API key in the .env file")
            return False
        
        # Configure Gemini
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-2.0-flash')
        
        # Test with a simple prompt
        test_prompt = """
        Please analyze this simple Python function and provide a JSON response with:
        {
            "overall_score": <float between 0-10>,
            "readability_score": <float between 0-10>,
            "modularity_score": <float between 0-10>,
            "bug_analysis_score": <float between 0-10>,
            "suggestions": ["suggestion1", "suggestion2"],
            "detailed_analysis": "Brief analysis"
        }
        
        Code:
        def add_numbers(a, b):
            return a + b
        """
        
        print("🔄 Testing Google Gemini API connection...")
        
        response = model.generate_content(test_prompt)
        
        if response and response.text:
            print("✅ Google Gemini API connection successful!")
            print(f"📝 Response preview: {response.text[:200]}...")
            return True
        else:
            print("❌ Error: No response from Gemini API")
            return False
            
    except ImportError:
        print("❌ Error: google-generativeai package not installed")
        print("Please run: pip install google-generativeai")
        return False
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

def test_app_imports():
    """Test that the application can import all required modules"""
    try:
        print("🔄 Testing application imports...")
        
        # Test main app import
        from app.main import app
        print("✅ FastAPI app import successful")
        
        # Test LLM service import
        from app.services.llm_service import LLMService
        print("✅ LLM service import successful")
        
        # Test database import
        from app.database import Base, engine
        print("✅ Database import successful")
        
        return True
        
    except Exception as e:
        print(f"❌ Error importing application modules: {str(e)}")
        return False

def main():
    """Main test function"""
    print("🧪 Code Review Assistant - Gemini Integration Test")
    print("=" * 50)
    
    # Test imports first
    if not test_app_imports():
        print("\n❌ Application import test failed. Please check dependencies.")
        sys.exit(1)
    
    # Test Gemini connection
    if not test_gemini_connection():
        print("\n❌ Gemini API test failed. Please check your API key and internet connection.")
        sys.exit(1)
    
    print("\n🎉 All tests passed! The Code Review Assistant is ready to run.")
    print("\nTo start the application, run:")
    print("  python run.py")
    print("\nThen open your browser to: http://localhost:8000")

if __name__ == "__main__":
    main()
