-- 1. Tipos de serviço público
INSERT INTO tipo_servico (nome, descricao)
VALUES
    ('Saúde', 'Unidades básicas, hospitais e centros de atenção à saúde.'),
    ('Educação', 'Escolas, creches, universidades e espaços educativos.'),
    ('Assistência Social', 'Centros de referência e apoio social à população.'),
    ('Transporte', 'Terminais, pontos de integração e equipamentos de mobilidade.')
ON CONFLICT (nome) DO NOTHING;

-- 2. Usuários de exemplo
INSERT INTO usuario (nome, email, senha_hash, data_nascimento, cidade, estado, ativo)
VALUES
    ('Ana Clara Souza', 'ana.souza@exemplo.com', 'hash_exemplo_01', '1998-04-12', 'Quixadá', 'CE', TRUE),
    ('Lucas Mendes', 'lucas.mendes@exemplo.com', 'hash_exemplo_02', '2001-09-25', 'Fortaleza', 'CE', TRUE),
    ('Mariana Lima', 'mariana.lima@exemplo.com', 'hash_exemplo_03', '1995-02-18', 'Itapiúna', 'CE', TRUE)
ON CONFLICT (email) DO NOTHING;

-- 3. Serviços públicos de exemplo
INSERT INTO servico_publico (
    nome, id_tipo, orgao_responsavel, endereco,
    latitude, longitude, horario_funcionamento, telefone, ativo
)
VALUES
    (
        'UBS Centro',
        (SELECT id_tipo FROM tipo_servico WHERE nome = 'Saúde'),
        'Secretaria de Saúde',
        'Rua da Paz, 120',
        -4.971200,
        -39.015400,
        'Seg a Sex, 7h às 17h',
        '(88) 99412-1001',
        TRUE
    ),
    (
        'Escola Municipal Dom Pedro',
        (SELECT id_tipo FROM tipo_servico WHERE nome = 'Educação'),
        'Secretaria de Educação',
        'Av. Plácido Castelo, 450',
        -4.968500,
        -39.019800,
        'Seg a Sex, 7h às 18h',
        '(88) 3412-2002',
        TRUE
    ),
    (
        'CRAS Sede',
        (SELECT id_tipo FROM tipo_servico WHERE nome = 'Assistência Social'),
        'Secretaria de Assistência Social',
        'Rua José de Alencar, 85',
        -4.974000,
        -39.012100,
        'Seg a Sex, 8h às 16h',
        '(88) 99876-3003',
        TRUE
    )
ON CONFLICT (nome, endereco) DO NOTHING;

-- 4. Avaliações iniciais (nota de 1 a 5; um registro por par usuário/serviço)
INSERT INTO avaliacao (id_user, id_servico, nota, comentario)
VALUES
    (
        (SELECT id_user FROM usuario WHERE email = 'ana.souza@exemplo.com'),
        (SELECT id_servico FROM servico_publico WHERE nome = 'UBS Centro' AND endereco = 'Rua da Paz, 120'),
        4,
        'Rampa de acesso bem posicionada e atendimento ágil na recepção.'
    ),
    (
        (SELECT id_user FROM usuario WHERE email = 'lucas.mendes@exemplo.com'),
        (SELECT id_servico FROM servico_publico WHERE nome = 'Escola Municipal Dom Pedro' AND endereco = 'Av. Plácido Castelo, 450'),
        5,
        'Calçadas niveladas, rotas acessíveis e sanitário adaptado.'
    ),
    (
        (SELECT id_user FROM usuario WHERE email = 'mariana.lima@exemplo.com'),
        (SELECT id_servico FROM servico_publico WHERE nome = 'CRAS Sede' AND endereco = 'Rua José de Alencar, 85'),
        3,
        'Acesso principal bom, mas faltava sinalização tátil em parte do corredor.'
    )
ON CONFLICT (id_user, id_servico) DO NOTHING;