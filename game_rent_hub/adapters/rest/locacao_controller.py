from flask import Blueprint, request, jsonify
import logging
from game_rent_hub.core.ports.locacao_service import ILocacaoService, ItemLocacaoInfo

logger = logging.getLogger(__name__)

class LocacaoController:
    """
    Controller para gerenciar endpoints relacionados a locações.
    Implementa o padrão Controller do MVC.
    """
    
    def __init__(self, service: ILocacaoService):
        """
        Inicializa o controller com suas dependências.
        
        Args:
            service: Implementação do serviço de locação
        """
        self._service = service
        self._blueprint = Blueprint('locacao_bp', __name__)
        self._registrar_rotas()
        
    @property
    def blueprint(self) -> Blueprint:
        """Retorna o blueprint com as rotas configuradas."""
        return self._blueprint
        
    def _locacao_para_dict(self, locacao):
        """Converte uma locação em um dicionário para resposta JSON."""
        return {
            "id": locacao.id,
            "cliente": {
                "id": locacao.cliente.id,
                "nome": locacao.cliente.nome
            },
            "data": locacao.data.isoformat(),
            "status": locacao.status,
            "valor_total": str(locacao.valor_total),
            "itens": [{
                "jogo": {
                    "id": item.jogo_plataforma.jogo.id,
                    "titulo": item.jogo_plataforma.jogo.titulo,
                    "plataforma": item.jogo_plataforma.plataforma.nome
                },
                "dias": item.dias,
                "quantidade": item.quantidade,
                "preco_diario": str(item.preco_no_momento),
                "valor_total": str(item.calcular_subtotal())
            } for item in locacao.itens]
        }
    
    def _registrar_rotas(self):
        """Registra todas as rotas do blueprint."""
        
        @self._blueprint.route('/locacoes', methods=['GET'])
        def listar_locacoes():
            """Lista todas as locações."""
            try:
                locacoes = self._service.listar_locacoes()
                return jsonify([self._locacao_para_dict(loc) for loc in locacoes])
            except Exception:
                return jsonify({"erro": "Erro interno ao listar locações"}), 500

        @self._blueprint.route('/locacoes/<int:locacao_id>', methods=['GET'])
        def buscar_locacao(locacao_id):
            """Busca uma locação pelo ID."""
            try:
                locacao = self._service.buscar_locacao(locacao_id)
                if not locacao:
                    return jsonify({"erro": "Locação não encontrada"}), 404
                return jsonify(self._locacao_para_dict(locacao))
            except ValueError as e:
                return jsonify({"erro": str(e)}), 404
            except Exception:
                return jsonify({"erro": "Erro interno ao buscar locação"}), 500

        @self._blueprint.route('/locacoes', methods=['POST'])
        def criar_locacao():
            """
            Cria uma nova locação.
            Espera um JSON no formato:
            {
                "cliente_id": 123,
                "itens": [
                    {
                        "jogo_plataforma_id": 456,
                        "dias": 5
                    }
                ]
            }
            """
            dados = request.get_json()
            logger.debug(f"LocacaoController: Recebido request para criar locação - dados: {dados}")

            # Validação básica
            if not dados or not dados.get('cliente_id') or not dados.get('itens'):
                msg = "Dados da locação inválidos. Necessário cliente_id e itens."
                logger.error(f"LocacaoController: {msg}")
                return jsonify({"erro": msg}), 400

            try:
                # Converte a lista de itens em um dicionário {jogo_plataforma_id: ItemLocacaoInfo}
                jogos_plataforma_e_dias = {}
                for item in dados['itens']:
                    try:
                        jp_id = int(item['jogo_plataforma_id'])
                        dias = int(item['dias'])
                        quantidade = int(item.get('quantidade', 1))
                        
                        if dias <= 0:
                            raise ValueError(f"Dias deve ser maior que zero, recebido: {dias}")
                        if quantidade <= 0:
                            raise ValueError(f"Quantidade deve ser maior que zero, recebido: {quantidade}")
                        
                        jogos_plataforma_e_dias[jp_id] = ItemLocacaoInfo(
                            dias=dias,
                            quantidade=quantidade
                        )
                    except (KeyError, ValueError) as e:
                        msg = f"Dados inválidos no item: {item}. Erro: {str(e)}"
                        logger.error(f"LocacaoController: {msg}")
                        return jsonify({"erro": msg}), 400
            except Exception as e:
                msg = f"Erro ao processar dados da locação: {str(e)}"
                logger.error(f"LocacaoController: {msg}")
                return jsonify({"erro": msg}), 400

            try:
                logger.debug(f"LocacaoController: Chamando serviço para criar locação - cliente_id: {dados['cliente_id']}, "
                           f"total_itens: {len(jogos_plataforma_e_dias)}")
                
                nova_locacao = self._service.realizar_locacao(
                    cliente_id=dados['cliente_id'],
                    jogos_plataforma_e_dias=jogos_plataforma_e_dias
                )
                
                logger.debug(f"LocacaoController: Locação criada com sucesso - ID: {nova_locacao.id}")
                return jsonify(self._locacao_para_dict(nova_locacao)), 201
                
            except ValueError as e:
                msg = str(e)
                logger.error(f"LocacaoController: Erro de validação ao criar locação - {msg}")
                return jsonify({"erro": msg}), 400
                
            except Exception as e:
                msg = f"Erro interno ao criar locação: {str(e)}"
                logger.error(f"LocacaoController: {msg}")
                return jsonify({"erro": msg}), 500

        @self._blueprint.route('/locacoes/<int:locacao_id>/cancelar', methods=['POST'])
        def cancelar_locacao(locacao_id):
            """Cancela uma locação existente."""
            try:
                locacao = self._service.cancelar_locacao(locacao_id)
                return jsonify(self._locacao_para_dict(locacao))
            except ValueError as e:
                return jsonify({"erro": str(e)}), 404
            except Exception:
                return jsonify({"erro": "Erro interno ao cancelar locação"}), 500

        @self._blueprint.route('/locacoes/<int:locacao_id>/jogos', methods=['POST'])
        def adicionar_jogo(locacao_id):
            """
            Adiciona um jogo a uma locação existente.
            Espera um JSON no formato:
            {
                "jogo_plataforma_id": 456,
                "dias": 5
            }
            """
            dados = request.get_json()

            if not dados or not dados.get('jogo_plataforma_id') or not dados.get('dias'):
                return jsonify({
                    "erro": "Dados inválidos. Necessário jogo_plataforma_id e dias."
                }), 400

            try:
                locacao = self._service.adicionar_jogo_a_locacao(
                    locacao_id=locacao_id,
                    jogo_plataforma_id=dados['jogo_plataforma_id'],
                    dias=dados['dias']
                )
                return jsonify(self._locacao_para_dict(locacao))
            except ValueError as e:
                return jsonify({"erro": str(e)}), 400
            except Exception:
                return jsonify({"erro": "Erro interno ao adicionar jogo"}), 500
