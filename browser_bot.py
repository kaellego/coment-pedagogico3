import time
import random
import os
from playwright.sync_api import sync_playwright
from ai_engine import GeminiContent

class CadernoVirtualBot:
    def __init__(self, api_key, usuario, senha, transcricao):
        self.ai = GeminiContent(api_key)
        self.usuario = usuario
        self.senha = senha
        self.transcricao = transcricao
        self.session_file = "sessao.json"
        self.url_social = "https://semanapedagogica.cadernovirtual.com.br/aluno/social"

    def rodar(self, total=10):
        with sync_playwright() as p:
            # Verifica se já temos uma sessão salva
            launch_args = {"headless": False, "slow_mo": 500}
            browser = p.chromium.launch(**launch_args)
            
            if os.path.exists(self.session_file):
                print("♻️ Carregando sessão anterior (sem login)...")
                context = browser.new_context(storage_state=self.session_file)
            else:
                print("🔑 Sessão não encontrada. Iniciando login inicial...")
                context = browser.new_context()

            page = context.new_page()
            page.goto(self.url_social)

            # Se não cair direto na social, precisa logar
            if "/aluno/social" not in page.url:
                print("🔓 Fazendo login e salvando sessão...")
                page.goto("https://semanapedagogica.cadernovirtual.com.br/aluno/")
                page.wait_for_selector('input')
                page.locator('input').first.fill(self.usuario)
                page.locator('input[type="password"]').fill(self.senha)
                page.click('button:has-text("Entrar")')
                
                # Aguarda o login concluir para salvar os cookies
                page.wait_for_url("**/social", timeout=60000)
                context.storage_state(path=self.session_file)
                print("💾 Sessão salva para os próximos acessos!")

            # Loop de postagens
            for i in range(total):
                try:
                    print(f"\n--- Rodada {i+1}/{total} ---")
                    msg = self.ai.gerar_comentario_unico(self.transcricao)
                    
                    # Abrir Form
                    page.wait_for_selector('[data-testid="TextFieldsIcon"]', timeout=15000)
                    page.click('[data-testid="TextFieldsIcon"]', force=True)
                    
                    # Preencher
                    page.wait_for_selector(".ql-editor")
                    page.locator(".ql-editor").click()
                    page.keyboard.press("Control+A")
                    page.keyboard.press("Backspace")
                    page.keyboard.type(msg)
                    
                    # Variar o fundo (0 a 30 conforme seu HTML anterior)
                    page.locator('id=gallery_miniature_image').nth(random.randint(0, 20)).click()
                    
                    # Salvar
                    page.click('button:has-text("Salvar")')
                    print(f"✅ Enviado: {msg}")
                    
                    # Tempo reduzido entre postagens
                    espera = random.randint(20, 45)
                    print(f"⏳ Próxima em {espera}s...")
                    time.sleep(espera)
                    
                except Exception as e:
                    print(f"⚠️ Falha nesta rodada: {e}")
                    page.reload() # Tenta recarregar a página em caso de erro

            browser.close()

if __name__ == "__main__":
    PALESTRA = "Transcrição da palestra aqui..."
    bot = CadernoVirtualBot("AIzaSyASYgTW4R2785t7JzxB0_HD1YBjLM6MuLA", "75359006153", "123", PALESTRA)
    bot.rodar(total=15)