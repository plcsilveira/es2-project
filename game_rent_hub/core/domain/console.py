from game_rent_hub.database import db
from sqlalchemy.orm import relationship

class Console(db.Model):
    """Representa a entidade Console e a tabela 'consoles'."""

    __tablename__ = 'consoles'

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False, unique=True)
    preco_por_hora = db.Column(db.Numeric(10, 2), nullable=False)

    # Relacionamento um-para-muitos com Acessorio
    acessorios = relationship("Acessorio", backref="console", lazy=True)