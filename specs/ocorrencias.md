# Spec: Notificação de Ocorrências
## RF004 · RS004

---

## Visão Geral

O morador pode registrar ocorrências que identificar na sua área de risco (rachaduras, solo cedendo, etc.). **Ocorrências não são alertas** — são avaliadas pela Defesa Civil, que define a situação e emite um parecer. O órgão pode atualizar a situação a qualquer momento.

---

## Endpoints

| Método | URL | Descrição |
|---|---|---|
| `POST` | `/api/ocorrencias/notificar/` | Morador registra nova ocorrência |
| `GET` | `/api/ocorrencias/minhas/` | Morador consulta suas ocorrências |
| `GET` | `/api/ocorrencias/` | Órgão lista todas as ocorrências |
| `PATCH` | `/api/ocorrencias/{id}/situacao/` | Órgão atualiza situação e emite parecer |

---

## Regras de Negócio

- Apenas moradores cadastrados podem registrar ocorrências
- O morador pode anexar foto (campo `foto_caminho`)
- Situações possíveis: `Recebida` → `Em análise` → `Encaminhada` → `Resolvida` / `Improcedente`
- Apenas o órgão pode atualizar a situação e adicionar parecer
- Rate limiting ativo em `POST /api/ocorrencias/` para evitar spam (RS004)
- Ocorrências não são excluídas do histórico

---

## Tipos de Ocorrência

- Rachadura em casa
- Solo cedendo
- Muro ou barreira danificado
- Água barrenta em nascente
- Outro

---

## Modelos Envolvidos

- `ocorrencia` — entidade principal

---

## Arquivos de Implementação

- `aplicacoes/ocorrencias/modelos.py`
- `aplicacoes/ocorrencias/servicos.py`
- `aplicacoes/ocorrencias/serializadores.py`
- `aplicacoes/ocorrencias/visoes.py`
- `nucleo/limitadores.py`
