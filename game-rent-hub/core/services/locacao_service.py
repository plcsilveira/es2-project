from datetime import date
from ..domain.locacao import Locacao
from ..domain.item_locacao import ItemLocacao
from ..ports.locacao_service import ILocacaoService
from ..ports.cliente_repository import IClienteRepository
from ..ports.jogo_repository import IJogoRepository
from ..ports.locacao_repository import ILocacaoRepository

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

    def realizar_locacao(self, cliente_id: int, jogos_plataforma_e_dias: dict) -> Locacao:
        # Passo 1: Buscar o cliente usando a porta do repositório
        cliente = self.cliente_repository.buscar_por_id(cliente_id)
        if not cliente:
            raise ValueError(f"Cliente com ID {cliente_id} não encontrado.")

        # Passo 2: Preparar os itens da locação e calcular o valor
        itens_locacao = []
        for jp_id, dias in jogos_plataforma_e_dias.items():
            jogo_plataforma = self.jogo_repository.buscar_jogo_plataforma_por_id(jp_id)
            if not jogo_plataforma:
                raise ValueError(f"Combinação de Jogo/Plataforma com ID {jp_id} não encontrada.")
            
            # Cria a entidade ItemLocacao, que pertence ao domínio
            item = ItemLocacao(jogo_plataforma=jogo_plataforma, dias=dias)
            itens_locacao.append(item)

        # Passo 3: Criar o objeto de domínio principal (Locacao)
        # A data da locação é registrada no momento da sua criação. [cite: 226]
        nova_locacao = Locacao(id=None, cliente=cliente, data=date.today(), itens=itens_locacao)
        # O valor total é calculado pela própria entidade Locacao. 

        # TODO: Passo 4 (Opcional) - Processar pagamento através de um Gateway de Pagamento
        # if self.pagamento_gateway.processar(nova_locacao):

        # Passo 5: Salvar a locação no banco de dados usando a porta do repositório
        locacao_salva = self.locacao_repository.salvar(nova_locacao)

        # TODO: Passo 6 (Opcional) - Enviar e-mail de confirmação via Gateway de E-mail

        # Passo 7: Retornar a locação criada
        return locacao_salva