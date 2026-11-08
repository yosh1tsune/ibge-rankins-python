import requests

class LocalityRequestService:
    ENDPOINT = 'https://servicodados.ibge.gov.br/api/v1/localidades'

    def execute(self):
        return self._response()

    def _response(self):
        try:
            response = requests.get(url=self._url())
            response.raise_for_status()
            return response.json()
        except:
            return

