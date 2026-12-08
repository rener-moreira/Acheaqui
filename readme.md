# AcheAqui — Plataforma de Serviços Públicos Urbanos

Aplicação desktop desenvolvida em **Python (Tkinter)** integrada a um banco de dados relacional **PostgreSQL** para o cadastro, consulta, filtragem e avaliação de serviços públicos urbanos.

Projeto desenvolvido para a disciplina de **Fundamentos de Bancos de Dados** (UFC — Campus Quixadá / Turma T01).

---

## Integrantes

- **Francisco Rener Moreira da Silva** — `565344`
- **Yanomã Duarte Freitas** — `582641`

---

## Tecnologias Utilizadas

- **Python 3**
- **PostgreSQL**
- **SQLAlchemy** & **psycopg2** (acesso ao banco de dados com consultas SQL parametrizadas)
- **Tkinter (`ttk`)** & **tkinter_icons** (interface gráfica)
- **python-dotenv** (gerenciamento de variáveis de ambiente)

---

## Estrutura do Repositório

```text
acheaqui/
├── banco.py              # Camada de acesso ao banco de dados (conexão e operações CRUD/busca)
├── main.py               # Interface gráfica (Menu Principal e telas de Usuários, Serviços e Avaliações)
├── icones.py             # Função auxiliar para carregamento de ícones da interface
├── 01_criar_banco.sql    # Script DDL para criação das tabelas, chaves e restrições
├── 02_povoar_banco.sql   # Script DML para povoamento inicial das tabelas
├── .env.example          # Modelo de variáveis de ambiente para conexão com o PostgreSQL
├── .gitignore            # Arquivos ignorados no controle de versão (inclui .env)
└── README.md             # Documentação do projeto
```

---

## Funcionalidades

- **Usuários:** cadastro, edição (com atualização opcional de senha), exclusão, listagem e busca por ID ou e-mail.
- **Serviços Públicos:** cadastro, edição, exclusão, listagem e busca combinada por ID, nome, tipo, órgão responsável, endereço, coordenadas (latitude/longitude), horário de funcionamento e telefone.
- **Avaliações:** registro, edição, exclusão e listagem de avaliações (notas de `1` a `5` e comentário opcional), garantindo uma avaliação por usuário para cada serviço.

---

## Configuração e Execução

### 1. Pré-requisitos

- **Python 3.10+** instalado
- **PostgreSQL** instalado e em execução

### 2. Clonar o repositório e instalar dependências

```bash
git clone https://github.com/rener-moreira/Acheaqui
cd acheaqui
pip install psycopg2-binary sqlalchemy python-dotenv tkinter-icons
```

### 3. Configurar o banco de dados PostgreSQL

1. Crie um banco de dados vazio no PostgreSQL (por exemplo, `acheaqui`).
2. Execute o script de criação das tabelas:
   ```bash
   psql -U postgres -d acheaqui -f 01_criar_banco.sql
   ```
3. Execute o script de povoamento inicial:
   ```bash
   psql -U postgres -d acheaqui -f 02_povoar_banco.sql
   ```
*(Os scripts também podem ser executados diretamente pelo Query Tool do pgAdmin.)*

### 4. Configurar as variáveis de ambiente

Copie o arquivo `.env.example` para `.env` na raiz do projeto e preencha com as credenciais do seu banco PostgreSQL:

```env
db_host=localhost
db_name=acheaqui
db_user=postgres
db_password=sua_senha_aqui
```

### 5. Executar a aplicação

```bash
python main.py
```

---

## Divisão de Contribuições

- **Francisco Rener Moreira da Silva:** modelagem inicial, introdução, menu principal e implementação completa da tela e operações de **Usuários**.
- **Yanomã Duarte Freitas:** descrição do domínio, implementação completa das telas e operações de **Serviços Públicos** e **Avaliações**, e revisão dos scripts SQL e documentação final.