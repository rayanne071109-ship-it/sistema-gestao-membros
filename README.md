# Sistema de Gestão de Membros — Dashboard e Cadastro

Sistema simples de cadastro de membros com dashboard analítico, feito como projeto de portfólio.

**O que ele faz:** cadastra membros (com foto e endereço), guarda os dados em um banco SQLite, e mostra um dashboard com total de membros, quantidade por perfil e por cidade.

## Funcionalidades

- **Cadastro:** nome, e-mail, cidade, endereço, perfil e data de cadastro
- **Dashboard:** total de membros, membros por perfil e membros por cidade
- **Perfis de acesso:** administrador e diretor — no app, o seletor de perfil só muda o que é mostrado em texto (não é autenticação de verdade)

## Stack

- Python, SQL, Streamlit
- SQLite (banco de dados local, sem servidor)
- pandas (para ler os dados e montar as contagens)

## Estrutura

```
sistema-gestao-membros/
├── README.md
├── app.py                    # App Streamlit: dashboard + tabela de membros
├── run_local.py              # Mesmos números do dashboard, no terminal
├── requirements.txt
├── .gitignore
├── data/
│   └── membros_exemplo.csv   # 8 membros fictícios, só para exemplo
├── src/
│   └── banco.py              # Cria o banco SQLite e carrega o CSV
└── sql/
    └── consultas.sql         # Consultas do dashboard, em SQL
```

## Como rodar

```bash
pip install -r requirements.txt
streamlit run app.py
```

Para testar sem o Streamlit, no terminal:

```bash
python run_local.py
```

## Dados de exemplo

Os 8 membros em `data/membros_exemplo.csv` são **fictícios**, só para demonstrar o sistema. Não são membros reais.

## Status

Em construção. Próximos passos: formulário de cadastro dentro do app, upload de foto, e busca por nome e cidade.

## Autora

Rayanne da Silva Rosa Fernandes — Engenheira de Dados Júnior
LinkedIn: linkedin.com/in/rayannerosacloud — GitHub: github.com/rayanne071109-ship-it
