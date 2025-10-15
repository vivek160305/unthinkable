import google.generativeai as genai
import os
import json
from typing import Dict, List, Any
from dotenv import load_dotenv

load_dotenv()

class LLMService:
    """Service for LLM-powered code analysis using Google Gemini"""
    
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY environment variable is required")
        
        genai.configure(api_key=api_key)
        self.model_name = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")
        self.model = genai.GenerativeModel(self.model_name)
    
    def analyze_code(self, code_content: str, filename: str, language: str = None) -> Dict[str, Any]:
        """
        Analyze code using Google Gemini and return structured review
        """
        try:
            prompt = self._build_analysis_prompt(code_content, filename, language)
            
            # Configure generation parameters
            generation_config = {
                "temperature": 0.3,
                "max_output_tokens": 2000,
            }
            
            response = self.model.generate_content(
                prompt,
                generation_config=generation_config
            )
            
            analysis_text = response.text
            
            # Try to parse as JSON, fallback to text parsing
            try:
                analysis = json.loads(analysis_text)
            except json.JSONDecodeError:
                analysis = self._parse_text_response(analysis_text)
            
            return analysis
            
        except Exception as e:
            return {
                "error": f"Gemini analysis failed: {str(e)}",
                "overall_score": 0.0,
                "readability_score": 0.0,
                "modularity_score": 0.0,
                "bug_analysis_score": 0.0,
                "suggestions": ["Analysis failed due to technical error"],
                "detailed_analysis": f"Error occurred during analysis: {str(e)}"
            }
    
    def _build_analysis_prompt(self, code_content: str, filename: str, language: str = None) -> str:
        """Build the analysis prompt for Google Gemini"""
        
        lang_hint = f" (Language: {language})" if language else ""
        
        prompt = f"""
        Please review this code for readability, modularity, and potential bugs, then provide improvement suggestions.
        
        File: {filename}{lang_hint}
        
        Code:
        ```
        {code_content}
        ```
        
        Please provide your analysis in the following JSON format:
        {{
            "overall_score": <float between 0-10>,
            "readability_score": <float between 0-10>,
            "modularity_score": <float between 0-10>,
            "bug_analysis_score": <float between 0-10>,
            "suggestions": [
                "Specific improvement suggestion 1",
                "Specific improvement suggestion 2",
                "..."
            ],
            "detailed_analysis": "Comprehensive analysis of the code covering structure, patterns, potential issues, and recommendations"
        }}
        
        Focus on:
        1. Code readability (naming conventions, comments, structure)
        2. Modularity (function/class design, separation of concerns)
        3. Potential bugs (logic errors, edge cases, error handling)
        4. Best practices (performance, security, maintainability)
        
        Provide specific, actionable suggestions for improvement.
        """
        
        return prompt
    
    def _parse_text_response(self, text: str) -> Dict[str, Any]:
        """Parse text response when JSON parsing fails"""
        return {
            "overall_score": 5.0,
            "readability_score": 5.0,
            "modularity_score": 5.0,
            "bug_analysis_score": 5.0,
            "suggestions": ["Gemini response could not be parsed. Please check the analysis manually."],
            "detailed_analysis": text
        }
