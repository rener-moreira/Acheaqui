import psycopg2
import os
from dotenv import load_dotenv 
from sqlalchemy import create_engine, text
from sqlalchemy.exc import IntegrityError, DataError

load_dotenv()

def conexao():   #Executa conexão com o Postgres (credenciais no .env)
    conectar = psycopg2.connect(
        host=os.getenv("db_host"),
        dbname=os.getenv("db_name"),
        user=os.getenv("db_user"),
        password=os.getenv("db_password")
    )
    return conectar

#URL de conexão com o BD
engine = create_engine(f"postgresql+psycopg2://postgres:{os.getenv("db_password")}@localhost:5432/{os.getenv("db_name")}")


def ler_user(): # Função mostrar todos os usuários do banco, ordena por id
    with engine.connect() as connection:
        result = connection.execute(text("select id_user, nome, email, cidade, ativo from usuario order by id_user")) 
        return result.fetchall()


def inserte(nome, email, senha, cidade, data_nasc , estado): #Função de cadastro de usuario no BD
    try:
        with engine.begin() as conn:
            conn.execute(text(
                 "INSERT INTO usuario (nome, email, senha_hash, cidade, data_nascimento, estado) VALUES (:nome, :email, :senha_hash, :cidade, :data_nascimento, :estado)"
                 ),
                 {
                      "nome":nome,"email": email,"senha_hash":senha, "cidade":cidade,"data_nascimento":data_nasc,"estado":estado
                      }
                      )
            return True

    except (IntegrityError, DataError):
            return False



def atualizar(id_user,nome, email, senha, cidade, data_nasc , estado): #Função para ATUALIZAR informações do Usuario

     try:
        with engine.begin() as conn:
                    if not senha:
                        result = conn.execute(text(
                        "UPDATE usuario SET nome=:nome, email=:email, cidade=:cidade, data_nascimento=:data_nasc, estado=:estado WHERE id_user=:id"
                        ),{
                            "nome":nome,"email": email, "cidade":cidade,"data_nasc":data_nasc,"estado":estado, "id":id_user
                        })

                    else:
                        result = conn.execute(text(
                        "UPDATE usuario SET nome=:nome, email=:email, senha_hash=:senha, cidade=:cidade, data_nascimento=:data_nasc, estado=:estado WHERE id_user=:id"
                        ),{
                        "nome":nome,"email": email,"senha":senha or None, "cidade":cidade,"data_nasc":data_nasc,"estado":estado, "id":id_user
                        })
                    return result.rowcount > 0
     except (IntegrityError, DataError):
         return False

def buscar_usuario(tipo, valor):

    try:
        with engine.connect() as conn:
            if tipo == "id":
                return conn.execute(text("SELECT id_user, nome, email, cidade, data_nascimento, estado FROM usuario WHERE id_user=:valor"
            ), {"valor": valor}).fetchone()  

            return conn.execute(text("SELECT id_user, nome, email, cidade, data_nascimento, estado FROM usuario WHERE LOWER(email)=LOWER(:valor)"
            ), {"valor": valor}).fetchone()
    except DataError:
        return None
        
def deletar(id_user):
     try:
         with engine.begin() as conn:
             result = conn.execute(
                 text("DELETE FROM usuario WHERE id_user=:id"),
                 {"id": int(id_user)},
             )
             return result.rowcount > 0
     except (IntegrityError, DataError, ValueError):
         return False


def ler_servicos(): # Lista os serviços com o nome do tipo, ordena por id
    with engine.connect() as connection:
        result = connection.execute(text("""
            SELECT s.id_servico, s.nome, t.nome AS tipo, s.orgao_responsavel, s.telefone, s.ativo
            FROM servico_publico s
            JOIN tipo_servico t ON s.id_tipo = t.id_tipo
            ORDER BY s.id_servico
        """))
        return result.fetchall()

def inserir_servico(nome, id_tipo, orgao, endereco, latitude, longitude, horario, telefone):
    try:
        lat_val = float(latitude)
        lon_val = float(longitude)
        with engine.begin() as conn:
            conn.execute(text("""
            INSERT INTO servico_publico
                (nome, id_tipo, orgao_responsavel, endereco, latitude, longitude, horario_funcionamento, telefone)
            VALUES
                (:nome, :id_tipo, :orgao, :endereco, :latitude, :longitude, :horario, :telefone)
        """),
        {
            "nome": nome,
            "id_tipo": id_tipo,
            "orgao": orgao,
            "endereco": endereco,
            "latitude": latitude,
            "longitude": longitude,
            "horario": horario or None,
            "telefone": telefone
        })
        return True
    except (IntegrityError, DataError):
        return False

def ler_tipos():
     with engine.connect() as connection:
          result = connection.execute(text("SELECT id_tipo, nome FROM tipo_servico ORDER BY nome"))
          return result.fetchall()

def deletar_servico(id_servico):
    try:
        with engine.begin() as conn:
            result = conn.execute(
                text("DELETE FROM servico_publico WHERE id_servico=:id"),
                {"id": int(id_servico)},
            )
            return result.rowcount > 0
    except (IntegrityError, DataError, ValueError):
        return False

def atualizar_servico(id_servico, nome, id_tipo, orgao, endereco, latitude, longitude, horario, telefone):
    try:
        lat_val = float(latitude)
        lon_val = float(longitude)
        with engine.begin() as conn:
            result = conn.execute(
                text(
                    """
                    UPDATE servico_publico
                    SET nome=:nome, id_tipo=:id_tipo, orgao_responsavel=:orgao, endereco=:endereco,
                        latitude=:latitude, longitude=:longitude, horario_funcionamento=:horario, telefone=:telefone
                    WHERE id_servico=:id
                    """
                ),
                {
                    "id": int(id_servico),
                    "nome": nome,
                    "id_tipo": int(id_tipo),
                    "orgao": orgao,
                    "endereco": endereco,
                    "latitude": lat_val,
                    "longitude": lon_val,
                    "horario": horario or None,
                    "telefone": telefone,
                },
            )
            return result.rowcount > 0
    except (IntegrityError, DataError, ValueError):
        return False

def buscar_servico(id_servico):
     with engine.connect() as connection:
          result = connection.execute(text("""
            SELECT s.id_servico, s.nome, t.nome AS tipo, s.orgao_responsavel, s.endereco,
                   s.latitude, s.longitude, s.horario_funcionamento, s.telefone
            FROM servico_publico s JOIN tipo_servico t ON s.id_tipo = t.id_tipo
            WHERE s.id_servico = :id  
          """), {"id": id_servico})
          return result.fetchone()

def filtrar_servicos(
    id_servico=None,
    nome=None,
    id_tipo=None,
    orgao=None,
    endereco=None,
    latitude=None,
    longitude=None,
    horario=None,
    telefone=None,
    ):
    condicoes = []
    parametros = {}

    if id_servico is not None:
        condicoes.append("s.id_servico = :id_servico")
        parametros["id_servico"] = int(id_servico)

    if nome:
        condicoes.append("s.nome ILIKE :nome")
        parametros["nome"] = f"%{nome}%"

    if id_tipo is not None:
        condicoes.append("s.id_tipo = :id_tipo")
        parametros["id_tipo"] = int(id_tipo)

    if orgao:
        condicoes.append("s.orgao_responsavel ILIKE :orgao")
        parametros["orgao"] = f"%{orgao}%"

    if endereco:
        condicoes.append("s.endereco ILIKE :endereco")
        parametros["endereco"] = f"%{endereco}%"

    if latitude is not None:
        condicoes.append("s.latitude = :latitude")
        parametros["latitude"] = float(latitude)

    if longitude is not None:
        condicoes.append("s.longitude = :longitude")
        parametros["longitude"] = float(longitude)

    if horario:
        condicoes.append("s.horario_funcionamento ILIKE :horario")
        parametros["horario"] = f"%{horario}%"

    if telefone:
        condicoes.append("s.telefone ILIKE :telefone")
        parametros["telefone"] = f"%{telefone}%"

    sql = """
        SELECT s.id_servico, s.nome, t.nome AS tipo, s.orgao_responsavel, s.telefone, s.ativo
        FROM servico_publico s
        JOIN tipo_servico t ON s.id_tipo = t.id_tipo
    """

    if condicoes:
        sql += " WHERE " + " AND ".join(condicoes)

    sql += " ORDER BY s.id_servico"

    with engine.connect() as connection:
        result = connection.execute(text(sql), parametros)
        return result.fetchall()

def ler_avaliacoes():
    with engine.connect() as connection:
        result = connection.execute(
            text(
                """
                SELECT a.id_avaliacao, u.nome AS usuario, s.nome AS servico,
                       a.nota, a.comentario, a.data_avaliacao
                FROM avaliacao a
                JOIN usuario u ON a.id_user = u.id_user
                JOIN servico_publico s ON a.id_servico = s.id_servico
                ORDER BY a.id_avaliacao
                """
            )
        )
        return result.fetchall()

def buscar_avaliacao(id_avaliacao):
    with engine.connect() as connection:
        result = connection.execute(
            text(
                """
                SELECT a.id_avaliacao, a.id_user, a.id_servico, a.nota, a.comentario, a.data_avaliacao
                FROM avaliacao a
                WHERE a.id_avaliacao = :id
                """
            ),
            {"id": int(id_avaliacao)},
        )
        return result.fetchone()

def inserir_avaliacao(id_user, id_servico, nota, comentario=None):
    try:
        with engine.begin() as conn:
            conn.execute(
                text(
                    """
                    INSERT INTO avaliacao (id_user, id_servico, nota, comentario)
                    VALUES (:id_user, :id_servico, :nota, :comentario)
                    """
                ),
                {
                    "id_user": int(id_user),
                    "id_servico": int(id_servico),
                    "nota": int(nota),
                    "comentario": comentario or None,
                },
            )
            return True
    except (IntegrityError, DataError, ValueError):
        return False

def atualizar_avaliacao(id_avaliacao, id_user, id_servico, nota, comentario=None):
    try:
        with engine.begin() as conn:
            result = conn.execute(
                text(
                    """
                    UPDATE avaliacao
                    SET id_user=:id_user, id_servico=:id_servico, nota=:nota, comentario=:comentario
                    WHERE id_avaliacao=:id
                    """
                ),
                {
                    "id": int(id_avaliacao),
                    "id_user": int(id_user),
                    "id_servico": int(id_servico),
                    "nota": int(nota),
                    "comentario": comentario or None,
                },
            )
            return result.rowcount > 0
    except (IntegrityError, DataError, ValueError):
        return False

def deletar_avaliacao(id_avaliacao):
    try:
        with engine.begin() as conn:
            result = conn.execute(
                text("DELETE FROM avaliacao WHERE id_avaliacao=:id"),
                {"id": int(id_avaliacao)},
            )
            return result.rowcount > 0
    except (IntegrityError, DataError, ValueError):
        return False