"""
Coffee Shops Tia Rosa - Módulo de Modelos
------------------------------------------
Define as entidades principais do sistema: Produto, Cliente,
ItemPedido e Pedido. Cada classe sabe converter a si mesma para
dicionário (to_dict) e reconstruir a partir de um dicionário
(from_dict), o que facilita a persistência em JSON.
"""

from datetime import datetime


class Produto:
    """Representa um item do cardápio."""

    def __init__(self, codigo, nome, categoria, preco, descricao=""):
        self.codigo = codigo
        self.nome = nome
        self.categoria = categoria
        self.preco = float(preco)
        self.descricao = descricao

    def to_dict(self):
        return {
            "codigo": self.codigo,
            "nome": self.nome,
            "categoria": self.categoria,
            "preco": self.preco,
            "descricao": self.descricao,
        }

    @staticmethod
    def from_dict(d):
        return Produto(
            d["codigo"], d["nome"], d["categoria"], d["preco"], d.get("descricao", "")
        )

    def __str__(self):
        return f"[{self.codigo}] {self.nome} - {self.categoria} - R$ {self.preco:.2f}"


class Cliente:
    """Representa um cliente cadastrado, com pontos de fidelidade."""

    def __init__(self, codigo, nome, telefone, pontos=0):
        self.codigo = codigo
        self.nome = nome
        self.telefone = telefone
        self.pontos = pontos

    def adicionar_pontos(self, valor_gasto):
        # Regra de fidelidade: 1 ponto a cada R$ 1,00 gasto
        pontos_ganhos = int(valor_gasto)
        self.pontos += pontos_ganhos
        return pontos_ganhos

    def resgatar_pontos(self, quantidade):
        if quantidade > self.pontos:
            return False
        self.pontos -= quantidade
        return True

    def to_dict(self):
        return {
            "codigo": self.codigo,
            "nome": self.nome,
            "telefone": self.telefone,
            "pontos": self.pontos,
        }

    @staticmethod
    def from_dict(d):
        return Cliente(d["codigo"], d["nome"], d["telefone"], d.get("pontos", 0))

    def __str__(self):
        return f"[{self.codigo}] {self.nome} - Tel: {self.telefone} - Pontos: {self.pontos}"


class ItemPedido:
    """Representa uma linha de um pedido: um produto e sua quantidade."""

    def __init__(self, produto, quantidade):
        self.produto = produto
        self.quantidade = quantidade

    @property
    def subtotal(self):
        return self.produto.preco * self.quantidade

    def to_dict(self):
        return {"produto": self.produto.to_dict(), "quantidade": self.quantidade}

    @staticmethod
    def from_dict(d):
        return ItemPedido(Produto.from_dict(d["produto"]), d["quantidade"])

    def __str__(self):
        return f"{self.quantidade}x {self.produto.nome} - R$ {self.subtotal:.2f}"


class Pedido:
    """Representa um pedido, vinculado (ou não) a um cliente cadastrado."""

    def __init__(self, numero, cliente_codigo=None, itens=None, data=None):
        self.numero = numero
        self.cliente_codigo = cliente_codigo
        self.itens = itens if itens is not None else []
        self.data = data if data is not None else datetime.now().strftime("%d/%m/%Y %H:%M")

    def adicionar_item(self, produto, quantidade):
        self.itens.append(ItemPedido(produto, quantidade))

    @property
    def total(self):
        return sum(item.subtotal for item in self.itens)

    def to_dict(self):
        return {
            "numero": self.numero,
            "cliente_codigo": self.cliente_codigo,
            "itens": [item.to_dict() for item in self.itens],
            "data": self.data,
        }

    @staticmethod
    def from_dict(d):
        itens = [ItemPedido.from_dict(i) for i in d.get("itens", [])]
        return Pedido(d["numero"], d.get("cliente_codigo"), itens, d.get("data"))

    def __str__(self):
        linhas = [f"Pedido #{self.numero} - {self.data}"]
        for item in self.itens:
            linhas.append(f"  {item}")
        linhas.append(f"  Total: R$ {self.total:.2f}")
        return "\n".join(linhas)
