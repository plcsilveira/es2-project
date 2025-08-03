from datetime import date
from decimal import Decimal
from typing import List
from .cliente import Cliente
from .item_locacao import ItemLocacao

class Locacao:
    def __init__(self, id: int, cliente: Cliente, data: date, itens: List[ItemLocacao] = None):
        self.id = id
        self.cliente = cliente
        self.data = data
        self.itens = itens or []
        self.valor_total = self.calcular_valor_total()

    def adicionar_item(self, item: ItemLocacao):
        """Adiciona um novo jogo à locação e recalcula o total."""
        self.itens.append(item)
        self.valor_total = self.calcular_valor_total()

    def calcular_valor_total(self) -> Decimal:
        """
        Calcula o custo total da locação somando os subtotais de todos os itens.
        Esta é uma regra de negócio central do domínio.
        """
        if not self.itens:
            return Decimal('0.0')
        
        total = sum(item.calcular_subtotal() for item in self.itens)
        return total