import unicodedata
from services.api.localities.locality_request_service import LocalityRequestService

class CityRequestService(LocalityRequestService):
    def __init__(self, name: str):
        self.name = self.__remove_special_characters(self.__format_name(name))

    def execute(self):
        if self.name: return super().execute()

    def _url(self):
        return f"{self.ENDPOINT}/municipios/{self.name}"

    @staticmethod
    def __remove_special_characters(texto):
        return unicodedata.normalize('NFKD', texto).encode('ASCII', 'ignore').decode('ASCII')

    @staticmethod
    def __format_name(name):
        return name.replace(' ', '-')
