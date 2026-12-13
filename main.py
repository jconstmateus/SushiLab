import streamlit as st
from classes.cliente import Cliente
from classes.sessao import Sessao
from classes.sushi import Sushi

# Configuração visual da página
st.set_page_config(
    page_title="🍣 SushiLab",
    layout="wide"
)

Sushi._contador = 0 # Força reinicialização do contador de Sushi (Bug de persistência na cache)

################################ Inicialização do session_state (so corre 1x)
if 'cliente' not in st.session_state:
    st.session_state.cliente = Cliente() # Persiste entre páginas

if 'sessao' not in st.session_state:
    st.session_state.sessao = Sessao(st.session_state.cliente) # Persiste entre páginas

if 'logs_global' not in st.session_state:  # Inicializa log para a sessão
    st.session_state.logs_global = []

if 'encomenda_finalizada' not in st.session_state: # Determina quando termina a sessão
    st.session_state.encomenda_finalizada = False

if st.session_state.encomenda_finalizada: # se encomenda já foi finalizada
    st.success("Encomenda finalizada! Recarregue a página para uma nova encomenda 🌸")

########################## Header visual
col1, col2 = st.columns([3, 1]) # formato da biblioteca

with col1:
    st.title("🍣 Bem-vindo ao SushiLab!")

with col2:
    st.image("images/logo.png", width=150)

########################  Instruções
with st.expander("Para testar o projeto:", expanded=True): # formato da biblioteca
    st.markdown("""
    1. Criar/Adicionar Sushi Personalizado (ABC) - Criação de Sushi Personalizado

    3. Adicionar Sushi Fixo (ABC) - Criação de Sushi com receitas fixas no Menu

    2. Adcionar Pokebowl (Ducktyping) - Criação de Pokebowl com receitas fixas no Menu

    4. Encomenda - Visualizar o pedido e adicionar Favoritos

    5. Favoritos - Visualizar os favoritos e reencomendar
    
    6. Terminar/Encomenda - Terminar encomenda e download recibo -> bloqueio das páginas até recarregar página.""")

####################  Estatisticas da sessão
col1, col2, col3 = st.columns(3)

with col1: # Peças encomendadas com variavel total_encomeda
    total_encomenda = len(st.session_state.cliente.get_encomenda().listar()) # atraves do get_encomenda das classes Sessao e Cliente
    st.metric("🛒 Itens na encomenda", total_encomenda) # função da biblioteca

with col2: # Peças nos favoritos com variavel total_favoritos
    total_favoritos = len(st.session_state.cliente.get_favoritos().listar()) # atraves do get_favoritos das classes Sessao e Cliente
    st.metric("⭐ Favoritos guardados", total_favoritos)

with col3: # Calculo total das peças com variavel preco_total
    preco_total = st.session_state.cliente.get_encomenda().calcular_total( # atraves do get_encomenda e calcular total das classes Sessao, Cliente e Encomenda
        st.session_state.sessao.get_menu() # calcular_total necessita de get_menu()
    )
    st.metric("💰 Total encomenda", f"{preco_total:.2f}€") # função da biblioteca
