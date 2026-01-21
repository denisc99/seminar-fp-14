from domain.ship import Ship


class GameState:
    def __init__(self, grid):
        self.__grid = grid
        self.__current_player = None

    def get_current_player(self):
        return self.__current_player

    def set_current_player(self, player):
        self.__current_player = player

    def get_grid(self):
        return self.__grid

