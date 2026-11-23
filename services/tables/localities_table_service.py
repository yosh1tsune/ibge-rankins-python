from rich.table import Table
from services.tables.table_service import TableService


class LocalitiesTableService(TableService):
    def __init__(self, data, locality_name, uf = ''):
        super().__init__(data)
        self.locality_name = locality_name
        self.uf = uf
        self.table = Table(title=self._build_title())

    def _build_title(self):
      if self.uf:
        return f"Ranking de nomes mais registrados: {self.locality_name}, {self.uf}"
      else:
        return f"Ranking de nomes mais registrados: {self.locality_name}"

    def _build_columns(self):
        self.table.add_column("Posição")
        self.table.add_column("Nome")
        self.table.add_column("Frequência")

    def _build_rows(self):
        for response in self.data:
            for results in response.get("res", []):
                self.table.add_row(str(results["ranking"]), str(results["nome"]), str(results["frequencia"]))

        return self.table
