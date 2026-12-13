from classes.mixins import LogMixin, ValidacaoStockMixin

class PokeBowl(LogMixin, ValidacaoStockMixin): # MRO - Duck Typing de produto temporário 
    
    def __init__(self, nome, receita):
        self._nome = nome
        self._preco_fixo = receita["preco"] 
        self._desc = receita["descricao"]
        
        super().__init__(logger_name="PokeBowl") 
        self.log_acao(f"PokeBowl criado: {nome}") # Uso LogMixin
    
    @property  # Métodos devolvidos como atributos, por segurança
    def nome(self):
        return self._nome
    
    def validar_produto(self, menu):
        self.log_acao("Iniciando validação PokeBowl")
        
        valido_stock = self.validar_stock(menu, self._nome, quantidade=1) # Us ValidacaoStockMixin
        
        resultado = valido_stock
        self.log_acao(f"Validação: {'✓ OK' if resultado else '✗ FALHOU'}")
        
        return resultado
    
    def calcular_preco(self, menu): # Duck typing - preço fixo como SushiFixo.
        return self._preco_fixo
    
    def get_descricao(self): # Duck typing - descrição fixa.
        return f"{self._nome}: {self._desc}"

# NAO TEM METODO DE CLONE() ! Não pode ser colocado nos favoritos. Não herda ABC. 