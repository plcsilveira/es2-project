from abc import ABC, abstractmethod
from typing import List, TypedDict, Mapping
from ..domain.locacao import Locacao

class ItemLocacaoInfo(TypedDict):
    dias: int
    quantidade: int  # Será obrigatório agora

class ILocacaoService(ABC):
    @abstractmethod
    def realizar_locacao(self, cliente_id: int, jogos_plataforma_e_dias: Mapping[int, ItemLocacaoInfo]) -> Locacao:
        """
        Orquestra o caso de uso de realizar uma nova locação.
        Args:
            cliente_id: O ID do cliente que está alugando.
            jogos_plataforma_e_dias: Dicionário onde a chave é o ID da entidade JogoPlataforma 
                e o valor é o número de dias.
                Ex: {101: 3, 205: 5} (aluga o jogoPlataforma 101 por 3 dias e o 205 por 5 dias)
        Returns:
            A locação criada.
        Raises:
            ValueError: Se o cliente não existir ou se algum jogo não estiver disponível.
        """
        pass
    
    @abstractmethod
    def buscar_locacao(self, locacao_id: int) -> Locacao:
        """
        Busca uma locação pelo ID.
        Args:
            locacao_id: O ID da locação.
        Returns:
            A locação encontrada.
        Raises:
            ValueError: Se a locação não existir.
        """
        pass
    
    @abstractmethod
    def listar_locacoes(self) -> List[Locacao]:
        """
        Lista todas as locações.
        Returns:
            Lista de todas as locações.
        """
        pass
    
    @abstractmethod
    def listar_locacoes_cliente(self, cliente_id: int) -> List[Locacao]:
        """
        Lista todas as locações de um cliente específico.
        Args:
            cliente_id: O ID do cliente.
        Returns:
            Lista das locações do cliente.
        Raises:
            ValueError: Se o cliente não existir.
        """
        pass
    
    @abstractmethod
    def cancelar_locacao(self, locacao_id: int) -> Locacao:
        """
        Cancela uma locação existente.
        Args:
            locacao_id: O ID da locação a ser cancelada.
        Returns:
            A locação cancelada.
        Raises:
            ValueError: Se a locação não existir ou já estiver cancelada.
        """
        pass
    
    @abstractmethod
    def adicionar_jogo_a_locacao(self, locacao_id: int, jogo_plataforma_id: int, dias: int) -> Locacao:
        """
        Adiciona um jogo a uma locação existente.
        Args:
            locacao_id: O ID da locação.
            jogo_plataforma_id: O ID do jogo/plataforma a ser adicionado.
            dias: Número de dias de locação para este jogo.
        Returns:
            A locação atualizada.
        Raises:
            ValueError: Se a locação ou jogo não existir, ou se o jogo não estiver disponível.
        """
        pass