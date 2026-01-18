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

    def apagar_ultima_postagem(self, page):
        try:
            print("🗑️ Tentando apagar a postagem recém-criada...")
            # 1. Localiza o botão de opções (geralmente três pontos ou ícone MoreVert) na primeira postagem
            # O Material UI costuma usar 'aria-label="settings"' ou 'MoreVertIcon'
            btn_opcoes = page.locator('button[aria-label*="settings"], button:has([data-testid="MoreVertIcon"])').first
            btn_opcoes.wait_for(state="visible", timeout=1000)
            btn_opcoes.click()

            # 2. Clica na opção "Excluir" ou "Apagar" que aparece no menu suspenso
            page.wait_for_selector('text="Excluir", text="Apagar", text="Remover"', timeout=5000)
            page.locator('text="Excluir", text="Apagar", text="Remover"').first.click()

            # 3. Confirma a exclusão se houver um modal de confirmação
            btn_confirmar = page.locator('button:has-text("Confirmar"), button:has-text("Sim"), button:has-text("Excluir")').last
            if btn_confirmar.is_visible():
                btn_confirmar.click()
            
            print("✅ Postagem apagada para limpeza do feed.")
            time.sleep(2) # Espera a animação de saída
        except Exception as e:
            print(f"⚠️ Não foi possível apagar a postagem: {e}")

    def postar_comentario(self, page, tema_da_palestra):
        form_aberto = False
        for tentativa in range(3):
            try:
                page.click('[data-testid="TextFieldsIcon"]', force=True, timeout=4000)
                page.wait_for_selector(".ql-editor", timeout=5000, state="visible")
                form_aberto = True
                break
            except:
                page.mouse.click(0, 0)
                time.sleep(0.5)

        if not form_aberto:
            raise Exception("Não foi possível abrir o editor.")

        msg = self.gerador.obter_comentario(tema_da_palestra)
        editor = page.locator(".ql-editor")
        editor.click()
        page.keyboard.press("Control+A")
        page.keyboard.press("Backspace")
        time.sleep(0.5)
        page.keyboard.type(msg)
        
        page.locator('id=gallery_miniature_image').nth(random.randint(0, 10)).click()

        print("   Enviando postagem...")
        page.click('button:has-text("Salvar")')
        
        # Espera o form fechar e a postagem aparecer
        page.wait_for_selector(".ql-editor", state="hidden", timeout=15000)
        time.sleep(1) # Tempo para o servidor processar a moeda e a postagem aparecer no topo
        
        # CHAMA A FUNÇÃO DE APAGAR
        self.apagar_ultima_postagem(page)

    def rodar(self, tema_da_palestra, total=50):
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False, slow_mo=200)
            if os.path.exists(self.session_file):
                context = browser.new_context(storage_state=self.session_file)
            else:
                context = browser.new_context()

            context.set_default_timeout(60000)
            page = context.new_page()
            
            try:
                print("🌐 Acessando plataforma...")
                page.goto(self.url_social, wait_until="domcontentloaded")
                time.sleep(4)

                if "social" not in page.url:
                    page.goto("https://semanapedagogica.cadernovirtual.com.br/aluno/")
                    page.locator('input').first.fill(self.usuario)
                    page.locator('input[type="password"]').fill(self.senha)
                    page.click('button:has-text("Entrar")')
                    page.wait_for_url("**/social", timeout=60000)
                    context.storage_state(path=self.session_file)

                for i in range(total):
                    print(f"\n--- Ciclo de Moeda {i+1}/{total} ---")
                    try:
                        self.postar_comentario(page, tema_da_palestra)
                    except Exception as e:
                        print(f"⚠️ Erro no ciclo {i+1}: {e}")
                        page.goto(self.url_social)
                        continue

                    espera = random.randint(1, 1)
                    print(f"⏳ Próximo ciclo em {espera}s...")
                    time.sleep(espera)

            finally:
                browser.close()

if __name__ == "__main__":
    USUARIO = "75359006153"
    SENHA = "123"
    bot = CadernoVirtualBot(USUARIO, SENHA)
    bot.rodar("GERAL", total=200)