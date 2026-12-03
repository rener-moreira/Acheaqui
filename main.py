import tkinter as tk 
from tkinter import ttk, messagebox
from icones import criar_icone
from banco import buscar, inserte

#Icones - Adiciona icones para a tela de login 

icone_menu = criar_icone("monitor", "#9ca3af", 50)
icone_user = criar_icone("users-round", "#3B82F6", 36)
icone_serv = criar_icone("building-2", "#34D399", 36)
icone_aval = criar_icone("star", "#FBBF24", 36)
icone_den = criar_icone("triangle-alert", "#FB923C", 36)


# #Função para criar nova janela
def tela_user(janela):
    nova = tk.Toplevel(janela) # TopLevel -> Cria nova janela
    nova.title("Usuarios")
    nova.geometry("650x450")

    # 1 -> Labels e Entry para receber dados dos usuários

    nome = tk.Label(nova,text="Nome: ")
    entrada_nome = tk.Entry(nova, width=10)

    senha = tk.Label(nova,text="Senha:")
    entrada_senha = tk.Entry(nova, width=10)

    email = tk.Label(nova, text="Email:")
    entrada_email = tk.Entry(nova, width=10)

    data_nasc = tk.Label(nova, text="D. Nasc.:")
    entrada_data = tk.Entry(nova, width=10)

    cidade = tk.Label(nova, text="Cidade:")
    entrada_cidade = tk.Entry(nova, width=10)

    estado = tk.Label(nova, text="Estado:")
    entrada_estado = tk.Entry(nova, width=10)


    nome.grid(row=1, column=0)
    entrada_nome.grid(row=1, column=1)

    senha.grid(row=2, column=0)
    entrada_senha.grid(row=2, column=1)

    email.grid(row=1, column=2)
    entrada_email.grid(row=1, column=3)

    data_nasc.grid(row=2, column=2)
    entrada_data.grid(row=2, column=3)

    cidade.grid(row=3, column=0)
    entrada_cidade.grid(row=3, column=1)

    estado.grid(row=3, column=2)
    entrada_estado.grid(row=3, column=3)

#BOTÕES -> Executam as Funções no Banco (banco.py)
# Cria BOTÕES DE: INSERIR, EXCLUIR, EDITAR E LIMPAR 

    inserir = tk.Button(nova, text="INSERIR", command=lambda:inserte(entrada_nome.get(), entrada_email.get(), entrada_senha.get(), entrada_cidade.get(), entrada_data.get(), entrada_estado.get()))
    editar = tk.Button(nova, text="EDITAR")
    excluir = tk.Button(nova, text="EXCLUIR")
    limpar = tk.Button(nova, text="LIMPAR")

    inserir.grid(row=4, column=0)
    editar.grid(row=4, column=1)
    excluir.grid(row=4, column=2)
    limpar.grid(row=4, column=3)


    colunas = ("id","nome", "email", "cidade", "ativo") # Colunas da consulta SQL

    tabela = ttk.Treeview(nova, columns=colunas, show="headings") # Treeview -> Tabela do modulo ttk 
    tabela.column("id", width=40, anchor="center")
    tabela.column("cidade", width=60, anchor="center")
    tabela.column("ativo", width=60, anchor="center")
    tabela.grid(row= 5, column= 0,columnspan= 4) # side="left", fill="both", expand=True

    dados = buscar()
    for row in dados:
        tabela.insert("", "end", values=tuple(row))

   
janela = tk.Tk()
janela.geometry("600x600")
janela.title("AcheAqui")
janela.grid_columnconfigure((0,1), weight=1)
janela.grid_rowconfigure((2,1), weight=1)
janela.configure(bg="#0b0f14")

titulo = tk.Label(
    janela,
    text="Menu Principal",
    font=("Arial", 30, "bold"),
    image=icone_menu.image,
    compound="top",
    bg="#1e293b",
    fg="#9ca3af",
    pady=20
)

titulo.grid(row=0, column=0, columnspan=2, sticky="nsew")

#Botões 

#Botão Usuários
bt_user = tk.Button(
    janela,
    text="USUÁRIOS\nConsultar Usuários",
    font=("Arial", 18, "bold"),
    image=icone_user.image,
    compound="top",
    fg="#9ca3af",
    bg="#0b1220",
    activebackground="#1a2f5a",
    activeforeground="#9ca3af",
    relief="flat",
    bd=0,
    command=lambda: tela_user(janela),
)

bt_user.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)

#Botão Avaliações


bt_aval = tk.Button(
    janela,
    text="Avaliações\n Consultar Avaliações",
    font=("Arial", 18, "bold"),
    image=icone_aval.image,
    compound="top",
    fg="#9ca3af",
    bg="#150b1f",
    activebackground="#3a1d5c",
    activeforeground="#9ca3af",
    relief="flat",
    bd=0
)

bt_aval.grid(row=2, column=0, sticky="nsew", padx=10, pady=10)


#Botão Serviços 

bt_serv = tk.Button(
    janela,
    text="SERVIÇOS\nCadastro e consulta",
    font=("Arial", 18, "bold"),
    image=icone_serv.image,
    compound="top",
    fg="#9ca3af",
    bg="#06150f",
    activebackground="#0f3d2b",
    activeforeground="#9ca3af",
    relief="flat",
    bd=0
)
bt_serv.grid(row=1, column=1, sticky="nsew", padx=10, pady=10)

#Botão Denúncias

bt_den = tk.Button(
    janela,
    text="DENÚNCIAS\nConsultar Denúncias",
    font=("Arial", 18, "bold"),
    image=icone_den.image,
    compound="top",
    fg="#9ca3af",
    bg="#1f1305",
    activebackground="#5a3410",
    activeforeground="#9ca3af",
    relief="flat",
    bd=0
)

bt_den.grid(row=2, column=1, sticky="nsew", padx=10, pady=10)


janela.mainloop()