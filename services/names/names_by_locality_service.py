from services.api.names.names_by_locality_request_service import NamesByLocalityRequestService

class NamesByLocalityService:
  def __init__(self, id: str):
    self.id = id

  def execute(self):
    return self.__response()

  def __response(self):
    return NamesByLocalityRequestService(name=self.id).execute()
