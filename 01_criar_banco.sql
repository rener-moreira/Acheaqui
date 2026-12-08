CREATE TABLE tipo_servico (
    id_tipo SERIAL PRIMARY KEY,
    nome VARCHAR(60) UNIQUE NOT NULL,
    descricao VARCHAR(200) NOT NULL CHECK (LENGTH(descricao) >= 10)
);

CREATE TABLE usuario (
    id_user SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    senha_hash VARCHAR(255) NOT NULL,
    data_nascimento DATE NOT NULL CHECK (data_nascimento <= CURRENT_DATE - INTERVAL '13 years'),
    cidade VARCHAR(80) NOT NULL,
    estado CHAR(2) NOT NULL,
    ativo BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE servico_publico (
    id_servico SERIAL PRIMARY KEY,
    nome VARCHAR(120) NOT NULL,
    id_tipo INT NOT NULL REFERENCES tipo_servico(id_tipo) ON DELETE RESTRICT,
    orgao_responsavel VARCHAR(120) NOT NULL,
    endereco VARCHAR(200) NOT NULL,
    latitude NUMERIC(9,6) NOT NULL CHECK (latitude BETWEEN -90 AND 90),
    longitude NUMERIC(9,6) NOT NULL CHECK (longitude BETWEEN -180 AND 180),
    horario_funcionamento VARCHAR(100),
    telefone VARCHAR(20) NOT NULL,
    ativo BOOLEAN NOT NULL DEFAULT TRUE,
    motivo_inativacao VARCHAR(200),
    UNIQUE (nome, endereco)
);

CREATE TABLE avaliacao (
    id_avaliacao SERIAL PRIMARY KEY,
    nota SMALLINT NOT NULL CHECK (nota BETWEEN 1 AND 5),
    comentario TEXT,
    data_avaliacao DATE NOT NULL DEFAULT CURRENT_DATE,
    id_user INT NOT NULL REFERENCES usuario(id_user) ON DELETE RESTRICT,
    id_servico INT NOT NULL REFERENCES servico_publico(id_servico) ON DELETE RESTRICT,
    UNIQUE (id_user, id_servico)
);