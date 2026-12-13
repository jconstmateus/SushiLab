import streamlit as st

st.title("🛒 Encomenda")

################################ Verifica se sessão já existe, caso contrario, pede para voltar ao menu principal
if 'sessao' not in st.session_state:
    st.error("Sessão não inicializada. Volte à página inicial (main)!")
    st.stop()

if st.session_state.encomenda_finalizada: # se enomenda já foi finalizada
    st.success("Encomenda finalizada! Recarregue a página para uma nova encomenda 🌸")
    st.stop()  # Para para bloquear restante página de aparecer

############################# Obter encomenda a partir de Sessão, e ingredientes a partir de Menu
encomenda = st.session_state.cliente.get_encomenda() 
menu = st.session_state.sessao.get_menu()

itens = encomenda.listar() # Lista itens da encomenda

if not itens:
    st.info("A sua encomenda está vazia!")
    st.markdown("Use o menu lateral para criar sushis ou escolher receitas!")

else: # Se ja existir elementos na encomenda
    st.subheader(f"Tens {len(itens)} item(ns) na encomenda")
    
    # Mostrar cada item
    for i, item in enumerate(itens, 1):
        with st.container():
            col1, col2, col3 = st.columns([3, 1, 1])
            
            with col1:
                st.markdown(f"{i}. {item.nome}") # i incrementa até o nº de elementos exsitentes
                st.caption(item.get_descricao()) # Obtem a descricao de cada atraves do metodo
                
                # Indica se é Sushi ou PokeBowl
                tipo = "🍣 Sushi" if hasattr(item, 'clone') else "🍚 PokeBowl" # Duck typing (PokeBowl) vs SushiABC c/ herança clone
                st.caption(tipo) # proveniente da biblioteca
            
            with col2:
                preco = item.calcular_preco(menu) # calcula preço individual com método calular_preço
                st.metric("Preço", f"{preco:.2f}€")
            
            with col3:
                # Botão favorito (só para Sushi ABC)
                if hasattr(item, 'clone'):
                    if st.button("❤️ Favorito", key=f"fav_{i}"): # Se for pressionado 
                        st.session_state.cliente.get_favoritos().adicionar(item) # favoritos.adicionar() clona Sushi (novo ID independente)
                        st.success(f"{item.nome} guardado nos favoritos!") 
            
            st.divider()
    
    st.divider()
    total = encomenda.calcular_total(menu) # Soma calcular_preco() de todos itens
    
    col1, col2 = st.columns([2, 1]) # apresenta resultado
    
    with col1:
        st.markdown("### 💰 Total da Encomenda") 
    
    with col2:
        st.markdown(f"### {total:.2f}€")
    
    ######################       Botão finalizar
    st.divider()
    
    if st.button("✓ FINALIZAR ENCOMENDA/TERMINAR SESSÃO", type="primary", use_container_width=True):
        st.session_state.encomenda_finalizada = True # Finaliza para bloquear todas as páginas

        recibo = "SUSHILAB - RECIBO\n\n"
        recibo += "ITENS ENCOMENDADOS:\n"
    
        for i, item in enumerate(itens, 1): # iteração para adicionar cada item e seu preço associado
            preco_item = item.calcular_preco(menu)
            recibo += f"{i}. {item.nome} - {preco_item:.2f}€\n"
    
        recibo += f"\nTOTAL: {total:.2f}€\n\n" # apresentação do valor total
        
        recibo += "LOGS DA SESSAO:\n"
        if 'logs_global' in st.session_state: # Apresentação dos logs se existirem 
            for log in st.session_state.logs_global:
                recibo += f"{log}\n"
    
        st.download_button( # botão de download para descarregar recibo em formato .txt
            label="Download Recibo",
            data=recibo,
            file_name="recibo_sushilab.txt",
            mime="text/plain",
            use_container_width=True
        )

        st.success("Encomenda finalizada! Recarregue a página para uma nova encomenda 🌸")
        st.stop()

######################################### LOGGING 

with st.sidebar:
    st.divider()
    st.subheader("Hitórico da sessão:")
    
    if 'logs_global' in st.session_state and st.session_state.logs_global:  # Utiliza logs de LogMixin
        for log in st.session_state.logs_global:
                st.caption(log) # imprime cada log
    else:
        st.caption("_Sem atividade_")
