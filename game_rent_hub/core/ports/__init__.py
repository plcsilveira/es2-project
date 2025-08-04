from .cliente_repository import IClienteRepository
from .jogo_repository import IJogoRepository
from .locacao_repository import ILocacaoRepository
from .locacao_service import ILocacaoService
from .cliente_service import IClienteService

__all__ = [
    'IClienteRepository',
    'IJogoRepository',
    'ILocacaoRepository',
    'ILocacaoService',
    'IClienteService'
]