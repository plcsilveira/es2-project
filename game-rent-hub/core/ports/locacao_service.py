from abc import ABC, abstractmethod
from ..domain.locacao import Locacao

class ILocacaoService(ABC):
    @abstractmethod
    def realizar_locacao(self, cliente_id: int, jogos_plataforma_e_dias: dict) -> Locacao:
        """
        Orquestra o caso de uso de realizar uma nova locação.
        - cliente_id: O ID do cliente que está alugando.
        - jogos_plataforma_e_dias: Um dicionário onde a chave é o ID da entidade JogoPlataforma e o valor é o número de dias.
        Ex: {101: 3, 205: 5} (aluga o jogoPlataforma 101 por 3 dias e o 205 por 5 dias)
        """
        pass