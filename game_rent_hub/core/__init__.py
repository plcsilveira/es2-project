# Ports
from .ports.cliente_service import IClienteService
from .ports.cliente_repository import IClienteRepository
from .ports.locacao_service import ILocacaoService
from .ports.locacao_repository import ILocacaoRepository
from .ports.jogo_repository import IJogoRepository

# Services
from .services.cliente_service import ServicoDeCliente
from .services.locacao_service import ServicoDeLocacao

# Domain
from .domain.cliente import Cliente
from .domain.locacao import Locacao, StatusLocacao
from .domain.jogo import Jogo
from .domain.jogo_plataforma import JogoPlataforma
from .domain.item_locacao import ItemLocacao
from .domain.plataforma import Plataforma

__all__ = [
    # Ports
    'IClienteService',
    'IClienteRepository',
    'ILocacaoService',
    'ILocacaoRepository',
    'IJogoRepository',
    
    # Services
    'ServicoDeCliente',
    'ServicoDeLocacao',
    
    # Domain
    'Cliente',
    'Locacao',
    'StatusLocacao',
    'Jogo',
    'JogoPlataforma',
    'ItemLocacao',
    'Plataforma'
]
