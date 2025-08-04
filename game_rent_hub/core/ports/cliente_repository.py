from abc import ABC, abstractmethod
from typing import List
from ..domain.cliente import Cliente

class IClienteRepository(ABC):
    @abstractmethod
    def salvar(self, cliente: Cliente) -> Cliente:
        """Salva ou atualiza um cliente no repositório."""
        pass

    @abstractmethod
    def buscar_por_id(self, id: int) -> Cliente | None:
        """Busca um cliente pelo ID."""
        pass

    @abstractmethod
    def buscar_por_email(self, email: str) -> Cliente | None:
        """Busca um cliente pelo email."""
        pass
        
    @abstractmethod
    def buscar_por_telefone(self, telefone: str) -> Cliente | None:
        """Busca um cliente pelo telefone."""
        pass
        
    @abstractmethod
    def listar_todos(self) -> List[Cliente]:
        """Lista todos os clientes."""
        pass
        
    @abstractmethod
    def excluir(self, cliente: Cliente) -> None:
        """Exclui um cliente do repositório."""
        pass
