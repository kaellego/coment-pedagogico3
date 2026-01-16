import requests
import random

class GeminiContent:
    def __init__(self, api_key):
        self.api_key = api_key
        self.url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={self.api_key}"
        # Lista para evitar repetições
        self.historico_mensagens = []

    def gerar_comentario_unico(self, transcricao):
        # Instrução para garantir que cada resposta mude o tom e o foco
        estilos = ["entusiasmado", "reflexivo", "curto e direto", "em formato de pergunta", "focado em tecnologia"]
        estilo_da_vez = random.choice(estilos)
        
        prompt = f"""
        Transcrição da Palestra: "{transcricao}"
        Mensagens já enviadas (NÃO REPITA): {self.historico_mensagens[-5:]}
        
        Tarefa: Comente sobre um ponto aleatório da palestra com um tom {estilo_da_vez}.
        Use emojis diferentes. Máximo 12 palavras.

        alguns comentarios de exmeplo no youtube  
@brave2828
​​Sesi Itumbiara, presente!


@brave2828
​​Bom dia!


@rubiavaz8880
​​Bom dia!!! 🤩🤩🤩


@pedroazevedo2447
​​SENAI FATESG - SESI UNIVERSITÁRIO, Presente!


@elzasoares6125
​​Bom dia ! SESI COLORADO GOIÂNIA 🥰


@BaZoOKeT
​​👏👏👏


@webertyperrys3265
​

#3
​Adorei o Intérprete de Libras no gingado 👏🏼👏🏼🤩


@joaopedrocaldas6657
​​Belo show


@milasantos6109
​​Bom dia!!!


@joaopedrocaldas6657
​​Otimas músicas!!!!!


@proftevo3727
​​Sesi Jundiaí, Anápolis GO. Saudações a todos colegas de profissão!


@ProfessorRodrigoRodrigues
​

#2
​👏👏👏👏


@LeticiaOliveira-iu2cb
​​👋👋👋👋


@edilaneferreira8969
​​Excelente abertura! Valorização da cultura goiana!


@mariellymota6715
​

#1
​👏🏼👏🏼👏🏼


@LeticiaOliveira-iu2cb
​​Linda apresentação!!!!


@michelementone4897
​​Muito obrigada pela apresentação maravilhosa


@Lunatico1984
​​SESI Jardim Colorado presente.


@milasantos6109
​​SESI Canaã, bom dia a todos!


@proftevo3727
​​Todo mundo cantando! Bora...


@adrianateixeira3401
​​Linda apresentação dos Violeiros de Goiás 👏


@suenedorneles
​​💗💗


@suenedorneles
​​Sesi Canaã presente!!!


@allynesousa8822
​​🤩


@michelementone4897
​​Unidigital EJA presente 🤩


@anapaulaneresdesouza9331
​​👏🏼👏🏼👏🏼


@alfredonetosenai
​​Equipe de Jataí presente!


@tacglierdefreitasdario
​​👏🏼👏🏼👏🏼👏🏼👏🏼


@KellytaRegiane
​​SENAI Goianésia presente


@anapaulaquinterno1469
​​❤🙏❤


@andreribeirobernardes3769
​​Amém


@mariellymota6715
​

#1
​🙏🏼


@webertyperrys3265
​

#3
​Amém 🙏🏼🙌🏼


@perdoadoeamado
​​Amém 🙏🏽


@mariellymota6715
​

#1
​uhuuuuul


@ProfessorRodrigoRodrigues
​

#2
​Aeeeeeeee


@valeriacosta8988
​​Amem. Que seja um ano abaençoado


@natanesilva6873
​​💯


@webertyperrys3265
​

#3
​😱😱👏🏼👏🏼👏🏼


@natanesilva6873
​​👏👏👏👏


@tainarasf933
​​👏🏽👏🏽👏🏽👏🏽👏🏽👏🏽


@mariagabrielly9992
​​🙏🏽


@carololiveira9719
​​Bom dia


@marianab.o.freitas8783
​​bom dia


@andreribeirobernardes3769
​​bom dia


@mariellymota6715
​

#1
​Bom dia Lunaaaaa


@ProfessorRodrigoRodrigues
​

#2
​BOOOOOM DIIIIIIAAAAAAAAAA!


@ProfessorRodrigoRodrigues
​

#2
​SIIIIIM


@alessandraneves185
​​Bom dia, Luna!!


@raynermax
​​Show!!!!


@raynermax
​​Vamos que vamos!!!!


@Prof.Me.Uessiley
​​Bom dia


@michelementone4897
​​Ótimos prêmios 🤩


@VitorSilva-mb2vq
​​Shoowwww 👋👋


@ciroroberto7281
​​Bom dia


@kamillaramos7068
​​O ensinar e o apreender é desafio diário!


@kah571
​​bom dia!


@valeriacosta8988
​​verdade


@thalitaroquete6423
​​BOM DIA!


@thalitaroquete6423
​​Tecnologia com propósito transforma a aprendizagem.


@khalytaSoares
​​UNIDIGITALhand-pink-wavingPRESENTE


@kah571
​​SESI jaiara presente!


@cleusamaria8534
​​Bom dia!! Excelente!!!


@thalitaroquete6423
​​SESI CRIXÁS hand-pink-waving


@marcusribeirorv
​​Como fazer com as pessoas se desenvolvam com o objetivo de usar as tecnologias para nós apresentadas e disponibilizadas?


@professor_alanferreiracara7532
​​Ótima Palestra com Inovação e Tecnologia


@thalitaroquete6423
​​Robôs fazem parte da atualidade e contribuem para avanços na educação, saúde e indústria.


@renia.sb.castro
​​Excepcional... O importante é que agregue e não que anule...


@kah571
​​SESI Jundiaí!


@thalitaroquete6423
​​Vivemos uma atualidade em que robôs e humanos trabalham juntos.


@renia.sb.castro
​​Em tempos de uma geração imediatista, como manter o equilíbrio e motivação para criação e crescimento pessoal x profissional? Dominamos a era de IA ou somos de fato sob o domínio?


@sheilatelesdejesustelesdej2204
​​Sesi Planalto!


@daniellarodrigues8026
​​Quais são as áreas mais e menos afetadas pelas mudanças atuais no mercado de trabalho? Como podemos nos preparar para enfrentar esse novo cenário?


@huiataribeiro
​​SENAI Aparecida rocket-red-countdown-liftoff


@kah571
​​A prática ativa transforma a educação! A aprendizagem colaborativa é uma das práticas que o SESI ja integra nas suas unidades!
        """
        
        payload = {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"temperature": 1.0, "top_p": 0.95}
        }

        try:
            response = requests.post(self.url, json=payload, timeout=10)
            if response.status_code == 200:
                texto = response.json()['candidates'][0]['content']['parts'][0]['text'].strip()
                # Remove aspas se a IA colocar
                texto = texto.replace('"', '')
                self.historico_mensagens.append(texto)
                return texto
            return f"Insight incrível sobre {random.choice(['educação', 'futuro', 'ensino'])}! 🚀"
        except:
            return "Excelente ponto abordado na palestra! 📚"