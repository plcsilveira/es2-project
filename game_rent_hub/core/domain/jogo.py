from game_rent_hub.database import db
from sqlalchemy.orm import relationship

class Jogo(db.Model):
    """Representa a entidade Jogo e a tabela 'jogos'."""
    
    __tablename__ = 'jogos'
    
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    
    # Relacionamento com a tabela de associação JogoPlataforma
    plataformas_disponiveis = relationship("JogoPlataforma", back_populates="jogo")
    
    def __init__(self, titulo: str):
        """
        Inicializa um novo jogo.
        
        Args:
            titulo: Título do jogo
        """
        if not titulo or len(titulo.strip()) < 2:
            raise ValueError("Título do jogo deve ter pelo menos 2 caracteres")
        if len(titulo) > 100:
            raise ValueError("Título do jogo não pode ter mais de 100 caracteres")
        
        self.titulo = titulo