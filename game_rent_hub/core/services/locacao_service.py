from typing import List, Mapping
import logging
from ..domain.locacao import Locacao, StatusLocacao
from ..domain.item_locacao import ItemLocacao
from ..ports.locacao_service import ILocacaoService, ItemLocacaoInfo
from ..ports.cliente_repository import IClienteRepository
from ..ports.jogo_repository import IJogoRepository
from ..ports.locacao_repository import ILocacaoRepository

logger = logging.getLogger(__name__)

class ServicoDeLocacao(ILocacaoService):
    """
    Esta classe implementa a Porta de Entrada ILocacaoService.
    Ela contém a lógica de negócio e orquestra as operações,
    dependendo apenas das abstrações (Portas de Saída).
    """

    def __init__(
        self,
        cliente_repository: IClienteRepository,
        jogo_repository: IJogoRepository,
        locacao_repository: ILocacaoRepository
    ):
        self.cliente_repository = cliente_repository
        self.jogo_repository = jogo_repository
        self.locacao_repository = locacao_repository

    def realizar_locacao(self, cliente_id: int, jogos_plataforma_e_dias: Mapping[int, ItemLocacaoInfo]) -> Locacao:
        logger.debug(f"ServicoDeLocacao: Iniciando locação para cliente {cliente_id}")
        
        # Passo 1: Buscar o cliente usando a porta do repositório
        cliente = self.cliente_repository.buscar_por_id(cliente_id)
        if not cliente:
            msg = f"Cliente com ID {cliente_id} não encontrado."
            logger.error(f"ServicoDeLocacao: {msg}")
            raise ValueError(msg)
        logger.debug(f"ServicoDeLocacao: Cliente {cliente.nome} encontrado")

        # Passo 2: Preparar os itens da locação e calcular o valor
        itens_locacao = []
        
        try:
            for jp_id, dados in jogos_plataforma_e_dias.items():
                logger.debug(f"ServicoDeLocacao: Processando jogo {jp_id} - Dados: {dados}")
                dias = int(dados.get('dias', 0))
                quantidade = int(dados.get('quantidade', 1))  # Default 1 se não especificado
                
                if dias <= 0:
                    msg = f"Número de dias inválido: {dias}"
                    logger.error(f"ServicoDeLocacao: {msg}")
                    raise ValueError(msg)
                    
                if quantidade <= 0:
                    msg = f"Quantidade inválida: {quantidade}"
                    logger.error(f"ServicoDeLocacao: {msg}")
                    raise ValueError(msg)
                    
                jogo_plataforma = self.jogo_repository.buscar_jogo_plataforma_por_id(jp_id)
                if not jogo_plataforma:
                    msg = f"Combinação de Jogo/Plataforma com ID {jp_id} não encontrada."
                    logger.error(f"ServicoDeLocacao: {msg}")
                    raise ValueError(msg)
                
                logger.debug(f"ServicoDeLocacao: Jogo encontrado: {jogo_plataforma.jogo.titulo}")
                
                # Cria a entidade ItemLocacao, que pertence ao domínio
                item = ItemLocacao(
                    jogo_plataforma=jogo_plataforma,
                    dias=dias,
                    quantidade=quantidade
                )
                itens_locacao.append(item)
                logger.debug(f"ServicoDeLocacao: Item adicionado à locação - dias: {dias}, quantidade: {quantidade}")
                
        except (TypeError, ValueError) as e:
            msg = f"Dados de locação inválidos: {str(e)}"
            logger.error(f"ServicoDeLocacao: {msg}")
            raise ValueError(msg)

        # Passo 3: Criar o objeto de domínio principal (Locacao)
        nova_locacao = Locacao(
            cliente=cliente,
            itens=itens_locacao
        )
        
        # Passo 4: Calcular o valor total
        nova_locacao.calcular_e_atualizar_valor_total()

        # TODO: Passo 5 (Opcional) - Processar pagamento através de um Gateway de Pagamento
        # if self.pagamento_gateway.processar(nova_locacao):

        # Passo 6: Salvar a locação no banco de dados usando a porta do repositório
        locacao_salva = self.locacao_repository.salvar(nova_locacao)

        # TODO: Passo 6 (Opcional) - Enviar e-mail de confirmação via Gateway de E-mail

        # Passo 7: Retornar a locação criada
        return locacao_salva

    def buscar_locacao(self, locacao_id: int) -> Locacao:
        """Busca uma locação pelo ID."""
        locacao = self.locacao_repository.buscar_por_id(locacao_id)
        if not locacao:
            raise ValueError(f"Locação com ID {locacao_id} não encontrada.")
        return locacao

    def listar_locacoes(self) -> List[Locacao]:
        """Lista todas as locações."""
        return self.locacao_repository.listar_todos()

    def listar_locacoes_cliente(self, cliente_id: int) -> List[Locacao]:
        """Lista todas as locações de um cliente."""
        # Verifica se o cliente existe
        cliente = self.cliente_repository.buscar_por_id(cliente_id)
        if not cliente:
            raise ValueError(f"Cliente com ID {cliente_id} não encontrado.")
        
        # Retorna as locações do cliente
        return self.locacao_repository.listar_por_cliente(cliente_id)

    def cancelar_locacao(self, locacao_id: int) -> Locacao:
        """Cancela uma locação existente."""
        # Busca a locação
        locacao = self.locacao_repository.buscar_por_id(locacao_id)
        if not locacao:
            raise ValueError(f"Locação com ID {locacao_id} não encontrada.")
            
        # Verifica se já está cancelada
        if locacao.status == StatusLocacao.CANCELADA:
            raise ValueError("Esta locação já está cancelada.")
            
        # Atualiza o status
        locacao.status = StatusLocacao.CANCELADA
        
        # Salva as alterações
        return self.locacao_repository.salvar(locacao)
    
    def adicionar_jogo_a_locacao(self, locacao_id: int, jogo_plataforma_id: int, dias: int) -> Locacao:
        """Adiciona um jogo a uma locação existente."""
        # Validações
        if not isinstance(dias, int) or dias <= 0:
            raise ValueError("Número de dias inválido.")
            
        # Busca a locação
        locacao = self.locacao_repository.buscar_por_id(locacao_id)
        if not locacao:
            raise ValueError(f"Locação com ID {locacao_id} não encontrada.")
            
        # Verifica se está cancelada
        if locacao.status == StatusLocacao.CANCELADA:
            raise ValueError("Não é possível adicionar jogos a uma locação cancelada.")
            
        # Busca o jogo/plataforma
        jogo_plataforma = self.jogo_repository.buscar_jogo_plataforma_por_id(jogo_plataforma_id)
        if not jogo_plataforma:
            raise ValueError(f"Combinação de Jogo/Plataforma com ID {jogo_plataforma_id} não encontrada.")
        
        # Cria o novo item
        novo_item = ItemLocacao(
            jogo_plataforma=jogo_plataforma,
            dias=dias
        )
        
        # Adiciona à locação
        locacao.itens.append(novo_item)
        
        # Recalcula o valor total usando o método correto
        locacao.calcular_e_atualizar_valor_total()
        
        # Salva as alterações
        return self.locacao_repository.salvar(locacao)