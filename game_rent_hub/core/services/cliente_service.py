from typing import List, Optional
from werkzeug.security import generate_password_hash

from ..domain.cliente import Cliente
from ..domain.locacao import Locacao
from ..ports.cliente_service import IClienteService
from ..ports.cliente_repository import IClienteRepository

class ServicoDeCliente(IClienteService):

    """Implementação do serviço de clientes."""
    
    def __init__(self, cliente_repository: IClienteRepository):
        self.cliente_repository = cliente_repository
    
    def criar_cliente(self, nome: str, email: str, telefone: str, senha: str) -> Cliente:
        """
        Cria um novo cliente.
        
        Args:
            nome: Nome do cliente
            email: Email do cliente
            telefone: Telefone do cliente
            senha: Senha do cliente (será hasheada)
            
        Returns:
            Cliente: O cliente criado
            
        Raises:
            ValueError: Se o email ou telefone já estiverem cadastrados
        """
        print(f"[DEBUG] ServicoDeCliente: Iniciando criação de cliente - nome: {nome}, email: {email}")
        
        # Verificar se já existe cliente com este email ou telefone
        print("[DEBUG] ServicoDeCliente: Verificando email duplicado")
        if self.cliente_repository.buscar_por_email(email):
            print(f"[ERROR] ServicoDeCliente: Email {email} já cadastrado")
            raise ValueError("Email já cadastrado")
            
        print("[DEBUG] ServicoDeCliente: Verificando telefone duplicado")
        if self.cliente_repository.buscar_por_telefone(telefone):
            print(f"[ERROR] ServicoDeCliente: Telefone {telefone} já cadastrado")
            raise ValueError("Telefone já cadastrado")
            
        print("[DEBUG] ServicoDeCliente: Criando novo cliente")
        try:
            senha_hash = generate_password_hash(senha)
            print("[DEBUG] ServicoDeCliente: Senha hasheada com sucesso")
            
            # Criar novo cliente com senha hasheada
            novo_cliente = Cliente(
                nome=nome,
                email=email,
                telefone=telefone,
                senha=senha_hash
            )
            print("[DEBUG] ServicoDeCliente: Objeto Cliente criado com sucesso")
            
            # Salvar no repositório
            print("[DEBUG] ServicoDeCliente: Salvando cliente no repositório")
            cliente_salvo = self.cliente_repository.salvar(novo_cliente)
            print(f"[DEBUG] ServicoDeCliente: Cliente salvo com ID: {cliente_salvo.id}")
            return cliente_salvo
            
        except Exception as e:
            print(f"[ERROR] ServicoDeCliente: Erro ao criar cliente: {str(e)}")
            raise
        
        # Salvar e retornar
        return self.cliente_repository.salvar(novo_cliente)
    
    def buscar_cliente(self, id: int) -> Optional[Cliente]:
        """Busca um cliente por ID."""
        return self.cliente_repository.buscar_por_id(id)
        
    def listar_clientes(self) -> List[Cliente]:
        """Lista todos os clientes."""
        return self.cliente_repository.listar_todos()
    
    def atualizar_cliente(
        self,
        cliente_id: int,
        nome: Optional[str] = None,
        email: Optional[str] = None,
        telefone: Optional[str] = None
    ) -> Cliente:
        """Atualiza os dados de um cliente."""
        # Buscar o cliente
        cliente = self.buscar_cliente(cliente_id)
        if not cliente:
            raise ValueError(f"Cliente com ID {cliente_id} não encontrado")
            
        # Se for atualizar o email, verificar se já existe
        if email and email != cliente.email:
            if self.cliente_repository.buscar_por_email(email):
                raise ValueError("Email já cadastrado")
            cliente.email = email
            
        # Se for atualizar o telefone, verificar se já existe
        if telefone and telefone != cliente.telefone:
            if self.cliente_repository.buscar_por_telefone(telefone):
                raise ValueError("Telefone já cadastrado")
            cliente.telefone = telefone
            
        # Atualizar o nome se fornecido
        if nome:
            cliente.nome = nome
            
        # Salvar as alterações
        return self.cliente_repository.salvar(cliente)
    
    def excluir_cliente(self, cliente_id: int) -> None:
        """Exclui um cliente."""
        # Verificar se o cliente existe
        cliente = self.buscar_cliente(cliente_id)
        if not cliente:
            raise ValueError(f"Cliente com ID {cliente_id} não encontrado")
            
        # Verificar se o cliente tem locações
        if cliente.locacoes:
            raise ValueError("Não é possível excluir cliente com locações")
            
        # Excluir o cliente
        self.cliente_repository.excluir(cliente)
    
    def listar_locacoes_cliente(self, cliente_id: int) -> List[Locacao]:
        """Lista todas as locações de um cliente."""
        cliente = self.buscar_cliente(cliente_id)
        if not cliente:
            raise ValueError(f"Cliente com ID {cliente_id} não encontrado")
        return cliente.locacoes
