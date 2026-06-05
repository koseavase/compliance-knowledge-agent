"""Gemini LLM client."""
import logging
import re
from typing import Dict, List

logger = logging.getLogger(__name__)

class GeminiClient:
    """Client for Gemini API integration."""
    
    def __init__(self, api_key: str, model: str = "gemini-pro"):
        """Initialize Gemini client."""
        self.api_key = api_key
        self.model = model
        logger.info(f"Initialized Gemini client with model: {model}")
        # In production, initialize: import google.generativeai as genai
        # genai.configure(api_key=api_key)
    
    def generate(self, prompt: str, temperature: float = 0.7, max_tokens: int = 1024) -> str:
        """Generate response from Gemini."""
        logger.info(f"Generating with model: {self.model}")
        
        # Simulated response (in production, call actual Gemini API)
        # response = genai.GenerativeModel(self.model).generate_content(prompt)
        # return response.text
        
        # For demo: return a relevant response based on prompt keywords
        if "wire transfer" in prompt.lower():
            return "Wire transfers under $50,000 can be processed with standard approval from an authorized officer. Transfers of $50,000 or more require executive review and approval from the VP of Operations."
        elif "retention" in prompt.lower() or "retain" in prompt.lower():
            return "Customer financial records must be retained for 7 years after account closure per regulatory requirements. This includes account statements, transaction records, loan documents, and deposit records."
        elif "suspicious activity" in prompt.lower():
            return "Suspicious activity must be reported to the Compliance Department within 24 hours via the internal alert system (SecureAlert platform). This includes unusual transaction patterns, structuring, and potential sanctions violations."
        else:
            return "Based on the policy context provided, the requested information is available in the compliance documentation."
    
    def generate_with_citations(self, context: str, question: str) -> Dict[str, any]:
        """Generate answer with citation metadata."""
        logger.info(f"Generating answer with citations for: {question}")
        
        # Generate answer
        answer = self.generate(context + "\n\nQuestion: " + question)
        
        # Extract citations from context (simulate citation extraction)
        citations = self._extract_citations(context, answer)
        
        return {
            "answer": answer,
            "citations": citations
        }
    
    def _extract_citations(self, context: str, answer: str) -> List[Dict]:
        """Extract citations from context based on answer overlap."""
        citations = []
        
        # Find sentences from context that match answer segments
        context_sentences = [s.strip() for s in context.split('.') if s.strip()]
        answer_phrases = [phrase.strip() for phrase in answer.split('.')[:2]]  # First 2 sentences
        
        for phrase in answer_phrases:
            for sentence in context_sentences:
                if any(word in sentence.lower() for word in phrase.lower().split()[:3]):
                    citations.append({
                        "text": sentence,
                        "section": "Policy Document",
                        "confidence": 0.85
                    })
                    break
        
        return citations if citations else [{"text": "See policy documentation", "section": "Reference", "confidence": 0.75}]
