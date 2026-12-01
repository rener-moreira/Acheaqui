import psycopg2
import os
from dotenv import load_dotenv
import tkinter as tk
from sqlalchemy import create_engine, text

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


def buscar(): # Função mostrar todos os usuários do banco, ordena por id
    with engine.connect() as connection:
        result = connection.execute(text("select id_user, nome, email, cidade, ativo from usuario order by id_user")) 
        return result.fetchall()
        