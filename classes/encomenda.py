class Encomenda:
    def __init__(self):
        self._sushis = [] # Lista vazia inicialmente

    def adicionar_sushi(self, s): # Preenchimento
        self._sushis.append(s)

    def listar(self):
        return self._sushis

    def calcular_total(self, menu): # Adiciona o preço de todos os itens com método calcular_preço 
        return sum(s.calcular_preco(menu) for s in self._sushis)