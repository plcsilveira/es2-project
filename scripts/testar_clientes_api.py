#!/usr/bin/env python3
import requests
import logging

# Configuração de logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# URL base da API
BASE_URL = "http://localhost:5000/api"

def criar_cliente(nome, email, telefone):
    """Cria um novo cliente via API"""
    dados_cliente = {
        "nome": nome,
        "email": email,
        "telefone": telefone,
        "senha": "123456"  # Senha padrão para testes
    }
    
    try:
        response = requests.post(f"{BASE_URL}/clientes", json=dados_cliente)
        if response.status_code == 201:
            cliente = response.json()
            logger.info(f"✅ Cliente criado com sucesso: {cliente['nome']} (ID: {cliente['id']})")
            return cliente['id']
        else:
            logger.error(f"❌ Erro ao criar cliente: {response.json()}")
            return None
    except Exception as e:
        logger.error(f"❌ Exceção ao criar cliente: {str(e)}")
        return None

def criar_dados_teste():
    """Cria alguns clientes para teste"""
    logger.info("🚀 Criando clientes de teste...")
    
    clientes = [
        {
            "nome": "Maria Silva Santos",
            "email": "maria@email.com",
            "telefone": "11999999999"
        },
        {
            "nome": "João Oliveira",
            "email": "joao@email.com",
            "telefone": "11988888888"
        },
        {
            "nome": "Ana Carolina Souza",
            "email": "ana@email.com",
            "telefone": "11977777777"
        }
    ]
    
    ids_criados = []
    for cliente in clientes:
        cliente_id = criar_cliente(**cliente)
        if cliente_id:
            ids_criados.append(cliente_id)
    
    logger.info(f"✨ {len(ids_criados)} clientes criados com sucesso!")
    return ids_criados

if __name__ == "__main__":
    criar_dados_teste()
