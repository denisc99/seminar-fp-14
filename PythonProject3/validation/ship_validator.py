from exceptions.errors import ValidationException


class ShipValidator:

    def validate_ship(self,ship,grid):
        if ship.get_x()<0 or ship.get_x()>grid.get_width() or ship.get_y()<0 or ship.get_y()>grid.get_height():
            raise ValidationException("Ship out of bounds")