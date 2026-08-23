from sistema import SistemaTiaRosa


def ler_texto(mensagem, obrigatorio=True):
    while True:
        valor = input(mensagem).strip()
        if valor or not obrigatorio:
            return valor
        print(">> Este campo não pode ficar vazio. Tente novamente.")


def ler_float(mensagem):
    while True:
        valor = input(mensagem).strip().replace(",", ".")
        try:
            numero = float(valor)
            if numero < 0:
                print(">> O valor não pode ser negativo.")
                continue
            return numero
        except ValueError:
            print(">> Digite um número válido (ex.: 8.50).")


def ler_inteiro(mensagem, minimo=None):
    while True:
        valor = input(mensagem).strip()
        try:
            numero = int(valor)
            if minimo is not None and numero < minimo:
                print(f">> Digite um número maior ou igual a {minimo}.")
                continue
            return numero
        except ValueError:
            print(">> Digite um número inteiro válido.")


def pausar():
    input("\nPressione ENTER para continuar...")


def menu_produtos(sistema):
    while True:
        print("\n--- CARDÁPIO ---")
        print("1. Cadastrar produto")
        print("2. Listar produtos")
        print("3. Editar produto")
        print("4. Remover produto")
        print("0. Voltar")
        opcao = ler_texto("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_produto(sistema)
        elif opcao == "2":
            listar_produtos(sistema)
        elif opcao == "3":
            editar_produto(sistema)
        elif opcao == "4":
            remover_produto(sistema)
        elif opcao == "0":
            break
        else:
            print(">> Opção inválida.")


def cadastrar_produto(sistema):
    print("\n-- Cadastro de Produto --")
    nome = ler_texto("Nome do produto: ")
    categoria = ler_texto("Categoria (ex.: Bebida, Doce, Salgado): ")
    preco = ler_float("Preço (R$): ")
    descricao = ler_texto("Descrição (opcional): ", obrigatorio=False)
    produto = sistema.cadastrar_produto(nome, categoria, preco, descricao)
    print(f">> Produto cadastrado com sucesso! {produto}")
    pausar()


def listar_produtos(sistema):
    print("\n-- Cardápio Atual --")
    produtos = sistema.listar_produtos()
    if not produtos:
        print("Nenhum produto cadastrado ainda.")
    else:
        for p in produtos:
            print(p)
            if p.descricao:
                print(f"     {p.descricao}")
    pausar()


def editar_produto(sistema):
    listar_produtos(sistema)
    codigo = ler_inteiro("Código do produto a editar (0 para cancelar): ")
    if codigo == 0:
        return
    produto = sistema.produtos.get(codigo)
    if not produto:
        print(">> Produto não encontrado.")
        pausar()
        return

    print("Deixe em branco para manter o valor atual.")
    nome = ler_texto(f"Nome [{produto.nome}]: ", obrigatorio=False)
    categoria = ler_texto(f"Categoria [{produto.categoria}]: ", obrigatorio=False)
    preco_str = ler_texto(f"Preço [{produto.preco:.2f}]: ", obrigatorio=False)
    descricao = ler_texto(f"Descrição [{produto.descricao}]: ", obrigatorio=False)

    preco = None
    if preco_str:
        try:
            preco = float(preco_str.replace(",", "."))
            if preco < 0:
                raise ValueError
        except ValueError:
            print(">> Digite um preço válido.")
            pausar()
            return
    sistema.editar_produto(
        codigo,
        nome=nome or None,
        categoria=categoria or None,
        preco=preco,
        descricao=descricao if descricao else None,
    )
    print(">> Produto atualizado com sucesso!")
    pausar()


def remover_produto(sistema):
    listar_produtos(sistema)
    codigo = ler_inteiro("Código do produto a remover (0 para cancelar): ")
    if codigo == 0:
        return
    if sistema.remover_produto(codigo):
        print(">> Produto removido com sucesso!")
    else:
        print(">> Produto não encontrado.")
    pausar()


def menu_clientes(sistema):
    while True:
        print("\n--- CLIENTES ---")
        print("1. Cadastrar cliente")
        print("2. Listar clientes")
        print("3. Buscar cliente por nome")
        print("0. Voltar")
        opcao = ler_texto("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_cliente(sistema)
        elif opcao == "2":
            listar_clientes(sistema)
        elif opcao == "3":
            buscar_cliente(sistema)
        elif opcao == "0":
            break
        else:
            print(">> Opção inválida.")


def cadastrar_cliente(sistema):
    print("\n-- Cadastro de Cliente --")
    nome = ler_texto("Nome do cliente: ")
    telefone = ler_texto("Telefone: ")
    cliente = sistema.cadastrar_cliente(nome, telefone)
    print(f">> Cliente cadastrado com sucesso! {cliente}")
    pausar()


def listar_clientes(sistema):
    print("\n-- Clientes Cadastrados --")
    clientes = sistema.listar_clientes()
    if not clientes:
        print("Nenhum cliente cadastrado ainda.")
    else:
        for c in clientes:
            print(c)
    pausar()


def buscar_cliente(sistema):
    nome = ler_texto("Digite parte do nome: ")
    encontrados = sistema.buscar_cliente_por_nome(nome)
    if not encontrados:
        print(">> Nenhum cliente encontrado.")
    else:
        for c in encontrados:
            print(c)
    pausar()


def menu_pedidos(sistema):
    while True:
        print("\n--- PEDIDOS ---")
        print("1. Fazer novo pedido")
        print("2. Listar pedidos")
        print("0. Voltar")
        opcao = ler_texto("Escolha uma opção: ")

        if opcao == "1":
            fazer_pedido(sistema)
        elif opcao == "2":
            listar_pedidos(sistema)
        elif opcao == "0":
            break
        else:
            print(">> Opção inválida.")


def fazer_pedido(sistema):
    if not sistema.produtos:
        print(">> Cadastre produtos antes de fazer um pedido.")
        pausar()
        return

    print("\n-- Novo Pedido --")
    cliente_codigo = None
    quer_cliente = ler_texto("Vincular a um cliente cadastrado? (s/n): ").lower()
    if quer_cliente == "s":
        listar_clientes(sistema)
        codigo = ler_inteiro("Código do cliente (0 para não vincular): ")
        if codigo != 0 and sistema.buscar_cliente(codigo):
            cliente_codigo = codigo
        elif codigo != 0:
            print(">> Cliente não encontrado, pedido seguirá sem cliente vinculado.")

    pedido = sistema.novo_pedido(cliente_codigo)

    while True:
        listar_produtos(sistema)
        codigo = ler_inteiro("Código do produto a adicionar (0 para finalizar pedido): ")
        if codigo == 0:
            break
        produto = sistema.produtos.get(codigo)
        if not produto:
            print(">> Produto não encontrado.")
            continue
        quantidade = ler_inteiro("Quantidade: ", minimo=1)
        pedido.adicionar_item(produto, quantidade)
        print(f">> {quantidade}x {produto.nome} adicionado ao pedido.")

    if not pedido.itens:
        print(">> Pedido cancelado (nenhum item adicionado).")
        pausar()
        return

    print("\n-- Resumo do Pedido --")
    print(pedido)
    pontos_ganhos = sistema.finalizar_pedido(pedido)
    if pontos_ganhos:
        print(f">> Cliente ganhou {pontos_ganhos} ponto(s) de fidelidade!")
    print(">> Pedido finalizado com sucesso!")
    pausar()


def listar_pedidos(sistema):
    print("\n-- Pedidos Realizados --")
    pedidos = sistema.listar_pedidos()
    if not pedidos:
        print("Nenhum pedido registrado ainda.")
    else:
        for p in pedidos:
            print(p)
            print("-" * 30)
    pausar()


def menu_principal():
    sistema = SistemaTiaRosa()

    while True:
        print("\n" + "=" * 40)
        print("   COFFEE SHOPS TIA ROSA - SISTEMA")
        print("=" * 40)
        print("1. Cardápio (Produtos)")
        print("2. Clientes")
        print("3. Pedidos")
        print("0. Sair")
        opcao = ler_texto("Escolha uma opção: ")

        if opcao == "1":
            menu_produtos(sistema)
        elif opcao == "2":
            menu_clientes(sistema)
        elif opcao == "3":
            menu_pedidos(sistema)
        elif opcao == "0":
            print("\nAté logo! Obrigado por usar o sistema Tia Rosa. ☕")
            break
        else:
            print(">> Opção inválida. Tente novamente.")


if __name__ == "__main__":
    menu_principal()
