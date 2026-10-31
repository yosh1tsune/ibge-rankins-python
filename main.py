from services.decadas.names_by_decade_service import NamesByDecadeService

class Main:
    @classmethod
    def dados(cls, a, b):
        print(a)
        print(b)

opcao = ''

while opcao != '4':
  print("""
  Escolha uma das seguintes opções:
    1 - Rankings por UF
    2 - Rankings por cidade
    3 - Frequencia de um nome por década
    4 - Sair
  """)
  opcao = input("""
  Selecione uma das opções acima para prosseguir:
  """)

  match opcao:
      case "1":
          localidade = input("Insira a sigla de um Estado para visualizar seu ranking: ")
          resultado = ""
      case "2":
          print("""
          Digite uma cidade (com acentos) e a sigla de sua UF, separados
          por virgula (Ex: São Paulo, SP), para ver os rankings ou 'ok' para retornar:
          """)
          localidade = input("Insira a sigla de um Estado para visualizar seu ranking: ")
          resultado = ""
      case "3":
          nomes = input("""
          A base de dados do IBGE não leva em conta nomes compostos
          (Ex: João Carlos), utilize apenas o primeiro nome.
          Digite um ou mais nomes, separados por vírgula, para ver sua
          frequência de uso por década ou 'ok' para retornar:
          """)
          resultado = NamesByDecadeService(nomes).execute()
      case "4":
          print("Sair")
      case _:
          print("Opção inválida")

  if resultado: print(resultado)