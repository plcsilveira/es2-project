from decimal import Decimal
from typing import List
from .acessorio import Acessorio

class Console:
    def __init__(self, id: int, nome: str, preco_por_hora: Decimal, acessorios: List[Acessorio] = None):
        self.id = id
        self.nome = nome
        self.preco_por_hora = preco_por_hora
        self.acessorios = acessorios or []