from domain.game_state import GameState
from domain.grid import Grid
from domain.ship import Ship
from domain.shot import Shot


class GameService:

    def __init__(self,grid_height,grid_width,ship_validator,ships_repository,shot_validator,shots_repository):
        grid = Grid(grid_height,grid_width)
        self.__game_state = GameState(grid)
        self.__ship_id_base = 0
        self.__ships_repository = ships_repository
        self.__shot_id_base = 0
        self.__shots_repository = shots_repository
        self.__ship_validator = ship_validator
        self.__shot_validator = shot_validator

    def add_ship(self,x,y,ship_type,orientation):
        ship = Ship(self.__ship_id_base+1,x,y,ship_type,orientation,self.__game_state.get_current_player())
        self.__ship_id_base += 1
        self.__ship_validator.validate(ship,self.__game_state.get_grid())
        self.__ships_repository.add(ship)

    def add_shot(self,x,y):
        shot = Shot(self.__shot_id_base+1,x,y,self.__game_state.get_current_player())
        self.__shot_id_base += 1
        self.__shot_validator.validate(shot,self.__game_state.get_grid())
        self.__shots_repository.add(shot)

    def get_grid(self):
        return self.__game_state.get_grid()

    def get_ships(self):
        return self.__ships_repository.get_all_ships()

    def get_shots(self):
        return self.__shots_repository.get_all_shots()