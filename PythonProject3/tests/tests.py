from domain.player import Player


class Tests:

    def __init__(self):
        pass

    def run_all_tests(self):
        print('Running all tests')
        self.__run_domain_tests()

    def __run_domain_tests(self):
        self.__run_player_test()

    def __run_player_test(self):
        print('Running player tests')
        name = "gigi"
        player = Player(name)
        assert player.get_name() == name