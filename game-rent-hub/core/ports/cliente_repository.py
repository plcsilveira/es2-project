from abc import ABC, abstractmethod
from ..domain.cliente import Cliente

class IClienteRepository(ABC):
    @abstractmethod
    def salvar(self, cliente: Cliente) -> Cliente:
        pass

    @abstractmethod
    def buscar_por_id(self, id: int) -> Cliente | None:
        pass
