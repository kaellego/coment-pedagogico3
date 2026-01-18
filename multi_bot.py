import time
import random
import os
import threading
from playwright.sync_api import sync_playwright
from ai_engine import GeradorManual

class CadernoVirtualBot:
    def __init__(self, usuario, senha, browser_type, canal=None):
        self.gerador = GeradorManual()
        self.usuario = usuario
        self.senha = senha
        self.browser_type = browser_type  # 'chromium', 'firefox' ou 'msedge'
        self.canal = canal                # Canal específico para o Edge
        self.session_file = f"sessao_{browser_type}.json"
        self.url_social = "https://semanapedagogica.cadernovirtual.com.br/aluno/social"

    def apagar_ultima_postagem(self, page):
        try:
            # Localiza o botão de opções da postagem no topo
            btn_opcoes = page.locator('button:has([data-testid="MoreVertIcon"]), button[aria-label*="settings"]').first
            btn_opcoes.wait_for(state="visible", timeout=2000)
            btn_opcoes.click()

            # Seleciona excluir
            page.wait_for_selector('text="Excluir", text="Apagar"', timeout=3000)
            page.locator('text="Excluir", text="Apagar"').first.click()

            # Confirma no modal
            btn_confirmar = page.locator('button:has-text("Apagar"), button:has-text("Sim"), button:has-text("Confirmar")').last
            if btn_confirmar.is_visible(timeout=2000):
                btn_confirmar.click()
            
            print(f"✅ [{self.browser_type.upper()}] Postagem apagada.")
            time.sleep(1)
        except:
            pass

    def postar_comentario(self, page, tema):
        editor_selector = ".ql-editor"
        page.wait_for_selector('[data-testid="TextFieldsIcon"]', timeout=10000)
        page.click('[data-testid="TextFieldsIcon"]', force=True)
        
        page.wait_for_selector(editor_selector, state="visible")
        msg = self.gerador.obter_comentario(tema)
        
        # Injeção rápida
        page.click(editor_selector)
        page.keyboard.press("Control+A")
        page.keyboard.press("Backspace")
        page.keyboard.type(msg, delay=20)
        
        # Fundo aleatório
        page.locator('id=gallery_miniature_image').nth(random.randint(0, 5)).click()

        page.click('button:has-text("Salvar")')
        page.wait_for_selector(editor_selector, state="hidden", timeout=10000)
        
        print(f"💰 [{self.browser_type.upper()}] Moeda ganha!")
        time.sleep(2) # Espera para garantir a contabilidade
        self.apagar_ultima_postagem(page)

    def rodar(self, tema, total):
        # Escalonar o início para não sobrecarregar o login simultâneo
        if self.browser_type == "firefox": time.sleep(10)
        if self.browser_type == "msedge": time.sleep(20)

        with sync_playwright() as p:
            # Define qual motor usar
            engine = p.firefox if self.browser_type == "firefox" else p.chromium
            
            # Lança o navegador (Edge usa motor chromium mas canal msedge)
            if self.browser_type == "msedge":
                browser = engine.launch(headless=False, channel="msedge")
            else:
                browser = engine.launch(headless=False)

            if os.path.exists(self.session_file):
                context = browser.new_context(storage_state=self.session_file)
            else:
                context = browser.new_context()

            page = context.new_page()
            context.set_default_timeout(60000)
            
            try:
                page.goto(self.url_social, wait_until="domcontentloaded")
                
                if "social" not in page.url:
                    print(f"🔑 [{self.browser_type.upper()}] Fazendo login...")
                    page.goto("https://semanapedagogica.cadernovirtual.com.br/aluno/")
                    page.locator('input').first.fill(self.usuario)
                    page.locator('input[type="password"]').fill(self.senha)
                    page.click('button:has-text("Entrar")')
                    page.wait_for_url("**/social", timeout=60000)
                    context.storage_state(path=self.session_file)

                for i in range(total):
                    print(f"🚀 [{self.browser_type.upper()}] Rodada {i+1}/{total}")
                    try:
                        self.postar_comentario(page, tema)
                    except Exception as e:
                        print(f"⚠️ [{self.browser_type.upper()}] Erro: {e}")
                        page.goto(self.url_social)
                    
                    time.sleep(random.randint(2, 5))
            finally:
                browser.close()

# Função auxiliar para as Threads
def iniciar_bot(user, password, b_type):
    bot = CadernoVirtualBot(user, password, b_type)
    bot.rodar("GERAL", total=100)

if __name__ == "__main__":
    USER_INFO = ("75359006153", "123")
    
    # Criando as 3 instâncias paralelas
    threads = [
        threading.Thread(target=iniciar_bot, args=(*USER_INFO, "chromium")), # Chrome
        threading.Thread(target=iniciar_bot, args=(*USER_INFO, "firefox")),  # Firefox
        threading.Thread(target=iniciar_bot, args=(*USER_INFO, "msedge"))    # Edge
    ]

    print("🔥 Iniciando Maratona Tripla de Moedas...")
    for t in threads:
        t.start()
    
    for t in threads:
        t.join()