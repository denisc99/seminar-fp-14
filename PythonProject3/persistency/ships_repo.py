from exceptions.errors import RepoException


class ShotsRepository:
    def __init__(self):
        self.__shots = {}

    def add_shot(self, shot):
        if shot.get_id_shot() in self.__shots:
            raise RepoException("Shot already in repository")
        self.__shots[shot.get_id_shot()] = shot

    def find_shot_by_id(self, id_shot):
        if id_shot not in self.__shots:
            raise RepoException("Shot not in repository")
        return self.__shots[id_shot]

    def get_shots(self):
        return list(self.__shots.values())

    def __len__(self):
        return len(self.__shots)