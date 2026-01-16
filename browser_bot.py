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

    def postar_comentario(self, page, tema_da_palestra):
        form_aberto = False
        for tentativa in range(3):
            try:
                print(f"   Iniciando tentativa {tentativa + 1} de abrir o formulário...")
                page.click('[data-testid="TextFieldsIcon"]', force=True, timeout=5000)
                page.wait_for_selector(".ql-editor", timeout=5000, state="visible")
                form_aberto = True
                break
            except:
                print("   O editor não abriu. Tentando resetar foco...")
                page.mouse.click(0, 0)
                time.sleep(1)

        if not form_aberto:
            raise Exception("Não foi possível abrir o editor.")

        msg = self.gerador.obter_comentario(tema_da_palestra)
        editor = page.locator(".ql-editor")
        editor.click()
        page.keyboard.press("Control+A")
        page.keyboard.press("Backspace")
        time.sleep(0.5)
        page.keyboard.type(msg)
        
        page.wait_for_selector('id=gallery_miniature_image', timeout=5000)
        fundos = page.locator('id=gallery_miniature_image')
        if fundos.count() > 0:
            fundos.nth(random.randint(0, min(10, fundos.count()-1))).click()

        print("   Enviando postagem...")
        page.click('button:has-text("Salvar")')
        page.wait_for_selector(".ql-editor", state="hidden", timeout=10000)
        print(f"✅ Postado com sucesso: {msg}")

    def rodar(self, tema_da_palestra, total=10):
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False, slow_mo=300)
            
            if os.path.exists(self.session_file):
                print("♻️ Carregando sessão anterior...")
                context = browser.new_context(storage_state=self.session_file)
            else:
                context = browser.new_context()
            
            context.set_default_timeout(60000) 
            page = context.new_page()
            
            try:
                print("🌐 Acessando plataforma...")
                try:
                    page.goto(self.url_social, wait_until="domcontentloaded", timeout=45000)
                except:
                    print("⚠️ Aviso: Tempo de carregamento excedido, prosseguindo...")

                time.sleep(5)
                if "social" not in page.url:
                    print("🔑 Login necessário...")
                    page.goto("https://semanapedagogica.cadernovirtual.com.br/aluno/", wait_until="domcontentloaded")
                    page.wait_for_selector('input', timeout=20000)
                    page.locator('input').first.fill(self.usuario)
                    page.locator('input[type="password"]').fill(self.senha)
                    page.click('button:has-text("Entrar")')
                    page.wait_for_url("**/social", timeout=60000)
                    context.storage_state(path=self.session_file)
                    print("💾 Sessão salva!")

                for i in range(total):
                    print(f"\n--- Postagem {i+1}/{total} ---")
                    try:
                        if "social" not in page.url:
                            page.goto(self.url_social, wait_until="domcontentloaded")
                        self.postar_comentario(page, tema_da_palestra)
                    except Exception as e:
                        print(f"⚠️ Erro na rodada {i+1}: {e}")
                        time.sleep(5)
                        page.goto(self.url_social, wait_until="domcontentloaded")
                        continue

                    espera = random.randint(20, 40)
                    print(f"⏳ Próxima postagem em {espera}s...")
                    time.sleep(espera)

            finally:
                print("🔌 Fechando navegador...")
                browser.close()

if __name__ == "__main__":
    # COLOQUE SEUS DADOS AQUI
    USUARIO = "75359006153"
    SENHA = "123"
    
    bot = CadernoVirtualBot(USUARIO, SENHA)
    bot.rodar("GERAL", total=80)