# Projeto: API GameRent Hub - Arquitetura Hexagonal

Este projeto é uma implementação da API de back-end para um sistema de locadora de jogos digitais, desenvolvido como parte da disciplina de **Engenharia de Software II** (Atividade Etapa 03).

O principal objetivo do projeto é aplicar os conceitos de arquiteturas de software modernas, utilizando a **Arquitetura Hexagonal (Portas e Adaptadores)** para construir um sistema desacoplado, testável e de fácil manutenção.

## 🚀 Como Executar o Projeto

### Pré-requisitos

- Python 3.12
- PDM (Python Dependency Manager)
- Docker e Docker Compose

### 1. Configuração Inicial

1. Clone o repositório:

```bash
git clone https://github.com/plcsilveira/es2-project.git
cd es2-project
```

2. Instale as dependências com PDM:

```bash
pdm install
```

3. Inicie o banco de dados PostgreSQL com Docker:

```bash
docker-compose up -d
```

### 2. Configuração do Banco de Dados

Execute o seguinte comando para resetar o banco de dados e criar as tabelas:

```bash
pdm run reset-db
```

Este comando irá:

- Limpar o banco de dados existente
- Remover as migrações antigas
- Inicializar novas migrações
- Criar todas as tabelas necessárias

### 3. Carregar Dados Iniciais

Para carregar os dados iniciais do sistema:

```bash
pdm run init-data
```

### 4. Executar o Servidor

Para iniciar o servidor de desenvolvimento:

```bash
pdm run start
```

O servidor estará disponível em `http://127.0.0.1:5000`

### 5. Testar a API

Para testar os endpoints da API, você pode usar os scripts de teste incluídos:

1. Teste de criação de clientes:

```bash
pdm run test-api-clientes
```

2. Teste completo da API de locações:

```bash
pdm run test-api
```

## Conceitos Centrais

A arquitetura do projeto é baseada no padrão **Hexagonal (Ports & Adapters)**. Essa abordagem visa isolar a lógica de negócio principal (o "Core" ou "Hexágono") das dependências externas, como frameworks web, bancos de dados e serviços de terceiros.

- **Core (Domínio, Serviços e Portas):** Contém a lógica de negócio pura, sem nenhuma dependência de tecnologia externa. Ele define as regras e os casos de uso da aplicação.
- **Adaptadores:** Peças de código que "traduzem" a comunicação entre o `Core` e o mundo exterior. Dividem-se em:
  - **Adaptadores de Entrada (Driving):** Acionam o `Core`, como um Controller REST que recebe requisições HTTP.
  - **Adaptadores de Saída (Driven):** São acionados pelo `Core`, como um Repositório que persiste dados em um banco de dados.

## Estrutura do Projeto

A estrutura do projeto segue rigorosamente os princípios da Arquitetura Hexagonal:

### Estrutura de Diretórios

```
es2-project/
├── game_rent_hub/         # Pacote principal da aplicação
│   ├── core/             # O Hexágono - núcleo da aplicação
│   │   ├── domain/      # Entidades e regras de negócio
│   │   ├── ports/       # Interfaces (portas) de entrada e saída
│   │   └── services/    # Implementação dos casos de uso
│   │
│   ├── adapters/        # Adaptadores para o mundo exterior
│   │   ├── rest/        # Adaptadores de entrada (API REST)
│   │   └── persistence/ # Adaptadores de saída (Banco de dados)
│   │
│   ├── factory.py       # Configuração e injeção de dependências
│   └── database.py      # Configuração do SQLAlchemy
│
├── tests/               # Testes automatizados
├── config.py           # Configurações da aplicação
├── run.py             # Script de inicialização
└── docker-compose.yml  # Configuração do ambiente
```

### Detalhamento da Estrutura

#### 📁 Core (O Hexágono)

O coração da aplicação, completamente isolado de detalhes técnicos externos. Implementa o princípio da Inversão de Dependências (DIP) do SOLID.

##### 📁 domain/

Entidades de domínio e regras de negócio. Implementa o princípio da Responsabilidade Única (SRP).

- `cliente.py`: Entidade Cliente e suas regras de negócio específicas
- `jogo.py`: Entidade Jogo e suas regras
- `locacao.py`: Entidade Locação com lógica de cálculo de valores
- `item_locacao.py`: Value Object representando item de uma locação
- `jogo_plataforma.py`: Entidade associativa entre Jogo e Plataforma
- `plataforma.py`: Entidade Plataforma
- `console.py`: Entidade Console
- `acessorio.py`: Entidade Acessório

##### 📁 ports/

Interfaces que definem os contratos de comunicação. Implementa o princípio da Segregação de Interfaces (ISP).

- `cliente_service.py`: Interface para operações de negócio com clientes
- `locacao_service.py`: Interface para operações de locação
- `cliente_repository.py`: Porta de saída para persistência de clientes
- `jogo_repository.py`: Porta de saída para persistência de jogos
- `locacao_repository.py`: Porta de saída para persistência de locações

##### 📁 services/

Implementações dos casos de uso. Implementa o princípio Aberto/Fechado (OCP).

- `cliente_service.py`: Implementação das operações de negócio de clientes
- `locacao_service.py`: Implementação da lógica de locações

#### 📁 Adapters

Implementações concretas das portas. Segue o princípio da Substituição de Liskov (LSP).

##### 📁 rest/

Adaptadores de entrada usando Flask.

- `cliente_controller.py`: Controller REST para operações de cliente
- `locacao_controller.py`: Controller REST para operações de locação

##### 📁 persistence/

Adaptadores de saída usando SQLAlchemy.

- `sql_cliente_repository.py`: Implementação da persistência de clientes
- `sql_jogo_repository.py`: Implementação da persistência de jogos
- `sql_locacao_repository.py`: Implementação da persistência de locações

#### 📄 Arquivos Principais

- `factory.py`: Configuração e injeção de dependências (DI Container)
- `database.py`: Configuração do SQLAlchemy
- `config.py`: Configurações da aplicação
- `run.py`: Script de inicialização
- `docker-compose.yml`: Configuração do ambiente Docker

## Tecnologias Utilizadas e Justificativas

| Tecnologia       | Propósito              | Justificativa da Escolha                                                                                                                                                                                                                             |
| :--------------- | :--------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Python 3.12+** | Linguagem Principal    | Linguagem moderna, com sintaxe clara e um vasto ecossistema, ideal para desenvolvimento rápido e robusto.                                                                                                                                            |
| **Flask**        | Framework Web          | Escolhido por ser um micro-framework minimalista. Ele não impõe uma estrutura rígida, permitindo que a Arquitetura Hexagonal seja implementada de forma pura, com o framework atuando apenas como um Adaptador de Entrada, sem interferir no `Core`. |
| **SQLAlchemy**   | ORM (Persistência)     | É o ORM padrão da comunidade Python. Facilita a interação com o banco de dados de forma orientada a objetos e, por ser agnóstico, permite trocar o banco de dados (ex: de SQLite para PostgreSQL) com o mínimo de alteração no código.               |
| **PostgreSQL**   | Banco de Dados         | Um sistema de banco de dados relacional de código aberto, poderoso e robusto, amplamente utilizado em ambientes de produção.                                                                                                                         |
| **Docker**       | Conteinerização do BD  | Garante um ambiente de banco de dados consistente, isolado e reprodutível para todos os desenvolvedores do projeto, eliminando problemas de configuração local.                                                                                      |
| **PDM**          | Gerenciador de Pacotes | Ferramenta moderna que unifica o gerenciamento de dependências e ambientes virtuais, seguindo os padrões da PEP 582. Simplifica o setup do projeto e garante a reprodutibilidade do ambiente.                                                        |
| **Pytest**       | Framework de Testes    | Padrão de fato para testes em Python, conhecido por sua simplicidade, sintaxe limpa e pelo poderoso sistema de fixtures, que é essencial para criar testes de integração limpos e isolados.                                                          |

## Configuração do Ambiente e Instalação

Siga os passos abaixo para configurar o ambiente de desenvolvimento local.

**Pré-requisitos:**

- Python 3.12 ou superior
- PDM instalado (siga as [instruções de instalação oficiais](https://pdm-project.org/latest/#installation))
- Docker e Docker Compose instalados

**Passos:**

1.  **Clone o repositório:**

    ```bash
    git clone <url-do-seu-repositorio>
    cd es2-project
    ```

2.  **Inicie o banco de dados:**
    Este comando irá baixar a imagem do PostgreSQL (apenas na primeira vez) e iniciar o contêiner em segundo plano.

    ```bash
    docker-compose up -d
    ```

3.  **Instale as dependências do Python:**
    O PDM irá criar um ambiente virtual (`.venv`) automaticamente e instalar todas as dependências listadas no arquivo `pyproject.toml`.
    ```bash
    pdm install
    ```

**Decisão de Design: Acoplamento do Domínio com o ORM**
Neste projeto, as entidades de domínio (em core/domain/) herdam de db.Model do SQLAlchemy. Estamos cientes de que isso cria um leve acoplamento técnico entre o núcleo da aplicação e o framework de persistência.

Essa foi uma decisão de design pragmática, um trade-off consciente. A alternativa "purista" exigiria a criação de uma camada de mapeamento adicional para converter entre objetos de domínio puros e modelos de persistência, adicionando uma complexidade que não traria benefícios educacionais significativos para o escopo desta atividade.

A abordagem adotada — um padrão comum em ecossistemas como Flask, Django e Spring (com JPA) — nos permite focar na separação crucial entre os serviços e os adaptadores via portas, que é o principal objetivo da Arquitetura Hexagonal, mantendo o código mais simples e produtivo.

## Princípios SOLID e Padrões de Projeto

### Princípios SOLID

1. **Single Responsibility Principle (SRP)**

   - Controllers lidam apenas com aspectos HTTP
   - Services encapsulam lógica de negócio
   - Repositories tratam apenas da persistência
   - Cada entidade tem responsabilidades bem definidas

2. **Open/Closed Principle (OCP)**

   - Interfaces dos services permitem extensão sem modificação
   - Novos adaptadores podem ser adicionados sem alterar o core
   - Novas regras de negócio podem ser adicionadas estendendo classes base

3. **Liskov Substitution Principle (LSP)**

   - Implementações de repositories são intercambiáveis
   - Services podem receber qualquer implementação que siga a interface
   - Controllers podem trabalhar com qualquer service que implemente a interface

4. **Interface Segregation Principle (ISP)**

   - Interfaces são pequenas e coesas
   - Portas específicas para cada tipo de operação
   - Clientes não dependem de interfaces que não usam

5. **Dependency Inversion Principle (DIP)**
   - Core depende apenas de abstrações
   - Inversão de controle via injeção de dependências
   - Factory gerencia a criação e conexão dos componentes

### Padrões de Projeto Utilizados

1. **Factory (factory.py)**

   - Criação e configuração centralizada de componentes
   - Injeção de dependências
   - Gerenciamento do ciclo de vida dos objetos

2. **Repository (adapters/persistence/)**

   - Abstrai o acesso a dados
   - Desacopla o domínio da persistência
   - Permite mudança de implementação de banco de dados

3. **Controller (adapters/rest/)**

   - Adaptadores de entrada da API REST
   - Conversão entre HTTP e chamadas de domínio
   - Tratamento de erros e respostas HTTP

4. **Service (core/services/)**

   - Orquestra operações de negócio
   - Gerencia transações
   - Implementa casos de uso

5. **Entity (core/domain/)**
   - Encapsula estado e comportamento
   - Implementa regras de negócio
   - Mantém invariantes do domínio



### 1. Divisão em Três Domínios Principais ✅

1. **Core (Domain Model)** ✅
   - Localização: core
   - Entidades em `/core/domain/`
   - Serviços em `/core/services/`
   - Completamente independente de frameworks externos
   - Implementa todas as regras de negócio

2. **Portas e Adaptadores** ✅
   - **Portas de Entrada** ✅
     - Definidas em `/core/ports/`
     - `ILocacaoService`, `IClienteService`
   - **Portas de Saída** ✅
     - Definidas em `/core/ports/`
     - `ILocacaoRepository`, `IClienteRepository`, `IJogoRepository`

3. **Adaptadores de Implementação** ✅
   - **Adaptadores de Entrada** ✅
     - REST Controllers em `/adapters/rest/`
   - **Adaptadores de Saída** ✅
     - SQL Repositories em `/adapters/persistence/`

### 2. Requisitos Específicos do Módulo de Gestão de Locações

1. **Definição das Entidades e Casos de Uso** ✅
   ```python
   # Entidades implementadas:
   - Jogo (core/domain/jogo.py)
   - Cliente (core/domain/cliente.py)
   - Locacao (core/domain/locacao.py)
   - Plataforma (core/domain/plataforma.py)
   ```

2. **Implementação do Domain Model** ✅
   ```python
   # Serviços implementados:
   - ServicoDeLocacao (core/services/locacao_service.py)
     - realizar_locacao()
     - adicionar_jogo_a_locacao()
     - calcular_e_atualizar_valor_total()
   ```

3. **Definição de Portas** ✅
   ```python
   # Portas de Entrada:
   - ILocacaoService (core/ports/locacao_service.py)
   
   # Portas de Saída:
   - ILocacaoRepository (core/ports/locacao_repository.py)
   - IJogoRepository (core/ports/jogo_repository.py)
   ```

4. **Implementação de Adaptadores** ✅
   ```python
   # Adaptador de Entrada:
   - LocacaoController (adapters/rest/locacao_controller.py)
     - POST /locacoes
     - GET /locacoes/{id}
     - POST /locacoes/{id}/jogos
     - POST /locacoes/{id}/cancelar
   
   # Adaptador de Saída:
   - SQLLocacaoRepository (adapters/persistence/sql_locacao_repository.py)
   ```

### Resultado Esperado ✅

1. **Desacoplamento** ✅
   - Core independente de frameworks
   - Comunicação via interfaces
   - Injeção de dependências

2. **Testabilidade** ✅
   - Scripts de teste implementados
   - Testes de API funcionando
   - Facilidade para mockar dependências

3. **Extensibilidade** ✅
   - Arquitetura permite novos adaptadores
   - Fácil adicionar novas funcionalidades
   - Padrões SOLID seguidos

### Conclusão

A implementação está **adequada** aos requisitos da atividade, apresentando:
- ✅ Arquitetura Hexagonal corretamente implementada
- ✅ Separação clara entre core, portas e adaptadores
- ✅ Todas as entidades e casos de uso solicitados
- ✅ Funcionalidades de locação completas
- ✅ Testes funcionando
