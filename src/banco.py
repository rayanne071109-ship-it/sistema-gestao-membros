"""Banco de dados do Sistema de Gestão de Membros.

Cria um banco SQLite, carrega o CSV de exemplo e tem funções
para listar membros e contar por perfil e por cidade.

Usa só sqlite3 (biblioteca padrão do Python) e pandas.
"""
import sqlite3
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent.parent
CAMINHO_CSV = BASE / "data" / "membros_exemplo.csv"
CAMINHO_BANCO = BASE / "membros.db"


def criar_banco(caminho_csv=CAMINHO_CSV, caminho_banco=CAMINHO_BANCO):
    """Cria a tabela membros e carrega os dados do CSV."""
    df = pd.read_csv(caminho_csv)
    conexao = sqlite3.connect(caminho_banco)
    df.to_sql("membros", conexao, if_exists="replace", index=False)
    conexao.close()
    return len(df)


def listar_membros(caminho_banco=CAMINHO_BANCO):
    """Devolve todos os membros, ordenados por nome."""
    conexao = sqlite3.connect(caminho_banco)
    df = pd.read_sql("SELECT * FROM membros ORDER BY nome", conexao)
    conexao.close()
    return df


def contar_por_perfil(caminho_banco=CAMINHO_BANCO):
    """Devolve a quantidade de membros por perfil."""
    conexao = sqlite3.connect(caminho_banco)
    df = pd.read_sql(
        "SELECT perfil, COUNT(*) AS total FROM membros GROUP BY perfil",
        conexao,
    )
    conexao.close()
    return df


def contar_por_cidade(caminho_banco=CAMINHO_BANCO):
    """Devolve a quantidade de membros por cidade."""
    conexao = sqlite3.connect(caminho_banco)
    df = pd.read_sql(
        "SELECT cidade, COUNT(*) AS total FROM membros GROUP BY cidade",
        conexao,
    )
    conexao.close()
    return df


if __name__ == "__main__":
    total = criar_banco()
    print(f"Banco criado com {total} membros.")
