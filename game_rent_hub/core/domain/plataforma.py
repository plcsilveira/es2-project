from game_rent_hub.database import db
from sqlalchemy.orm import relationship

class Plataforma(db.Model):
    """Representa a entidade Plataforma e a tabela 'plataformas'."""
    
    __tablename__ = 'plataformas'
    
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False, unique=True)
    
    # Relacionamento com a tabela de associação JogoPlataforma
    jogos_associados = relationship("JogoPlataforma", back_populates="plataforma")
    
    def __init__(self, nome: str):
        """
        Inicializa uma nova plataforma.
        
        Args:
            nome: Nome da plataforma (ex: 'PlayStation 5', 'Xbox Series X', etc)
        """
        if not nome or len(nome.strip()) < 2:
            raise ValueError("Nome da plataforma deve ter pelo menos 2 caracteres")
        if len(nome) > 100:
            raise ValueError("Nome da plataforma não pode ter mais de 100 caracteres")
            
        self.nome = nome