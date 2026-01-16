import requests

class GeminiContent:
    def __init__(self, api_key):
        self.api_key = api_key
        self.url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={self.api_key}"
        self.historico = []

    def gerar_comentario_palestra(self, transcricao):
        prompt = f"""
        Palestra: "{transcricao}"
        Comentários anteriores: {self.historico}
        
        Tarefa: Escreva um comentário NOVO, curto e empolgado (máx 12 palavras) sobre um ponto específico da palestra acima. 
        Use emojis. Não repita ideias dos comentários anteriores.
        """
        
        payload = {"contents": [{"parts": [{"text": prompt}]}], "generationConfig": {"temperature": 1.0}}
        try:
            response = requests.post(self.url, json=payload, timeout=10)
            if response.status_code == 200:
                texto = response.json()['candidates'][0]['content']['parts'][0]['text'].strip()
                self.historico.append(texto[:15])
                return texto
            return "Muito interessante essa parte da palestra! 🚀"
        except:
            return "Excelente reflexão para nossa prática! 📚"