from services.api.names.names_request_service import NamesRequestService

class NamesByDecadeRequestService(NamesRequestService):
    def __init__(self, names: str):
        self.names = names

    def execute(self):
        return super().execute()

    def _url(self):
        return f"{self.ENDPOINT}/{self.names}"
