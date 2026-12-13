import streamlit as st

st.title("🍱Criar Sushi Personalizado")
st.caption("Faça a sua receita - 2x peças")
##################################################

# Verifica se sessão já existe, caso contrario, pede para voltar ao menu principal
if 'sessao' not in st.session_state:
    st.error("Sessão não inicializada. Volte à página inicial (main)!")
    st.stop()

if st.session_state.encomenda_finalizada: # se enomenda já foi finalizada
    st.success("Encomenda finalizada! Recarregue a página para uma nova encomenda 🌸")
    st.stop()  # Para para bloquear restante página de aparecer

# Obter ingredientes a partir da classe Menu
menu = st.session_state.sessao.get_menu()
ingredientes = menu.get_ingredientes()

###################################################### Recolha ingredientes (1 - protienas)

# Header
st.subheader("Escolhe os ingredientes")

col1, col2 = st.columns([1, 2])  # formato biblioteca, cria duas colunas
with col1:
    st.image("images/proteina.png", use_container_width=True)  # primeira com imagem

with col2:  # max_selections=2 aplica RegraQuantidade via UI
    proteinas_disponiveis = [
        ing for ing in ingredientes["proteinas"].keys()
        if menu.get_stock(ing) > 0
    ]
    proteinas = st.multiselect(
        "Proteínas (máx 2):",
        options=proteinas_disponiveis,
        max_selections=2,
        help="Escolhe até 2 proteínas"
    )
st.divider()

#################################################### Repete para vegetais

col1, col2 = st.columns([1, 2])  
with col1:
    st.image("images/vegetal.png", use_container_width=True)

with col2:
    vegetais_disponiveis = [
        ing for ing in ingredientes["vegetais"].keys()
        if menu.get_stock(ing) > 0
    ]
    vegetais = st.multiselect(
        "Vegetais (máx 2):",
        options=vegetais_disponiveis,
        max_selections=2,
        help="Escolhe até 2 vegetais"
    )
st.divider()

#################################################### Repete para cobertura 

col1, col2 = st.columns([1, 2])  
with col1:
    st.image("images/cobertura.png", use_container_width=True)

with col2:
    coberturas_disponiveis = [
        ing for ing in ingredientes["coberturas"].keys()
        if menu.get_stock(ing) > 0
    ]
    cobertura = st.selectbox(
        "Cobertura:",
        options=["Nenhuma"] + coberturas_disponiveis
    )
st.divider()

#################################################### Repete para fritura, com checkbox

if cobertura != "Nenhuma": # RegraFritura: fritura exige cobertura
    frito = st.checkbox("🔥 Fritar sushi?") # biblioteca -> fritar TRUE
else:
    st.warning("Para fritar, introduza uma cobertura!")
    frito = False # mantem frito como False

##################################################### Mostrar escolhas
if proteinas or vegetais or cobertura: # se tiverem algum elemento
    st.divider()
    st.subheader("Lista de ingredientes escolhidos:")
    
    preview = [] # declara lista vazia, para preencher com:
    if proteinas:
        preview.append(f"\nProteínas: {', '.join(proteinas)}") 
    if vegetais:
        preview.append(f"\nVegetais: {', '.join(vegetais)}")
    if cobertura != "Nenhuma":
        preview.append(f"\nCobertura: {cobertura}")
    if frito:
        preview.append("\nFrito")
    
    st.markdown(" \n ".join(preview))

######################## Cria SushiPersonalizado via Sessao → valida (ABC+Stock) → adiciona Encomenda
st.divider()
col1, col2 = st.columns([2, 1])

with col1: # Botão ENCOMENDAR (action principal)
    if st.button("✓ ENCOMENDAR", type="primary", use_container_width=True): # se botão streamlit for pressionado
            cobert_final = None if cobertura == "Nenhuma" else cobertura
            sushi = st.session_state.sessao.criar_personalizado( # chama metodo de criar_personalizado da sessão
                proteinas, # envia os atributos pré-filtrados pelo streamlit e ABC Sushi implementa todos os seus métodos
                vegetais,
                cobert_final,
                frito
            )
            
            if sushi: # se Sushi criado, chamada do método de sessão de adicionar a encomenda
                st.session_state.sessao.adicionar_a_encomenda(sushi)
                st.success(f"{sushi.nome} adicionado à encomenda!") # sushi.nome vem de SushiPersonalizado!
                
                # mostrar preço
                preco = sushi.calcular_preco(menu) #Sushi ABC chama o seu método de calcular_preço
                st.info(f"Preço: {preco:.2f}€")
            else:
                st.error("Não foi possível criar o sushi. Verifique o stock ou regras!") # Erro

with col2:
    if st.button("Limpar", use_container_width=True):
        st.rerun() # biblioteca limpa toda a página

######################################### LOGGING 

with st.sidebar:
    st.divider()
    st.subheader("Hitórico da sessão:")
    
    if 'logs_global' in st.session_state and st.session_state.logs_global:  # Utiliza logs de LogMixin
        for log in st.session_state.logs_global:
                st.caption(log) #imprime cada log
    else:
        st.caption("_Sem atividade_")
