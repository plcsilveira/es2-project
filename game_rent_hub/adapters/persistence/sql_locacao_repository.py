from typing import List
import logging
from game_rent_hub.core.ports.locacao_repository import ILocacaoRepository
from game_rent_hub.core.domain.locacao import Locacao
from game_rent_hub.database import db

logger = logging.getLogger(__name__)

class SQLLocacaoRepository(ILocacaoRepository):
    """Implementação da porta de repositório de Locação com SQLAlchemy."""

    def salvar(self, locacao: Locacao) -> Locacao:
        """
        Salva ou atualiza uma locação.
        Graças ao `cascade` que definimos no modelo Locacao,
        o SQLAlchemy salvará a locação e todos os seus itens
        relacionados em uma única transação.
        """
        try:
            logger.debug(f"SQLLocacaoRepository: Tentando salvar locação - Cliente ID: {locacao.cliente_id}, "
                        f"Total Itens: {len(locacao.itens)}, Valor Total: {locacao.valor_total}")
            db.session.add(locacao)
            db.session.commit()
            logger.debug(f"SQLLocacaoRepository: Locação salva com sucesso - ID: {locacao.id}")
            return locacao
        except Exception as e:
            logger.error(f"SQLLocacaoRepository: Erro ao salvar locação - {str(e)}")
            db.session.rollback()
            raise

    def buscar_por_id(self, id: int) -> Locacao | None:
        """Busca uma locação por ID."""
        try:
            logger.debug(f"SQLLocacaoRepository: Buscando locação por ID: {id}")
            locacao = db.session.get(Locacao, id)
            if locacao:
                logger.debug(f"SQLLocacaoRepository: Locação encontrada - Cliente ID: {locacao.cliente_id}")
            else:
                logger.debug("SQLLocacaoRepository: Locação não encontrada")
            return locacao
        except Exception as e:
            logger.error(f"SQLLocacaoRepository: Erro ao buscar locação - {str(e)}")
            raise
    
    def listar_todos(self) -> List[Locacao]:
        """Lista todas as locações."""
        try:
            logger.debug("SQLLocacaoRepository: Listando todas as locações")
            locacoes = Locacao.query.order_by(db.desc(Locacao.data)).all()
            logger.debug(f"SQLLocacaoRepository: {len(locacoes)} locações encontradas")
            return locacoes
        except Exception as e:
            logger.error(f"SQLLocacaoRepository: Erro ao listar locações - {str(e)}")
            raise
    
    def listar_por_cliente(self, cliente_id: int) -> List[Locacao]:
        """Lista todas as locações de um cliente."""
        try:
            logger.debug(f"SQLLocacaoRepository: Listando locações do cliente {cliente_id}")
            locacoes = Locacao.query.filter_by(cliente_id=cliente_id).order_by(db.desc(Locacao.data)).all()
            logger.debug(f"SQLLocacaoRepository: {len(locacoes)} locações encontradas para o cliente {cliente_id}")
            return locacoes
        except Exception as e:
            logger.error(f"SQLLocacaoRepository: Erro ao listar locações do cliente - {str(e)}")
            raise
    
    def deletar(self, id: int) -> bool:
        """
        Deleta uma locação por ID.
        Retorna True se a locação foi deletada, False se não foi encontrada.
        """
        locacao = self.buscar_por_id(id)
        if locacao:
            db.session.delete(locacao)
            db.session.commit()
            return True
        return False