import requests

class NamesRequestService:
    ENDPOINT = 'https://servicodados.ibge.gov.br/api/v2/censos/nomes'

    def execute(self):
        return self.__response()

    def __response(self):
        data = requests.get(self._url())
        return data.json()

