# Projeto Final de Fundamentos de Programação - Gestor de conteúdos textuais
# Grupo:
# 148570 - Nicole Gusanu
# 148580 - Lautaro Sebastian
# 149633 - Manuel Chaves
#
# Ficheiro principal: é este que se executa.

from gestor import Gestor
from texto import limpar


class Main:
    def __init__(self):
        self._gestor = Gestor()

    def mostrar_menu(self):
        print("\n--- GESTOR DE CONTEÚDOS TEXTUAIS ---")
        print()
        print("1) Listar textos")
        print("2) Pesquisar textos por palavra-chave")
        print("3) Processar texto")
        print("4) Listar palavras proibidas")
        print("5) Adicionar palavra proibida")
        print("6) Apagar palavra proibida")
        print("7) Editar palavra proibida")
        print("0) Sair")

    def executar(self):
        if not self._gestor.carregar_dados():
            print("Não existem textos na pasta 'textos'. O programa vai fechar.")
            return None
        print(self._gestor)

        opcao = ""
        while opcao != "0":
            self.mostrar_menu()
            opcao = limpar(input("Escolha uma opção: "))

            if opcao == "1":
                self._gestor.listar_textos()
            elif opcao == "2":
                self._gestor.pesquisar_textos()
            elif opcao == "3":
                self._gestor.processar_texto()
            elif opcao == "4":
                self._gestor.listar_palavras_proibidas()
            elif opcao == "5":
                self._gestor.adicionar_palavra_proibida()
            elif opcao == "6":
                self._gestor.apagar_palavra_proibida()
            elif opcao == "7":
                self._gestor.editar_palavras_proibidas()
            elif opcao == "0":
                print("Programa terminado.")
            else:
                print("Opção inválida. Escolha uma opção do menu.")


def main():
    programa = Main()
    try:
        programa.executar()
    except KeyboardInterrupt:
        # O utilizador carregou em Ctrl+C
        print("\nPrograma interrompido.")
    except EOFError:
        # Deixou de haver dados para ler no input()
        print("\nPrograma terminado.")


main()
