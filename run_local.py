"""Sistema de Gestão de Membros - versão no terminal.

Faz o mesmo que o dashboard do app.py, sem precisar do Streamlit:
cria o banco, carrega o CSV e imprime os números do dashboard.

Rodar: python run_local.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from banco import contar_por_cidade, contar_por_perfil, criar_banco, listar_membros

total = criar_banco()
print(f"Banco criado com {total} membros.")

membros = listar_membros()
print(f"\nTotal de membros: {len(membros)}")

print("\nMembros por perfil:")
print(contar_por_perfil().to_string(index=False))

print("\nMembros por cidade:")
print(contar_por_cidade().to_string(index=False))

print("\nMembros cadastrados:")
print(membros.to_string(index=False))
