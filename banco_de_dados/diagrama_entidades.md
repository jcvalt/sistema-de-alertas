# DIAGRAMA DE ENTIDADE-RELACIONAMENTO (MERMAID)
## Sistema de Alerta e Prevenção de Desastres

```mermaid
erDiagram
    USUARIO ||--o| MORADOR : "possui perfil morador"
    USUARIO ||--o{ ALERTA : "emite (orgao_responsavel)"
    USUARIO ||--o{ HISTORICO_MORADOR : "autor alteracao"
    USUARIO ||--o{ ACAO_PUBLICA : "publica"
    USUARIO ||--o{ ORIENTACAO_PREVENCAO : "publica"
    USUARIO ||--o{ REGISTRO_AUDITORIA : "gera log"

    AREA_RISCO ||--o{ MORADOR : "vincula residencias"
    AREA_RISCO ||--o{ ALERTA : "afetada por"
    AREA_RISCO ||--o{ ACAO_PUBLICA : "referenciada em"
    AREA_RISCO ||--o{ SENSOR_MONITORAMENTO : "possui instalado"

    MORADOR ||--o{ OCORRENCIA : "notifica"
    MORADOR ||--o{ HISTORICO_MORADOR : "possui historico"
    MORADOR ||--o{ ENTREGA_ALERTA : "recebe"

    ALERTA ||--o{ ENTREGA_ALERTA : "gera fila de entrega"

    SENSOR_MONITORAMENTO ||--o{ LEITURA_SENSOR : "registra leituras"
    SENSOR_MONITORAMENTO ||--o{ AVISO_SENSOR : "dispara avisos"
    LEITURA_SENSOR ||--o| AVISO_SENSOR : "origem do aviso"

    USUARIO {
        int id PK
        string nome_completo
        string cpf UK
        string email UK
        string celular
        string perfil
        string orgao_instituicao
        string senha_hash
        string situacao
        boolean segundo_fator_ativo
        string segundo_fator_segredo
    }

    AREA_RISCO {
        int id PK
        string nome UK
        string bairro
        string municipio
        string delimitacao_geografica
        string tipo_risco
        string nivel_risco_atual
        string situacao
    }

    MORADOR {
        int id PK
        int usuario_id FK
        string cpf UK
        string nome_completo
        string celular
        string cep
        string logradouro
        string numero
        string bairro
        string municipio
        string estado
        int area_risco_id FK
        int quantidade_pessoas_residencia
        boolean possui_cadeirante
        int quantidade_cadeirantes
        boolean possui_necessidade_especial
        string descricao_necessidade_especial_criptografada
        datetime data_cadastro
        datetime data_ultima_atualizacao
    }

    HISTORICO_MORADOR {
        int id PK
        int morador_id FK
        int autor_id FK
        datetime data_hora
        string campo_alterado
        string valor_anterior
        string valor_novo
    }

    ALERTA {
        int id PK
        string nivel
        string gravidade
        int area_risco_id FK
        string localizacao_especifica
        string descricao_orientacoes
        datetime data_hora_emissao
        int autor_id FK
        string situacao
        int total_moradores_notificados
    }

    ENTREGA_ALERTA {
        int id PK
        int alerta_id FK
        int morador_id FK
        string canal
        string status
        int tentativas
        datetime data_hora_envio
        datetime data_hora_entrega
    }

    OCORRENCIA {
        int id PK
        int morador_id FK
        string tipo
        string localizacao
        string descricao
        string foto_caminho
        datetime data_hora_registro
        string situacao
        string parecer_orgao
    }

    ACAO_PUBLICA {
        int id PK
        string titulo
        string texto
        datetime data_publicacao
        int area_risco_id FK
        string tipo
        int publicado_por_id FK
    }

    ORIENTACAO_PREVENCAO {
        int id PK
        string titulo
        string conteudo
        string categoria
        int area_risco_id FK
        int ordem_exibicao
        int publicado_por_id FK
    }

    SENSOR_MONITORAMENTO {
        int id PK
        string identificacao UK
        string tipo_sensor
        int area_risco_id FK
        decimal limite_referencia_maximo
        string unidade_medida
        string situacao
    }

    LEITURA_SENSOR {
        int id PK
        int sensor_id FK
        decimal valor_lido
        datetime data_hora_leitura
        boolean limite_excedido
    }

    AVISO_SENSOR {
        int id PK
        int sensor_id FK
        int leitura_id FK
        datetime data_hora_aviso
        string descricao_aviso
        string situacao
    }

    REGISTRO_AUDITORIA {
        int id PK
        int usuario_id FK
        string tipo_operacao
        int area_risco_id FK
        string detalhes
        string ip_origem
        datetime data_hora
    }
```
