from game_rent_hub.database import db
from sqlalchemy.orm import relationship
from sqlalchemy import ForeignKey

class JogoPlataforma(db.Model):
    """
    Representa a tabela de associação entre Jogo e Plataforma,
    armazenando o preço diário específico para essa combinação.
    """
    
    __tablename__ = 'jogos_plataformas'
    
    id = db.Column(db.Integer, primary_key=True)
    preco_diario = db.Column(db.Numeric(10, 2), nullable=False) # Numeric é ideal para valores monetários
    
    # Chaves estrangeiras
    jogo_id = db.Column(db.Integer, ForeignKey('jogos.id'), nullable=False)
    plataforma_id = db.Column(db.Integer, ForeignKey('plataformas.id'), nullable=False)
    
    # Relacionamentos de volta para Jogo e Plataforma
    jogo = relationship("Jogo", back_populates="plataformas_disponiveis")
    plataforma = relationship("Plataforma", back_populates="jogos_associados")
    
    def __init__(self, jogo_id: int, plataforma_id: int, preco_diario: float):
        """
        Inicializa uma nova associação entre Jogo e Plataforma.
        
        Args:
            jogo_id: ID do jogo
            plataforma_id: ID da plataforma
            preco_diario: Preço diário do aluguel nesta plataforma
        """
        if not isinstance(preco_diario, (int, float)) or preco_diario <= 0:
            raise ValueError("Preço diário deve ser um número positivo")
            
        self.jogo_id = jogo_id
        self.plataforma_id = plataforma_id
        self.preco_diario = preco_diario