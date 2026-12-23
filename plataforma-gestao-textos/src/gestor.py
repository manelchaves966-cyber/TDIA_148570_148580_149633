# Classe Gestor: junta tudo. Carrega os dados e trata das opções dos menus.

import os

from texto import Texto, limpar
from palavras_proibidas import PalavrasProibidas
from analise_sentimento import AnaliseSentimento


def procurar_pasta_projeto():
    """Devolve o caminho até à pasta do projeto, conforme a pasta onde o programa foi executado."""
    nomes = os.listdir(".")  # "." é a pasta onde estamos
    if "textos" in nomes:
        return ""
    elif "plataforma-gestao-textos" in nomes:
        return "plataforma-gestao-textos/"
    else:
        return "../"  # estamos na pasta src, por isso subimos uma pasta


PASTA_PROJETO = procurar_pasta_projeto()
PASTA_TEXTOS = PASTA_PROJETO + "textos/"
PASTA_LEXICOS = PASTA_PROJETO + "lexicos/"
PASTA_RELATORIOS = PASTA_PROJETO + "relatorios/"


class Gestor:
    def __init__(self):
        self._lista_textos = []
        self._lexico_palavras_proibidas = PalavrasProibidas(
            PASTA_LEXICOS + "lexico_palavras_proibidas.txt")
        self._lexico_analise_sentimento = AnaliseSentimento(
            PASTA_LEXICOS + "lexico_analise_sentimento.txt")

    def get_lista_textos(self):
        return self._lista_textos

    def set_lista_textos(self, lista_textos):
        self._lista_textos = lista_textos

    def get_lexico_palavras_proibidas(self):
        return self._lexico_palavras_proibidas

    def get_lexico_analise_sentimento(self):
        return self._lexico_analise_sentimento

    def __str__(self):
        return (f"Dados carregados: {len(self._lista_textos)} textos, "
                f"{self._lexico_palavras_proibidas}, {self._lexico_analise_sentimento}.")

    # RF1 - Carregar dados
    def carregar_dados(self):
        """Carrega os textos e os léxicos. Devolve False se não houver textos."""
        self.carregar_textos()
        if len(self._lista_textos) == 0:
            return False
        self._lexico_palavras_proibidas.carregar()
        self._lexico_analise_sentimento.carregar()
        return True

    def carregar_textos(self):
        try:
            nomes = os.listdir(PASTA_TEXTOS)  # lista com os nomes dos ficheiros da pasta
        except OSError:
            print("Erro: não foi possível abrir a pasta 'textos'.")
            nomes = []
        nomes.sort()  # por ordem alfabética, para os IDs serem sempre os mesmos

        for nome in nomes:
            if nome[-4:].lower() == ".txt":
                try:
                    titulo = ""
                    corpo = ""
                    primeira = True
                    with open(PASTA_TEXTOS + nome, "r", encoding="utf-8") as ficheiro:
                        for linha in ficheiro:
                            if primeira:  # a primeira linha é o título
                                titulo = limpar(linha)
                                primeira = False
                            else:         # o resto é o corpo
                                corpo = corpo + linha
                    corpo = limpar(corpo)
                except OSError:
                    print(f"Erro: não foi possível abrir o ficheiro '{nome}'.")
                except UnicodeDecodeError:
                    print(f"Erro: o ficheiro '{nome}' não está em UTF-8.")
                else:
                    if titulo == "":
                        titulo = "(sem título)"
                    novo_id = len(self._lista_textos) + 1
                    self._lista_textos.append(Texto(novo_id, nome, titulo, corpo))

    # RF2 - Listar textos
    def listar_textos(self):
        print("\nTextos disponíveis:")
        self.mostrar_textos(self._lista_textos)

    def mostrar_textos(self, textos):
        """Mostra uma lista de textos, um por linha."""
        for texto in textos:
            print(texto)

    # RF4 - Pesquisar textos por palavra-chave
    def pesquisar_textos(self):
        chave = limpar(input("Palavra-chave: ")).lower()
        if chave == "":
            print("Tem de escrever uma palavra-chave.")
            return None

        encontrados = []
        for texto in self._lista_textos:
            if chave in texto.get_titulo().lower() or chave in texto.get_corpo().lower():
                encontrados.append(texto)

        if len(encontrados) == 0:
            print(f"Não foram encontrados textos com '{chave}'.")
        else:
            print(f"\nTextos encontrados: {len(encontrados)}")
            self.mostrar_textos(encontrados)

    # RF3 - Processar texto
    def procurar_texto(self, id_texto):
        """Devolve o texto com esse ID ou None se não existir."""
        for texto in self._lista_textos:
            if texto.get_id() == id_texto:
                return texto
        return None

    def processar_texto(self):
        self.listar_textos()
        try:
            id_texto = int(input("ID do texto: "))
        except ValueError:
            print("ID inválido. Tem de ser um número inteiro.")
            return None

        texto = self.procurar_texto(id_texto)
        if texto == None:
            print(f"Não existe nenhum texto com o ID {id_texto}.")
            return None

        opcao = ""
        while opcao != "6":
            self.mostrar_menu_texto(texto)
            opcao = limpar(input("Escolha uma opção: "))
            print()

            if opcao == "1":
                print(texto.get_corpo())
            elif opcao == "2":
                print(f"O corpo do texto tem {texto.get_tamanho()} caracteres.")
            elif opcao == "3":
                self.mostrar_proibidas_do_texto(texto)
            elif opcao == "4":
                print(self.resumo_sentimento(texto))
            elif opcao == "5":
                self.criar_relatorio(texto)
            elif opcao == "6":
                print("A voltar ao menu inicial...")
            else:
                print("Opção inválida. Escolha uma opção de 1 a 6.")

    def mostrar_menu_texto(self, texto):
        print("\n--- GESTOR DE CONTEÚDOS TEXTUAIS ---")
        print("Texto:")
        print(texto)
        print()
        print("1) Visualizar corpo")
        print("2) Ver tamanho do corpo")
        print("3) Listar palavras proibidas no texto")
        print("4) Realizar análise de sentimento")
        print("5) Criar relatório completo")
        print("6) Voltar ao menu inicial")

    def mostrar_proibidas_do_texto(self, texto):
        encontradas = self._lexico_palavras_proibidas.listar_palavras_proibidas(
            texto.get_texto_completo())
        if len(encontradas) == 0:
            print("Este texto não tem palavras proibidas.")
        else:
            print("Palavras proibidas neste texto:")
            for palavra in encontradas:
                print(f"- {palavra}")

    # RF9 - Análise de sentimento
    def resumo_sentimento(self, texto):
        """Devolve o resultado da análise do título, do corpo e do total."""
        analise = self._lexico_analise_sentimento
        pontos_titulo = analise.analisar_sentimento(texto.get_titulo())
        pontos_corpo = analise.analisar_sentimento(texto.get_corpo())
        pontos_total = pontos_titulo + pontos_corpo

        resumo = "Análise de sentimento:\n"
        resumo = resumo + f"- Título: {analise.classificar(pontos_titulo)} ({pontos_titulo})\n"
        resumo = resumo + f"- Corpo: {analise.classificar(pontos_corpo)} ({pontos_corpo})\n"
        resumo = resumo + f"- Total: {analise.classificar(pontos_total)} ({pontos_total})"
        return resumo

    # RF10 - Relatório
    def criar_relatorio(self, texto):
        ocorrencias = self._lexico_palavras_proibidas.analisar_texto(texto.get_texto_completo())

        relatorio = "--- RELATÓRIO DO TEXTO ---\n"
        relatorio = relatorio + f"Nome do ficheiro: {texto.get_nome_ficheiro()}\n"
        relatorio = relatorio + f"ID: {texto.get_id()}\n"
        relatorio = relatorio + f"Título: {texto.get_titulo()}\n"
        relatorio = relatorio + f"Tamanho: {texto.get_tamanho()} caracteres\n"
        relatorio = relatorio + "\nPalavras proibidas (título e corpo):\n"
        if len(ocorrencias) == 0:
            relatorio = relatorio + "- Nenhuma\n"
        else:
            for palavra, vezes in ocorrencias.items():
                relatorio = relatorio + f"- {palavra}: {vezes}\n"
        relatorio = relatorio + "\n" + self.resumo_sentimento(texto) + "\n"

        print(relatorio)

        nome = f"relatório_{texto.get_id()}.txt"
        try:
            with open(PASTA_RELATORIOS + nome, "w", encoding="utf-8") as ficheiro:
                ficheiro.write(relatorio)
        except OSError:
            print("Erro: não foi possível guardar o relatório. Confirme que existe a pasta 'relatorios'.")
        else:
            print(f"Relatório guardado em relatorios/{nome}")

    # RF6 - Listar palavras proibidas
    def listar_palavras_proibidas(self):
        palavras = self._lexico_palavras_proibidas.get_palavras_proibidas()
        if len(palavras) == 0:
            print("A lista de palavras proibidas está vazia.")
        else:
            ordenadas = palavras[:]  # cópia, para não mudar a ordem da lista original
            ordenadas.sort()
            print("\nPalavras proibidas:")
            for palavra in ordenadas:
                print(f"- {palavra}")

    # RF7 - Adicionar palavra proibida
    def adicionar_palavra_proibida(self):
        palavra = input("Palavra a adicionar: ")
        print(self._lexico_palavras_proibidas.adicionar_palavra(palavra))

    # RF8 - Apagar palavra proibida
    def apagar_palavra_proibida(self):
        palavra = input("Palavra a apagar: ")
        print(self._lexico_palavras_proibidas.remover_palavra(palavra))

    # Pedido na lista de métodos da classe Gestor do enunciado
    def editar_palavras_proibidas(self):
        antiga = input("Palavra a alterar: ")
        nova = input("Nova palavra: ")
        print(self._lexico_palavras_proibidas.editar_palavra(antiga, nova))
