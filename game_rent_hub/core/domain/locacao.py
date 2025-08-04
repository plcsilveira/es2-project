from game_rent_hub.database import db
from sqlalchemy.orm import relationship
from sqlalchemy import ForeignKey, Enum as SQLEnum
from datetime import date
from decimal import Decimal
from enum import Enum

class StatusLocacao(str, Enum):
    """Enumeração dos possíveis estados de uma locação."""
    ATIVA = "ATIVA"
    CANCELADA = "CANCELADA"
    CONCLUIDA = "CONCLUIDA"

class Locacao(db.Model):
    """Representa a entidade Locacao e a tabela 'locacoes'."""

    __tablename__ = 'locacoes'

    def __init__(self, cliente=None, data=None, itens=None, id=None):
        """
        Inicializa uma nova Locacao.

        Args:
            cliente (Cliente): O cliente que está fazendo a locação
            data (date, optional): Data da locação. Se None, usa a data atual.
            itens (list, optional): Lista de ItemLocacao. Defaults to None.
            id (int, optional): ID da locação. Defaults to None.
        """
        self.id = id
        self.cliente = cliente
        if cliente:
            self.cliente_id = cliente.id
        self.data = data or date.today()
        self.itens = itens or []
        self.valor_total = Decimal('0.0')
        self.status = StatusLocacao.ATIVA
        if itens:
            self.calcular_e_atualizar_valor_total()

    id = db.Column(db.Integer, primary_key=True)
    data = db.Column(db.Date, nullable=False, default=date.today)
    valor_total = db.Column(db.Numeric(10, 2), nullable=False, default=Decimal('0.0'))
    status = db.Column(SQLEnum(StatusLocacao), nullable=False, default=StatusLocacao.ATIVA)

    # Chave estrangeira para o Cliente
    cliente_id = db.Column(db.Integer, ForeignKey('clientes.id'), nullable=False)
    
    # Relacionamento um-para-muitos com ItemLocacao
    # cascade="all, delete-orphan" significa que os itens são salvos e deletados
    # junto com a locação.
    itens = relationship("ItemLocacao", backref="locacao", lazy=True, cascade="all, delete-orphan")

    def calcular_e_atualizar_valor_total(self):
        """
        Calcula o custo total da locação somando os subtotais de todos os itens
        e atualiza o atributo valor_total.
        Esta é uma regra de negócio que será chamada pelo serviço antes de salvar.
        """
        if not self.itens:
            self.valor_total = Decimal('0.0')
        else:
            self.valor_total = sum(item.calcular_subtotal() for item in self.itens)
        return self.valor_total 