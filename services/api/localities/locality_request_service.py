import requests

class LocalityRequestService:
    ENDPOINT = 'https://servicodados.ibge.gov.br/api/v1/localidades'

    def execute(self):
        return self.__response()

    def __response(self):
        data = requests.get(self._url())
        return data.json()

