from services.api.names.names_request_service import NamesRequestService

class NamesByLocalityRequestService(NamesRequestService):
    def __init__(self, name: str):
        self.name = name

    def execute(self):
        return super().execute()

    def _url(self):
        return f"{self.ENDPOINT}/ranking/?localidade={self.name}"
