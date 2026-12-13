from classes.mixins import LogMixin

class Favoritos(LogMixin): # Uso Mixin de Logging
    def __init__(self):
        super().__init__(logger_name="Favoritos")
        self._lista = [] # Lista vazia inicialmente

    def adicionar(self, sushi): # Preenchimento
        self._lista.append(sushi.clone())
        self.log_acao(f"Guardado favorito: {sushi.nome}") # Logging
        
    def listar(self):
        return self._lista