# Atomic Cafe

Bem-vindo ao repositório do **Atomic Cafe**, uma aplicação web moderna para personalização de bebidas, desenvolvida com arquitetura de microsserviços e containerização total.

---

## Sobre o Projeto

O sistema permite que o cliente monte o seu café selecionando ingredientes base (ex: Espresso, Leite) e adicionais. O backend utiliza **Teoria dos Conjuntos** para identificar automaticamente se a combinação forma uma receita clássica (ex: Latte, Mocha) ou cria uma bebida personalizada com nomenclatura dinâmica.

### Tech Stack

* **Frontend:** Javascript (Vanilla) + Vite + CSS.
* **Backend:** Python 3.10 + Flask + SQLAlchemy.
* **Banco de Dados:** PostgreSQL 15.
* **Infraestrutura:** Docker & Docker Compose.
* **Testes:** Pytest (Unitários/Integração) e Cypress (E2E).

---

## Como Executar

### Pré-requisitos
* Docker e Docker Compose instalados.
* Git instalado.

### 1. Clonar e Subir o Ambiente

```bash
git clone https://github.com/CayoViegas/AtomicCafe.git
cd atomic-cafe

# Subir os containers (Backend, Frontend e Banco)
docker compose up -d --build
```

### 2. Configuração Inicial do Banco de Dados

**Passo Crucial**: Assim que os containers subirem, o banco de dados estará vazio. Você precisa criar as tabelas e popular os ingredientes iniciais.

Execute os comandos abaixo no seu terminal:

```bash
# 1. Cria as tabelas (Migrations)
docker exec -it atomic_cafe_back db upgrade

# 2. Popula o banco com os dados mestres (Seed)
docker exec -it atomic_cafe_back python seed.py
```

### 3. Acessar a Aplicação

* **Frontend (Cliente):** http://localhost:5173
* **Backend (API):** http://localhost:5000

---

## Executando os Testes

O projeto segue a pirâmide de testes para garantir qualidade de ponta a ponta.

### Backend (Testes Unitários e de Integração)

Utiliza `pytest` com banco de dados em memória (SQLite) para garantir isolamento.

```bash
# Roda os testes dentro do container do backend
docker exec -it atomic_cafe_back pytest -v
```

### Frontend (Testes E2E - Ponta a Ponta)

Utiliza `Cypress` para simular o usuário clicando na interface.

*Requisito:* Node.js intalado localmente na pasta `frontend`.

```bash
cd frontend
# Modo Headless (Terminal)
npx cypress run

# Modo Interativo (Interface Visual)
npx cypress open
```

### QA / BDD (Testes de Comportamento)

Utiliza **Behave** para validar as regras de negócio descritas em linguagem natural (Gherkin). Estes testes garantem que a API cumpre os requisitos funcionais.

*Localização:* `qa-tests/`

```bash
cd qa-tests
# Crie e ative um ambiente virtual (recomendado)
python3 -m venv venv
source venv/bin/activate

# Instale as dependências
pip install -r requirements.txt

# Execute os cenários
behave
```

---

## Estrutura do Projeto

```Plaintext
atomic-cafe/
├── backend/            # API Flask
│   ├── app/            # Código da Aplicação (MVC)
│   ├── migrations/     # Histórico do Banco de Dados
│   ├── tests/          # Testes Pytest
│   └── seed.py         # Script de população
├── frontend/           # Interface Vite
│   ├── src/            # Código JS e CSS
│   └── cypress/        # Testes E2E
├── docs/               # Documentação Técnica
└── docker-compose.yaml # Orquestração dos Containers
```

## Documentação Adicional

Para detalhes técnicos sobre regras de negócio e estratégia de QA, consulte a pasta `/docs`:

* [Especificação de Funcionalidades (Gherkin)](./docs/especificacao_cafe.feature)
* [Plano e Estratégia de Testes](./docs/plano_de_testes.md)

---

## Próximos Passos

Para evoluir o projeto e garantir ainda mais qualidade, os seguintes passos foram mapeados:

* **Testes de Comportamento (BDD):** Implementar a execução automatizada das especificações Gherkin (`docs/especificacao_cafe.feature`) utilizando a ferramenta **Behave** no Python.
* **Análise Estática de Código:** Configurar o **SonarQube** via Docker para monitorar a qualidade do código, cobertura de testes e code smells.
* **CI/CD:** Configurar pipeline (GitHub Actions) para rodar os testes unitários e E2E a cada push.
* **Autenticação:** Implementar login para diferenciar "Cliente" de "Admin" (que cadastra receitas).