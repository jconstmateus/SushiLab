import streamlit as st

st.title("🍚 PokeBowl")
st.caption("Produto da semana")

# Verifica se sessão já existe, caso contrario, pede para voltar ao menu principal
if 'sessao' not in st.session_state:
    st.error("Sessão não inicializada. Volte à página inicial (main)!")
    st.stop()

if st.session_state.encomenda_finalizada: # se enomenda já foi finalizada
    st.success("Encomenda finalizada! Recarregue a página para uma nova encomenda 🌸")
    st.stop()  # Para para bloquear restante página de aparecer
    
menu = st.session_state.sessao.get_menu() #Obter os itens do menu

############################### Filtrar só PokeBowls, excluir produtos fixos como SushiFixo
pokebowls = {
    nome: info 
    for nome, info in menu._receitas.items() 
    if nome.startswith("PokeBowl")
}

st.subheader("Escolhe o teu PokeBowl")

############################## Mostrar receitas disponíveis
for nome, info in pokebowls.items(): # Para a quantidade de receitas existentes através da classe Menu
    with st.container():
        col1, col2, col3 = st.columns([3, 1, 1])
        
        with col1: # primeira coluna: nome, descrição que vai buscar a classe Menu
            st.markdown(f"{nome}")
            st.caption(info["descricao"])
        
        with col2: # segunda coluna, obteve o stock atraves da classe Menu
            stock = menu.get_stock(nome)
            if stock > 0:
                st.success(f"Stock: {stock}")
            else:
                st.error("Esgotado")
        
        with col3: # terceira coluna, obteve o preço atraves da classe Menu
            st.metric("Preço", f"{info['preco']:.2f}€")
        
        # botão de encomenda
        if stock > 0: # se stock positivo, botão disponível
            if st.button(
                f"✓ Encomendar",
                key=f"poke_{nome}",
                use_container_width=True,
                type="primary"
            ):
                pokebowl = st.session_state.sessao.criar_pokebowl(nome) # envia o aributo do nome para Sessao criar Pokebowl
                
                if pokebowl:
                    st.session_state.sessao.adicionar_a_encomenda(pokebowl) # se criado, sessão pode adicionar a encomenda
                    st.success(f"{nome} adicionado à encomenda!")
                    st.rerun() # reinicia processo para atualizar Stock
                else:
                    st.error("Não foi possível criar o PokeBowl!")
        else:
            st.button( # se stock negativo deve informar
                "Esgotado",
                key=f"poke_disabled_{nome}", # botão inutilizavel
                disabled=True,
                use_container_width=True
            )
        
        st.divider()

######################################### LOGGING 

with st.sidebar:
    st.divider()
    st.subheader("Hitórico da sessão:")
    
    if 'logs_global' in st.session_state and st.session_state.logs_global:  # Utiliza logs de LogMixin
        for log in st.session_state.logs_global:
                st.caption(log) # imprime cada log
    else:
        st.caption("_Sem atividade_")
