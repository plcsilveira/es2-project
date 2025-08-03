from decimal import Decimal
from .jogo import Jogo
from .plataforma import Plataforma

class JogoPlataforma:
    def __init__(self, jogo: Jogo, plataforma: Plataforma, preco_diario: Decimal):
        self.jogo = jogo
        self.plataforma = plataforma
        self.preco_diario = preco_diario