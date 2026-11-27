# PRD — Product Requirements Document
## Sistema de Alerta e Prevenção de Desastres
### Defesa Civil de Alagoas · CESMAC 2026.2

---

## 1. Visão Geral do Produto

### 1.1 Resumo Executivo

O **Sistema de Alerta e Prevenção de Desastres** é uma plataforma web e mobile-first desenvolvida para a **Defesa Civil de Alagoas**, com o objetivo de reduzir riscos à vida e ao patrimônio de moradores em áreas de risco geotécnico e hidrológico (encostas, alagamentos) no município de Maceió/AL.

O sistema conecta, em tempo real, os técnicos da Defesa Civil aos moradores cadastrados, permitindo a emissão de alertas de emergência, o monitoramento de sensores de campo, o registro de ocorrências pelos próprios cidadãos e a publicação de ações e orientações de prevenção.

### 1.2 Problema a Resolver

Maceió possui diversas áreas de risco ativo (ex: Encosta do Pinheiro, Grotão do Mutange), onde moradores convivem com risco de deslizamento e alagamento. Os principais problemas identificados são:

- **Comunicação lenta e ineficiente** entre Defesa Civil e moradores em situações de emergência
- **Falta de rastreabilidade** dos alertas emitidos e dos moradores notificados
- **Ausência de canal digital** para o morador reportar ocorrências (rachaduras, solo cedendo, etc.)
- **Dados de moradores vulneráveis** (cadeirantes, doentes) não centralizados para apoio ao socorro
- **Sensores de monitoramento** sem sistema de visualização e avisos integrados

### 1.3 Solução Proposta

Uma plataforma SPA (Single Page Application) com backend em Django REST Framework, banco de dados PostgreSQL/SQLite e interface responsiva que:

1. Permite o **cadastro de moradores** vinculados à sua área de risco, incluindo dados de mobilidade e saúde (protegidos por LGPD)
2. Permite que a **Defesa Civil emita alertas** com nível, gravidade e orientações, entregues em até 60 segundos
3. Permite que **moradores registrem ocorrências** (rachaduras, solo cedendo) diretamente pelo app
4. Publica **ações, obras e comunicados** do órgão para toda a comunidade
5. Exibe **orientações de prevenção** (antes, durante e depois de desastres)
6. Monitora **sensores de campo** e gera avisos automáticos quando limites são excedidos

---

## 2. Público-Alvo

| Perfil | Descrição | Necessidades Principais |
|---|---|---|
| **Morador / Cidadão** | Residente em área de risco em Maceió/AL | Receber alertas, reportar ocorrências, acessar orientações |
| **Servidor da Defesa Civil** | Técnico ou gestor do órgão responsável | Emitir alertas, monitorar moradores, gerenciar sensores |
| **Administrador do Sistema** | Responsável técnico pela plataforma | Gerenciar usuários, perfis e permissões |

---

## 3. Objetivos e Métricas de Sucesso

| Objetivo | Métrica | Meta |
|---|---|---|
| Rapidez na comunicação de alertas | Tempo de entrega do alerta | ≤ 60 segundos após emissão |
| Cobertura de moradores | % de moradores cadastrados nas áreas de risco | > 70% das residências mapeadas |
| Rastreabilidade | Alertas com autor, data e hora registrados | 100% dos alertas |
| Conformidade LGPD | Dados de saúde criptografados em repouso | 100% dos campos sensíveis |
| Disponibilidade | Uptime do sistema | ≥ 99% em horários de pico |

---

## 4. Funcionalidades do Produto

### 4.1 Módulo do Morador (App)

| ID | Funcionalidade | Prioridade |
|---|---|---|
| RF001 | Cadastro de morador com vinculação obrigatória a área de risco | Alta |
| RF003 | Receber e visualizar alertas ativos da Defesa Civil | Alta |
| RF004 | Notificar ocorrências (rachaduras, solo cedendo, etc.) | Alta |
| RF005 | Consultar ações e obras do órgão público | Média |
| RF006 | Acessar orientações de prevenção (antes/durante/depois) | Média |

### 4.2 Módulo da Defesa Civil (Painel Web)

| ID | Funcionalidade | Prioridade |
|---|---|---|
| RF002 | Cadastrar e gerenciar áreas de risco (sem exclusão) | Alta |
| RF003 | Emitir alertas de emergência com 2FA obrigatório | Alta |
| RF007 | Integrar e monitorar sensores de campo | Alta |
| RF009 | Consultar moradores por área em emergência (auditado) | Alta |
| RF004 | Visualizar e atualizar status de ocorrências | Média |
| RF005 | Publicar ações, obras e comunicados | Média |
| RF006 | Publicar guias de prevenção | Baixa |

### 4.3 Módulo de Administração

| ID | Funcionalidade | Prioridade |
|---|---|---|
| RF008 | Gerenciar usuários e perfis (sem exclusão, alternância de situação) | Alta |
| RF008 | Cadastrar servidores da Defesa Civil | Alta |

---

## 5. Requisitos Não Funcionais

| Código | Requisito | Detalhe |
|---|---|---|
| RNF01 | **Usabilidade** | Interface simples, mensagens de erro claras, acessível |
| RNF02 | **Disponibilidade** | Suporte a picos de acesso durante emergências |
| RNF03 | **Desempenho** | Alerta entregue em até 60 segundos |
| RNF04 | **Plataforma** | Mobile-first responsivo (funciona em celular sem app nativo) |
| RNF05 | **Confiabilidade** | Cache offline e fila de reenvio de ocorrências |
| RNF06 | **Conformidade LGPD** | Dados de saúde e mobilidade criptografados em repouso |
| RNF07 | **Rastreabilidade** | Histórico de alterações e log de auditoria permanentes |

---

## 6. Requisitos de Segurança

| Código | Requisito |
|---|---|
| RS001 | Apenas o perfil `orgao_responsavel` pode emitir alertas; requer 2FA (TOTP) |
| RS002 | Dados sensíveis de saúde criptografados (Fernet/AES-128) |
| RS003 | Acesso à consulta de moradores por área é auditado (usuário, data, hora) |
| RS004 | Rate limiting nas notificações de ocorrências para evitar spam |
| RS005 | Exibição da data de última atualização do cadastro do morador |
| RS006 | Fila de envio de alertas com monitoramento e reenvio automático em caso de falha |

---

## 7. Restrições e Premissas

- **CPF do morador é imutável** após cadastro — identificador permanente
- **Áreas de risco nunca são excluídas** — apenas mudam de situação
- **Usuários nunca são excluídos** — apenas inativados
- Dados de saúde/mobilidade são protegidos por LGPD e só acessíveis no contexto de socorro
- O segundo fator (TOTP) é obrigatório e permanente para o perfil `orgao_responsavel`
- O sistema deve funcionar com SQLite em desenvolvimento e PostgreSQL em produção

---

## 8. Stack Tecnológica

| Camada | Tecnologia |
|---|---|
| Backend | Python 3.14 · Django 5 · Django REST Framework |
| Banco de Dados | SQLite (dev) / PostgreSQL (produção) |
| Autenticação | JWT (PyJWT) + TOTP (pyotp) |
| Criptografia | Cryptography (Fernet/AES-128-CBC + HMAC-SHA256) |
| Frontend | HTML5 · CSS3 · JavaScript Vanilla (SPA) |
| Ícones | Font Awesome 6 |
| Testes | Django TestCase (25 testes unitários) |

---

## 9. Cronograma

| Marco | Data |
|---|---|
| Documento de Requisitos v0.1 | Outubro/2026 |
| Ata de Reunião com stakeholders | 01/10/2026 |
| Backend e banco de dados | Novembro/2026 |
| Protótipo HTML funcional | Novembro/2026 |
| Entrega AV03 | 23/11/2026 |
