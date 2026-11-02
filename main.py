from textwrap import dedent

from services.names.names_by_decade_service import NamesByDecadeService
from services.names.names_by_locality_service import NamesByLocalityService

from services.api.localities.city_request_service import CityRequestService
from services.api.localities.state_request_service import StateRequestService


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

            resultado = ''

            match opcao:
                case "1":
                    localidade = ''

                    while localidade != 'ok':
                        localidade = input("Digite a sigla de um Estado para ver os rankings ou 'ok' para retornar:\n")

                        if len(localidade) != 2:
                            print("Entrada inválida. Insira apenas os dois caracteres da sigla da UF desejada.\n")
                            continue

                        dados = StateRequestService(localidade).execute()

                        if dados:
                            resultado = NamesByLocalityService(dados['id']).execute()
                            print(resultado)
                        else:
                            print("UF não encontrada. Revise a entrada e insira uma sigla válida.\n")

                    continue

                case "2":
                    localidade = ''

                    while localidade != 'ok':
                        localidade = input(dedent("""
                            Digite uma cidade (com acentos) e a sigla de sua UF, separados
                            por virgula (Ex: São Paulo, SP), para ver os rankings ou 'ok' para retornar:
                        """))

                        if localidade == 'ok':
                            continue

                        dados = CityRequestService(localidade).execute()

                        if dados:
                            resultado = NamesByLocalityService(dados['id']).execute()
                            print(resultado)
                        else:
                            print("Município não encontrado. Revise a entrada e insira um município válido.\n")

                    continue
                case "3":
                    nomes = ''

                    while nomes != 'ok':
                        nomes = input(dedent("""
                            A base de dados do IBGE não leva em conta nomes compostos (Ex: João Carlos), utilize apenas o primeiro
                            nome. Digite um ou mais nomes, separados por vírgula, para ver sua frequência de uso por década ou 'ok'
                            para retornar:
                        """))

                        if nomes == 'ok':
                            continue

                        resultado = NamesByDecadeService(nomes).execute()
                        if resultado:
                            print(resultado)
                        else:
                            print("Sem dados para o nome informado.\n")

                    continue
                case "4":
                    print("Sair")
                case _:
                    print("Opção inválida")

Main().execute()
