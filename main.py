from textwrap import dedent

from services.names.names_by_decade_service import NamesByDecadeService
from services.names.names_by_locality_service import NamesByLocalityService

class Main:
    def execute(self):
        opcao = ''

        while opcao != '4':
            print(dedent("""
                Escolha uma das seguintes opções:
                1 - Rankings por UF
                2 - Rankings por cidade
                3 - Frequencia de um nome por década
                4 - Sair
            """))

            opcao = input("Selecione uma das opções acima para prosseguir: \n")

            self.__opcoes__(opcao=opcao)

    def __opcoes__(self, opcao):
        match opcao:
            case "1":
                self.__nomes_por_uf__()
            case "2":
                self.__nomes_por_municipio__()
            case "3":
                self.__quantidade_por_decada__()
            case "4":
                print("Sair")
            case _:
                print("Opção inválida")

    def __nomes_por_uf__(self):
        localidade = ''

        while localidade != 'ok':
            localidade = input("Digite a sigla de um Estado para ver os rankings ou 'ok' para retornar:\n")

            if localidade == 'ok': continue

            if len(localidade) != 2:
                print("Entrada inválida. Insira apenas os dois caracteres da sigla da UF desejada.\n")
                continue

            print(NamesByLocalityService(localidade, 'uf').execute())

    def __nomes_por_municipio__(self):
        localidade = ''

        while localidade != 'ok':
            localidade = input(dedent("""
                Digite uma cidade (com acentos) e a sigla de sua UF, separados
                por virgula (Ex: São Paulo, SP), para ver os rankings ou 'ok' para retornar:
            """))

            if localidade == 'ok': continue

            print(NamesByLocalityService(localidade, 'municipio').execute())

    def __quantidade_por_decada__(self):
        nomes = ''

        while nomes != 'ok':
            nomes = input(dedent("""
                A base de dados do IBGE não leva em conta nomes compostos (Ex: João Carlos), utilize apenas o primeiro
                nome. Digite um ou mais nomes, separados por vírgula, para ver sua frequência de uso por década ou 'ok'
                para retornar:
            """))

            if nomes == 'ok':
                continue

            NamesByDecadeService(nomes).execute()

Main().execute()
