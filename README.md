<p align="center">
  <img src="images/logo.png" alt="SushiLab logo" width="150">
</p>

<h1 align="center">SushiLab</h1>

A small academic project built to practise object-oriented programming: a sushi ordering app with a Streamlit interface.

🚧 **Work in progress.** The code (class names, comments and UI text) is currently written in Portuguese. It is still being maintained and translated to English.

**Live demo:** [add Streamlit Cloud link here]

## About

SushiLab is an ordering app for a fictional Asian restaurant. Customers can build custom sushi from individual ingredients, order set-recipe sushi and poke bowls, save favourites, reorder them and download a receipt at the end of the session.

The focus is not the interface but the design behind it: class hierarchies, mixins, validation rules and how the pieces collaborate.

**Academic context:** Object-Oriented Programming (UC 21093), BSc in Computer Engineering, Universidade Aberta, 2025/26.
Author: Jessica Mateus Constantino

## OOP concepts demonstrated

| Concept | Where |
|---|---|
| Abstract base classes (ABC) | `Sushi` and `Regras` define mandatory contracts |
| Multiple inheritance and MRO | `SushiPersonalizado(LogMixin, ValidacaoStockMixin, Sushi)` |
| Mixins | `LogMixin`, `ValidacaoStockMixin`, `ImportarMenuMixin` |
| Duck typing | `PokeBowl` offers the same interface as `Sushi` without inheriting from it |
| Composition | `Sessao` is made of `Cliente`, `Menu` and the validation rules |
| Properties | Read-only getters protect `id`, `nome`, ingredients |
| Clone pattern | Favourites store independent copies of a sushi |
| Single responsibility | `Sessao` orchestrates, products validate themselves, the UI only displays |

## Features

* Build custom sushi by choosing proteins, vegetables and toppings
* Order set-recipe sushi and poke bowls
* Save favourites (independent clones) and reorder them
* Two layers of validation: preventive in the UI (limits, out-of-stock options hidden) and in the backend (business rules and stock)
* Automatic stock management
* Full session log, shown live in the sidebar
* Receipt download (TXT)
* Menu loaded from `menu.json`, so it can change without touching the code

## How to run

Requirements: Python 3.10+ and Streamlit.

```bash
# 1. Create a virtual environment (if you don't have one yet)
python -m venv venv

# 2. Activate it
venv\Scripts\activate            # Windows
source venv/bin/activate         # Linux / macOS

# 3. Install Streamlit
pip install streamlit

# 4. Run the app (opens in your browser)
streamlit run main.py
```

## Project structure

```
SushiLab/
├── main.py                 Home page, initialises the session
├── menu.json               Menu data (ingredients, recipes, stock)
├── requirements.txt
├── images/                 Interface images
├── pages/                  Streamlit pages
│   ├── 1_Criar_Sushi.py    Build custom sushi
│   ├── 2_Sushis_Fixos.py   Order set-recipe sushi
│   ├── 3_PokeBowl.py       Order poke bowls
│   ├── 4_Encomenda.py      Order summary, favourites, checkout and receipt
│   └── 5_Favoritos.py      View and reorder favourites
└── classes/                Backend (OOP)
    ├── mixins.py           LogMixin, ValidacaoStockMixin, ImportarMenuMixin
    ├── sushi.py            ABC Sushi, SushiPersonalizado, SushiFixo
    ├── pokebowl.py         PokeBowl (duck typing)
    ├── regras.py           ABC Regras (validation rules)
    ├── menu.py             Ingredients, recipes and stock
    ├── encomenda.py        Order
    ├── favoritos.py        Favourites
    ├── cliente.py          Customer
    └── sessao.py           Orchestrator
```

## Known limitations

* Data lives in the session only: reloading the page resets stock, order and favourites (no database yet)
* Favourites cannot be removed
* Images are generic per category, not per ingredient

## Possible next steps

* Translate code and comments to English
* Remove items from favourites
* Persist data (SQLite or JSON)
* Alternative menus (e.g. weekend, night) loaded through `ImportarMenuMixin`
* Admin dashboard with sales and stock charts