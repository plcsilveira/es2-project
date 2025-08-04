from flask import Blueprint, request, jsonify
from game_rent_hub.core.ports.cliente_service import IClienteService

class ClienteController:
    """
    Controller para gerenciar endpoints relacionados a clientes.
    Implementa o padrão Controller do MVC.
    """
    
    def __init__(self, service: IClienteService):
        """
        Inicializa o controller com suas dependências.
        
        Args:
            service: Implementação do serviço de cliente
        """
        self._service = service
        self._blueprint = Blueprint('cliente_bp', __name__)
        self._registrar_rotas()
        
    @property
    def blueprint(self) -> Blueprint:
        """Retorna o blueprint com as rotas configuradas."""
        return self._blueprint
        
    def _cliente_para_dict(self, cliente):
        """Converte um cliente em um dicionário para resposta JSON."""
        return {
            "id": cliente.id,
            "nome": cliente.nome,
            "email": cliente.email,
            "telefone": cliente.telefone
        }
    
    def _registrar_rotas(self):
        """Registra todas as rotas do blueprint."""
        
        @self._blueprint.route('/clientes', methods=['GET'])
        def listar_clientes():
            """Lista todos os clientes."""
            try:
                clientes = self._service.listar_clientes()
                return jsonify([self._cliente_para_dict(c) for c in clientes])
            except Exception:
                return jsonify({"erro": "Erro interno ao listar clientes"}), 500

        @self._blueprint.route('/clientes/<int:cliente_id>', methods=['GET'])
        def buscar_cliente(cliente_id):
            """Busca um cliente pelo ID."""
            try:
                cliente = self._service.buscar_cliente(cliente_id)
                if not cliente:
                    return jsonify({"erro": "Cliente não encontrado"}), 404
                return jsonify(self._cliente_para_dict(cliente))
            except Exception:
                return jsonify({"erro": "Erro interno ao buscar cliente"}), 500

        @self._blueprint.route('/clientes', methods=['POST'])
        def criar_cliente():
            """
            Endpoint para criar um novo cliente.
            Espera um JSON no corpo da requisição, ex:
            {
                "nome": "João Silva",
                "email": "joao@email.com",
                "telefone": "11999999999",
                "senha": "123456"
            }
            """
            print("[DEBUG] ClienteController: Iniciando criação de cliente")
            dados = request.get_json()
            print(f"[DEBUG] ClienteController: Dados recebidos: {dados}")

            # Validação básica dos dados
            campos_obrigatorios = ['nome', 'email', 'telefone', 'senha']
            for campo in campos_obrigatorios:
                if campo not in dados:
                    erro = f"Campo {campo} é obrigatório"
                    print(f"[ERROR] ClienteController: {erro}")
                    return jsonify({"erro": erro}), 400

            try:
                print("[DEBUG] ClienteController: Chamando serviço para criar cliente")
                # O controller apenas delega a chamada para o serviço
                novo_cliente = self._service.criar_cliente(
                    nome=dados['nome'],
                    email=dados['email'],
                    telefone=dados['telefone'],
                    senha=dados['senha']
                )

                # Retornar o cliente criado (sem a senha)
                return jsonify(self._cliente_para_dict(novo_cliente)), 201

            except ValueError as e:
                return jsonify({"erro": str(e)}), 400
            except Exception:
                return jsonify({"erro": "Erro interno ao criar cliente"}), 500

        @self._blueprint.route('/clientes/<int:cliente_id>', methods=['PUT'])
        def atualizar_cliente(cliente_id):
            """
            Atualiza os dados de um cliente.
            Espera um JSON no corpo da requisição com os campos a serem atualizados.
            """
            dados = request.get_json()
            if not dados:
                return jsonify({"erro": "Dados não fornecidos"}), 400

            try:
                cliente = self._service.atualizar_cliente(
                    cliente_id,
                    nome=dados.get('nome'),
                    email=dados.get('email'),
                    telefone=dados.get('telefone')
                )
                return jsonify(self._cliente_para_dict(cliente))
            except ValueError as e:
                return jsonify({"erro": str(e)}), 404
            except Exception:
                return jsonify({"erro": "Erro interno ao atualizar cliente"}), 500

        @self._blueprint.route('/clientes/<int:cliente_id>', methods=['DELETE'])
        def excluir_cliente(cliente_id):
            """Exclui um cliente."""
            try:
                self._service.excluir_cliente(cliente_id)
                return '', 204
            except ValueError as e:
                return jsonify({"erro": str(e)}), 404
            except Exception:
                return jsonify({"erro": "Erro interno ao excluir cliente"}), 500

        @self._blueprint.route('/clientes/<int:cliente_id>/locacoes', methods=['GET'])
        def listar_locacoes_cliente(cliente_id):
            """Lista todas as locações de um cliente específico."""
            try:
                locacoes = self._service.listar_locacoes_cliente(cliente_id)
                return jsonify([{
                    "id": loc.id,
                    "data": loc.data.isoformat(),
                    "valor_total": str(loc.valor_total),
                    "itens": len(loc.itens)
                } for loc in locacoes])
            except ValueError as e:
                return jsonify({"erro": str(e)}), 404
            except Exception:
                return jsonify({"erro": "Erro interno ao listar locações"}), 500
