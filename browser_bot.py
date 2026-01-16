import time
import random
import os
from playwright.sync_api import sync_playwright
from ai_engine import GeradorManual

class CadernoVirtualBot:
    def __init__(self, usuario, senha):
        self.gerador = GeradorManual()
        self.usuario = usuario
        self.senha = senha
        self.session_file = "sessao.json"
        self.url_social = "https://semanapedagogica.cadernovirtual.com.br/aluno/social"

    def rodar(self, tema_da_palestra, total=10):
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            
            # Carrega sessão (cookies) para não logar toda hora
            if os.path.exists(self.session_file):
                context = browser.new_context(storage_state=self.session_file)
            else:
                context = browser.new_context()

            page = context.new_page()
            
            try:
                print("🌐 Acessando plataforma...")
                page.goto(self.url_social)

                # Se pedir login
                if "social" not in page.url:
                    print("🔑 Realizando login inicial...")
                    page.goto("https://semanapedagogica.cadernovirtual.com.br/aluno/")
                    page.locator('input').first.fill(self.usuario)
                    page.locator('input[type="password"]').fill(self.senha)
                    page.click('button:has-text("Entrar")')
                    page.wait_for_url("**/social", timeout=60000)
                    context.storage_state(path=self.session_file)

                for i in range(total):
                    print(f"\n--- Postagem {i+1}/{total} ---")
                    
                    # Pega um comentário condizente com o tema que você definiu
                    msg = self.gerador.obter_comentario(tema_da_palestra)
                    
                    # Abre formulário
                    page.click('[data-testid="TextFieldsIcon"]', force=True)
                    page.wait_for_selector(".ql-editor", timeout=10000)
                    
                    # Preenche
                    editor = page.locator(".ql-editor")
                    editor.click()
                    page.keyboard.press("Control+A")
                    page.keyboard.press("Backspace")
                    page.keyboard.type(msg)
                    
                    # Seleciona fundo aleatório
                    page.locator('id=gallery_miniature_image').nth(random.randint(0, 15)).click()
                    
                    # Salva
                    page.click('button:has-text("Salvar")')
                    print(f"✅ Postado: {msg}")
                    
                    # Intervalo entre comentários
                    espera = random.randint(30, 60)
                    print(f"⏳ Próximo em {espera}s...")
                    time.sleep(espera)

            except Exception as e:
                print(f"⚠️ Erro: {e}")
            finally:
                browser.close()

if __name__ == "__main__":
    # CONFIGURAÇÕES
    USER = "75359006153"
    PASS = "123"
    
    bot = CadernoVirtualBot(USER, PASS)
    
    # Mude o primeiro parâmetro conforme o que estiver passando na palestra:
    # Opções: "IA", "ETICA", "FUTURO" ou "GERAL"
    bot.rodar("IA", total=10)