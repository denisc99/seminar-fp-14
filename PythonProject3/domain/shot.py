class Shot:

    def __init__(self,id_shot,player,x,y):
        self.__id_shot = id_shot
        self.__player = player
        self.__x = x
        self.__y = y

    def get_id_shot(self):
        return self.__id_shot

    def get_player(self):
        return self.__player
    def get_x(self):
        return self.__x
    def get_y(self):
        return self.__y
