# Spec: Autenticação e Gestão de Usuários
## RF008 · RS001 · RS004

---

## Visão Geral

O módulo de autenticação controla o acesso ao sistema por meio de **JWT + TOTP (2FA)**. Existem três perfis de usuário: `morador`, `orgao_responsavel` e `administrador`. Nenhum usuário é excluído — apenas inativado.

---

## Fluxo de Login

```
1. POST /api/auth/login/ { identificador: CPF ou e-mail, senha }
2. Se perfil orgao_responsavel com 2FA ativo:
      → Retorna { requer_segundo_fator: true, token_temporario }
      → POST /api/auth/segundo-fator/ { token_temporario, codigo_totp }
      → Retorna { token_acesso, usuario }
3. Outros perfis:
      → Retorna { token_acesso, usuario }
```

---

## Endpoints

| Método | URL | Descrição |
|---|---|---|
| `POST` | `/api/auth/login/` | Login com CPF/e-mail + senha |
| `POST` | `/api/auth/segundo-fator/` | Validação TOTP (6 dígitos) |
| `POST` | `/api/auth/cadastro/` | Cadastro de morador |
| `POST` | `/api/auth/cadastro-servidor/` | Cadastro de servidor público |
| `GET` | `/api/usuarios/` | Listar usuários (órgão/admin) |
| `POST` | `/api/usuarios/{id}/alternar-situacao/` | Ativar / inativar usuário |

---

## Regras de Negócio

- CPF e e-mail são únicos no sistema
- Usuários NUNCA são excluídos (campo `situacao`: ativo/inativo)
- O perfil `orgao_responsavel` tem TOTP gerado automaticamente no cadastro
- O token JWT carrega: `usuario_id`, `perfil`, `segundo_fator_validado`, `exp`
- Apenas administradores podem cadastrar perfis `orgao_responsavel` ou `administrador`

---

## Modelos Envolvidos

- `usuario` — tabela principal com todos os perfis

---

## Arquivos de Implementação

- `aplicacoes/usuarios/modelos.py`
- `aplicacoes/usuarios/servicos.py`
- `aplicacoes/usuarios/serializadores.py`
- `aplicacoes/usuarios/visoes.py`
- `nucleo/autenticacao_jwt.py`
- `nucleo/permissoes.py`
