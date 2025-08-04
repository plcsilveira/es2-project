from abc import ABC, abstractmethod
from typing import List, Optional
from ..domain.cliente import Cliente
from ..domain.locacao import Locacao

class IClienteService(ABC):
    """Interface para o serviço de clientes."""
    
    @abstractmethod
    def criar_cliente(self, nome: str, email: str, telefone: str, senha: str) -> Cliente:
        """
        Cria um novo cliente.
        
        Args:
            nome: Nome do cliente
            email: Email do cliente (deve ser único)
            telefone: Telefone do cliente (deve ser único)
            senha: Senha do cliente (será hasheada antes de salvar)
            
        Returns:
            Cliente: O cliente criado
            
        Raises:
            ValueError: Se o email ou telefone já estiverem cadastrados
        """
        pass
    
    @abstractmethod
    def buscar_cliente(self, id: int) -> Optional[Cliente]:
        """
        Busca um cliente pelo ID.
        
        Args:
            id: ID do cliente
            
        Returns:
            Cliente: O cliente encontrado ou None se não existir
        """
        pass
    
    @abstractmethod
    def listar_clientes(self) -> List[Cliente]:
        """
        Lista todos os clientes.
        
        Returns:
            List[Cliente]: Lista de todos os clientes
        """
        pass
    
    @abstractmethod
    def atualizar_cliente(
        self, 
        cliente_id: int, 
        nome: Optional[str] = None,
        email: Optional[str] = None,
        telefone: Optional[str] = None
    ) -> Cliente:
        """
        Atualiza os dados de um cliente.
        
        Args:
            cliente_id: ID do cliente a ser atualizado
            nome: Novo nome (opcional)
            email: Novo email (opcional)
            telefone: Novo telefone (opcional)
            
        Returns:
            Cliente: O cliente atualizado
            
        Raises:
            ValueError: Se o cliente não existir ou se o novo email/telefone já estiver em uso
        """
        pass
    
    @abstractmethod
    def excluir_cliente(self, cliente_id: int) -> None:
        """
        Exclui um cliente.
        
        Args:
            cliente_id: ID do cliente a ser excluído
            
        Raises:
            ValueError: Se o cliente não existir
        """
        pass
    
    @abstractmethod
    def listar_locacoes_cliente(self, cliente_id: int) -> List[Locacao]:
        """
        Lista todas as locações de um cliente.
        
        Args:
            cliente_id: ID do cliente
            
        Returns:
            List[Locacao]: Lista das locações do cliente
            
        Raises:
            ValueError: Se o cliente não existir
        """
        pass
