import json

class LogMixin: # Transversa a vária classes, adiciona logging por objeto criado 
    def __init__(self, logger_name="SushiLab", **kwargs):
        self.logger_name = logger_name
        self._logs = []
        super().__init__(**kwargs) # Recebe qualquer tipo de argumento
    
    def log_acao(self, mensagem):
        log_entry = f"[{self.logger_name}] {mensagem}"
        self._logs.append(log_entry)
        print(log_entry)
        
        # Adaptada para impressão em Streamlit (menos suscetível a bug de cache)
        try:
            import streamlit as st
            if 'logs_global' in st.session_state: # Se existir 
                st.session_state.logs_global.append(log_entry) # Junta-se as log_entry aos logs_global de Streamlit
        except:
            pass  # Sem Streamlit = ignora


class ValidacaoStockMixin: # Transversa a vária classes de produtos, verifica o stock
    def __init__(self, **kwargs): 
        super().__init__(**kwargs) # Recebe qualquer tipo de argumento
    
    def validar_stock(self, menu, item, quantidade=1): # Para cada elemento (seja ingrediente ou nome)
        stock_disponivel = menu.get_stock(item) # Confirma stock em menu
        
        if stock_disponivel < quantidade: # Efeitos de logging e retorno de valores 
            self.log_acao(f"ERRO Stock: '{item}' (precisa {quantidade}, disponível {stock_disponivel})")
            return False
        
        self.log_acao(f"Stock OK: '{item}' ({quantidade}x, disponível {stock_disponivel})")
        return True


class ImportarMenuMixin: # Mixin para importar dados de JSON. Reutilizável em outras classes no futuro.
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs) # Recebe qualquer tipo de argumento
    
    def importar_de_json(self, filepath): # Atualmente, importa apenas de json
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                return json.load(f) # Devolve para carregamento em Menu 

        except FileNotFoundError: # Eventuais erros de carregamento
            print(f"[ImportarMenuMixin] Ficheiro '{filepath}' não encontrado")
            return {}

        except json.JSONDecodeError:
            print(f"[ImportarMenuMixin] JSON inválido em '{filepath}'")
            return {}

# Extensão futura: Classe Promocoes pode usar importar_de_json("promocoes.json")
# para carregar promoções (ex: "2x1 terças", "Happy Hour -30%")