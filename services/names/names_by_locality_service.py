from services.api.names.names_by_locality_request_service import NamesByLocalityRequestService
from services.api.localities.state_request_service import StateRequestService
from services.api.localities.city_request_service import CityRequestService
from services.tables.localities_table_service import LocalitiesTableService

class NamesByLocalityService:
    def __init__(self, locality_name: str, locality_type: str):
      self.locality_name = locality_name
      self.locality_type = locality_type
      self.locality_data = self.__locality_data()

    def execute(self):
      return self.__table()

    def __table(self):
        if not self.locality_data:
          if self.locality_type == 'uf':
              print("UF não encontrada. Revise a entrada e insira uma sigla válida.\n")
          elif self.locality_type == 'municipio':
              print("Município não encontrado. Revise a entrada e insira um município válido.\n")

          return

        if isinstance(self.locality_data, list) and self.locality_type == 'municipio':
            print("Existe mais de um município com este nome no Brasil. Insira também a sigla da UF, separada por virgula. Ex: São Paulo, SP")
            return

        response = self._response()

        if response: LocalitiesTableService(response, self.locality_data['nome'], uf = self.__uf()).execute()

    def __locality_data(self):
        if self.locality_type == 'uf':
            return StateRequestService(self.locality_name).execute()
        elif self.locality_type == 'municipio':
            return CityRequestService(self.locality_name).execute()

    def __uf(self):
       if self.locality_type == 'municipio':
          return self.locality_data['microrregiao']['mesorregiao']['UF']['sigla']
       else:
          return ''

    def _response(self):
      return NamesByLocalityRequestService(id=self.locality_data['id']).execute()
