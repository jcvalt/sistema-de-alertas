-- =============================================================================
-- 01_ddl.sql | Sistema de Alerta e Prevenção de Desastres
-- SGBD: PostgreSQL 16 | Banco: alerta_desastres_db
-- DDL: tipos enumerados e 13 tabelas, com as 4 integridades:
--   ENTIDADE ............ PRIMARY KEY e UNIQUE
--   REFERENCIAL ......... FOREIGN KEY com ON DELETE explícito
--   DOMÍNIO ............. tipo, NOT NULL, DEFAULT, ENUM e CHECK de coluna
--   DEFINIDA PELO USUÁRIO  CHECK entre colunas (regras de negócio) e trigger
-- =============================================================================

-- Tipos enumerados (integridade de DOMÍNIO)
CREATE TYPE perfil_usuario_tipo      AS ENUM ('morador', 'orgao_responsavel', 'administrador');
CREATE TYPE situacao_usuario_tipo    AS ENUM ('ativo', 'inativo');
CREATE TYPE tipo_risco_area          AS ENUM ('Deslizamento', 'Alagamento');
CREATE TYPE nivel_risco_area         AS ENUM ('Baixo', 'Médio', 'Alto');
CREATE TYPE situacao_area_risco      AS ENUM ('Ativa', 'Em monitoramento', 'Desativada');
CREATE TYPE nivel_alerta_tipo        AS ENUM ('Atenção', 'Alerta', 'Emergência');
CREATE TYPE gravidade_alerta_tipo    AS ENUM ('Baixa', 'Média', 'Alta');
CREATE TYPE situacao_alerta_tipo     AS ENUM ('Ativo', 'Encerrado');
CREATE TYPE tipo_ocorrencia_tipo     AS ENUM ('Rachadura em casa', 'Solo cedendo',
                                              'Muro ou barreira danificado',
                                              'Água barrenta em nascente', 'Outro');
CREATE TYPE situacao_ocorrencia_tipo AS ENUM ('Recebida', 'Em análise', 'Encaminhada',
                                              'Resolvida', 'Improcedente');
CREATE TYPE tipo_acao_publica        AS ENUM ('Ação em andamento', 'Concluída', 'Comunicado');
CREATE TYPE categoria_prevencao_tipo AS ENUM ('Antes: prepare-se', 'Durante: o que fazer',
                                              'Depois: retorno');
CREATE TYPE canal_entrega_tipo       AS ENUM ('aplicativo', 'sms', 'whatsapp');
CREATE TYPE status_entrega_tipo      AS ENUM ('pendente', 'entregue', 'falha');
CREATE TYPE situacao_aviso_sensor    AS ENUM ('Pendente', 'Avaliado', 'Descartado');

-- 1) USUARIO (RF008, RS001)
CREATE TABLE usuario (
    id                    SERIAL PRIMARY KEY,                               -- entidade
    nome_completo         VARCHAR(255)             NOT NULL,                -- domínio
    cpf                   VARCHAR(14)              NOT NULL UNIQUE,         -- entidade
    email                 VARCHAR(255)             NOT NULL UNIQUE,         -- entidade
    celular               VARCHAR(20)              NOT NULL,
    perfil                perfil_usuario_tipo      NOT NULL,                -- domínio (ENUM)
    orgao_instituicao     VARCHAR(255)             NULL,
    senha_hash            VARCHAR(255)             NOT NULL,
    situacao              situacao_usuario_tipo    NOT NULL DEFAULT 'ativo',
    segundo_fator_ativo   BOOLEAN                  NOT NULL DEFAULT FALSE,
    segundo_fator_segredo VARCHAR(64)              NULL,
    criado_em             TIMESTAMPTZ              NOT NULL DEFAULT CURRENT_TIMESTAMP,
    atualizado_em         TIMESTAMPTZ              NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_usuario_cpf_formato                                      -- domínio
        CHECK (cpf ~ '^[0-9]{3}\.[0-9]{3}\.[0-9]{3}-[0-9]{2}$'),
    CONSTRAINT chk_orgao_obrigatorio                                        -- definida pelo usuário (RF008)
        CHECK (perfil <> 'orgao_responsavel' OR orgao_instituicao IS NOT NULL)
);

-- 2) AREA_RISCO (RF002) - áreas nunca são excluídas; preservadas por situação
CREATE TABLE area_risco (
    id                     SERIAL PRIMARY KEY,
    nome                   VARCHAR(255)        NOT NULL UNIQUE,
    bairro                 VARCHAR(150)        NOT NULL,
    municipio              VARCHAR(150)        NOT NULL,
    delimitacao_geografica TEXT                NOT NULL,
    tipo_risco             tipo_risco_area     NOT NULL,
    nivel_risco_atual      nivel_risco_area    NOT NULL,
    situacao               situacao_area_risco NOT NULL DEFAULT 'Ativa',
    criado_em              TIMESTAMPTZ         NOT NULL DEFAULT CURRENT_TIMESTAMP,
    atualizado_em          TIMESTAMPTZ         NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- 3) MORADOR (RF001, RS002, RS005) - CPF imutável (trigger) e vinculado a uma área
CREATE TABLE morador (
    id                            SERIAL PRIMARY KEY,
    usuario_id                    INTEGER      NOT NULL UNIQUE
                                  REFERENCES usuario(id) ON DELETE RESTRICT,     -- referencial (1:1)
    area_risco_id                 INTEGER      NOT NULL
                                  REFERENCES area_risco(id) ON DELETE RESTRICT,  -- referencial
    cpf                           VARCHAR(14)  NOT NULL UNIQUE,
    nome_completo                 VARCHAR(255) NOT NULL,
    celular                       VARCHAR(20)  NOT NULL,
    cep                           VARCHAR(9)   NOT NULL,
    logradouro                    VARCHAR(255) NOT NULL,
    numero                        VARCHAR(20)  NOT NULL,
    bairro                        VARCHAR(150) NOT NULL,
    municipio                     VARCHAR(150) NOT NULL,
    estado                        VARCHAR(2)   NOT NULL DEFAULT 'AL',
    complemento                   VARCHAR(150) NULL,
    quantidade_pessoas_residencia INTEGER      NOT NULL DEFAULT 1,
    relacao_pessoas_residencia    TEXT         NULL,
    possui_cadeirante             BOOLEAN      NOT NULL DEFAULT FALSE,
    quantidade_cadeirantes        INTEGER      NOT NULL DEFAULT 0,
    possui_necessidade_especial   BOOLEAN      NOT NULL DEFAULT FALSE,
    descricao_necessidade_especial_criptografada TEXT NULL,  -- RS002: criptografado na aplicação
    data_cadastro                 TIMESTAMPTZ  NOT NULL DEFAULT CURRENT_TIMESTAMP,
    data_ultima_atualizacao       TIMESTAMPTZ  NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_morador_cpf_formato                                      -- domínio
        CHECK (cpf ~ '^[0-9]{3}\.[0-9]{3}\.[0-9]{3}-[0-9]{2}$'),
    CONSTRAINT chk_morador_estado_uf CHECK (estado ~ '^[A-Z]{2}$'),         -- domínio
    CONSTRAINT chk_morador_pessoas   CHECK (quantidade_pessoas_residencia >= 1),
    CONSTRAINT chk_morador_cadeirantes                                      -- definida pelo usuário
        CHECK (quantidade_cadeirantes >= 0
               AND quantidade_cadeirantes <= quantidade_pessoas_residencia
               AND (possui_cadeirante OR quantidade_cadeirantes = 0))
);

-- 4) HISTORICO_MORADOR (RF001, RNF07)
CREATE TABLE historico_morador (
    id             SERIAL PRIMARY KEY,
    morador_id     INTEGER      NOT NULL REFERENCES morador(id) ON DELETE CASCADE,
    autor_id       INTEGER      NOT NULL REFERENCES usuario(id) ON DELETE RESTRICT,
    data_hora      TIMESTAMPTZ  NOT NULL DEFAULT CURRENT_TIMESTAMP,
    campo_alterado VARCHAR(100) NOT NULL,
    valor_anterior TEXT         NULL,
    valor_novo     TEXT         NULL,
    justificativa  VARCHAR(255) NULL
);

-- 5) ALERTA (RF003, RS001)
CREATE TABLE alerta (
    id                          SERIAL PRIMARY KEY,
    area_risco_id               INTEGER               NOT NULL REFERENCES area_risco(id) ON DELETE RESTRICT,
    autor_id                    INTEGER               NOT NULL REFERENCES usuario(id)    ON DELETE RESTRICT,
    nivel                       nivel_alerta_tipo     NOT NULL,
    gravidade                   gravidade_alerta_tipo NOT NULL,
    localizacao_especifica      VARCHAR(255)          NULL,
    descricao_orientacoes       TEXT                  NOT NULL,
    data_hora_emissao           TIMESTAMPTZ           NOT NULL DEFAULT CURRENT_TIMESTAMP,
    situacao                    situacao_alerta_tipo  NOT NULL DEFAULT 'Ativo',
    data_hora_encerramento      TIMESTAMPTZ           NULL,
    total_moradores_notificados INTEGER               NOT NULL DEFAULT 0,
    CONSTRAINT chk_alerta_notificados CHECK (total_moradores_notificados >= 0),
    CONSTRAINT chk_encerramento_consistente                                 -- definida pelo usuário
        CHECK ((situacao = 'Ativo' AND data_hora_encerramento IS NULL)
            OR (situacao = 'Encerrado' AND data_hora_encerramento IS NOT NULL
                AND data_hora_encerramento >= data_hora_emissao))
);

-- 6) ENTREGA_ALERTA (RF003, RS006, RNF03) - fila e registro de entregas por canal
CREATE TABLE entrega_alerta (
    id                SERIAL PRIMARY KEY,
    alerta_id         INTEGER             NOT NULL REFERENCES alerta(id)  ON DELETE CASCADE,
    morador_id        INTEGER             NOT NULL REFERENCES morador(id) ON DELETE CASCADE,
    canal             canal_entrega_tipo  NOT NULL DEFAULT 'aplicativo',
    status            status_entrega_tipo NOT NULL DEFAULT 'pendente',
    tentativas        INTEGER             NOT NULL DEFAULT 0,
    data_hora_envio   TIMESTAMPTZ         NOT NULL DEFAULT CURRENT_TIMESTAMP,
    data_hora_entrega TIMESTAMPTZ         NULL,
    mensagem_erro     TEXT                NULL,
    CONSTRAINT chk_entrega_tentativas CHECK (tentativas >= 0),
    CONSTRAINT chk_entrega_data                                             -- definida pelo usuário
        CHECK (status <> 'entregue' OR data_hora_entrega IS NOT NULL)
);

-- 7) OCORRENCIA (RF004, RS004)
CREATE TABLE ocorrencia (
    id                 SERIAL PRIMARY KEY,
    morador_id         INTEGER                  NOT NULL REFERENCES morador(id) ON DELETE RESTRICT,
    atualizado_por_id  INTEGER                  NULL     REFERENCES usuario(id) ON DELETE RESTRICT,
    tipo               tipo_ocorrencia_tipo     NOT NULL,
    localizacao        VARCHAR(255)             NOT NULL,
    descricao          TEXT                     NOT NULL,
    foto_caminho       VARCHAR(500)             NULL,
    data_hora_registro TIMESTAMPTZ              NOT NULL DEFAULT CURRENT_TIMESTAMP,
    situacao           situacao_ocorrencia_tipo NOT NULL DEFAULT 'Recebida',
    parecer_orgao      TEXT                     NULL,
    atualizado_em      TIMESTAMPTZ              NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- 8) ACAO_PUBLICA (RF005)
CREATE TABLE acao_publica (
    id               SERIAL PRIMARY KEY,
    publicado_por_id INTEGER           NOT NULL REFERENCES usuario(id)    ON DELETE RESTRICT,
    area_risco_id    INTEGER           NULL     REFERENCES area_risco(id) ON DELETE SET NULL,
    titulo           VARCHAR(255)      NOT NULL,
    texto            TEXT              NOT NULL,
    data_publicacao  TIMESTAMPTZ       NOT NULL DEFAULT CURRENT_TIMESTAMP,
    tipo             tipo_acao_publica NOT NULL DEFAULT 'Ação em andamento'
);

-- 9) ORIENTACAO_PREVENCAO (RF006)
CREATE TABLE orientacao_prevencao (
    id               SERIAL PRIMARY KEY,
    publicado_por_id INTEGER                  NOT NULL REFERENCES usuario(id)    ON DELETE RESTRICT,
    area_risco_id    INTEGER                  NULL     REFERENCES area_risco(id) ON DELETE SET NULL,
    titulo           VARCHAR(255)             NOT NULL,
    conteudo         TEXT                     NOT NULL,
    categoria        categoria_prevencao_tipo NOT NULL,
    ordem_exibicao   INTEGER                  NOT NULL DEFAULT 0,
    criado_em        TIMESTAMPTZ              NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_orientacao_ordem CHECK (ordem_exibicao >= 0)
);

-- 10) SENSOR_MONITORAMENTO (RF007)
CREATE TABLE sensor_monitoramento (
    id                       SERIAL PRIMARY KEY,
    area_risco_id            INTEGER        NOT NULL REFERENCES area_risco(id) ON DELETE RESTRICT,
    identificacao            VARCHAR(100)   NOT NULL UNIQUE,
    tipo_sensor              VARCHAR(150)   NOT NULL,  -- texto livre (tipos a definir com o cliente)
    limite_referencia_maximo NUMERIC(10, 2) NOT NULL,
    unidade_medida           VARCHAR(30)    NOT NULL,
    situacao                 VARCHAR(30)    NOT NULL DEFAULT 'Ativo',
    criado_em                TIMESTAMPTZ    NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_sensor_situacao CHECK (situacao IN ('Ativo', 'Inativo'))
);

-- 11) LEITURA_SENSOR (RF007)
CREATE TABLE leitura_sensor (
    id                SERIAL PRIMARY KEY,
    sensor_id         INTEGER        NOT NULL REFERENCES sensor_monitoramento(id) ON DELETE CASCADE,
    valor_lido        NUMERIC(10, 2) NOT NULL,
    data_hora_leitura TIMESTAMPTZ    NOT NULL DEFAULT CURRENT_TIMESTAMP,
    limite_excedido   BOOLEAN        NOT NULL DEFAULT FALSE
);

-- 12) AVISO_SENSOR (RF007)
CREATE TABLE aviso_sensor (
    id                  SERIAL PRIMARY KEY,
    sensor_id           INTEGER               NOT NULL REFERENCES sensor_monitoramento(id) ON DELETE CASCADE,
    leitura_id          INTEGER               NOT NULL REFERENCES leitura_sensor(id)       ON DELETE CASCADE,
    avaliado_por_id     INTEGER               NULL     REFERENCES usuario(id)              ON DELETE RESTRICT,
    data_hora_aviso     TIMESTAMPTZ           NOT NULL DEFAULT CURRENT_TIMESTAMP,
    descricao_aviso     TEXT                  NOT NULL,
    situacao            situacao_aviso_sensor NOT NULL DEFAULT 'Pendente',
    data_hora_avaliacao TIMESTAMPTZ           NULL
);

-- 13) REGISTRO_AUDITORIA (RS003, RF009, RNF07)
CREATE TABLE registro_auditoria (
    id            SERIAL PRIMARY KEY,
    usuario_id    INTEGER      NOT NULL REFERENCES usuario(id)    ON DELETE RESTRICT,
    area_risco_id INTEGER      NULL     REFERENCES area_risco(id) ON DELETE SET NULL,
    tipo_operacao VARCHAR(100) NOT NULL,
    detalhes      TEXT         NOT NULL,
    ip_origem     VARCHAR(50)  NULL,
    data_hora     TIMESTAMPTZ  NOT NULL DEFAULT CURRENT_TIMESTAMP
);
-- =============================================================================
-- 02_indices.sql | Campos indexados
-- PRIMARY KEY e UNIQUE já criam índice automaticamente no PostgreSQL; por isso
-- não há índices extras para cpf e e-mail (seriam redundantes).
-- =============================================================================

-- Chaves estrangeiras usadas em junções e filtros frequentes
CREATE INDEX idx_usuario_perfil          ON usuario(perfil);
CREATE INDEX idx_area_risco_situacao     ON area_risco(situacao);
CREATE INDEX idx_area_risco_bairro       ON area_risco(bairro);
CREATE INDEX idx_morador_area_risco      ON morador(area_risco_id);
CREATE INDEX idx_historico_morador       ON historico_morador(morador_id);
CREATE INDEX idx_alerta_area_risco       ON alerta(area_risco_id);
CREATE INDEX idx_entrega_alerta_alerta   ON entrega_alerta(alerta_id);
CREATE INDEX idx_entrega_alerta_morador  ON entrega_alerta(morador_id);
CREATE INDEX idx_entrega_alerta_status   ON entrega_alerta(status);
CREATE INDEX idx_ocorrencia_morador      ON ocorrencia(morador_id);
CREATE INDEX idx_ocorrencia_situacao     ON ocorrencia(situacao);
CREATE INDEX idx_acao_area_risco         ON acao_publica(area_risco_id);
CREATE INDEX idx_orientacao_categoria    ON orientacao_prevencao(categoria);
CREATE INDEX idx_sensor_area             ON sensor_monitoramento(area_risco_id);
CREATE INDEX idx_leitura_sensor_data     ON leitura_sensor(sensor_id, data_hora_leitura DESC);
CREATE INDEX idx_aviso_sensor            ON aviso_sensor(sensor_id);
CREATE INDEX idx_aviso_situacao          ON aviso_sensor(situacao);
CREATE INDEX idx_auditoria_usuario       ON registro_auditoria(usuario_id);
CREATE INDEX idx_auditoria_data          ON registro_auditoria(data_hora);
CREATE INDEX idx_auditoria_operacao      ON registro_auditoria(tipo_operacao);

-- Índice composto: listagem dos alertas ativos mais recentes (RF003)
CREATE INDEX idx_alerta_situacao_emissao ON alerta(situacao, data_hora_emissao DESC);

-- Índice parcial: moradores que podem precisar de socorro prioritário (RF009)
CREATE INDEX idx_morador_necessidade_especial
    ON morador(area_risco_id)
    WHERE possui_cadeirante = TRUE OR possui_necessidade_especial = TRUE;
-- =============================================================================
-- 03_trigger.sql | Triggers do banco
-- Trigger 1: impede a alteração do CPF do morador (RF001)
-- Trigger 2: atualiza data_ultima_atualizacao a cada UPDATE em morador
-- Trigger 3: registra em registro_auditoria cada alerta emitido (RS003)
-- =============================================================================

-- Trigger 1: CPF imutável
CREATE OR REPLACE FUNCTION fn_morador_bloqueia_alteracao_cpf()
RETURNS TRIGGER
LANGUAGE plpgsql
AS $$
BEGIN
    IF NEW.cpf IS DISTINCT FROM OLD.cpf THEN
        RAISE EXCEPTION 'O CPF do morador (id=%) não pode ser alterado após o cadastro (RF001).', OLD.id
            USING ERRCODE = 'integrity_constraint_violation';
    END IF;
    RETURN NEW;
END;
$$;

CREATE TRIGGER tg_morador_bloqueia_alteracao_cpf
BEFORE UPDATE OF cpf ON morador
FOR EACH ROW
EXECUTE FUNCTION fn_morador_bloqueia_alteracao_cpf();

-- Trigger 2: timestamp automático do morador
CREATE OR REPLACE FUNCTION fn_atualizar_timestamp_morador()
RETURNS TRIGGER
LANGUAGE plpgsql
AS $$
BEGIN
    NEW.data_ultima_atualizacao := CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$;

CREATE TRIGGER tg_morador_atualizar_timestamp
BEFORE UPDATE ON morador
FOR EACH ROW
EXECUTE FUNCTION fn_atualizar_timestamp_morador();

-- Trigger 3: auditoria automática da emissão de alertas
CREATE OR REPLACE FUNCTION fn_auditar_emissao_alerta()
RETURNS TRIGGER
LANGUAGE plpgsql
AS $$
BEGIN
    INSERT INTO registro_auditoria (usuario_id, tipo_operacao, area_risco_id, detalhes)
    VALUES (
        NEW.autor_id,
        'ALERTA_EMITIDO',
        NEW.area_risco_id,
        'Alerta nível ' || NEW.nivel || ' / gravidade ' || NEW.gravidade ||
        ' emitido. ID do alerta: ' || NEW.id
    );
    RETURN NEW;
END;
$$;

CREATE TRIGGER tg_alerta_auditar_emissao
AFTER INSERT ON alerta
FOR EACH ROW
EXECUTE FUNCTION fn_auditar_emissao_alerta();
-- =============================================================================
-- 04_views.sql | Views de apoio ao órgão responsável
-- =============================================================================

-- Painel de alertas ativos, com área, responsável e moradores afetados
CREATE OR REPLACE VIEW painel_monitoramento_alertas AS
SELECT
    a.id                         AS alerta_id,
    a.nivel                      AS nivel_alerta,
    a.gravidade                  AS gravidade_alerta,
    a.situacao                   AS situacao_alerta,
    a.data_hora_emissao,
    a.descricao_orientacoes,
    ar.id                        AS area_id,
    ar.nome                      AS area_nome,
    ar.bairro                    AS area_bairro,
    ar.municipio                 AS area_municipio,
    ar.nivel_risco_atual         AS nivel_risco_area,
    ar.tipo_risco,
    u.nome_completo              AS servidor_responsavel,
    u.orgao_instituicao          AS orgao_responsavel,
    COUNT(DISTINCT m.id)         AS total_moradores_na_area,
    a.total_moradores_notificados
FROM alerta a
JOIN area_risco ar ON ar.id = a.area_risco_id
JOIN usuario    u  ON u.id  = a.autor_id
LEFT JOIN morador m ON m.area_risco_id = ar.id
WHERE a.situacao = 'Ativo'
GROUP BY
    a.id, a.nivel, a.gravidade, a.situacao, a.data_hora_emissao,
    a.descricao_orientacoes, a.total_moradores_notificados,
    ar.id, ar.nome, ar.bairro, ar.municipio, ar.nivel_risco_atual, ar.tipo_risco,
    u.nome_completo, u.orgao_instituicao
ORDER BY a.data_hora_emissao DESC;

-- Ocorrências por área de risco, para priorizar ações de campo
CREATE OR REPLACE VIEW resumo_ocorrencias_por_area AS
SELECT
    ar.id                AS area_id,
    ar.nome              AS area_nome,
    ar.bairro,
    ar.municipio,
    ar.nivel_risco_atual,
    COUNT(o.id)          AS total_ocorrencias,
    COUNT(o.id) FILTER (WHERE o.situacao = 'Recebida')   AS ocorrencias_recebidas,
    COUNT(o.id) FILTER (WHERE o.situacao = 'Em análise') AS ocorrencias_em_analise,
    COUNT(o.id) FILTER (WHERE o.situacao = 'Resolvida')  AS ocorrencias_resolvidas,
    COUNT(DISTINCT m.id) AS total_moradores_cadastrados
FROM area_risco ar
LEFT JOIN morador    m ON m.area_risco_id = ar.id
LEFT JOIN ocorrencia o ON o.morador_id    = m.id
WHERE ar.situacao <> 'Desativada'
GROUP BY ar.id, ar.nome, ar.bairro, ar.municipio, ar.nivel_risco_atual
ORDER BY total_ocorrencias DESC, ar.nivel_risco_atual DESC;
-- =============================================================================
-- 05_permissoes.sql | Contas e permissões (princípio do menor privilégio)
-- Executar por último: tabelas, índices, triggers e views já devem existir.
--   role_administrador -> controle total (DBA)
--   role_aplicacao     -> SELECT/INSERT/UPDATE nas 13 tabelas; sem DELETE e sem DDL
--   role_leitura       -> SELECT nas views e em tabelas sem dados pessoais/sensíveis
--   role_auditoria     -> SELECT somente em registro_auditoria e historico_morador
-- =============================================================================

-- Grupos de permissão (sem login)
CREATE ROLE role_administrador NOLOGIN;
CREATE ROLE role_aplicacao     NOLOGIN;
CREATE ROLE role_leitura       NOLOGIN;
CREATE ROLE role_auditoria     NOLOGIN;

-- Contas de acesso (senhas ilustrativas: trocar antes de qualquer uso real)
CREATE USER usr_admin_db   WITH PASSWORD 'AdminDB@2026!' NOSUPERUSER NOCREATEDB NOCREATEROLE;
CREATE USER usr_aplicacao  WITH PASSWORD 'AppSenha@2026!' NOSUPERUSER NOCREATEDB NOCREATEROLE;
CREATE USER usr_relatorio  WITH PASSWORD 'RelSenha@2026!' NOSUPERUSER NOCREATEDB NOCREATEROLE;
CREATE USER usr_auditor    WITH PASSWORD 'AuditSenha@2026!' NOSUPERUSER NOCREATEDB NOCREATEROLE;

GRANT role_administrador TO usr_admin_db;
GRANT role_aplicacao     TO usr_aplicacao;
GRANT role_leitura       TO usr_relatorio;
GRANT role_auditoria     TO usr_auditor;

-- Nada herdado por PUBLIC
REVOKE ALL ON ALL TABLES    IN SCHEMA public FROM PUBLIC;
REVOKE ALL ON ALL SEQUENCES IN SCHEMA public FROM PUBLIC;
REVOKE CREATE ON SCHEMA public FROM PUBLIC;

GRANT USAGE ON SCHEMA public
    TO role_administrador, role_aplicacao, role_leitura, role_auditoria;

-- Administrador: controle total
GRANT ALL PRIVILEGES ON ALL TABLES    IN SCHEMA public TO role_administrador;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO role_administrador;
GRANT CREATE ON SCHEMA public TO role_administrador;

-- Aplicação (backend Django): leitura e escrita operacional, sem DELETE nem DDL
GRANT SELECT, INSERT, UPDATE ON
    usuario, area_risco, morador, historico_morador, alerta, entrega_alerta,
    ocorrencia, acao_publica, orientacao_prevencao, sensor_monitoramento,
    leitura_sensor, aviso_sensor, registro_auditoria
TO role_aplicacao;
GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA public TO role_aplicacao;

-- Relatórios/BI: somente leitura, sem usuario (senha_hash, segundo fator) e sem morador (CPF, saúde)
GRANT SELECT ON
    painel_monitoramento_alertas, resumo_ocorrencias_por_area,
    area_risco, alerta, ocorrencia, acao_publica, orientacao_prevencao,
    sensor_monitoramento, leitura_sensor, aviso_sensor
TO role_leitura;

-- Auditoria: somente leitura dos logs
GRANT SELECT ON registro_auditoria, historico_morador TO role_auditoria;