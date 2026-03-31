import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="supermercado"
)

cursor = con.cursor()

def cadastrar_produto():
    marca = input("Marca: ")
    nome = input("Nome: ")
    preco = float(input("Preço: "))
    qtde = int(input("Quantidade: "))

    sql = "INSERT INTO produtos (marca, nome, preco, qtde_estoque) VALUES (%s,%s,%s,%s)"
    cursor.execute(sql, (marca, nome, preco, qtde))
    con.commit()
    print("Produto cadastrado!")

def ver_produtos():
    cursor.execute("SELECT * FROM produtos")
    for p in cursor.fetchall():
        print(p)

def editar_produto():
    id = input("ID do produto: ")
    nome = input("Novo nome: ")
    cursor.execute("UPDATE produtos SET nome=%s WHERE id=%s", (nome, id))
    con.commit()

def excluir_produto():
    id = input("ID do produto: ")
    cursor.execute("DELETE FROM produtos WHERE id=%s", (id,))
    con.commit()


def cadastrar_funcionario():
    nome = input("Nome: ")
    cpf = input("CPF: ")
    cargo = input("Cargo: ")
    salario = float(input("Salário: "))
    telefone = input("Telefone: ")

    sql = "INSERT INTO funcionarios (nome, cpf, cargo, salario, telefone) VALUES (%s,%s,%s,%s,%s)"
    cursor.execute(sql, (nome, cpf, cargo, salario, telefone))
    con.commit()

def ver_funcionarios():
    cursor.execute("SELECT * FROM funcionarios")
    for f in cursor.fetchall():
        print(f)

def editar_funcionario():
    id = input("ID: ")
    nome = input("Novo nome: ")
    cursor.execute("UPDATE funcionarios SET nome=%s WHERE id=%s", (nome, id))
    con.commit()

def excluir_funcionario():
    id = input("ID: ")
    cursor.execute("DELETE FROM funcionarios WHERE id=%s", (id,))
    con.commit()

def cadastrar_cliente():
    nome = input("Nome: ")
    endereco = input("endereco: ")
    email = input("email: ")
    telefone = input("telefone: ")

    sql = "INSERT INTO clientes (nome, endereco, email, telefone) VALUES (%s,%s,%s,%s)"
    cursor.execute(sql, (nome, endereco, email, telefone))
    con.commit()
    print("Cliente cadastrado")

def ver_todos_clientes(): 
    cursor.execute("SELECT * FROM clientes")
    for c in cursor.fetchall():
        print(c)

def editar_clientes():
    id = input("ID: ")
    nome = input("Novo nome: ")
    cursor.execute("UPDATE clientes SET nome=%s WHERE id=%s", (nome, id))
    con.commit()

def excluir_clientes():
    id = input("ID: ")
    cursor.execute("DELETE FROM clientes WHERE id=%s", (id,))
    con.commit()

def realizar_venda():
    id_func = int(input("ID do funcionário: "))
    id_cli = int(input("ID do cliente: "))
    id_prod = int(input("ID do produto: "))
    qtde = int(input("Quantidade: "))

    cursor.execute("SELECT preco, qtde_estoque FROM produtos WHERE id=%s", (id_prod,))
    resultado = cursor.fetchone()

    if resultado:
        preco, estoque = resultado

        if qtde > estoque:
            print("Estoque insuficiente")
            return

        total = preco * qtde

        sql = """INSERT INTO vendas 
        (data_venda, id_funcionario, id_cliente, id_produto, qtde_comprada, valor_total)
        VALUES (NOW(), %s, %s, %s, %s, %s)"""

        cursor.execute(sql, (id_func, id_cli, id_prod, qtde, total))

        
        cursor.execute(
            "UPDATE produtos SET qtde_estoque = qtde_estoque - %s WHERE id=%s",
            (qtde, id_prod)
        )

        con.commit()
        print("Venda realizada com sucesso!")
    else:
        print("Produto não encontrado!")

def ver_vendas():
    cursor.execute("SELECT * FROM vendas")
    for v in cursor.fetchall():
        print(v)

def menu_produtos():
    while True:
        print("1 - Cadastrar produto")
        print("2 - Ver produtos")
        print("3 - Editar produto")
        print("4 - Excluir produto")
        print("0 - Voltar")

        opcao = input("Opção: ")

        if opcao == "1":
            cadastrar_produto()
        elif opcao == "2":
            ver_produtos()
        elif opcao == "3":
            editar_produto()
        elif opcao == "4":
            excluir_produto()
        elif opcao == "0":
            break

def menu_funcionarios():
    while True:
        print("1 - Cadastrar funcionário")
        print("2 - Ver funcionários")
        print("3 - Editar funcionário")
        print("4 - Excluir funcionário")
        print("0 - Voltar")

        opcao = input("Opção: ")

        if opcao == "1":
            cadastrar_funcionario()
        elif opcao == "2":
            ver_funcionarios()
        elif opcao == "3":
            editar_funcionario()
        elif opcao == "4":
            excluir_funcionario()
        elif opcao == "0":
            break
def menu_clientes():
    while True:
        print("1 - Cadastrar cliente")
        print("2 - Ver clientes")
        print("3 - Editar cliente")
        print("4 - Excluir cliente")
        print("0 - Voltar")

        opcao = input("Opção: ")

        if opcao == "1":
            cadastrar_cliente()
        elif opcao == "2":
            ver_todos_clientes()
        elif opcao == "3":
            editar_clientes()
        elif opcao == "4":
            excluir_clientes()
        elif opcao == "0":
            break

def menu_vendas():
    while True:
        print("1 - Realizar venda")
        print("2 - Ver vendas")
        print("0 - Voltar")

        opcao = input("Opção: ")

        if opcao == "1":
            realizar_venda()
        elif opcao == "2":
            ver_vendas()
        elif opcao == "0":
            break

while True:
    print("1 - Menu Produtos")
    print("2 - Menu Funcionários")
    print("3 - Menu Clientes")
    print("4 - Menu Vendas")
    print("0 - Sair")

    opcao = input("Opção: ")

    if opcao == "1":
        menu_produtos()
    elif opcao == "2":
        menu_funcionarios()
    elif opcao == "3":
        menu_clientes()
    elif opcao == "4":
        menu_vendas()
    elif opcao == "0":
        break

    