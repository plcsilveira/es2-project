from abc import ABC, abstractmethod
from typing import List
from ..domain.locacao import Locacao

class ILocacaoRepository(ABC):
    @abstractmethod
    def salvar(self, locacao: Locacao) -> Locacao:
        """
        Salva ou atualiza uma locação.
        Args:
            locacao: A locação a ser salva.
        Returns:
            A locação salva com ID atualizado (se for uma nova locação).
        """
        pass
    
    @abstractmethod
    def buscar_por_id(self, id: int) -> Locacao | None:
        """
        Busca uma locação por ID.
        Args:
            id: O ID da locação.
        Returns:
            A locação encontrada ou None se não existir.
        """
        pass
    
    @abstractmethod
    def listar_todos(self) -> List[Locacao]:
        """
        Lista todas as locações.
        Returns:
            Lista de todas as locações.
        """
        pass
    
    @abstractmethod
    def listar_por_cliente(self, cliente_id: int) -> List[Locacao]:
        """
        Lista todas as locações de um cliente.
        Args:
            cliente_id: O ID do cliente.
        Returns:
            Lista das locações do cliente.
        """
        pass
    
    @abstractmethod
    def deletar(self, id: int) -> bool:
        """
        Deleta uma locação por ID.
        Args:
            id: O ID da locação a ser deletada.
        Returns:
            True se deletada com sucesso, False caso contrário.
        """
        pass