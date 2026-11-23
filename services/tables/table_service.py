from rich.console import Console


class TableService:
    def __init__(self, data):
        self.data = data
        self.table = None

    def execute(self):
        self._build_columns()
        self._build_rows()
        Console().print(self.table)

    def _build_columns(self):
        pass

    def _build_rows(self):
        pass
