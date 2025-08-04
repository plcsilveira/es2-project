from typing import List
from game_rent_hub.core.ports.cliente_repository import IClienteRepository
from game_rent_hub.core.domain.cliente import Cliente
from game_rent_hub.database import db

class SQLClienteRepository(IClienteRepository):
    """
    Esta é a classe de Adaptador de Saída para o repositório de Cliente.
    Ela implementa a porta IClienteRepository usando a tecnologia SQLAlchemy.
    """

    def salvar(self, cliente: Cliente) -> Cliente:
        """Salva ou atualiza um cliente no banco de dados."""
        print(f"[DEBUG] SQLClienteRepository: Salvando cliente - email: {cliente.email}")
        try:
            db.session.add(cliente)
            print("[DEBUG] SQLClienteRepository: Cliente adicionado à sessão")
            db.session.commit()
            print(f"[DEBUG] SQLClienteRepository: Commit realizado com sucesso. ID do cliente: {cliente.id}")
            return cliente
        except Exception as e:
            print(f"[ERROR] SQLClienteRepository: Erro ao salvar cliente: {str(e)}")
            db.session.rollback()
            raise

    def buscar_por_id(self, id: int) -> Cliente | None:
        """Busca um cliente pelo ID."""
        print(f"[DEBUG] SQLClienteRepository: Buscando cliente por ID: {id}")
        cliente = Cliente.query.get(id)
        if cliente:
            print("[DEBUG] SQLClienteRepository: Cliente encontrado")
        else:
            print("[DEBUG] SQLClienteRepository: Cliente não encontrado")
        return cliente
        
    def buscar_por_email(self, email: str) -> Cliente | None:
        """Busca um cliente pelo email."""
        print(f"[DEBUG] SQLClienteRepository: Buscando cliente por email: {email}")
        cliente = Cliente.query.filter_by(email=email).first()
        if cliente:
            print("[DEBUG] SQLClienteRepository: Cliente encontrado")
        else:
            print("[DEBUG] SQLClienteRepository: Cliente não encontrado")
        return cliente
        
    def buscar_por_telefone(self, telefone: str) -> Cliente | None:
        """Busca um cliente pelo telefone."""
        print(f"[DEBUG] SQLClienteRepository: Buscando cliente por telefone: {telefone}")
        cliente = Cliente.query.filter_by(telefone=telefone).first()
        if cliente:
            print("[DEBUG] SQLClienteRepository: Cliente encontrado")
        else:
            print("[DEBUG] SQLClienteRepository: Cliente não encontrado")
        return cliente
        
    def listar_todos(self) -> List[Cliente]:
        """Lista todos os clientes."""
        return Cliente.query.all()
        
    def excluir(self, cliente: Cliente) -> None:
        """Exclui um cliente do banco de dados."""
        db.session.delete(cliente)
        db.session.commit()