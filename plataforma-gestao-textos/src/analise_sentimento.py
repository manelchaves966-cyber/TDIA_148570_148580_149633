# Classe AnaliseSentimento: guarda o léxico de sentimento e calcula a pontuação dos textos.

from texto import separar_palavras, dividir, limpar

# A partir deste valor (positivo ou negativo) o sentimento passa a "muito"
LIMITE_MUITO = 4

# Uma negação deixa de contar quando aparece um destes sinais
SINAIS = [".", "!", "?", ",", ";", ":", "\n"]


class AnaliseSentimento:
    def __init__(self, caminho):
        self._caminho = caminho  # caminho do ficheiro do léxico
        self._palavras_positivas = {}  # exemplo: {"bom": 1, "ótimo": 2}
        self._palavras_negativas = {}  # exemplo: {"mau": -1, "péssimo": -2}
        self._palavras_negacao = []    # exemplo: ["não", "nunca"]

    def get_palavras_positivas(self):
        return self._palavras_positivas

    def get_palavras_negativas(self):
        return self._palavras_negativas

    def get_palavras_negacao(self):
        return self._palavras_negacao

    def set_palavras_positivas(self, palavras):
        self._palavras_positivas = palavras

    def set_palavras_negativas(self, palavras):
        self._palavras_negativas = palavras

    def set_palavras_negacao(self, palavras):
        self._palavras_negacao = palavras

    def __str__(self):
        return (f"{len(self._palavras_positivas)} palavras positivas, "
                f"{len(self._palavras_negativas)} negativas e "
                f"{len(self._palavras_negacao)} de negação")

    def carregar(self):
        """Lê o ficheiro do léxico, que está dividido em três partes."""
        parte = ""  # parte do ficheiro que estamos a ler
        try:
            with open(self._caminho, "r", encoding="utf-8") as ficheiro:
                for linha in ficheiro:
                    linha = limpar(linha).lower()
                    if linha == "palavras positivas:":
                        parte = "positivas"
                    elif linha == "palavras negativas:":
                        parte = "negativas"
                    elif linha == "palavras de negação:":
                        parte = "negação"
                    elif linha != "":
                        self.guardar_linha(linha, parte)
        except FileNotFoundError:
            print("Aviso: o ficheiro de análise de sentimento não existe.")
        except OSError:
            print("Erro: não foi possível abrir o ficheiro de análise de sentimento.")
        except UnicodeDecodeError:
            print("Erro: o ficheiro de análise de sentimento não está em UTF-8.")

    def guardar_linha(self, linha, parte):
        """Guarda uma linha do léxico no dicionário ou na lista certa."""
        if parte == "negação":
            self._palavras_negacao.append(linha)
        else:
            try:
                # "bom: 1" fica dividido em ["bom", " 1"]
                partes = dividir(linha, [":"])
                palavra = limpar(partes[0])
                pontos = int(partes[1])
            except (ValueError, IndexError):
                print(f"Aviso: a linha '{linha}' do léxico de sentimento foi ignorada.")
            else:
                if parte == "positivas":
                    self._palavras_positivas[palavra] = pontos
                elif parte == "negativas":
                    self._palavras_negativas[palavra] = pontos

    def analisar_sentimento(self, texto):
        """Devolve a pontuação de sentimento de um texto."""
        total = 0
        # Dividimos em partes para um "não" não afetar o que vem depois de um sinal
        # de pontuação ou numa linha nova
        for frase in dividir(texto, SINAIS):
            negacoes = 0  # negações encontradas desde a última palavra com pontuação
            for palavra in separar_palavras(frase):
                if palavra in self._palavras_negacao:
                    negacoes = negacoes + 1
                else:
                    pontos = 0
                    if palavra in self._palavras_positivas:
                        pontos = self._palavras_positivas[palavra]
                    elif palavra in self._palavras_negativas:
                        pontos = self._palavras_negativas[palavra]

                    if pontos != 0:
                        # Número ímpar de negações: troca o sinal
                        if negacoes % 2 == 1:
                            pontos = pontos * -1
                        total = total + pontos
                        negacoes = 0
        return total

    def classificar(self, pontuacao):
        """Transforma a pontuação numa classificação."""
        if pontuacao >= LIMITE_MUITO:
            return "Muito positivo"
        elif pontuacao > 0:
            return "Positivo"
        elif pontuacao == 0:
            return "Neutro"
        elif pontuacao > -LIMITE_MUITO:
            return "Negativo"
        else:
            return "Muito negativo"
