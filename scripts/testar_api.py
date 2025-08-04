#!/usr/bin/env python3
import requests
import logging

# Configuração de logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# URL base da API
BASE_URL = "http://localhost:5000/api"

def teste_criar_locacao():
    """Testa a criação de uma nova locação"""
    logger.info("\n=== Testando criação de locação ===")
    
    # Dados da locação
    dados_locacao = {
        "cliente_id": 3, 
        "itens": [
            {
                "jogo_plataforma_id": 1,  # Assumindo que existe um jogo_plataforma com ID 1
                "dias": 5,
                "quantidade": 1
            }
        ]
    }

    try:
        response = requests.post(f"{BASE_URL}/locacoes", json=dados_locacao)
        if response.status_code == 201:
            locacao = response.json()
            logger.info("✅ Locação criada com sucesso!")
            logger.info(f"ID da locação: {locacao['id']}")
            logger.info(f"Cliente: {locacao['cliente']['nome']}")
            logger.info(f"Valor total: R$ {locacao['valor_total']}")
            for item in locacao['itens']:
                logger.info(f"Jogo: {item['jogo']['titulo']} ({item['jogo']['plataforma']})")
                logger.info(f"Dias: {item['dias']}")
                logger.info(f"Preço diário: R$ {item['preco_diario']}")
                logger.info(f"Valor total do item: R$ {item['valor_total']}")
            return locacao['id']
        else:
            logger.error(f"❌ Erro ao criar locação: {response.json()}")
            return None
    except Exception as e:
        logger.error(f"❌ Exceção ao criar locação: {str(e)}")
        return None

def teste_buscar_locacao(locacao_id):
    """Testa a busca de uma locação específica"""
    logger.info("\n=== Testando busca de locação ===")
    
    try:
        response = requests.get(f"{BASE_URL}/locacoes/{locacao_id}")
        if response.status_code == 200:
            locacao = response.json()
            logger.info("✅ Locação encontrada!")
            logger.info(f"Status: {locacao['status']}")
            logger.info(f"Valor total: R$ {locacao['valor_total']}")
            return True
        else:
            logger.error(f"❌ Erro ao buscar locação: {response.json()}")
            return False
    except Exception as e:
        logger.error(f"❌ Exceção ao buscar locação: {str(e)}")
        return False

def teste_adicionar_jogo(locacao_id):
    """Testa a adição de um novo jogo a uma locação existente"""
    logger.info("\n=== Testando adição de jogo à locação ===")
    
    dados_jogo = {
        "jogo_plataforma_id": 2,  # Assumindo que existe um jogo_plataforma com ID 2
        "dias": 3,
        "quantidade": 1
    }

    try:
        response = requests.post(
            f"{BASE_URL}/locacoes/{locacao_id}/jogos", 
            json=dados_jogo
        )
        if response.status_code == 200:
            locacao = response.json()
            logger.info("✅ Jogo adicionado com sucesso!")
            logger.info(f"Novo valor total: R$ {locacao['valor_total']}")
            return True
        else:
            logger.error(f"❌ Erro ao adicionar jogo: {response.json()}")
            return False
    except Exception as e:
        logger.error(f"❌ Exceção ao adicionar jogo: {str(e)}")
        return False

def teste_listar_locacoes():
    """Testa a listagem de todas as locações"""
    logger.info("\n=== Testando listagem de locações ===")
    
    try:
        response = requests.get(f"{BASE_URL}/locacoes")
        if response.status_code == 200:
            locacoes = response.json()
            logger.info("✅ Locações listadas com sucesso!")
            logger.info(f"Total de locações: {len(locacoes)}")
            return True
        else:
            logger.error(f"❌ Erro ao listar locações: {response.json()}")
            return False
    except Exception as e:
        logger.error(f"❌ Exceção ao listar locações: {str(e)}")
        return False

def teste_cancelar_locacao(locacao_id):
    """Testa o cancelamento de uma locação"""
    logger.info("\n=== Testando cancelamento de locação ===")
    
    try:
        response = requests.post(f"{BASE_URL}/locacoes/{locacao_id}/cancelar")
        if response.status_code == 200:
            locacao = response.json()
            logger.info("✅ Locação cancelada com sucesso!")
            logger.info(f"Status final: {locacao['status']}")
            return True
        else:
            logger.error(f"❌ Erro ao cancelar locação: {response.json()}")
            return False
    except Exception as e:
        logger.error(f"❌ Exceção ao cancelar locação: {str(e)}")
        return False

def executar_testes():
    """Executa todos os testes em sequência"""
    logger.info("🚀 Iniciando testes da API...")

    # Testa listagem inicial
    teste_listar_locacoes()

    # Cria uma nova locação e executa testes com ela
    locacao_id = teste_criar_locacao()
    if locacao_id:
        teste_buscar_locacao(locacao_id)
        teste_adicionar_jogo(locacao_id)
        teste_cancelar_locacao(locacao_id)

    # Testa listagem final
    teste_listar_locacoes()

    logger.info("\n✨ Testes concluídos!")

if __name__ == "__main__":
    executar_testes()
