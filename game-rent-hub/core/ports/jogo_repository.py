from abc import ABC, abstractmethod
from ..domain.jogo_plataforma import JogoPlataforma

class IJogoRepository(ABC):
    @abstractmethod
    def buscar_jogo_plataforma_por_id(self, id: int) -> JogoPlataforma | None:
        pass
