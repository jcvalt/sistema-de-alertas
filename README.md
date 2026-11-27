# Sistema de Alerta e Prevenção de Desastres

Plataforma web e *mobile-first* desenvolvida para apoiar a **Defesa Civil de Alagoas** (projeto acadêmico **CESMAC 2026.2**) na redução de riscos à vida e ao patrimônio em áreas de risco geotécnico e hidrológico (encostas e alagamentos), com foco inicial no município de Maceió/AL.

O sistema conecta em tempo real os técnicos do órgão responsável aos moradores cadastrados, permitindo a emissão de alertas de emergência, o monitoramento de sensores de campo, o registro de ocorrências pelos cidadãos e a publicação de ações e orientações de prevenção.

> **Autores:** Julia Cavalcante e Pedro Leão

---

## Sumário

- [Funcionalidades](#-funcionalidades)
- [Arquitetura e Tecnologias](#-arquitetura-e-tecnologias)
- [Estrutura do Repositório](#-estrutura-do-repositório)
- [Como Executar Localmente](#-como-executar-localmente)
- [Testes Automatizados](#-testes-automatizados)
- [Dados e Credenciais de Demonstração](#-dados-e-credenciais-de-demonstração)
- [Segurança e Conformidade (LGPD)](#-segurança-e-conformidade-lgpd)
- [Endpoints Principais da API](#-endpoints-principais-da-api)
- [Documentação Complementar](#-documentação-complementar)

---

## Funcionalidades

### Módulo do Morador
- **Cadastro vinculado à área de risco (`RF001`):** registro com CPF imutável, endereço e informações de saúde/mobilidade protegidas por criptografia.
- **Recebimento de alertas (`RF003`):** visualização de alertas ativos da Defesa Civil com nível, gravidade e orientações.
- **Notificação de ocorrências (`RF004`):** envio de relatos de campo (rachaduras, solo cedendo, alagamentos, etc.) com proteção contra spam (*rate limiting*).
- **Ações públicas (`RF005`):** acompanhamento de obras, vistorias e comunicados do órgão público.
- **Guias de prevenção (`RF006`):** orientações para agir antes, durante e depois de desastres.

### Módulo da Defesa Civil (Órgão Responsável)
- **Gestão de áreas de risco (`RF002`):** cadastro e atualização de áreas mapeadas (sem exclusão física, apenas mudança de situação).
- **Emissão de alertas (`RF003` / `RS001`):** disparo de alertas para áreas específicas com exigência de autenticação em dois fatores (**2FA TOTP**).
- **Monitoramento de sensores (`RF007`):** acompanhamento de sensores de campo, leituras e avisos automáticos quando limites são excedidos.
- **Consulta de emergência (`RF009` / `RS003`):** listagem de moradores vulneráveis por área em situação de emergência, com registro obrigatório em auditoria.
- **Gestão de ocorrências, ações e prevenção (`RF004`, `RF005`, `RF006`):** atualização de status das ocorrências e publicação de comunicados e guias.

### Módulo de Administração
- **Gestão de usuários e perfis (`RF008`):** cadastro de servidores e ativação/inativação de contas (sem exclusão física).

---

## Arquitetura e Tecnologias

O backend segue uma **arquitetura em camadas** (`Visões → Serializadores → Serviços → Repositórios → Modelos`), aplicando princípios **SOLID**, **Repository Pattern** e **Strategy Pattern** para os canais de entrega de alertas (`CanalAplicativo`, `CanalSMS`, `CanalWhatsapp`).

| Camada | Tecnologias |
|---|---|
| **Backend** | Python, Django `>=5.1,<5.2`, Django REST Framework `>=3.15.2`, `django-cors-headers` |
| **Autenticação & Segurança** | JWT (`PyJWT`), 2FA TOTP (`pyotp`), Criptografia Fernet AES-128 (`cryptography`) |
| **Banco de Dados** | SQLite (padrão em desenvolvimento) / PostgreSQL via `psycopg` (produção) — 13 tabelas, índices, triggers e views |
| **Frontend (SPA integrada)** | SPA servida diretamente pelo Django (`configuracao/visoes_frontend.py`) + protótipo HTML/CSS/JS |
| **Frontend Angular (complementar)** | Angular 19, TypeScript `~5.6.2`, RxJS `~7.8.0` |
| **Testes** | `Django TestCase` nos módulos de domínio |

---

## Estrutura do Repositório

```text
Projeto Mozart/
├── backend/                          # API REST e SPA servida pelo Django
│   ├── configuracao/                 # settings.py, urls.py, wsgi.py e visoes_frontend.py
│   ├── nucleo/                       # JWT, 2FA, criptografia Fernet, canais de alerta, auditoria e permissões
│   ├── aplicacoes/                   # Módulos de domínio (acoes, alertas, areas_risco, moradores, ocorrencias, prevencao, sensores, usuarios)
│   ├── .env.exemplo                  # Modelo de variáveis de ambiente
│   ├── manage.py
│   └── requirements.txt
├── frontend/                         # Aplicação Angular 19 (módulos de autenticação, morador e painel do órgão)
├── banco_de_dados/                   # schema.sql, dados_iniciais.sql e diagrama_entidades.md
├── docs/                             # prd.md, arquitetura.md e matriz_rastreabilidade.md
├── specs/                            # Especificações por módulo (alertas, areas_risco, autenticacao, moradores, ocorrencias, sensores)
├── Documento_de_Requisitos_Sistema_Alerta_Desastres (2).docx
├── Sistema de Alerta e Prevenção de Desastres.html
└── README.md
```

---

## Como Executar Localmente

### Pré-requisitos
- **Python 3.11+** (recomendado Python 3.12+)
- **Node.js 18+ e npm** (opcional, apenas se for executar o frontend Angular separadamente)
- **PostgreSQL** (opcional; sem `.env` configurado com PostgreSQL, o Django usa `backend/db.sqlite3` automaticamente)

### 1. Backend (Django + SPA integrada)

Entre na pasta `backend/`:

```powershell
cd backend
```

Crie e ative o ambiente virtual:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Instale as dependências:

```powershell
pip install -r requirements.txt
```

*(Opcional)* Caso queira usar PostgreSQL ou personalizar chaves, copie `.env.exemplo` para `.env` e ajuste as variáveis:

```powershell
Copy-Item .env.exemplo .env
```

Aplique as migrações, popule os dados de demonstração e inicie o servidor:

```powershell
python manage.py migrate
python manage.py popular_dados_demonstracao
python manage.py runserver
```

Acesse no navegador:
- **Aplicação Web (SPA):** `http://127.0.0.1:8000/`
- **Django Admin:** `http://127.0.0.1:8000/admin/`

### 2. Frontend Angular (Opcional)

Se quiser rodar o projeto Angular na porta `4200` (já liberada no `CORS_ORIGENS_PERMITIDAS` do `.env.exemplo`):

```powershell
cd frontend
npm install
npm start
```

Acesse `http://localhost:4200/`.

---

## Testes Automatizados

Com o ambiente virtual ativado dentro de `backend/`, execute:

```powershell
python manage.py test
```

Cada módulo em `backend/aplicacoes/*/` possui sua suíte de testes (`test_acoes.py`, `test_alertas.py`, `test_areas_risco.py`, `test_moradores.py`, `test_ocorrencias.py`, `test_prevencao.py`, `test_sensores.py`, `test_usuarios.py`).

---

## Dados e Credenciais de Demonstração

O comando `python manage.py popular_dados_demonstracao` cria usuários, áreas de risco (ex.: *Encosta do Pinheiro*), moradores, ocorrências, ações, orientações e sensores para testes.

| Perfil | CPF | Senha | Observação |
|---|---|---|---|
| **Administrador** | `000.000.000-00` | `Senha@123` | Gestão de usuários e perfis |
| **Órgão Responsável (Defesa Civil)** | `111.111.111-11` | `Senha@123` | 2FA ativo — segredo TOTP: `JBSWY3DPEHPK3PXP` |
| **Morador (Maria da Silva)** | `123.456.789-00` | `Senha@123` | Vinculada à área de risco |
| **Morador (José dos Santos)** | `222.333.444-55` | `Senha@123` | Vinculado à área de risco |
| **Morador (Ana Paula Oliveira)** | `333.444.555-66` | `Senha@123` | Vinculada à área de risco |

---

## Segurança e Conformidade (LGPD)

- **Autenticação JWT (`PyJWT`):** tokens assinados para controle de sessão.
- **2FA obrigatório (`pyotp`):** emissão de alertas exige verificação TOTP para o perfil `orgao_responsavel`.
- **Criptografia em repouso (`Fernet` / AES-128):** dados sensíveis de saúde e mobilidade dos moradores são criptografados no banco (`nucleo/criptografia.py`).
- **Auditoria e Rastreabilidade:** consultas de emergência e emissões de alerta são registradas em log de auditoria (`nucleo/auditoria.py` e trigger no banco).
- **Integridade de registros:** CPF do morador é imutável após o cadastro; áreas de risco e usuários não sofrem exclusão física.
- **Rate limiting (`nucleo/limitadores.py`):** limitação de frequência no envio de ocorrências para evitar abusos.

---

## Endpoints Principais da API

| Método | Endpoint | Descrição |
|---|---|---|
| `POST` | `/api/auth/login/` | Autenticação por CPF/e-mail e senha |
| `POST` | `/api/auth/segundo-fator/` | Validação do código 2FA (TOTP) |
| `POST` | `/api/auth/cadastro/` | Cadastro público de morador |
| `POST` | `/api/auth/cadastro-servidor/` | Cadastro de servidor do órgão responsável |
| `GET/PUT` | `/api/moradores/me/` | Consulta e atualização do próprio cadastro de morador |
| `GET` | `/api/moradores/consulta-emergencia/` | Consulta auditada de moradores por área de risco |
| `GET/POST` | `/api/areas-risco/` | Listagem e cadastro de áreas de risco |
| `POST` | `/api/alertas/emitir/` | Emissão de alerta de emergência (Órgão + 2FA) |
| `GET` | `/api/alertas/ativo/` | Consulta de alerta ativo para o morador |
| `GET/POST` | `/api/ocorrencias/` | Registro e acompanhamento de ocorrências |
| `GET/POST` | `/api/sensores/` | Monitoramento e cadastro de sensores |
| `GET/POST` | `/api/acoes/` | Publicação e listagem de ações públicas |
| `GET/POST` | `/api/prevencao/` | Publicação e consulta de orientações de prevenção |
| `GET` | `/api/usuarios/` | Gestão de usuários do sistema |

---

## Documentação Complementar

- [PRD — Product Requirements Document](docs/prd.md)
- [Arquitetura do Sistema](docs/arquitetura.md)
- [Matriz de Rastreabilidade](docs/matriz_rastreabilidade.md)
- [Diagrama de Entidades (ER)](banco_de_dados/diagrama_entidades.md)
- [Schema SQL Completo](banco_de_dados/schema.sql)
- Especificações por módulo na pasta [`specs/`](specs/)
