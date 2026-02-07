import json
import os

DB = "filmes.json"


def carregar():
    if not os.path.exists(DB):
        return []
    with open(DB, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def salvar(lista):
    with open(DB, "w", encoding="utf-8") as f:
        json.dump(lista, f, indent=2, ensure_ascii=False)


def listar(lista):
    if not lista:
        print("Nenhum filme cadastrado.")
        return
    for f in lista:
        print(f"ID={f['id']} | Título={f['titulo']} | Ano={f['ano']} | Gênero={f['genero']}")


def criar(lista, titulo, ano, genero):
    novo_id = len(lista) + 1
    item = {
        "id": novo_id,
        "titulo": titulo,
        "ano": ano,
        "genero": genero
    }
    lista.append(item)
    salvar(lista)
    return item


def ler(lista, item_id):
    return next((f for f in lista if f["id"] == item_id), None)


def atualizar(lista, item_id, titulo=None, ano=None, genero=None):
    for f in lista:
        if f["id"] == item_id:
            if titulo:
                f["titulo"] = titulo
            if ano:
                f["ano"] = ano
            if genero:
                f["genero"] = genero
            salvar(lista)
            return f
    return None


def deletar(lista, item_id):
    for f in lista:
        if f["id"] == item_id:
            lista.remove(f)
            salvar(lista)
            return True
    return False


# ====== Menu ========

def menu():
    lista = carregar()

    while True:
        print("\n=-=-= CATALOGO DE FILMES =-=-=")
        print("1 - Listar Filmes")
        print("2 - Cadastrar Filme")
        print("3 - Buscar por ID")
        print("4 - Atualizar Filme")
        print("5 - Deletar Filme")
        print("0 - Sair")
        op = input("escolha a opção desejada: ").strip()

        if op == "1":
            listar(lista)

        elif op == "2":
            titulo = input("Título: ").strip()
            ano = input("Ano: ").strip()
            genero = input("Gênero: ").strip()

            if not titulo or not ano or not genero:
                print("Todos os campos são obrigatórios.")
                continue

            criado = criar(lista, titulo, ano, genero)
            print("Cadastro realizado:", criado)

        elif op == "3":
            try:
                item_id = int(input("ID do filme: ").strip())
            except ValueError:
                print("ID inválido.")
                continue
            print(ler(lista, item_id) or "Filme não encontrado.")

        elif op == "4":
            try:
                item_id = int(input("ID do filme: ").strip())
            except ValueError:
                print("ID inválido.")
                continue

            titulo = input("Novo título (Enter para manter): ").strip()
            ano = input("Novo ano (Enter para manter): ").strip()
            genero = input("Novo gênero (Enter para manter): ").strip()

            resultado = atualizar(lista, item_id, titulo or None, ano or None, genero or None)
            print(resultado or "Film não encontrado.")

        elif op == "5":
            try:
                item_id = int(input("ID do filme: ").strip())
            except ValueError:
                print("ID inválido.")
                continue
            print("Filme deletado." if deletar(lista, item_id) else "Filme não encontrado.")

        elif op == "0":
            print("Saindo...")
            break

        else:
            print("Opçao invalida.")


if __name__ == "__main__":
    menu()