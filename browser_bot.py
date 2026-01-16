import time
import random
from playwright.sync_api import sync_playwright
from ai_engine import GeminiContent

class CadernoVirtualBot:
    def __init__(self, api_key, usuario, senha, transcricao):
        self.ai = GeminiContent(api_key)
        self.usuario = usuario
        self.senha = senha
        self.transcricao = transcricao
        self.url_base = "https://semanapedagogica.cadernovirtual.com.br/aluno/"

    def fazer_login(self, page):
        print(f"🔑 Tentando login para o usuário: {self.usuario}...")
        page.goto(self.url_base)
        try:
            # Espera e preenche o usuário (CPF ou Email)
            page.wait_for_selector('input', timeout=20000)
            page.locator('input').first.fill(self.usuario)
            
            # Preenche a senha
            page.locator('input[type="password"]').fill(self.senha)
            
            # Clica no botão Entrar (usando o texto exato que você passou)
            page.click('button:has-text("Entrar")')
            
            # Aguarda carregar a parte social
            page.wait_for_url("**/social", timeout=30000)
            print("✅ Login realizado e página Social carregada!")
        except Exception as e:
            print(f"❌ Erro no login: {e}. Verifique se a página carregou corretamente.")

    def postar_comentario(self, page):
        print("\n📝 Postando novo insight...")
        try:
            texto = self.ai.gerar_comentario_palestra(self.transcricao)
            
            # Abre o formulário
            page.wait_for_selector('[data-testid="TextFieldsIcon"]', timeout=15000)
            page.click('[data-testid="TextFieldsIcon"]', force=True)
            
            # Preenche o editor
            page.wait_for_selector(".ql-editor", timeout=10000)
            editor = page.locator(".ql-editor")
            editor.click()
            page.keyboard.press("Control+A")
            page.keyboard.press("Backspace")
            page.keyboard.type(texto)

            # Escolhe fundo aleatório
            page.locator('id=gallery_miniature_image').nth(random.randint(0, 15)).click()

            # Salva
            page.click('button:has-text("Salvar")')
            print(f"✅ Postado: {texto}")
            return True
        except Exception as e:
            print(f"⚠️ Falha na postagem: {e}")
            return False

    def rodar(self, total_postagens=10):
        with sync_playwright() as p:
            # slow_mo reduzido para ser mais rápido
            browser = p.chromium.launch(headless=False, slow_mo=200)
            page = browser.new_page()
            
            self.fazer_login(page)
            
            for i in range(total_postagens):
                print(f"\n--- Progresso: {i+1}/{total_postagens} ---")
                sucesso = self.postar_comentario(page)
                
                if i < total_postagens - 1:
                    # TEMPO REDUZIDO: entre 15 e 30 segundos
                    espera = random.randint(15, 30)
                    print(f"⏳ Aguardando {espera}s para a próxima...")
                    time.sleep(espera)
            
            print("\n✨ Maratona de postagens concluída!")
            time.sleep(5)
            browser.close()

if __name__ == "__main__":
    # CONFIGURAÇÕES
    CHAVE_GEMINI = "AIzaSyASYgTW4R2785t7JzxB0_HD1YBjLM6MuLA"
    USUARIO_SITE = "75359006153"
    SENHA_SITE = "123"
    
    TEXTO_PALESTRA = """
    Insira aqui o texto da palestra que está ocorrendo para o bot comentar.
    Exemplo: A inclusão digital nas escolas rurais e os desafios da conectividade.
    """

    bot = CadernoVirtualBot(CHAVE_GEMINI, USUARIO_SITE, SENHA_SITE, TEXTO_PALESTRA)
    bot.rodar(total_postagens=20) # Define quantas postagens quer fazer no total