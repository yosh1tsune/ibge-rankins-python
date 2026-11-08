import unicodedata
from services.api.localities.locality_request_service import LocalityRequestService

class CityRequestService(LocalityRequestService):
    def __init__(self, name: str):
        city_and_state = name.split(',')
        self.city = self.__format(city_and_state[0], '-')
        self.state = self.__format(city_and_state[1], '').upper() if len(city_and_state) > 1 else ' '

    def execute(self):
        if self.city: return super().execute()

    def _response(self):
        response = super()._response()
        if isinstance(response, dict):
            return response
        elif isinstance(response, list) and len(response) > 1:
            city = [city for city in response if city['microrregiao']['mesorregiao']['UF']['sigla'] == self.state]
            return city[0] if city else response

    def _url(self):
        return f"{self.ENDPOINT}/municipios/{self.__remove_special_characters(self.city)}"

    @staticmethod
    def __remove_special_characters(texto):
        return unicodedata.normalize('NFKD', texto).encode('ASCII', 'ignore').decode('ASCII')

    @staticmethod
    def __format(name, sub):
        return name.replace(' ', sub)
