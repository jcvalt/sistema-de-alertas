# Arquitetura do Sistema
## Sistema de Alerta e Prevenção de Desastres
### CESMAC 2026.2 · Defesa Civil de Alagoas

---

## 1. Visão Geral da Arquitetura

O sistema adota uma arquitetura **em camadas** (Layered Architecture) com separação clara de responsabilidades, integrada ao padrão **MVC/MTV** do Django e aos princípios **SOLID** de Programação Orientada a Objetos.

```
┌──────────────────────────────────────────────────────────────┐
│                        FRONTEND (SPA)                        │
│         HTML5 + CSS3 + JS Vanilla · Font Awesome 6           │
│  Responsivo (mobile-first) · Sem framework front-end         │
└──────────────────────┬───────────────────────────────────────┘
                       │  HTTP/JSON (REST API)
                       ▼
┌──────────────────────────────────────────────────────────────┐
│                   BACKEND (Django REST)                      │
│                                                              │
│  ┌─────────────┐  ┌──────────────┐  ┌───────────────────┐   │
│  │   Visões    │  │  Serializad. │  │    Permissões     │   │
│  │  (views.py) │  │ (DRF Serial) │  │  (nucleo/perm.)   │   │
│  └──────┬──────┘  └──────┬───────┘  └───────────────────┘   │
│         │                │                                    │
│  ┌──────▼──────────────────────────────────────────────┐     │
│  │                  Serviços de Negócio                │     │
│  │  ServicoAlerta · ServicoCadastroMorador ·           │     │
│  │  ServicoUsuario · ServicoSensor · etc.              │     │
│  └──────┬──────────────────────────────────────────────┘     │
│         │                                                     │
│  ┌──────▼──────────────────────────────────────────────┐     │
│  │                    Repositórios                     │     │
│  │  RepositorioAlerta · RepositorioMorador ·           │     │
│  │  RepositorioUsuario · etc. (abstração do ORM)       │     │
│  └──────┬──────────────────────────────────────────────┘     │
│         │                                                     │
│  ┌──────▼──────────────────────────────────────────────┐     │
│  │                   Modelos Django                    │     │
│  │  Usuario · Morador · AreaRisco · Alerta ·           │     │
│  │  Ocorrencia · Sensor · AcaoPublica · etc.           │     │
│  └──────┬──────────────────────────────────────────────┘     │
│         │  Django ORM                                        │
└─────────┼────────────────────────────────────────────────────┘
          │
          ▼
┌──────────────────────────────────────────────────────────────┐
│                   BANCO DE DADOS                             │
│         SQLite (dev) · PostgreSQL (produção)                 │
│         13 tabelas · 25+ índices · 2 triggers · 2 views      │
└──────────────────────────────────────────────────────────────┘
```

---

## 2. Estrutura de Diretórios

```
Projeto Mozart/
├── backend/                          # Backend Django
│   ├── configuracao/                 # Settings, URLs raiz, frontend SPA
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── visoes_frontend.py        # SPA HTML embutido
│   ├── nucleo/                       # Módulos transversais (cross-cutting)
│   │   ├── autenticacao_jwt.py       # JWT: geração e validação de tokens
│   │   ├── criptografia.py           # Fernet AES-128 para dados sensíveis
│   │   ├── canais_alerta.py          # ABC + canais de entrega de alerta (OOP)
│   │   ├── permissoes.py             # Classes de permissão DRF
│   │   ├── auditoria.py              # Log de auditoria (RS003, RNF07)
│   │   ├── limitadores.py            # Rate limiting (RS004)
│   │   └── tratador_erros.py         # Respostas de erro padronizadas
│   ├── aplicacoes/                   # Módulos de domínio
│   │   ├── usuarios/                 # RF008: Gestão de usuários e autenticação
│   │   ├── moradores/                # RF001, RF009: Cadastro de moradores
│   │   ├── areas_risco/              # RF002: Áreas de risco
│   │   ├── alertas/                  # RF003: Emissão de alertas
│   │   ├── ocorrencias/              # RF004: Ocorrências de moradores
│   │   ├── acoes/                    # RF005: Ações públicas
│   │   ├── prevencao/                # RF006: Orientações de prevenção
│   │   └── sensores/                 # RF007: Sensores de monitoramento
│   ├── manage.py
│   └── db.sqlite3
├── banco_de_dados/
│   ├── schema.sql                    # DDL completo com triggers, views, permissões
│   ├── dados_iniciais.sql            # Seed de dados de demonstração
│   └── diagrama_entidades.md         # Diagrama ER em Mermaid
├── docs/
│   ├── prd.md                        # Product Requirements Document
│   ├── arquitetura.md                # Este arquivo
│   └── matriz_rastreabilidade.md     # Mapeamento Requisito → Código
├── specs/
│   ├── autenticacao.md
│   ├── alertas.md
│   ├── moradores.md
│   ├── areas_risco.md
│   ├── ocorrencias.md
│   └── sensores.md
└── frontend/                         # Componentes Angular (complementar)
```

---

## 3. Padrões de Projeto Utilizados

### 3.1 Arquitetura em Camadas (Layered)

Cada módulo de domínio segue rigorosamente a mesma estrutura de camadas:

```
Requisição HTTP
      ↓
  Visão (views.py)          ← Recebe, valida entrada, retorna resposta HTTP
      ↓
  Serializador (DRF)        ← Converte e valida dados JSON ↔ Python
      ↓
  Serviço (servicos.py)     ← Regras de negócio, orquestração
      ↓
  Repositório (repos.py)    ← Abstração das queries ao banco
      ↓
  Modelo (modelos.py)       ← Entidade ORM mapeada à tabela
      ↓
  Banco de Dados
```

### 3.2 Pilares de POO Aplicados

| Pilar | Implementação |
|---|---|
| **Encapsulamento** | `self._repositorio` (privado) em todos os serviços; `self._cifrador` em `ServicoCriptografia` |
| **Herança** | `CanalEntregaBase (ABC)` → `CanalAplicativo`, `CanalSMS`, `CanalWhatsapp`; `BasePermission` → 4 classes de permissão |
| **Polimorfismo** | `enviar(morador, alerta)` sobrescrito em cada canal; `has_permission()` em cada classe de permissão |
| **Abstração** | `@abstractmethod` em `CanalEntregaBase`; Repositórios abstraem o ORM dos serviços |

### 3.3 Strategy Pattern
O módulo `nucleo/canais_alerta.py` implementa o padrão **Strategy** para os canais de entrega: o `GerenciadorFilaEntrega` mantém uma lista de canais (`CanalEntregaBase`) e executa `enviar()` em cada um, permitindo adicionar novos canais sem alterar o serviço de alertas.

### 3.4 Repository Pattern
Cada módulo possui um `repositorios.py` que encapsula as queries Django ORM, desacoplando as regras de negócio (serviços) da camada de persistência.

---

## 4. Fluxo Principal: Emissão de Alerta

```
[Servidor Defesa Civil]
        |
        | POST /api/alertas/emitir/ { nivel, gravidade, area_risco, ... }
        |
        ▼
[VisaoEmitirAlerta] → verifica JWT + 2FA validado
        |
        ▼
[ServicoAlerta.emitir_alerta()]
        |
        ├── Verifica perfil orgao_responsavel (PermissaoOrgaoResponsavel)
        ├── Busca área de risco no banco (RepositorioAreaRisco)
        ├── Busca moradores da área (Morador.objects.filter)
        ├── Encerra alertas anteriores da mesma área
        ├── Cria novo Alerta no banco
        ├── Dispara fila de entrega (GerenciadorFilaEntrega)
        │       ├── CanalAplicativo.enviar() → EntregaAlerta gravada
        │       ├── CanalSMS.enviar() → integração futura
        │       └── CanalWhatsapp.enviar() → integração futura
        └── Registra auditoria (ServicoAuditoria.registrar_operacao)
                        ↓
              [Trigger tg_alerta_auditar_emissao]
              → INSERT automático em registro_auditoria
        |
        ▼
[Resposta 201] { alerta, total_entregues, mensagem_sucesso }

[Morador — polling 10s]
        |
        | GET /api/alertas/ativo/
        ▼
  Recebe o alerta em até 60 segundos (RNF03)
```

---

## 5. Modelo de Dados (Entidades Principais)

```mermaid
erDiagram
    USUARIO ||--o| MORADOR : "possui perfil"
    USUARIO ||--o{ ALERTA : "emite"
    AREA_RISCO ||--o{ MORADOR : "vincula"
    AREA_RISCO ||--o{ ALERTA : "afetada"
    ALERTA ||--o{ ENTREGA_ALERTA : "gera fila"
    MORADOR ||--o{ OCORRENCIA : "notifica"
    MORADOR ||--o{ ENTREGA_ALERTA : "recebe"
    SENSOR_MONITORAMENTO ||--o{ LEITURA_SENSOR : "registra"
    LEITURA_SENSOR ||--o| AVISO_SENSOR : "origina"
```

---

## 6. Segurança

| Mecanismo | Implementação |
|---|---|
| **Autenticação** | JWT (PyJWT) com expiração de 8h |
| **2FA** | TOTP via pyotp (RFC 6238) — obrigatório para `orgao_responsavel` |
| **Criptografia em repouso** | Fernet (AES-128-CBC + HMAC-SHA256) para dados sensíveis de saúde |
| **Autorização** | Classes de permissão DRF: `PermissaoMorador`, `PermissaoOrgaoResponsavel`, `PermissaoAdministrador` |
| **Rate Limiting** | `nucleo/limitadores.py` — throttle em POST de ocorrências |
| **Auditoria** | `nucleo/auditoria.py` + trigger `tg_alerta_auditar_emissao` no banco |
| **HTTPS** | Configurado via `SECURE_SSL_REDIRECT` em produção |

---

## 7. API REST — Endpoints Principais

| Método | Endpoint | Descrição | Perfil |
|---|---|---|---|
| `POST` | `/api/auth/login/` | Autenticação por CPF/e-mail + senha | Público |
| `POST` | `/api/auth/segundo-fator/` | Validação 2FA TOTP | Público |
| `POST` | `/api/auth/cadastro/` | Cadastro de morador | Público |
| `POST` | `/api/auth/cadastro-servidor/` | Cadastro de servidor | Público |
| `GET/PUT` | `/api/moradores/me/` | Meu cadastro de morador | Morador |
| `GET` | `/api/moradores/consulta-emergencia/` | Moradores por área (auditado) | Órgão |
| `GET/POST` | `/api/areas-risco/` | Listar e cadastrar áreas | Órgão |
| `POST` | `/api/alertas/emitir/` | Emitir alerta de emergência | Órgão + 2FA |
| `GET` | `/api/alertas/ativo/` | Alerta ativo no momento | Morador |
| `GET/POST` | `/api/ocorrencias/` | Ocorrências (morador e órgão) | Morador/Órgão |
| `GET/POST` | `/api/sensores/` | Sensores de monitoramento | Órgão |
| `GET/POST` | `/api/acoes/` | Ações e comunicados | Ambos |
| `GET/POST` | `/api/prevencao/` | Orientações de prevenção | Ambos |
| `GET` | `/api/usuarios/` | Listar usuários do sistema | Órgão/Admin |
