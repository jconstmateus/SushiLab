from classes.menu import Menu
from classes.regras import RegraQuantidade, RegraFritura, RegraExistenciaIngrediente
from classes.sushi import SushiPersonalizado, SushiFixo
from classes.pokebowl import PokeBowl
from classes.mixins import LogMixin, ValidacaoStockMixin
from collections import Counter # Biblioteca extra para contagem de ingredientes

class Sessao(LogMixin, ValidacaoStockMixin): # classe orquestradora , usa mixin de logging
    def __init__(self, cliente): # inicializar as classes
        super().__init__(logger_name="Sessao") # Inicializa sua identificação para LogMixin
        self._cliente = cliente
        self._menu = Menu()
        self._regras = [
            RegraQuantidade(),
            RegraFritura(),
            RegraExistenciaIngrediente()
        ]
    
    def get_menu(self):
        return self._menu

    def get_regras(self):
        return self._regras

    def get_cliente(self):
        return self._cliente

#############################################################

    # Criar Sushi Personalizado (SUSHI ABC)
    def criar_personalizado(self, prot, veg, cobert, frito=False):
        sushi = SushiPersonalizado(prot, veg, cobert, frito) # cria instancia com atributos adquiridos 
        
        if sushi.validar_sushi(self._regras, self._menu): # ABC Regras + ValidacaoStockMixin
            ingredientes = prot + veg
            if cobert:
                ingredientes.append(cobert)
            
            contagem = Counter(ingredientes) # Conta duplicados (ex: 2x atum)
            for item, qtd in contagem.items():
                self._menu.consumir_stock(item, qtd) # Decrementa stock por quantidade
                self.log_acao(f"Stock consumido: {item} (qtd={qtd})")
            
            return sushi
        return None

#############################################################

    # Criar Sushi Fixo (SUSHI ABC)
    def criar_fixo(self, nome):
        receita = self._menu.get_receita(nome) # Obtem a receita associada ao nome no Menu
        if receita:
            sushi = SushiFixo(nome, receita) # Cria instancia
            
            if sushi.validar_sushi(self._regras, self._menu):
                self._menu.consumir_stock(nome, quantidade=1)
                self.log_acao(f"Stock consumido: {nome}")
                return sushi
        return None

#############################################################

    # Criar Pokebowl (Duck typing)
    def criar_pokebowl(self, nome):
        receita = self._menu.get_receita(nome)
        if receita:
            pokebowl = PokeBowl(nome, receita)
            
            if pokebowl.validar_produto(self._menu):
                self._menu.consumir_stock(nome, quantidade=1)
                self.log_acao(f"Stock consumido: {nome}")
                return pokebowl
        return None

#############################################################

    def adicionar_a_encomenda(self, produto): # Adiciona produto à encomenda (SRP: separação criar/adicionar)- usado pela Streamlit
        if produto:
            self._cliente.get_encomenda().adicionar_sushi(produto)
            self.log_acao(f"Adicionado à encomenda: {produto.nome}")

############################################################

    def reencomendar_favorito(self, sushi_favorito): # Reencomenda favorito a partir de clone(), e deve validar stock
        self.log_acao(f"Reencomendando favorito: {sushi_favorito.nome}")
    
        novo_sushi = sushi_favorito.clone()
    
        if isinstance(novo_sushi, SushiFixo): # Verifica tipo de sushi - se suhifixo deve validar stock apenas por NOME
            if not self.validar_stock(self._menu, novo_sushi.nome, quantidade=1): # se stock não validado
                self.log_acao("Reencomenda rejeitada (stock insuficiente)")
                return None 

            self._menu.consumir_stock(novo_sushi.nome, quantidade=1) # Consome stock por nome se stock valido
    
        else:  # se for SushiPersonalizado - valida stock por ingredientes
            ingredientes = novo_sushi.proteinas + novo_sushi.vegetais
            if novo_sushi.cobertura:
                ingredientes.append(novo_sushi.cobertura)
        
            contagem = Counter(ingredientes) # conta ing e conta duplicados
        
            for item, qtd in contagem.items(): # Valida cada ingrediente
                if not self.validar_stock(self._menu, item, qtd):
                    self.log_acao("Reencomenda rejeitada (stock insuficiente)")
                    return None
        
            for item, qtd in contagem.items(): # Consome stock por ingredientes
                self._menu.consumir_stock(item, qtd)
    
        self.adicionar_a_encomenda(novo_sushi)
        return novo_sushi

########################################################################