Projeto académico

Licenciatura em Engenharia Informática
Universidade Aberta
UC: 21093 - Programação por Objetos

Docentes: Leonel Morgado & Nelson Russo
Tutores: Paulo Quaresma e Vítor Cavaleiro

Aluno: Jessica Mateus Constantino, Nº: 2400119

Ano Letivo: 2025/26
-----------------------------------------------------------------------------------------------------------------------------

Requisitos:
- Python 3.10+
- Streamlit 

-----------------------------------------------------------------------------------------------------------------------------

Execução: 
- bash

python -m venv venv                    # 1. Criar ambiente virtual se ainda não existir, ou não funcionar corretamente 

venv\Scripts\activate                  # 2. Ativar ambiente para Windows
source venv/bin/activate               # 2. Ativar ambiente para Linux/macOS

pip install streamlit                  # 3. Instalar biblioteca Streamlit 

streamlit run main.py                  # 4. Correr programa, irá abrir uma página no browser

-----------------------------------------------------------------------------------------------------------------------------

SushiLab é um projeto de encomenda de produtos asiaticos num restaurante ficticio, com objetivo de incorporar a possibilidade de produtos fixos, semanais, mas sobretudo a criação de peças de sushi. 

----------------------------------------------------------------------------------------------------------------------------

Objetivos principais:

- Classes Abstratas (ABC): Sushi com contratos obrigatórios
- Composição: Sessão tem Cliente, Menu e Regras, por exemplo
- Mixins: LogMixin, ValidacaoStockMixin, ImportarMenuMixin
- Duck Typing: PokeBowl sem herança Sushi, por exemplo
- Herança Múltipla: SushiPersonalizado(LogMixin, ValidacaoStockMixin, Sushi), por exemplo
- Properties: Encapsulamento com getters read-only
- MRO: Resolução métodos em herança múltipla

-----------------------------------------------------------------------------------------------------------------------------

Estrutura: 
SushiLab/
    main.py                -> Página inicial, inicializa sessão
    menu.json              -> Dados para carregamento menu (ingredientes, receitas, stock)
    images/                -> Banco de imagens para interface
    pages/                 -> Páginas Streamlit
        1_Criar_Sushi.py   -> Permite criar sushi personalizados
        2_Sushis_Fixos.py  -> Permite encomendar receitas fixas de sushi
        3_PokeBowl.py      -> Permite encomendar receitas fixas de pokebowl  
        4_Encomenda.py     -> Permite visualizar encomendar, adicionar favoritos, termina sessão e permite descarregar recibo
        5_Favoritos.py     -> Permite visualizar favoritos, e reencomendar
    classes/               -> Backend estruturado por classe (POO)
        __init__.py        -> Permite inicialização da sessão na biblioteca
        mixins.py          ->LogMixin, ValidacaoStockMixin, ImportarMenuMixin
        sushi.py           -> ABC Sushi, SushiPersonalizado, SushiFixo
        pokebowl.py        -> Duck typing
        regras.py          -> ABC Regras validação
        menu.py            -> Gestão ingredientes/stock
        encomenda.py       -> Métodos/atributos relacionados com encomenda
        favoritos.py       -> Métodos/atributos relacionados com favoritos
        cliente.py         -> Métodos/atributos relacionados com cliente
        sessao.py          -> Classe orquestradora

-----------------------------------------------------------------------------------------------------------------------------

Funcionalidades (com biblioteca):
- Criar sushi personalizado (escolher ingredientes)
- Encomendar sushis fixos (receitas pré-definidas)
- Encomendar PokeBowls
- Guardar sushis favoritos (clone independente)
- Validação dupla camada (UI + backend)
- Gestão stock automática
- Logging completo da sessão
- Download recibo TXT