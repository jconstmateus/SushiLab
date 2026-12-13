from abc import ABC, abstractmethod
from classes.mixins import LogMixin, ValidacaoStockMixin
from collections import Counter

class Sushi(ABC): 
    _contador = 0 # reset contador para 0, para cada sessão
    
    def __init__(self, nome=None):
        Sushi._contador += 1
        self._id = Sushi._contador
        self._nome = nome
        
###########################

   # Contratos abstratos ABC a herdar
    @abstractmethod
    def calcular_preco(self, menu): pass

    @abstractmethod
    def validar_sushi(self, regras, menu): pass

    @abstractmethod
    def clone(self): pass

    @abstractmethod
    def get_descricao(self): pass
##########################################

    # Métodos devolvidos como atributos, por segurnaça
    @property
    def id(self): return self._id

    @property
    def nome(self): return self._nome

    @property
    def proteinas(self): return getattr(self, '_prot', [])

    @property
    def vegetais(self): return getattr(self, '_veg', [])

    @property
    def cobertura(self): return getattr(self, '_cobert', None)

#########################################################################

class SushiPersonalizado(LogMixin, ValidacaoStockMixin, Sushi): # MRO
    def __init__(self, prot, veg, cobert, frito=False):
        super().__init__(
            logger_name="SushiPersonalizado", # atributo para LogMixin
            nome=None
        )
        
        self._prot = prot if isinstance(prot, list) else [prot] # Normaliza para lista
        self._veg = veg if isinstance(veg, list) else [veg]
        self._cobert = cobert
        self._frito = frito
        
        self.log_acao(f"Criado: {self.get_descricao()}") # envia log para LogMixin
    
    @property
    def nome(self):
        return f"Sushi #{self._id}"
    
    def validar_sushi(self, regras, menu):
        self.log_acao("Iniciando validação") # envia log para LogMixin
        
        # Valida regras ABC
        valido_abc = all(r.validar_regras(self, menu) for r in regras)
        
        # Valida stock com quantidades com ValidacaoStockMixin
        ingredientes = self._prot + self._veg
        if self._cobert:
            ingredientes.append(self._cobert)
        
        contagem = Counter(ingredientes)
        
        valido_stock = all(
            self.validar_stock(menu, item, qtd)
            for item, qtd in contagem.items()
        )
        
        resultado = valido_abc and valido_stock # Verifica Mixin + Regras ABC
        self.log_acao(f"Validação: {'OK' if resultado else 'FALHOU'}") # envia log para LogMixin
        
        return resultado
    
    def calcular_preco(self, menu): # Calculo por peças individuais , pelo preço do Menu
        total = sum(menu.get_preco(i) for i in self._prot + self._veg)
        total += menu.get_preco(self._cobert) if self._cobert else 0
        total += 0.20 if self._frito else 0
        return round(total, 2)
    
    def clone(self): # Método para clonar independentemente para Favoritos
        return SushiPersonalizado(
            list(self._prot),
            list(self._veg),
            self._cobert,
            self._frito
        )
    
    def get_descricao(self): # Obtenção de descrição a partir dos ingredientes 
        cob = self._cobert if self._cobert else "sem cobertura"
        frit = "frito" if self._frito else "não frito"
        return f"{self.nome}: {', '.join(self._prot)}; {', '.join(self._veg)}; {cob}; {frit}"

#########################################################################

class SushiFixo(LogMixin, ValidacaoStockMixin, Sushi): # MRO
    def __init__(self, nome, receita):
        super().__init__(
            logger_name="SushiFixo",
            nome=nome
        )
        
        self._preco_fixo = receita["preco"] # difere de SushiPersonalizado - é direto
        self._desc = receita["descricao"] # difere de SushiPersonalizado - é direto
        self._prot = receita.get("proteinas", [])
        self._veg = receita.get("vegetais", [])
        self._cobert = receita.get("cobertura", None)
        self._frito = receita.get("frito", False)
        
        self.log_acao(f"Sushi fixo criado: {nome}")
    
    def validar_sushi(self, regras, menu): # difere de SushiPersonalizado - é direto
        self.log_acao("Iniciando validação receita")
        
        valido_abc = all(r.validar_regras(self, menu) for r in regras)
        valido_stock = self.validar_stock(menu, self._nome, quantidade=1)
        
        resultado = valido_abc and valido_stock
        self.log_acao(f"Validação: {'✓ OK' if resultado else '✗ FALHOU'}")
        
        return resultado
    
    def calcular_preco(self, menu): # difere de SushiPersonalizado - é direto
        return self._preco_fixo
    
    def clone(self): 
        receita = {
            "preco": self._preco_fixo,
            "descricao": self._desc,
            "proteinas": self._prot,
            "vegetais": self._veg,
            "cobertura": self._cobert,
            "frito": self._frito
        }
        return SushiFixo(self._nome, receita)
    
    def get_descricao(self):
        return f"{self._nome}: {self._desc}" # difere de SushiPersonalizado - é direto
