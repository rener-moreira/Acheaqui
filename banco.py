import psycopg2
import os
from dotenv import load_dotenv
import tkinter as tk
from tkinter import messagebox 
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
                 "INSERT INTO usuario (nome, email, senha_hash, cidade, data_nascimento, estado) VALUES (:nome, :email, :senha_hash, :cidade,:data_nascimento, :estado)"
                 ),
                 {
                      "nome":nome,"email": email,"senha_hash":senha, "cidade":cidade,"data_nascimento":data_nasc,"estado":estado
                      }
                      )
            return True

    except IntegrityError or DataError:
            return False



def atualizar(id_user,nome, email, senha, cidade, data_nasc , estado): #Função para ATUALIZAR informações do Usuario
     with engine.begin() as conn:
                 conn.execute(text(
                      "UPDATE usuario SET nome=:nome, email=:email, senha_hash=:senha, cidade=:cidade, data_nascimento=:data_nasc, estado=:estado WHERE id_user=:id"
                 ),
                 {
                     "nome":nome,"email": email,"senha":senha, "cidade":cidade,"data_nasc":data_nasc,"estado":estado, "id":id_user
                 })



def deletar(id_user):
     with engine.begin() as conn:
          conn.execute(text(
               "DELETE FROM usuario WHERE id_user=:id"
          ),
          {"id":id_user}
          )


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
            result = conn.execute(text("DELETE FROM servico_publico WHERE id_servico=:id"), {"id": id_servico})
            return result.rowcount > 0
    except (IntegrityError, DataError):
        return False

def atualizar_servico(id_servico, nome, id_tipo, orgao, endereco, latitude, longitude, horario, telefone):
     try:
          with engine.begin() as conn:
               result = conn.execute(text("""
                    UPDATE servico_publico
                    SET nome=:nome, id_tipo=:id_tipo, orgao_responsavel=:orgao, endereco=:endereco,
                        latitude=:latitude, longitude=:longitude, horario_funcionamento=:horario, telefone=:telefone
                    WHERE id_servico=:id
               """), {
                    "id": id_servico, "nome": nome, "id_tipo": id_tipo, "orgao": orgao,
                    "endereco": endereco, "latitude": latitude, "longitude": longitude,
                    "horario": horario or None, "telefone": telefone
                    
               })
               return result.rowcount > 0
     except (IntegrityError, DataError):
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