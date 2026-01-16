import requests
import json

class GeminiContent:
    def __init__(self, api_key):
        self.api_key = api_key
        # Alterado para gemini-2.0-flash que você usou no início e v1beta
        self.url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={self.api_key}"

    def gerar(self, contexto):
        payload = {
            "contents": [{"parts": [{"text": f"Gere uma frase curta (10 palavras) para professores sobre {contexto}."}]}]
        }
        try:
            print(f"DEBUG: Enviando prompt para Gemini 2.0...")
            response = requests.post(self.url, json=payload, timeout=10)
            print(f"DEBUG: Status Code API: {response.status_code}")
            
            data = response.json()
            if response.status_code != 200:
                print(f"❌ ERRO API: {data.get('error', {}).get('message', 'Erro desconhecido')}")
                return "Inovação é o futuro da educação!"

            return data['candidates'][0]['content']['parts'][0]['text'].strip()
        except Exception as e:
            print(f"❌ Erro na geração: {e}")
            return "Educação em foco!"