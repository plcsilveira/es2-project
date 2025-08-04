from game_rent_hub.database import db
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship
from decimal import Decimal

class ItemLocacao(db.Model):
    """Representa um item dentro de uma Locacao e a tabela 'itens_locacao'."""

    __tablename__ = 'itens_locacao'

    def __init__(self, jogo_plataforma=None, dias=0, quantidade=1, id=None, locacao=None):
        """
        Inicializa um novo ItemLocacao.

        Args:
            jogo_plataforma (JogoPlataforma): O jogo e plataforma selecionados
            dias (int): Quantidade de dias da locação
            quantidade (int, optional): Quantidade de cópias. Defaults to 1.
            id (int, optional): ID do item. Defaults to None.
            locacao (Locacao, optional): Locação à qual o item pertence. Defaults to None.
        """
        self.id = id
        self.jogo_plataforma = jogo_plataforma
        self.dias = dias
        self.quantidade = quantidade
        self.locacao = locacao
        
        if jogo_plataforma:
            self.jogo_plataforma_id = jogo_plataforma.id
            self.preco_no_momento = jogo_plataforma.preco_diario
        else:
            self.preco_no_momento = Decimal('0.0')

    id = db.Column(db.Integer, primary_key=True)
    dias = db.Column(db.Integer, nullable=False)
    quantidade = db.Column(db.Integer, nullable=False, default=1)
    preco_no_momento = db.Column(db.Numeric(10, 2), nullable=False) # Armazena o preço do dia da locação

    # Chaves estrangeiras
    locacao_id = db.Column(db.Integer, ForeignKey('locacoes.id'), nullable=False)
    jogo_plataforma_id = db.Column(db.Integer, ForeignKey('jogos_plataformas.id'), nullable=False)

    # Relacionamento para acessar o objeto JogoPlataforma a partir de um item
    jogo_plataforma = relationship("JogoPlataforma", lazy="joined")

    def calcular_subtotal(self) -> Decimal:
        """
        Calcula o custo deste item específico na locação.
        Esta é uma regra de negócio que continua na entidade.
        """
        if self.dias <= 0:
            raise ValueError("O número de dias da locação deve ser positivo.")
        return self.preco_no_momento * Decimal(self.dias) * Decimal(self.quantidade)