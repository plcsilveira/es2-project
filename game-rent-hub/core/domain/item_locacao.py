from decimal import Decimal
from .jogo_plataforma import JogoPlataforma

class ItemLocacao:
    def __init__(self, jogo_plataforma: JogoPlataforma, dias: int, quantidade: int = 1):
        if dias <= 0:
            raise ValueError("O número de dias da locação deve ser positivo.")
        self.jogo_plataforma = jogo_plataforma
        self.dias = dias
        self.quantidade = quantidade

    def calcular_subtotal(self) -> Decimal:
        """Calcula o custo deste item específico na locação."""
        return self.jogo_plataforma.preco_diario * Decimal(self.dias) * Decimal(self.quantidade)