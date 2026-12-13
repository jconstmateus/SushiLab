import streamlit as st

st.title("🍣 Sushis - Receitas")
st.caption("Receitas clássicas do menu - 4x peças")

############################### Verifica se sessão já existe, caso contrario, pede para voltar ao menu principal
if 'sessao' not in st.session_state:
    st.error("Sessão não inicializada. Volte à página inicial (main)!")
    st.stop()

if st.session_state.encomenda_finalizada: # se enomenda já foi finalizada
    st.success("Encomenda finalizada! Recarregue a página para uma nova encomenda 🌸")
    st.stop()  # Para para bloquear restante página de aparecer

menu = st.session_state.sessao.get_menu() # Obter receitas a partir da classe Menu

########################################### Filtrar só Sushis (excluir PokeBowls)
sushis_fixos = {
    nome: info 
    for nome, info in menu._receitas.items() # retira toda a informação necessária das receitas 
    if not nome.startswith("PokeBowl")
}

# EfG-Q3b  - nao implementado para evitar bug
# sushis_fixos = {
#        nome:info
#       for nome, info in menu.get_receitas().items() # ALTERCAO: getter publico 
#       if not nome.startswith("Pokebowl") }
#

########################################### Mostrar receitas disponiveis
for nome, info in sushis_fixos.items(): # Para a quantidade de receitas existentes através da classe Menu
    with st.container():
        col1, col2, col3 = st.columns([3, 1, 1]) 
        
        with col1: # primeira coluna: nome, descrição que vai buscar a Menu
            st.markdown(f"{nome}") 
            st.caption(info["descricao"]) 

        # Mostrar ingredientes listados
            detalhes = []
            if "proteinas" in info and info["proteinas"]:
                detalhes.append(f"🐟{', '.join(info['proteinas'])}")
            if "vegetais" in info and info["vegetais"]:
                detalhes.append(f"🫛{', '.join(info['vegetais'])}")
            if info.get("cobertura"):
                detalhes.append(f"🥬{info['cobertura']}")
            if info.get("frito"):
                detalhes.append("🔥Frito")
            
            if detalhes:
                st.caption(" • ".join(detalhes))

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
                key=f"sushi_{nome}", 
                use_container_width=True,
                type="primary"
            ):
                sushi = st.session_state.sessao.criar_fixo(nome) # envia o aributo do nome para Sessao criar SushiFixo
                
                if sushi:
                    st.session_state.sessao.adicionar_a_encomenda(sushi) # se criado, sessão pode adicionar a encomenda
                    st.rerun() # reinicia processo para atualizar Stock
                    st.success(f"{nome} adicionado à encomenda!")
                else:
                    st.error("Não foi possível encomendar o sushi!")
        else:
            st.button( # se stock negativo deve informar
                "Esgotado",
                key=f"sushi_disabled_{nome}", # botão inutilizavel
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
