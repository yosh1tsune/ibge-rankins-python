from rich.table import Table
from rich.console import Console

class DecadesTableService:
    def __init__(self, data):
        self.data = data
        self.table = Table(title=f"Frequência de registros por década: {data[0]['nome']}")

    def execute(self):
        self.__build_columns()

        self.__build_rows()

        Console().print(self.table)

    def __build_columns(self):
        self.table.add_column("Período")
        for response in self.data:
          self.table.add_column(f"Frequência {response['nome']}")

    def __build_rows(self):
        self.rows = self.__rows()
        for row in self.rows:
            for response in self.data:
                for results in response.get("res", []):
                    if results["periodo"] in row:
                        row.append(str(results["frequencia"]))

            self.table.add_row(*row)

        return self.table

    def __rows(self):
        return [
          ['1930['], ['[1930,1940['], ['[1940,1950['], ['[1950,1960['],
          ['[1960,1970['], ['[1970,1980['], ['[1980,1990['], ['[1990,2000['],
          ['[2000,2010[']
        ]