from services.api.localities.locality_request_service import LocalityRequestService

class CityRequestService(LocalityRequestService):
    def __init__(self, name: str):
        self.name = name

    def execute(self):
        return super().execute()

    def _url(self):
        return f"{self.ENDPOINT}/municipios/{self.name}"
