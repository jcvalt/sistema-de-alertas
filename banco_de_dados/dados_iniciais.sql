-- =============================================================================
-- DADOS INICIAIS DE DEMONSTRAÇÃO (dados_iniciais.sql)
-- Carga inicial alinhada ao protótipo HTML e aos requisitos do sistema
-- =============================================================================

-- 1. Usuários Iniciais
-- Senha padrão para todos: 'Senha@123' (hash Argon2/PBKDF2 gerado para Django)
INSERT INTO usuario (id, nome_completo, cpf, email, celular, perfil, orgao_instituicao, senha_hash, situacao, segundo_fator_ativo, segundo_fator_segredo) VALUES
(1, 'Administrador do Sistema', '000.000.000-00', 'admin@alerta.al.gov.br', '(82) 98888-0001', 'administrador', NULL, 'pbkdf2_sha256$870000$mockhash$5J0B4Xq0kQ', 'ativo', FALSE, NULL),
(2, 'Defesa Civil de Maceió', '111.111.111-11', 'defesacivil@maceio.al.gov.br', '(82) 98888-0002', 'orgao_responsavel', 'Defesa Civil de Maceió', 'pbkdf2_sha256$870000$mockhash$5J0B4Xq0kQ', 'ativo', TRUE, 'JBSWY3DPEHPK3PXP'),
(3, 'Maria da Silva', '123.456.789-00', 'maria.silva@email.com', '(82) 99999-0000', 'morador', NULL, 'pbkdf2_sha256$870000$mockhash$5J0B4Xq0kQ', 'ativo', FALSE, NULL),
(4, 'José dos Santos', '222.333.444-55', 'jose.santos@email.com', '(82) 99999-1111', 'morador', NULL, 'pbkdf2_sha256$870000$mockhash$5J0B4Xq0kQ', 'ativo', FALSE, NULL),
(5, 'Ana Paula Oliveira', '333.444.555-66', 'ana.oliveira@email.com', '(82) 99999-2222', 'morador', NULL, 'pbkdf2_sha256$870000$mockhash$5J0B4Xq0kQ', 'ativo', FALSE, NULL);

SELECT setval('usuario_id_seq', (SELECT MAX(id) FROM usuario));

-- 2. Áreas de Risco (Conforme Protótipo HTML)
INSERT INTO area_risco (id, nome, bairro, municipio, delimitacao_geografica, tipo_risco, nivel_risco_atual, situacao) VALUES
(1, 'Encosta do Pinheiro', 'Pinheiro', 'Maceió', 'Setor Encosta Alta - Polígono Lat -9.6450 Long -35.7350', 'Deslizamento', 'Alto', 'Ativa'),
(2, 'Grotão do Mutange', 'Mutange', 'Maceió', 'Setor Encosta Lagoa - Polígono Lat -9.6380 Long -35.7420', 'Deslizamento', 'Médio', 'Em monitoramento'),
(3, 'Baixa do Jaraguá', 'Jaraguá', 'Maceió', 'Bacia Central Baixa - Polígono Lat -9.6700 Long -35.7200', 'Alagamento', 'Baixo', 'Ativa');

SELECT setval('area_risco_id_seq', (SELECT MAX(id) FROM area_risco));

-- 3. Moradores Vinculados às Áreas de Risco (Conforme Protótipo HTML)
INSERT INTO morador (id, usuario_id, cpf, nome_completo, celular, cep, logradouro, numero, bairro, municipio, estado, complemento, area_risco_id, quantidade_pessoas_residencia, relacao_pessoas_residencia, possui_cadeirante, quantidade_cadeirantes, possui_necessidade_especial, descricao_necessidade_especial_criptografada, data_cadastro, data_ultima_atualizacao) VALUES
(1, 3, '123.456.789-00', 'Maria da Silva', '(82) 99999-0000', '57057-000', 'Rua das Acácias', '120', 'Pinheiro', 'Maceió', 'AL', NULL, 1, 4, 'Mãe, 2 filhos e 1 avó', TRUE, 1, FALSE, NULL, '2026-09-12 10:00:00-03', '2026-09-12 10:00:00-03'),
(2, 4, '222.333.444-55', 'José dos Santos', '(82) 99999-1111', '57057-010', 'Beco da Paz', '15', 'Pinheiro', 'Maceió', 'AL', NULL, 1, 2, 'Casal', FALSE, 0, TRUE, 'gAAAAABm...Hipertensão severa', '2026-05-03 14:30:00-03', '2026-05-03 14:30:00-03'),
(3, 5, '333.444.555-66', 'Ana Paula Oliveira', '(82) 99999-2222', '57017-020', 'Rua do Sol', '48', 'Mutange', 'Maceió', 'AL', NULL, 2, 3, 'Pais e 1 filho', FALSE, 0, FALSE, NULL, '2026-10-21 09:15:00-03', '2026-10-21 09:15:00-03');

SELECT setval('morador_id_seq', (SELECT MAX(id) FROM morador));

-- 4. Ocorrências Iniciais (Conforme Protótipo HTML)
INSERT INTO ocorrencia (id, morador_id, tipo, localizacao, descricao, data_hora_registro, situacao, parecer_orgao, atualizado_por_id, atualizado_em) VALUES
(1, 1, 'Rachadura em casa', 'Rua das Acácias, 120', 'Fissuras diagonais na parede da sala aumentando após a chuva de ontem.', '2026-10-25 08:30:00-03', 'Em análise', 'Equipe de vistoria de campo agendada.', 2, '2026-10-25 10:00:00-03');

SELECT setval('ocorrencia_id_seq', (SELECT MAX(id) FROM ocorrencia));

-- 5. Ações e Notícias do Órgão Público (Conforme Protótipo HTML)
INSERT INTO acao_publica (id, titulo, texto, data_publicacao, area_risco_id, tipo, publicado_por_id) VALUES
(1, 'Obra de contenção de barreira', 'Instalação de muro de arrimo e drenagem profunda. Previsão: 45 dias.', '2026-10-20 14:00:00-03', 1, 'Ação em andamento', 2),
(2, 'Limpeza de canais', 'Canais desobstruídos antes do período crítico de chuvas.', '2026-10-18 11:00:00-03', 3, 'Concluída', 2),
(3, 'Comunicado', 'Simulado de evacuação comunitária no dia 15/11, às 9h no ponto de apoio do bairro.', '2026-10-22 09:00:00-03', NULL, 'Comunicado', 2);

SELECT setval('acao_publica_id_seq', (SELECT MAX(id) FROM acao_publica));

-- 6. Orientações de Prevenção e Preparação (Conforme Protótipo HTML)
INSERT INTO orientacao_prevencao (id, titulo, conteudo, categoria, area_risco_id, ordem_exibicao, publicado_por_id) VALUES
(1, 'Antes: prepare-se', 'Separe documentos, lanterna, água e remédios essenciais em uma mochila de emergência. Combine previamente com sua família um ponto de encontro seguro.', 'Antes: prepare-se', NULL, 1, 2),
(2, 'Durante: o que fazer', 'Saia da casa imediatamente se receber alerta de nível Emergência ou notar estalos. Não volte para buscar objetos. Siga rigorosamente as orientações da Defesa Civil.', 'Durante: o que fazer', NULL, 2, 2),
(3, 'Depois: retorno', 'Só retorne à sua residência quando o órgão público liberar formalmente o local. Observe atentamente se surgiram rachaduras novas e notifique de imediato pelo app.', 'Depois: retorno', NULL, 3, 2);

SELECT setval('orientacao_prevencao_id_seq', (SELECT MAX(id) FROM orientacao_prevencao));

-- 7. Sensores de Teste (RF007)
INSERT INTO sensor_monitoramento (id, identificacao, tipo_sensor, area_risco_id, limite_referencia_maximo, unidade_medida, situacao) VALUES
(1, 'SNS-PIN-01', 'Pluviômetro e inclinômetro de encosta', 1, 45.00, 'mm/h', 'Ativo'),
(2, 'SNS-MUT-01', 'Sensor piezoelétrico de fissura', 2, 10.00, 'mm', 'Ativo');

SELECT setval('sensor_monitoramento_id_seq', (SELECT MAX(id) FROM sensor_monitoramento));
