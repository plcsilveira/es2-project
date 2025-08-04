# GameRent Hub - Guia para Agentes AI

## 🏗️ Arquitetura do Projeto

Este é um projeto Python que implementa uma API para locação de jogos usando Arquitetura Hexagonal (Ports & Adapters).

### Decisão de Design Importante

O projeto usa uma abordagem pragmática onde as entidades de domínio herdam de `db.Model` do SQLAlchemy. Esta é uma decisão consciente de trade-off para simplificar o código, mantendo o foco na separação via portas.

### Estrutura do Projeto

```
game_rent_hub/
├── core/                  # Núcleo da aplicação (domínio)
│   ├── domain/           # Entidades de domínio
│   ├── ports/           # Interfaces (portas)
│   └── services/        # Implementação dos casos de uso
├── adapters/             # Adaptadores
│   ├── persistence/     # Implementações SQLAlchemy
│   └── rest/           # Controllers REST (Flask)
└── factory.py           # Configuração e DI
```

## 🔑 Padrões Principais

### Entidades de Domínio

- Herdam de `db.Model` do SQLAlchemy
- Implementam regras de negócio próprias
- Exemplo: `Locacao.calcular_e_atualizar_valor_total()` em `core/domain/locacao.py`

### Portas (Interfaces)

- Usam `abc.ABC` e `@abstractmethod`
- Documentação clara dos contratos
- Exemplo: `ILocacaoService` em `core/ports/locacao_service.py`

### Serviços

- Implementam portas de entrada
- Injeção de dependências via construtor
- Exemplo: `ServicoDeLocacao` em `core/services/locacao_service.py`

### Adaptadores

- Implementam portas de saída
- Mapeiam entre domínio e infraestrutura
- Exemplo: `SQLClienteRepository` em `adapters/persistence/sql_cliente_repository.py`

## 🛠️ Workflows de Desenvolvimento

### Setup do Ambiente

```bash
pdm install  # Instala dependências
flask db upgrade  # Aplica migrações
```

### Dependências Principais

- Flask >= 3.1.1
- SQLAlchemy >= 3.1.1
- Pydantic >= 2.11.7
- Python 3.12

## 📝 Convenções

### Nomenclatura

- Portas (interfaces): prefixo `I` (ex: `IClienteRepository`)
- Adaptadores SQL: prefixo `SQL` (ex: `SQLClienteRepository`)
- Serviços: sufixo `Service` (ex: `LocacaoService`)

### Validações

- Entidades validam seus próprios dados
- Serviços validam regras de negócio complexas
- Exceções customizadas para erros de domínio

### Documentação

- Docstrings em português
- Comentários explicam o "porquê", não o "o quê"
- TODOs marcam pontos de extensão futura
