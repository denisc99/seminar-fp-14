class Ship:
    def __init__(self,id_ship,ship_type,x,y,orientation,player):
        self.__id_ship = id_ship
        self.__type = ship_type
        self.__x = x
        self.__y = y
        self.__orientation = orientation
        self.__player = player

    def get_player(self):
        return self.__player

    def get_type(self):
        return self.__type
    def get_x(self):
        return self.__x
    def get_y(self):
        return self.__y
    def get_orientation(self):
        return self.__orientation
