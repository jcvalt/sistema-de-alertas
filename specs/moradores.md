# Spec: Cadastro de Moradores
## RF001 · RF009 · RS002 · RS005 · RNF06 · RNF07

---

## Visão Geral

O morador se cadastra informando dados pessoais, endereço e **vinculação obrigatória a uma área de risco**. Dados de saúde e mobilidade são **criptografados em repouso** (LGPD). O CPF é **imutável** após o cadastro. O sistema mantém **histórico completo** de todas as alterações.

---

## Endpoints

| Método | URL | Descrição |
|---|---|---|
| `POST` | `/api/auth/cadastro/` | Cadastro inicial (cria usuário + morador) |
| `GET` | `/api/moradores/me/` | Consultar meu cadastro |
| `PUT` | `/api/moradores/me/` | Atualizar meu cadastro |
| `GET` | `/api/moradores/consulta-emergencia/` | Listar moradores por área (auditado, órgão) |

---

## Regras de Negócio

- CPF é **imutável** após o cadastro — funciona como identificador permanente
- O morador **deve** estar vinculado a uma área de risco cadastrada
- Toda atualização do cadastro gera um registro em `historico_morador`
- Dados de saúde (`descricao_necessidade_especial`) são criptografados com Fernet antes de salvar
- A consulta `/consulta-emergencia/` é registrada no `registro_auditoria` (usuário, data, hora)
- A data de última atualização é sempre exibida para o órgão identificar cadastros desatualizados

---

## Campos Sensíveis (LGPD / RS002)

| Campo | Proteção |
|---|---|
| `descricao_necessidade_especial` | Criptografado (Fernet AES-128) em repouso |
| `possui_cadeirante` / `quantidade_cadeirantes` | Acesso restrito ao perfil órgão |

---

## Modelos Envolvidos

- `morador` — dados cadastrais completos
- `historico_morador` — log imutável de alterações
- `usuario` — vinculado por OneToOneField
- `area_risco` — vinculada por ForeignKey

---

## Arquivos de Implementação

- `aplicacoes/moradores/modelos.py`
- `aplicacoes/moradores/servicos.py`
- `aplicacoes/moradores/serializadores.py`
- `aplicacoes/moradores/visoes.py`
- `nucleo/criptografia.py`
- `nucleo/auditoria.py`
