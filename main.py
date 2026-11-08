from textwrap import dedent

from services.names.names_by_decade_service import NamesByDecadeService
from services.names.names_by_locality_service import NamesByLocalityService

class Main:
    def execute(self):
        while True:
            print(dedent("""
                Escolha uma das seguintes opções:
                1 - Rankings por UF
                2 - Rankings por cidade
                3 - Frequencia de um nome por década
                4 - Sair
            """))

            option = input("Selecione uma das opções acima para prosseguir: \n")

            if option == '4': break

            self.__options(option=option)

    def __options(self, option):
        match option:
            case "1":
                self.__names_by_uf()
            case "2":
                self.__names_by_city()
            case "3":
                self.__ranking_per_decade()
            case "4":
                print("Sair")
            case _:
                print("Opção inválida")

    def __names_by_uf(self):
        while True:
            locality = input("Digite a sigla de um Estado para ver os rankings ou 'ok' para retornar:\n")

            if locality == 'ok': break

            if len(locality) != 2:
                print("Entrada inválida. Insira apenas os dois caracteres da sigla da UF desejada.\n")
                continue

            NamesByLocalityService(locality_name=locality, locality_type='uf').execute()

    def __names_by_city(self):
        while True:
            locality = input(dedent("""
                Digite uma cidade e a sigla de sua UF, separados por virgula (Ex: São Paulo, SP), para ver os rankings
                ou 'ok' para retornar:
            """))

            if locality == 'ok': break

            NamesByLocalityService(locality_name=locality, locality_type='municipio').execute()

    def __ranking_per_decade(self):
        while True:
            names = input(dedent("""
                A base de dados do IBGE não leva em conta nomes compostos (Ex: João Carlos), utilize apenas o primeiro
                nome. Digite um ou mais nomes, separados por vírgula, para ver sua frequência de uso por década ou 'ok'
                para retornar:
            """))

            if names == 'ok': break

            NamesByDecadeService(names).execute()

Main().execute()
