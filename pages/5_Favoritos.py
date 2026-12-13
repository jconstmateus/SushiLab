import streamlit as st

st.title("⭐ Favoritos")

######################### Verifica se sessão já existe, caso contrario, pede para voltar ao menu principal
if 'sessao' not in st.session_state:
    st.error("Sessão não inicializada. Volta à página inicial (main)!")
    st.stop()

if st.session_state.encomenda_finalizada: # se enomenda já foi finalizada
    st.success("Encomenda finalizada! Recarregue a página para uma nova encomenda 🌸")
    st.stop()  # Para para bloquear restante página de aparecer

favoritos = st.session_state.cliente.get_favoritos() # acede aos favoritos através do método dentro de Sessão
menu = st.session_state.sessao.get_menu() # igualmente para aceder ao Menu
lista_favoritos = favoritos.listar() # lista todos os favoritos

if not lista_favoritos: #################### Se ainda não existirem, devolve instruções 
    st.info("Ainda não tem favoritos guardados!")
    st.markdown("**Como guardar favoritos:**")
    st.markdown("1. Criar ou escolher um sushi")
    st.markdown("2. Ir à página **Encomenda**")
    st.markdown("3. Clicar no botão **❤️ Favorito**")
    st.caption("_Nota: PokeBowls não podem ser guardados (produto temporário)_") # Ducktyping não tem clone()!
else:
    st.subheader(f"Tens {len(lista_favoritos)} favorito(s)🎏")
    
    ####################  Mostrar cada favorito enumerados
    for i, fav in enumerate(lista_favoritos, 1):
        with st.container():
            col1, col2, col3 = st.columns([3, 1, 1])
            
            with col1:
                st.markdown(f"{i}. {fav.nome}") # i incrementa até o nº de elementos exsitentes
                st.caption(fav.get_descricao()) # Obtem a descricao de cada atraves do metodo
            
            with col2:
                preco = fav.calcular_preco(menu) # calcula preço individual com método calular_preço
                st.metric("Preço", f"{preco:.2f}€")
            
            with col3:
                if st.button(
                    "Reencomendar",
                    key=f"reenc_{i}",
                    use_container_width=True,
                    type="primary"
                    ):

                    novo_sushi = st.session_state.sessao.reencomendar_favorito(fav) # sessão encarrega-se de realizar o processo de verif + reencomendar
                
                    if novo_sushi:  
                        st.success(f"{fav.nome} reencomendado!")
                    else: 
                        st.error("Stock insuficiente!")

######################################### LOGGING 

with st.sidebar:
    st.divider()
    st.subheader("Hitórico da sessão:")
    
    if 'logs_global' in st.session_state and st.session_state.logs_global:  # Utiliza logs de LogMixin
        for log in st.session_state.logs_global:
                st.caption(log) # imprime cada log
    else:
        st.caption("_Sem atividade_")
