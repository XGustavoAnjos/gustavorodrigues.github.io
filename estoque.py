import sqlite3

# Cria (ou abre) o banco de dados no próprio arquivo estoque.db
conexao = sqlite3.connect("estoque.db")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS produtos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    preco REAL NOT NULL,
    quantidade INTEGER NOT NULL
)
""")
conexao.commit()


def cadastrar():
    nome = input("Nome do produto: ")
    preco = float(input("Preço: ").replace(",", "."))
    quantidade = int(input("Quantidade: "))
    cursor.execute(
        "INSERT INTO produtos (nome, preco, quantidade) VALUES (?, ?, ?)",
        (nome, preco, quantidade),
    )
    conexao.commit()
    print("Produto cadastrado!")


def listar():
    cursor.execute("SELECT id, nome, preco, quantidade FROM produtos")
    produtos = cursor.fetchall()
    if not produtos:
        print("Nenhum produto cadastrado.")
        return
    for id_, nome, preco, quantidade in produtos:
        print(f"{id_} - {nome} | R$ {preco:.2f} | Qtd: {quantidade}")


def entrada():
    id_ = int(input("ID do produto: "))
    qtd = int(input("Quantidade que entrou: "))
    cursor.execute(
        "UPDATE produtos SET quantidade = quantidade + ? WHERE id = ?", (qtd, id_)
    )
    conexao.commit()
    print("Estoque atualizado!")


def saida():
    id_ = int(input("ID do produto: "))
    qtd = int(input("Quantidade que saiu: "))
    cursor.execute("SELECT quantidade FROM produtos WHERE id = ?", (id_,))
    resultado = cursor.fetchone()
    if resultado is None:
        print("Produto não encontrado.")
    elif qtd > resultado[0]:
        print("Estoque insuficiente.")
    else:
        cursor.execute(
            "UPDATE produtos SET quantidade = quantidade - ? WHERE id = ?", (qtd, id_)
        )
        conexao.commit()
        print("Estoque atualizado!")


def estoque_baixo():
    cursor.execute("SELECT nome, quantidade FROM produtos WHERE quantidade <= 5")
    produtos = cursor.fetchall()
    if not produtos:
        print("Nenhum produto com estoque baixo.")
    for nome, quantidade in produtos:
        print(f"ATENÇÃO: {nome} está com {quantidade} unidades.")


def remover():
    id_ = int(input("ID do produto: "))
    cursor.execute("DELETE FROM produtos WHERE id = ?", (id_,))
    conexao.commit()
    print("Produto removido!")


while True:
    print("\n===== CONTROLE DE ESTOQUE =====")
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Entrada de estoque")
    print("4 - Saída de estoque")
    print("5 - Estoque baixo")
    print("6 - Remover produto")
    print("0 - Sair")

    opcao = input("Escolha: ")

    try:
        if opcao == "1":
            cadastrar()
        elif opcao == "2":
            listar()
        elif opcao == "3":
            entrada()
        elif opcao == "4":
            saida()
        elif opcao == "5":
            estoque_baixo()
        elif opcao == "6":
            remover()
        elif opcao == "0":
            print("Até logo!")
            break
        else:
            print("Opção inválida.")
    except ValueError:
        print("Digite um número válido.")

conexao.close()