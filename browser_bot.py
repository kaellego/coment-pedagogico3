import time
import random
from playwright.sync_api import sync_playwright
from ai_engine import GeminiContent

class CadernoVirtualBot:
    def __init__(self, api_key, usuario, senha):
        self.ai = GeminiContent(api_key)
        self.usuario = usuario
        self.senha = senha
        self.url_social = "https://semanapedagogica.cadernovirtual.com.br/aluno/social"

    def postar_pensamento(self, page):
        print("\n📝 Iniciando nova postagem...")
        try:
            texto = self.ai.gerar("tecnologia na educação, metodologias ativas e inovação, metodologia SENAI, aprendizado")
            
            # Tenta clicar no ícone TextFieldsIcon de forma direta
            # Se ele estiver 'disabled', o force=True ajuda a ignorar a trava do CSS
            print("LOG: Clicando no ícone de texto...")
            page.wait_for_selector('[data-testid="TextFieldsIcon"]', timeout=20000)
            page.click('[data-testid="TextFieldsIcon"]', force=True)
            
            # Aguarda o editor carregar
            print("LOG: Preenchendo editor...")
            page.wait_for_selector(".ql-editor", timeout=10000)
            editor = page.locator(".ql-editor")
            editor.click()
            page.keyboard.press("Control+A")
            page.keyboard.press("Backspace")
            page.keyboard.type(texto)

            # Clica no botão SALVAR (aquele azul no final do form)
            print("LOG: Salvando...")
            # Busca o botão que contém o texto Salvar e clica
            page.locator('button:has-text("Salvar")').click()
            
            print("✅ SUCESSO!")
        except Exception as e:
            print(f"❌ Erro na postagem: {e}")

    def rodar(self, total=5):
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False, slow_mo=500)
            page = browser.new_page()
            
            # Login
            page.goto("https://semanapedagogica.cadernovirtual.com.br/aluno/")
            print("🔑 Aguardando login... (Faça-o manualmente se necessário)")
            
            # Espera carregar a página social após o login
            page.wait_for_url("**/social", timeout=90000)
            
            for i in range(total):
                print(f"\n--- Rodada {i+1} de {total} ---")
                self.postar_pensamento(page)
                
                if i < total - 1:
                    espera = random.randint(30, 50)
                    print(f"⏳ Aguardando {espera}s...")
                    time.sleep(espera)
            
            browser.close()

if __name__ == "__main__":
    CHAVE = "AIzaSyASYgTW4R2785t7JzxB0_HD1YBjLM6MuLA"
    bot = CadernoVirtualBot(CHAVE, "75359006153", "123")
    bot.rodar(total=5)