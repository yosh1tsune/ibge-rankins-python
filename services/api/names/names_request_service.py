import requests

class NamesRequestService:
    ENDPOINT = 'https://servicodados.ibge.gov.br/api/v2/censos/nomes'

    def execute(self):
        return self.__response()

    def __response(self):
        try:
            response = requests.get(self._url())
            response.raise_for_status()
            return response.json()
        except:
            return

