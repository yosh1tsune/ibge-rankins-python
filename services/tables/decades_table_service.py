from rich.table import Table
from services.tables.table_service import TableService


class DecadesTableService(TableService):
    ROWS = [
        ['1930['], ['[1930,1940['], ['[1940,1950['], ['[1950,1960['],
        ['[1960,1970['], ['[1970,1980['], ['[1980,1990['], ['[1990,2000['],
        ['[2000,2010[']
    ]

    def __init__(self, data):
        super().__init__(data)
        self.table = Table(title=f"Frequência de registros por década: {data[0]['nome']}")

    def _build_columns(self):
        self.table.add_column("Período")
        for response in self.data:
            self.table.add_column(f"Frequência {response['nome']}")

    def _build_rows(self):
        rows = [list(r) for r in self.ROWS]
        for row in rows:
            for response in self.data:
                for results in response.get("res", []):
                    if results["periodo"] in row:
                        row.append(str(results["frequencia"]))

            self.table.add_row(*row)

        return self.table
