from services.api.names.names_by_decade_request_service import NamesByDecadeRequestService

class NamesByDecadeService:
  def __init__(self, names: str):
    self.names = names.replace(',', '|').replace(' ', '')

  def execute(self):
    return self.__response()

  def __response(self):
    return NamesByDecadeRequestService(names=self.names).execute()
