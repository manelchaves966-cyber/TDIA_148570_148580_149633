# Classe PalavrasProibidas: guarda a lista de palavras proibidas e procura-as nos textos.

from texto import separar_palavras, limpar


class PalavrasProibidas:
    def __init__(self, caminho):
        self._caminho = caminho  # caminho do ficheiro do léxico
        self._palavras_proibidas = []
        self._erro_leitura = False

    def get_palavras_proibidas(self):
        return self._palavras_proibidas

    def set_palavras_proibidas(self, palavras):
        self._palavras_proibidas = palavras

    def __str__(self):
        return f"{len(self._palavras_proibidas)} palavras proibidas"

    def carregar(self):
        """Lê o ficheiro, que tem uma palavra por linha."""
        palavras = []
        try:
            with open(self._caminho, "r", encoding="utf-8") as ficheiro:
                for linha in ficheiro:
                    palavra = limpar(linha).lower()
                    if palavra != "" and palavra not in palavras:
                        palavras.append(palavra)
        except FileNotFoundError:
            print("Aviso: o ficheiro de palavras proibidas não existe. A lista começa vazia.")
        except OSError:
            print("Erro: não foi possível abrir o ficheiro de palavras proibidas.")
            self._erro_leitura = True
        except UnicodeDecodeError:
            print("Erro: o ficheiro de palavras proibidas não está em UTF-8.")
            self._erro_leitura = True
        else:
            self._palavras_proibidas = palavras

    def guardar(self):
        """Escreve a lista no ficheiro. Devolve True se correu bem e False se deu erro."""
        # Se o ficheiro existe mas não foi lido, não escrevemos por cima para não perder palavras.
        if self._erro_leitura:
            return False
        try:
            with open(self._caminho, "w", encoding="utf-8") as ficheiro:
                for palavra in self._palavras_proibidas:
                    ficheiro.write(palavra + "\n")
        except OSError:
            return False
        return True

    def palavra_valida(self, palavra):
        """Verifica se foi escrita só uma palavra, sem espaços nem símbolos."""
        return separar_palavras(palavra) == [palavra]

    # Os três métodos seguintes devolvem uma mensagem a dizer o que aconteceu.
    # Se não der para guardar no ficheiro, a lista volta a ficar como estava.
    def adicionar_palavra(self, palavra):
        palavra = limpar(palavra).lower()
        if not self.palavra_valida(palavra):
            return "Palavra inválida. Escreva só uma palavra, sem espaços nem símbolos."
        if palavra in self._palavras_proibidas:
            return f"A palavra '{palavra}' já existe na lista."
        self._palavras_proibidas.append(palavra)
        if not self.guardar():
            self._palavras_proibidas.pop()
            return "Erro: não foi possível guardar o ficheiro. A palavra não foi adicionada."
        return f"A palavra '{palavra}' foi adicionada."

    def remover_palavra(self, palavra):
        palavra = limpar(palavra).lower()
        if palavra not in self._palavras_proibidas:
            return f"A palavra '{palavra}' não existe na lista."
        posicao = self._palavras_proibidas.index(palavra)
        self._palavras_proibidas.pop(posicao)
        if not self.guardar():
            self._palavras_proibidas.insert(posicao, palavra)
            return "Erro: não foi possível guardar o ficheiro. A palavra não foi apagada."
        return f"A palavra '{palavra}' foi apagada."

    def editar_palavra(self, antiga, nova):
        antiga = limpar(antiga).lower()
        nova = limpar(nova).lower()
        if antiga not in self._palavras_proibidas:
            return f"A palavra '{antiga}' não existe na lista."
        if not self.palavra_valida(nova):
            return "Palavra inválida. Escreva só uma palavra, sem espaços nem símbolos."
        if nova in self._palavras_proibidas:
            return f"A palavra '{nova}' já existe na lista."
        posicao = self._palavras_proibidas.index(antiga)
        self._palavras_proibidas[posicao] = nova
        if not self.guardar():
            self._palavras_proibidas[posicao] = antiga
            return "Erro: não foi possível guardar o ficheiro. A palavra não foi alterada."
        return f"A palavra '{antiga}' foi trocada por '{nova}'."

    def analisar_texto(self, texto):
        """Devolve um dicionário com cada palavra proibida encontrada e o número de vezes."""
        ocorrencias = {}
        for palavra in separar_palavras(texto):
            if palavra in self._palavras_proibidas:
                if palavra in ocorrencias:
                    ocorrencias[palavra] = ocorrencias[palavra] + 1
                else:
                    ocorrencias[palavra] = 1
        return ocorrencias

    def listar_palavras_proibidas(self, texto):
        """Devolve a lista das palavras proibidas que aparecem no texto, sem repetições."""
        encontradas = []
        for palavra in self.analisar_texto(texto):
            encontradas.append(palavra)
        return encontradas
