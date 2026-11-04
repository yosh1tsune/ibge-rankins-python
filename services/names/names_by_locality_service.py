from services.api.names.names_by_locality_request_service import NamesByLocalityRequestService
from services.api.localities.state_request_service import StateRequestService
from services.api.localities.city_request_service import CityRequestService
from services.tables.localities_table_service import LocalitiesTableService

class NamesByLocalityService:
    def __init__(self, localidade: str, tipo: str):
      self.localidade = localidade
      self.tipo = tipo
      self.locality_data = self.__locality_data()

    def execute(self):
      return self.__table()

    def __table(self):
        if not self.locality_data:
          if self.tipo == 'uf':
              print("UF não encontrada. Revise a entrada e insira uma sigla válida.\n")
          elif self.tipo == 'municipio':
              print("Município não encontrado. Revise a entrada e insira um município válido.\n")

          return

        response = self._response()
        if response: LocalitiesTableService(response, self.locality_data['nome']).execute()

    def __locality_data(self):
        if self.tipo == 'uf':
            return StateRequestService(self.localidade).execute()
        elif self.tipo == 'municipio':
            return CityRequestService(self.localidade).execute()

    def _response(self):
      return NamesByLocalityRequestService(name=self.locality_data['id']).execute()
