import requests

class LocalityRequestService:
    ENDPOINT = 'https://servicodados.ibge.gov.br/api/v1/localidades'

    def execute(self):
        return self.__response()

    def __response(self):
        return requests.get(self._url()).json()

