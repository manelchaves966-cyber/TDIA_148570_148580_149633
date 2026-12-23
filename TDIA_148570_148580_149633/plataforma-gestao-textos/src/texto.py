# Classe Texto: guarda os dados de um texto lido de um ficheiro.


def limpar(texto):
    """Tira os espaços e as mudanças de linha do início e do fim de um texto."""
    vazios = [" ", "\n", "\t"]
    while len(texto) > 0 and texto[0] in vazios:
        texto = texto[1:]  # fica tudo menos o primeiro caractere
    while len(texto) > 0 and texto[-1] in vazios:
        texto = texto[:-1]  # fica tudo menos o último caractere
    return texto


def dividir(texto, separadores):
    """Corta o texto sempre que encontra um dos separadores. Devolve a lista das partes."""
    partes = []
    parte = ""
    for letra in texto:
        if letra in separadores:
            partes.append(parte)  # chegou ao fim de uma parte
            parte = ""
        else:
            parte = parte + letra
    partes.append(parte)  # a última parte não tem separador a seguir
    return partes


def separar_palavras(texto):
    """Recebe um texto e devolve uma lista com as palavras em minúsculas e sem pontuação."""
    texto_limpo = ""
    for letra in texto.lower():
        # Ficam só letras, números e "_". O resto passa a ser um espaço.
        if letra.isalpha() or letra.isnumeric() or letra == "_":
            texto_limpo = texto_limpo + letra
        else:
            texto_limpo = texto_limpo + " "
    palavras = []
    for palavra in dividir(texto_limpo, [" "]):
        if palavra != "":  # dois espaços seguidos dão uma parte vazia
            palavras.append(palavra)
    return palavras


class Texto:
    def __init__(self, id_texto, nome_ficheiro, titulo, corpo):
        # O "_" no início do nome indica que o atributo só deve ser usado dentro da classe.
        # Fora da classe usamos os métodos get e set.
        self._id = id_texto
        self._nome_ficheiro = nome_ficheiro
        self._titulo = titulo
        self._corpo = corpo
        self._tamanho = len(corpo)

    # Métodos para ler os atributos (getters)
    def get_id(self):
        return self._id

    def get_nome_ficheiro(self):
        return self._nome_ficheiro

    def get_titulo(self):
        return self._titulo

    def get_corpo(self):
        return self._corpo

    def get_tamanho(self):
        return self._tamanho

    # Métodos para alterar os atributos (setters)
    # O ID e o tamanho não têm set: o ID é fixo e o tamanho depende do corpo.
    def set_nome_ficheiro(self, nome_ficheiro):
        self._nome_ficheiro = nome_ficheiro

    def set_titulo(self, titulo):
        self._titulo = titulo

    def set_corpo(self, corpo):
        self._corpo = corpo
        self._tamanho = len(corpo)  # se o corpo muda, o tamanho também muda

    def get_texto_completo(self):
        """Título e corpo juntos, para procurar palavras nos dois."""
        return self._titulo + "\n" + self._corpo

    def __str__(self):
        # É isto que aparece quando fazemos print() de um texto
        return f"{self._id} | {self._nome_ficheiro} | {self._titulo}"
