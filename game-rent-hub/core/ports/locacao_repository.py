from abc import ABC, abstractmethod
from ..domain.locacao import Locacao

class ILocacaoRepository(ABC):
    @abstractmethod
    def salvar(self, locacao: Locacao) -> Locacao:
        pass