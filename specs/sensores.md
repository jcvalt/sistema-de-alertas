# Spec: Sensores de Monitoramento
## RF007 · Tópico 3 da Ata

---

## Visão Geral

A Defesa Civil cadastra sensores físicos instalados nas áreas de risco (pluviômetros, inclinômetros, sensores de fissura, etc.). O tipo de sensor é **texto livre**, conforme deliberado na Ata de 01/10/2026 — o sistema não impõe tipos fixos de hardware. Quando uma leitura excede o limite configurado, um **aviso automático** é gerado e exibido no painel.

---

## Endpoints

| Método | URL | Descrição |
|---|---|---|
| `GET` | `/api/sensores/` | Listar sensores cadastrados |
| `POST` | `/api/sensores/` | Cadastrar novo sensor |
| `POST` | `/api/sensores/leituras/` | Registrar leitura de sensor |
| `GET` | `/api/sensores/avisos/` | Listar avisos pendentes |
| `PATCH` | `/api/sensores/avisos/{id}/` | Avaliar ou descartar aviso |

---

## Regras de Negócio

- O campo `tipo_sensor` é **texto livre** (ex: "Pluviômetro e inclinômetro de encosta")
- Cada sensor tem um `limite_referencia_maximo` e `unidade_medida`
- Quando `valor_lido >= limite_referencia_maximo`, o campo `limite_excedido` é marcado `True`
- Um `aviso_sensor` é gerado automaticamente quando o limite é excedido
- Situações de aviso: `Pendente`, `Avaliado`, `Descartado`
- Sensores podem ser desativados (`situacao: Inativo`) sem exclusão

---

## Modelos Envolvidos

- `sensor_monitoramento` — cadastro do sensor
- `leitura_sensor` — registro de cada leitura
- `aviso_sensor` — avisos gerados por leituras críticas

---

## Arquivos de Implementação

- `aplicacoes/sensores/modelos.py`
- `aplicacoes/sensores/servicos.py`
- `aplicacoes/sensores/serializadores.py`
- `aplicacoes/sensores/visoes.py`
