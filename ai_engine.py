import random

class GeradorManual:
    def __init__(self):
        # Aqui você configura os temas da palestra e os comentários que deseja
        self.banco_de_dados = {
            "IA": [
                "A IA está transformando nossa forma de ensinar! 🤖",
                "Incrível como a inteligência artificial personaliza o aprendizado.",
                "Tecnologia e educação: um caminho sem volta. ✨",
                "O papel do professor na era da IA é fundamental. 🎓"
            ],
            "ETICA": [
                "Precisamos falar sobre ética no uso dessas ferramentas. 🧐",
                "O pensamento crítico deve guiar o uso da tecnologia.",
                "Ética digital: um desafio necessário para nossas escolas.",
                "Segurança e responsabilidade acima de tudo! 🛡️"
            ],
            "FUTURO": [
                "O futuro da educação é híbrido e colaborativo! 🚀",
                "Preparando nossos alunos para desafios que ainda nem existem.",
                "Inovação não é apenas tecnologia, é mentalidade! 💡",
                "Que momento inspirador para pensar no amanhã."
            ],
            "GERAL": [
                "Evento maravilhoso! Muito aprendizado hoje. 👏",
                "Orgulho de fazer parte desta jornada pedagógica.",
                "Troca de experiências fundamental para nossa prática. 📚",
                "Saindo da palestra com muitas ideias novas!"
            ]
        }
        self.historico = []

    def obter_comentario(self, tema):
        # Se o tema não existir no dicionário, usa o "GERAL"
        opcoes = self.banco_de_dados.get(tema.upper(), self.banco_de_dados["GERAL"])
        
        # Filtra para não repetir o último comentário feito
        disponiveis = [msg for msg in opcoes if msg not in self.historico[-3:]]
        
        escolha = random.choice(disponiveis if disponiveis else opcoes)
        self.historico.append(escolha)
        return escolha