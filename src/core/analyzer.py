import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

class CodeAnalyzer:
    def __init__(self):
        key = os.getenv("OPENAI_API_KEY")
        if not key:
            raise ValueError("OPENAI_API_KEY bulunamadı! .env dosyasını kontrol edin.")
        genai.configure(api_key=key)
        self.model = genai.GenerativeModel('gemini-3-pro')

    def analyze_code(self, code_content: str):
        prompt = f"""
        Sen profesyonel bir Siber Güvenlik uzmanısın. 
        Sana verilen C/C++ kodunu analiz et ve zafiyetleri bul.
        Cevabını SADECE saf JSON formatında ver. Başka hiçbir açıklama ekleme.
        
        JSON Yapısı:
        {{
            "score": 0-100 arası puan,
            "vulnerabilities": [
                {{"type": "Hata", "severity": "High/Medium/Low", "line": 1, "description": "...", "fix": "..."}}
            ],
            "summary": "Özet"
        }}

        Kod:
        {code_content}
        """

        try:
            response = self.model.generate_content(
                prompt,
                generation_config={
                    "response_mime_type": "application/json"
                }
            )
            
            return json.loads(response.text)
            
        except Exception as e:
            return {
                "error": f"AI Hatası: {str(e)}",
                "score": 0,
                "vulnerabilities": [],
                "summary": "Analiz sırasında teknik bir sorun oluştu."
            }