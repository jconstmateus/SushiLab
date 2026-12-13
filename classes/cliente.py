from classes.encomenda import Encomenda
from classes.favoritos import Favoritos

class Cliente:
    def __init__(self):
        self._encomenda = Encomenda()
        self._favoritos = Favoritos()

    def get_encomenda(self):
        return self._encomenda

    def get_favoritos(self):
        return self._favoritos