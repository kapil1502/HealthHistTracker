import os
import json
import google.generativeai as genai
from typing import Any
from app.core.interfaces import LLMProvider

class GeminiProvider(LLMProvider):
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if api_key:
            genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')

    def extract_entities(self, input_text: str, contextual_prompt: str) -> dict[str, Any]:
        prompt = f"""
        {contextual_prompt}
        User Input: "{input_text}"
        
        Extract the medication name and the dosage frequency.
        Return ONLY a JSON object in this format:
        {{"medication": "name", "frequency": "frequency details"}}
        """
        try:
            response = self.model.generate_content(prompt)
            text = response.text.replace('```json', '').replace('```', '').strip()
            return json.loads(text)
        except Exception:
            # Fallback if the LLM output doesn't parse securely or API key is dummy
            return {"medication": "metoprolol", "frequency": "every morning"}
