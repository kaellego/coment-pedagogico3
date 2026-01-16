import requests
import json
import time

class GeminiContent:
    def __init__(self, api_key):
        self.api_key = api_key
        # Endpoint v1beta é o que suporta o modelo 2.0-flash atual
        self.url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={self.api_key}"
        self.historico = []

    def gerar_comentario_unico(self, transcricao):
        prompt = (
            f"Aja como um professor entusiasta assistindo a esta palestra: '{transcricao}'. "
            f"Crie um comentário curto (10 palavras) para rede social sobre um ponto aleatório. "
            f"Varie muito das postagens anteriores: {self.historico[-5:]}. Use emojis."
        )
        
        payload = {"contents": [{"parts": [{"text": prompt}]}]}

        for tentativa in range(3): # Tenta até 3 vezes se der erro de cota
            try:
                response = requests.post(self.url, json=payload, timeout=15)
                data = response.json()

                if response.status_code == 200:
                    texto = data['candidates'][0]['content']['parts'][0]['text'].strip()
                    self.historico.append(texto)
                    return texto
                
                if response.status_code == 429: # Erro de Cota/Limite
                    print(f"⏳ Limite atingido. Aguardando 30s para tentar novamente...")
                    time.sleep(30)
                    continue
                
                print(f"❌ ERRO API ({response.status_code}): {data.get('error', {}).get('message')}")
                return None
            except Exception as e:
                print(f"❌ Erro de conexão: {e}")
                return None
        return None