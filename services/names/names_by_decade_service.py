from services.api.names.names_by_decade_request_service import NamesByDecadeRequestService
from services.tables.decades_table_service import DecadesTableService

class NamesByDecadeService:
    def __init__(self, names: str):
        self.names = self.__format_names(names)
        self.response = self.__response()

    def execute(self):
        return self.__table()

    def __response(self):
        return NamesByDecadeRequestService(names=self.names).execute()

    def __table(self):
        if self.response:
            DecadesTableService(data=self.response).execute()
        else:
            print("Sem dados para o nome informado.\n")

    @staticmethod
    def __format_names(names):
        return names.replace(',', '|').replace(' ', '')
