
# EfG-Q1e
# Exemplo NAO INTEGRADO para evitar bugs com biblioteca

"""
from abc import ABC, abstractmethod
from classes.mixin import LogMixin # para usar mixin

class Promocao(LOgMixin, ABC): 
    def__init__(self,nome, **kwargs)
        super().__.init__(logger_name="Promocao"), **kwargs
        sel._nome = nome

        @abstractmethod
            def calcular_desconto(self, preco):
            pass

        @abstractmethod
            def validar_aplicavel(self, hora):
            pass # por implementar

        @abstractmethod
            def get_descricao(self):
            pass

class HappyHour (Promocao) # herda de promoção 
    def__init__(self):
        super().__init__(Nome= Happy hour)
        self.log_acao("happy hour iniciado") # usa mixin

    def calcular_desconto(self, preco):
        desconto = preco * 0.20
        self.log.acao(f"Desconto aplicado de 20%")

    def validar_aplicavel(self, hora):
        aplicavel = 18 <= hora <= 20
        self.log.acao()

    def get_descricao(self):
        return "Happy hour -20%"

    
"""