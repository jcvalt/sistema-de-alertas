# Spec: Emissão e Gestão de Alertas
## RF003 · RS001 · RS006 · RNF03

---

## Visão Geral

Apenas o perfil `orgao_responsavel` com **2FA validado** pode emitir alertas. Um alerta possui nível, gravidade, área de risco e orientações. Ao ser emitido, é entregue automaticamente a todos os moradores cadastrados na área afetada em **até 60 segundos** (RNF03).

---

## Fluxo de Emissão

```
1. POST /api/alertas/emitir/ { nivel, gravidade, area_risco, descricao_orientacoes }
2. ServicoAlerta verifica permissão + 2FA
3. Busca moradores da área no banco
4. Encerra alertas anteriores da mesma área
5. Cria Alerta com total_moradores_notificados real
6. GerenciadorFilaEntrega.processar_alerta() → EntregaAlerta por morador
7. ServicoAuditoria.registrar_operacao() → log permanente
8. Resposta: { alerta, total_entregues, mensagem_sucesso }
```

---

## Endpoints

| Método | URL | Descrição |
|---|---|---|
| `POST` | `/api/alertas/emitir/` | Emitir novo alerta (requer 2FA) |
| `POST` | `/api/alertas/{id}/encerrar/` | Encerrar alerta ativo |
| `GET` | `/api/alertas/ativo/` | Consultar alerta ativo no momento |
| `GET` | `/api/alertas/historico/` | Histórico de alertas encerrados |

---

## Regras de Negócio

- Somente `orgao_responsavel` com `segundo_fator_validado=True` no JWT pode emitir
- Apenas **1 alerta ativo por área** — o anterior é encerrado automaticamente
- `total_moradores_notificados` é calculado em tempo real (não estimado)
- Alertas são **imutáveis** após emissão (apenas encerramento é permitido)
- Fila de entrega usa padrão Strategy com 3 canais: aplicativo, SMS, WhatsApp
- Trigger `tg_alerta_auditar_emissao` grava automaticamente no `registro_auditoria`

---

## Canais de Entrega (Strategy Pattern)

```python
CanalEntregaBase (ABC)
    ├── CanalAplicativo   → disponibiliza no feed do app (< 60s)
    ├── CanalSMS          → integração futura
    └── CanalWhatsapp     → integração futura
```

---

## Modelos Envolvidos

- `alerta` — registro do alerta emitido
- `entrega_alerta` — fila de entregas por morador e canal
- `registro_auditoria` — log de auditoria permanente

---

## Arquivos de Implementação

- `aplicacoes/alertas/modelos.py`
- `aplicacoes/alertas/servicos.py`
- `aplicacoes/alertas/serializadores.py`
- `aplicacoes/alertas/visoes.py`
- `nucleo/canais_alerta.py`
- `nucleo/auditoria.py`
