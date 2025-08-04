import re
from game_rent_hub.database import db
from sqlalchemy.orm import relationship

class Cliente(db.Model):
    """
    Representa a entidade Cliente e a tabela 'clientes' no banco de dados.
    Esta é uma entidade de domínio que também atua como modelo de persistência.
    """
    
    # Define o nome da tabela no banco de dados
    __tablename__ = 'clientes'
    
    # Mapeia os atributos da classe para as colunas da tabela
    # nullable=False e unique=True são as "Bean Validations" para o banco de dados
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False, unique=True)
    telefone = db.Column(db.String(20), nullable=False, unique=True)
    senha = db.Column(db.String(255), nullable=False) # Senhas devem ser armazenadas como hash
    
    # Define o relacionamento com a entidade Locacao
    # O backref cria um atributo 'cliente' na classe Locacao automaticamente
    locacoes = relationship("Locacao", backref="cliente", lazy=True)
    
    def __init__(self, nome: str, email: str, telefone: str, senha: str):
        """
        Construtor da classe Cliente.
        Realiza validações dos dados antes de criar o objeto.
        """
        self.validar_nome(nome)
        self.validar_email(email)
        self.validar_telefone(telefone)
        self.validar_senha(senha)
        
        self.nome = nome
        self.email = email
        self.telefone = telefone
        self.senha = senha
    
    @staticmethod
    def validar_nome(nome: str) -> None:
        """Valida o nome do cliente."""
        if not nome or len(nome.strip()) < 3:
            raise ValueError("Nome deve ter pelo menos 3 caracteres")
        if len(nome) > 100:
            raise ValueError("Nome não pode ter mais de 100 caracteres")
    
    @staticmethod
    def validar_email(email: str) -> None:
        """Valida o email do cliente."""
        if not email:
            raise ValueError("Email é obrigatório")
            
        # Regex básico para validação de email
        padrao = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(padrao, email):
            raise ValueError("Email inválido")
        
        if len(email) > 100:
            raise ValueError("Email não pode ter mais de 100 caracteres")
    
    @staticmethod
    def validar_telefone(telefone: str) -> None:
        """Valida o telefone do cliente."""
        if not telefone:
            raise ValueError("Telefone é obrigatório")
            
        # Remove caracteres não numéricos
        numeros = re.sub(r'\D', '', telefone)
        
        # Verifica se tem entre 10 e 11 dígitos (com ou sem DDD)
        if len(numeros) < 10 or len(numeros) > 11:
            raise ValueError("Telefone inválido. Deve ter entre 10 e 11 dígitos")
    
    @staticmethod
    def validar_senha(senha: str) -> None:
        """Valida a senha do cliente."""
        if not senha:
            raise ValueError("Senha é obrigatória")
            
        if len(senha) < 6:
            raise ValueError("Senha deve ter pelo menos 6 caracteres")
            
        # Removemos a validação de tamanho máximo pois ela só deve ser aplicada
        # à senha original, não à hash que será gerada depois