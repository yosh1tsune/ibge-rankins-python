from rich.table import Table
from rich.console import Console

class LocalitiesTableService:
    def __init__(self, data, locality_name):
        self.data = data
        self.locality_name = locality_name
        self.table = Table(title=f"Ranking de nomes mais registrados: {locality_name}")

    def execute(self):
        self.__build_columns()

        self.__build_rows()

        Console().print(self.table)

    def __build_columns(self):
        self.table.add_column("Posição")
        self.table.add_column("Nome")
        self.table.add_column("Frequência")

    def __build_rows(self):
        for response in self.data:
            for results in response.get("res", []):
                self.table.add_row(str(results["ranking"]), str(results["nome"]), str(results["frequencia"]))

        return self.table
