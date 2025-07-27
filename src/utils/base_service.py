from utils.base_repository import BaseRepository

class BaseService:
    def __init__(self, repository: BaseRepository):
        self.reposiroty: BaseRepository = repository