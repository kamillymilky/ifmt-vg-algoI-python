"""Funções do gerenciador de contatos (Desafio do Módulo 02)."""
import json
from pathlib import Path

ARQUIVO = Path("contatos.json")


def carregar_contatos():
    if ARQUIVO.exists():
        return json.loads(ARQUIVO.read_text(encoding="utf-8"))
    return {}


def salvar_contatos(contatos):
    ARQUIVO.write_text(
        json.dumps(contatos, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def listar_contatos(contatos):
    if not contatos:
        print("\nSua lista está vazia.")
        return

    print("\n--- Contatos em ordem alfabética ---")
    for nome in sorted(contatos, key=str.casefold):
        print(f"{nome}: {contatos[nome]}")


contatos = carregar_contatos()

while True:
    print("\n1. Adicionar contato")
    print("2. Ver contatos")
    print("3. Remover contato")
    print("4. Sair")

    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        nome = input("Nome: ").strip()
        telefone = input("Telefone: ").strip()

        if nome and telefone:
            contatos[nome] = telefone
            salvar_contatos(contatos)
            print(f"Contato de {nome} salvo!")
        else:
            print("Preencha o nome e o telefone.")

    elif opcao == "2":
        listar_contatos(contatos)

    elif opcao == "3":
        nome = input("Nome do contato que deseja remover: ").strip()

        if nome in contatos:
            del contatos[nome]
            salvar_contatos(contatos)
            print("Contato removido.")
        else:
            print("Contato não encontrado.")

    elif opcao == "4":
        print("Até mais!")
        break

    else:
        print("Opção inválida.")
