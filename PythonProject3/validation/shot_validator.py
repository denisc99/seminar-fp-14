from exceptions.errors import ValidationException


class ShotValidator:

    def validate_shot(self, shot, grid):
        if shot.get_x()<0 or shot.get_x()>grid.get_width() or shot.get_y()<0 or shot.get_y()>grid.get_height():
            raise ValidationException("Shot out of bounds")