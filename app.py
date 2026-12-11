"""App Streamlit do Sistema de Gestão de Membros.

Mostra o dashboard (total, por perfil e por cidade) e a tabela de membros.
O seletor de perfil só muda o texto mostrado — não é autenticação de verdade.

Rodar: streamlit run app.py
"""
import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from banco import contar_por_cidade, contar_por_perfil, criar_banco, listar_membros

st.title("Sistema de Gestão de Membros")
st.write("Dashboard e cadastro de membros — projeto de portfólio, em construção.")

# Cria o banco com os dados de exemplo, se ainda não existir
criar_banco()

# Seletor de perfil: só muda o texto, não é login de verdade
perfil = st.selectbox("Perfil de acesso", ["administrador", "diretor"])
if perfil == "administrador":
    st.write("Você está vendo como **administrador**: pode ver todos os membros e os números do dashboard.")
else:
    st.write("Você está vendo como **diretor**: pode ver o resumo e a tabela de membros.")

membros = listar_membros()
por_perfil = contar_por_perfil()
por_cidade = contar_por_cidade()

st.header("Dashboard")
st.metric("Total de membros", len(membros))

st.subheader("Membros por perfil")
st.dataframe(por_perfil, use_container_width=True)

st.subheader("Membros por cidade")
st.dataframe(por_cidade, use_container_width=True)

st.header("Membros cadastrados")
st.dataframe(membros, use_container_width=True)
