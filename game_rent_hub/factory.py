from flask import Flask
from config import Config
from .database import db

# Importe as implementações concretas (Adaptadores)
from .adapters.persistence.sql_cliente_repository import SQLClienteRepository
from .adapters.persistence.sql_jogo_repository import SQLJogoRepository
from .adapters.persistence.sql_locacao_repository import SQLLocacaoRepository

# Importe os controladores
from .adapters.rest.cliente_controller import ClienteController
from .adapters.rest.locacao_controller import LocacaoController

# Importe os serviços do Core
from .core.services.locacao_service import ServicoDeLocacao
from .core.services.cliente_service import ServicoDeCliente

def create_app(config_class=Config):
    """
    Esta é a Application Factory.
    Ela constrói e configura a aplicação e seus componentes.
    """
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Inicializa o SQLAlchemy com as configurações da aplicação
    db.init_app(app)

    # --- Injeção de Dependência (Onde a Mágica Acontece) ---
    # Aqui nós conectamos as implementações concretas (adaptadores)
    # com a lógica de negócio (serviços).

    # 1. Instanciamos os adaptadores de repositório concretos
    cliente_repo = SQLClienteRepository()
    jogo_repo = SQLJogoRepository()
    locacao_repo = SQLLocacaoRepository()

    # 2. Instanciamos os serviços do Core, injetando os repositórios (adaptadores de saída)
    servico_de_cliente = ServicoDeCliente(cliente_repository=cliente_repo)
    servico_de_locacao = ServicoDeLocacao(
        cliente_repository=cliente_repo,
        jogo_repository=jogo_repo,
        locacao_repository=locacao_repo
    )

    # 3. Instanciamos e registramos os controllers, injetando os serviços
    cliente_controller = ClienteController(servico_de_cliente)
    locacao_controller = LocacaoController(servico_de_locacao)

    app.register_blueprint(cliente_controller.blueprint, url_prefix='/api')
    app.register_blueprint(locacao_controller.blueprint, url_prefix='/api')

    return app