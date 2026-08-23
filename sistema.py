"""Regras de negócio do sistema Coffee Shops Tia Rosa."""

from TiaRosaVFinal import Cliente, Pedido, Produto


class SistemaTiaRosa:
    def __init__(self):
        self.produtos = {}
        self.clientes = {}
        self.pedidos = []
        self._proximo_codigo_produto = 1
        self._proximo_codigo_cliente = 1
        self._proximo_numero_pedido = 1

    def cadastrar_produto(self, nome, categoria, preco, descricao=""):
        produto = Produto(
            self._proximo_codigo_produto, nome, categoria, preco, descricao
        )
        self.produtos[produto.codigo] = produto
        self._proximo_codigo_produto += 1
        return produto

    def listar_produtos(self):
        return list(self.produtos.values())

    def editar_produto(self, codigo, nome=None, categoria=None, preco=None, descricao=None):
        produto = self.produtos.get(codigo)
        if not produto:
            return False
        if nome is not None:
            produto.nome = nome
        if categoria is not None:
            produto.categoria = categoria
        if preco is not None:
            produto.preco = float(preco)
        if descricao is not None:
            produto.descricao = descricao
        return True

    def remover_produto(self, codigo):
        return self.produtos.pop(codigo, None) is not None

    def cadastrar_cliente(self, nome, telefone):
        cliente = Cliente(self._proximo_codigo_cliente, nome, telefone)
        self.clientes[cliente.codigo] = cliente
        self._proximo_codigo_cliente += 1
        return cliente

    def listar_clientes(self):
        return list(self.clientes.values())

    def buscar_cliente(self, codigo):
        return self.clientes.get(codigo)

    def buscar_cliente_por_nome(self, nome):
        termo = nome.casefold()
        return [c for c in self.clientes.values() if termo in c.nome.casefold()]

    def novo_pedido(self, cliente_codigo=None):
        pedido = Pedido(self._proximo_numero_pedido, cliente_codigo)
        self._proximo_numero_pedido += 1
        return pedido

    def finalizar_pedido(self, pedido):
        self.pedidos.append(pedido)
        cliente = self.buscar_cliente(pedido.cliente_codigo)
        return cliente.adicionar_pontos(pedido.total) if cliente else 0

    def listar_pedidos(self):
        return self.pedidos
