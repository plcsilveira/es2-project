from typing import List
from game_rent_hub.core.ports.jogo_repository import IJogoRepository
from game_rent_hub.core.domain.jogo import Jogo
from game_rent_hub.core.domain.jogo_plataforma import JogoPlataforma
from game_rent_hub.database import db

class SQLJogoRepository(IJogoRepository):
    """Implementação da porta de repositório de Jogo com SQLAlchemy."""

    def buscar_jogo_plataforma_por_id(self, id: int) -> JogoPlataforma | None:
        """Busca uma combinação específica de jogo e plataforma."""
        return db.session.get(JogoPlataforma, id)
    
    def buscar_jogo_por_id(self, id: int) -> Jogo | None:
        """Busca um jogo por ID."""
        return db.session.get(Jogo, id)
    
    def listar_jogos(self) -> List[Jogo]:
        """Lista todos os jogos disponíveis."""
        return Jogo.query.all()
    
    def listar_jogos_por_plataforma(self, plataforma_id: int) -> List[JogoPlataforma]:
        """Lista todos os jogos disponíveis para uma plataforma específica."""
        return JogoPlataforma.query.filter_by(plataforma_id=plataforma_id).all()