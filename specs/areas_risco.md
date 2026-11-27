# Spec: Áreas de Risco
## RF002

---

## Visão Geral

As áreas de risco geotécnico e hidrológico são cadastradas e gerenciadas exclusivamente pelo perfil `orgao_responsavel`. **Nenhuma área é excluída** — apenas muda de situação (Ativa / Em monitoramento / Desativada). Toda área tem bairro, município, tipo de risco, nível atual e delimitação geográfica.

---

## Endpoints

| Método | URL | Descrição |
|---|---|---|
| `GET` | `/api/areas-risco/` | Listar todas as áreas |
| `POST` | `/api/areas-risco/` | Cadastrar nova área |
| `GET` | `/api/areas-risco/{id}/` | Detalhar área específica |
| `PUT` | `/api/areas-risco/{id}/` | Atualizar área |
| `POST` | `/api/areas-risco/{id}/alternar-situacao/` | Ativar / Desativar área |

---

## Regras de Negócio

- Áreas **nunca são excluídas** — somente `situacao` muda
- O campo `nome` é único no sistema
- Áreas desativadas não podem receber novos alertas
- Moradores podem continuar vinculados a áreas em qualquer situação (preserva histórico)
- Situações possíveis: `Ativa`, `Em monitoramento`, `Desativada`
- Tipos de risco: `Deslizamento`, `Alagamento`
- Níveis de risco: `Baixo`, `Médio`, `Alto`

---

## Modelos Envolvidos

- `area_risco` — entidade principal

---

## Arquivos de Implementação

- `aplicacoes/areas_risco/modelos.py`
- `aplicacoes/areas_risco/servicos.py`
- `aplicacoes/areas_risco/serializadores.py`
- `aplicacoes/areas_risco/visoes.py`
