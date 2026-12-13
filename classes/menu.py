from classes.mixins import ImportarMenuMixin
import os # Para carregar json

class Menu(ImportarMenuMixin): # Utiliza Mixin de Importar Menu
    def __init__(self):
        super().__init__() 

        dados = self.importar_de_json("menu.json")
        self._ingredientes = dados["ingredientes"]
        self._receitas = dados["receitas"]
        self._stock = dados["stock"]
    
    def get_stock(self, item):
        return self._stock.get(item, 0)
    
    def consumir_stock(self, item, quantidade=1):
        if item in self._stock:
            self._stock[item] -= quantidade
            print(f"  [Menu] Stock consumido: {item} ({self._stock[item]+quantidade} → {self._stock[item]})")
            return True
        return False
    
    def get_preco(self, ing):
        for grupo in self._ingredientes.values():
            if ing in grupo:
                return grupo[ing]
        return 0
    
    def get_receita(self, nome):
        # EfG-Q3b
        # return self._receitas.copy() # NOVO METODO COM ATRIBUTO PROTEGIDO
        return self._receitas.get(nome, {})
    
    def get_ingredientes(self):
        return self._ingredientes