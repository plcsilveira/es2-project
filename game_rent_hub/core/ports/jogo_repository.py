from abc import ABC, abstractmethod
from typing import List
from ..domain.jogo import Jogo
from ..domain.jogo_plataforma import JogoPlataforma

class IJogoRepository(ABC):
    @abstractmethod
    def buscar_jogo_plataforma_por_id(self, id: int) -> JogoPlataforma | None:
        """Busca uma combinação específica de jogo e plataforma."""
        pass
    
    @abstractmethod
    def listar_jogos(self) -> List[Jogo]:
        """Lista todos os jogos disponíveis."""
        pass
    
    @abstractmethod
    def buscar_jogo_por_id(self, id: int) -> Jogo | None:
        """Busca um jogo por ID."""
        pass
    
    @abstractmethod
    def listar_jogos_por_plataforma(self, plataforma_id: int) -> List[JogoPlataforma]:
        """Lista todos os jogos disponíveis para uma plataforma específica."""
        pass