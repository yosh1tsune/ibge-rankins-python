from services.api.names.names_by_locality_request_service import NamesByLocalityRequestService
from services.api.localities.state_request_service import StateRequestService
from services.api.localities.city_request_service import CityRequestService

class NamesByLocalityService:
    def __init__(self, localidade: str, tipo: str):
      self.localidade = localidade
      self.tipo = tipo
      self.localidade_id = self._locality_data()

    def execute(self):
      return self._response()

    def _locality_data(self):
        if self.tipo == 'uf':
            return StateRequestService(self.localidade).execute()['id']
        elif self.tipo == 'municipio':
            return CityRequestService(self.localidade).execute()['id']

    def _response(self):
      return NamesByLocalityRequestService(name=self.localidade_id).execute()
