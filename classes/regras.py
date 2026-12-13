from abc import ABC, abstractmethod

class Regras(ABC):
    # Contrato abstrato ABC a herdar
    @abstractmethod
    def validar_regras(self, sushi, menu): pass


class RegraQuantidade(Regras): # Verifica limite quantidade 
    def validar_regras(self, sushi, menu):
        if len(sushi.proteinas) > 2 or len(sushi.vegetais) > 2:
            print(f"Erro Quantidade: Sushi {sushi.nome} tem ingredientes em excesso.")
            return False
        return True


class RegraFritura(Regras):  # Verifica fritura apenas com alguma cobertura
    def validar_regras(self, sushi, menu):
        if hasattr(sushi, '_frito') and sushi._frito and not sushi.cobertura:
            print(f"Erro Fritura: Sushi {sushi.nome} frito sem cobertura.")
            return False
        return True


class RegraExistenciaIngrediente(Regras): # Verifica se ingrediente existe no Menu
    def validar_regras(self, sushi, menu):
        ing = menu.get_ingredientes()
        if any(p not in ing["proteinas"] for p in sushi.proteinas) \
                or any(v not in ing["vegetais"] for v in sushi.vegetais) \
                or (sushi.cobertura and sushi.cobertura not in ing["coberturas"]):
            print(f"Erro Ingredientes: Sushi {sushi.nome} contém ingredientes não existentes no Menu.")
            return False
        return True