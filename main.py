import tkinter as tk
import re
from tkinter import ttk, messagebox
from icones import criar_icone
from banco import ler_user, inserte, atualizar, deletar, ler_servicos, ler_tipos, inserir_servico, deletar_servico, buscar_servico, atualizar_servico, filtrar_servicos, ler_avaliacoes, buscar_avaliacao, inserir_avaliacao, atualizar_avaliacao, deletar_avaliacao, buscar_usuario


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
    nova.geometry("800x450")
    nova.columnconfigure((0, 1, 2, 3), weight=1)
    

    # 1 -> Labels e Entry para receber dados dos usuários

    id_user = tk.Label(nova, text="ID:", font=("Arial", 12, "bold"))
    entrada_id = tk.Entry(nova, width=25)

    nome = tk.Label(nova,text="Nome: ", font=("Arial", 12, "bold"))
    entrada_nome = tk.Entry(nova, width=25)

    senha = tk.Label(nova,text="Senha:", font=("Arial", 12, "bold"))
    entrada_senha = tk.Entry(nova, width=25)

    email = tk.Label(nova, text="Email:", font=("Arial", 12, "bold"))
    entrada_email = tk.Entry(nova, width=25)

    data_nasc = tk.Label(nova, text="D. Nasc.:", font=("Arial", 12, "bold"))
    entrada_data = tk.Entry(nova, width=25)

    cidade = tk.Label(nova, text="Cidade:", font=("Arial", 12, "bold"))
    entrada_cidade = tk.Entry(nova, width=25)

    estado = tk.Label(nova, text="Estado:", font=("Arial", 12, "bold"))
    entrada_estado = tk.Entry(nova, width=25)


    id_user.grid(row=0, column=0, columnspan=3)
    entrada_id.grid(row=0, column=2)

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

 

    #Funções de auxilio

    def acao_inserir():
        nome = entrada_nome.get()
        email = entrada_email.get()
        senha = entrada_senha.get()
        cidade = entrada_cidade.get()
        data = entrada_data.get().strip()
        estado = entrada_estado.get().strip().upper() 

        if not all([nome, email, senha, cidade, data, estado]):
            messagebox.showwarning("Atenção", "Preencha todos os campos!", parent=nova) 
            return

        if len(estado) != 2:
            messagebox.showwarning("Atenção", "Use APENAS a sigla do estado. Ex: CE!", parent=nova)
            return

        if len(senha) < 8:
            messagebox.showwarning("Atenção", "A senha deve ter no mínimo 8 caracteres.", parent=nova)
            return        
        
        ok = inserte(nome, email, senha, cidade, data, estado)

        if ok:
            atualizar_tabela()
            messagebox.showinfo("Sucesso", "Usuario cadastrado com sucesso!!", parent=nova)
        else: 
            messagebox.showerror("Erro", "Não foi possível cadastrar. Confira os dados (e-mail já usado,data AAAA-MM-DD, idade mínima de 13 anos).",
            parent=nova)



    def acao_editar():
        identificação = entrada_id.get()
        nome = entrada_nome.get()
        email = entrada_email.get()
        senha = entrada_senha.get()
        cidade = entrada_cidade.get()
        data = entrada_data.get().strip()
        estado = entrada_estado.get().strip().upper()

        if not all([identificação,nome, email, cidade, data, estado]):
            messagebox.showwarning("Atenção", "Preencha todos os campos!", parent=nova) 
            return

        if not identificação:
            messagebox.showerror("Sem ID", "Digite o ID para editar", parent=nova)
            return 

        if len(estado) != 2:
            messagebox.showwarning("Atenção", "Use APENAS a sigla do estado. Ex: CE!", parent=nova)
            return        
        
        ok = atualizar(identificação,nome, email, senha, cidade, data, estado)

        if ok:
            atualizar_tabela()
            messagebox.showinfo("Sucesso", "Usuario atualizado com sucesso!!", parent=nova)
        else: 
            messagebox.showerror("ATENÇÃO", "Usuário não pode ser atualizado", parent=nova)

    def acao_excluir():
        if not entrada_id.get():
            messagebox.showwarning("Atenção", "Selecione um usuário para excluir.", parent=nova)
            return

        confirmar = messagebox.askyesno("Confirmar Exclusão", "Tem certeza que deseja excluir este usuário?", parent=nova)

        if not confirmar:
            return

        ok = deletar(entrada_id.get())

        if ok:
                atualizar_tabela()
                messagebox.showinfo("Sucesso", "Usuário excluído!", parent=nova)
        else:
                messagebox.showerror(..., "Não foi possível excluir. O usuário pode ter avaliações ou denúncias ou o ID não existe.", parent=nova)



    #BOTÕES -> Executam as Funções no Banco (banco.py)
    # Cria BOTÕES DE: INSERIR, EXCLUIR, EDITAR E LIMPAR 

    inserir = tk.Button(nova, text="INSERIR", font=("Arial", 12, "bold"), command=lambda:acao_inserir())
    editar = tk.Button(nova, text="EDITAR", font=("Arial", 12, "bold"), command=lambda:acao_editar())
    excluir = tk.Button(nova, text="EXCLUIR", font=("Arial", 12, "bold"), command=lambda:acao_excluir())
    buscar = tk.Button(nova, text="BUSCAR", font=("Arial", 12, "bold"), command=lambda:executar_buscar())
    limpar = tk.Button(nova, text="LIMPAR", font=("Arial", 12, "bold"), command=lambda:limpar_tela())

    inserir.grid(row=5, column=0)
    editar.grid(row=5, column=1)
    excluir.grid(row=5, column=2)
    buscar.grid(row=5, column=3)
    limpar.grid(row=5, column=4)

    def atualizar_tabela():
        tabela.delete(*tabela.get_children())
        for row in ler_user():
            tabela.insert("", "end", values=tuple(row))

    def limpar_tela():
     entrada_id.delete(0, tk.END)
     entrada_nome.delete(0, tk.END)
     entrada_email.delete(0, tk.END)
     entrada_senha.delete(0, tk.END)
     entrada_cidade.delete(0, tk.END)
     entrada_data.delete(0, tk.END)
     entrada_estado.delete(0, tk.END)


    #  messagebox.showinfo("Sucesso", "Todos os campos do formulário foram limpos com sucesso.", parent=nova)
    

    #Tabela do banco - Função (Buscar)

    colunas = ("id","nome", "email", "cidade", "ativo") # Colunas da Tabela do BD

    tabela = ttk.Treeview(nova, columns=colunas, show="headings") # Treeview -> Tabela do modulo ttk 

    for coluna in colunas:
        tabela.heading(coluna, text=coluna.capitalize())
    tabela.column("id", width=40, anchor="center")
    tabela.column("cidade", width=60, anchor="center")
    tabela.column("ativo", width=60, anchor="center")
    tabela.grid(row=6, column= 0, columnspan= 5, sticky="nsew")

    busca = tk.Label(nova, text="Buscar:", font=("Arial", 12, "bold"))
    entrada_busca = tk.Entry(nova, width=25)

    busca.grid(row=4, column=0)
    entrada_busca.grid(row=4, column=1)

    def executar_buscar(event=None):

        termo = entrada_busca.get().strip()

        if not termo:
            atualizar_tabela()
            return
        if termo.isdigit():
            tipo, valor = "id", int(termo)
        elif "@" in termo:
            tipo, valor = "email", termo
        else:
            messagebox.showwarning("Atenção", "Digite um ID ou email validos", parent=nova)

        try: 
            usuario = buscar_usuario(tipo, valor)
        except Exception as e:
            messagebox.showerror("Erro", f"Falha na busca: {e}", parent=nova)
            return

        if usuario is None:
            messagebox.showinfo("Busca", "Nenhum usuário encontrado", parent=nova)
            return

        for item in tabela.get_children():
            tabela.delete(item)
        tabela.insert("", "end", values=tuple(usuario))

        def ao_digitar(event=None):
            if not entrada_busca.get().strip():
                atualizar_tabela()

        entrada_busca.bind("<KeyRelease>", ao_digitar)

    

        


    def selecionar(event): #Seleciona e preenche os campos do formulario ao clicar na linha da tabela
        item = tabela.selection()
        if not item:
            return
        codigo = tabela.item(item[0])["values"][0]
        dados = buscar_usuario("id", int(codigo))
        if dados is None:
            return
        limpar_tela()
        entrada_id.insert(0, str(dados.id_user))
        entrada_nome.insert(0, dados.nome)
        entrada_email.insert(0, dados.email)
        entrada_cidade.insert(0, dados.cidade)
        entrada_data.insert(0, str(dados.data_nascimento))
        entrada_estado.insert(0, dados.estado)

    tabela.bind("<<TreeviewSelect>>", selecionar)


    atualizar_tabela()

#TELA de serviços
def tela_servicos(janela):
    nova = tk.Toplevel(janela)
    nova.title("Serviços")
    nova.geometry("800x450")
    nova.columnconfigure((1, 3), weight=1)
    nova.rowconfigure(6, weight=1)

    fonte = ("Arial", 12, "bold")

    def criar_campo(texto, linha, coluna):
        tk.Label(nova, text=texto, font=fonte).grid(row=linha, column=coluna, sticky="e", padx=5, pady=3)
        entrada = tk.Entry(nova, width=25)
        entrada.grid(row=linha, column=coluna + 1, sticky="ew", padx=5, pady=3)
        return entrada

    entrada_id = criar_campo("ID:", 0, 0)
    entrada_nome = criar_campo("Nome:", 1, 0)
    entrada_orgao = criar_campo("Órgão:", 2, 0)
    entrada_endereco = criar_campo("Endereço:", 2, 2)
    entrada_latitude = criar_campo("Latitude:", 3, 0)
    entrada_longitude = criar_campo("Longitude:", 3, 2)
    entrada_horario = criar_campo("Horário:", 4, 0)
    entrada_telefone = criar_campo("Telefone:", 4, 2)

    tipos = {nome: id_tipo for id_tipo, nome in ler_tipos()}
    tk.Label(nova, text="Tipo:", font=fonte).grid(row=1, column=2, sticky="e", padx=5)
    combo_tipo = ttk.Combobox(nova, values=list(tipos), state="readonly")
    combo_tipo.grid(row=1, column=3, sticky="ew", padx=5)
    
    colunas = ("id", "nome", "tipo", "orgao", "telefone", "ativo")

    tabela = ttk.Treeview(nova, columns=colunas, show="headings")
    for coluna in colunas:
        tabela.heading(coluna, text=coluna.capitalize())
        tabela.column(coluna, width=120)
    tabela.column("id", width=40, anchor="center")
    tabela.column("ativo", width=60, anchor="center")
    tabela.grid(row= 6, column= 0, columnspan= 4, sticky="nsew")

    def atualizar_tabela(filtros=None):
        tabela.delete(*tabela.get_children())
        rows = filtrar_servicos(**filtros) if filtros else ler_servicos()
        for row in rows:
            tabela.insert("", "end", values=tuple(row))

    def buscar():
        id_texto = entrada_id.get().strip()
        lat_texto = entrada_latitude.get().strip().replace(",", ".")
        lon_texto = entrada_longitude.get().strip().replace(",", ".")
        tipo_selecionado = combo_tipo.get()

        try:
            id_num = int(id_texto) if id_texto else None
            lat_num = float(lat_texto) if lat_texto else None
            lon_num = float(lon_texto) if lon_texto else None
        except ValueError:
            messagebox.showwarning(
                "Atenção",
                "ID deve ser um número inteiro e Latitude/Longitude devem ser números válidos.",
                parent=nova,
            )
            return

        filtros = {
            "id_servico": id_num,
            "nome": entrada_nome.get().strip() or None,
            "id_tipo": tipos[tipo_selecionado] if tipo_selecionado else None,
            "orgao": entrada_orgao.get().strip() or None,
            "endereco": entrada_endereco.get().strip() or None,
            "latitude": lat_num,
            "longitude": lon_num,
            "horario": entrada_horario.get().strip() or None,
            "telefone": entrada_telefone.get().strip() or None,
        }
        atualizar_tabela(filtros)
    
    def inserir():
        dados = ler_campos()
        if dados is None:
            return
        if inserir_servico(*dados):
            messagebox.showinfo("Sucesso", "Serviço cadastrado.", parent=nova)
            atualizar_tabela()
        else:
            messagebox.showerror(
                "Erro",
                "Não foi possível cadastrar. Verifique se o serviço já existe e se os valores são válidos.",
                parent=nova,
            )
    
    def validar_dados_servico(nome, endereco, lat_num, lon_num, telefone):
        if len(nome) < 3:
            messagebox.showwarning("Atenção", "Informe um nome válido para o serviço (mínimo 3 caracteres).", parent=nova)
            return False

        if len(endereco) < 5:
            messagebox.showwarning("Atenção", "Informe um endereço válido (mínimo 5 caracteres).", parent=nova)
            return False    

        if not (-90 <= lat_num <= 90):
            messagebox.showwarning("Atenção", "Latitude deve estar entre -90 e 90.", parent=nova)
            return False

        if not (-180 <= lon_num <= 180):
            messagebox.showwarning("Atenção", "Longitude deve estar entre -180 e 180.", parent=nova)
            return False

        if len(telefone) > 20 or not re.fullmatch(r"[0-9()\-\s+]+", telefone):
            messagebox.showwarning(
                "Atenção",
                "Telefone inválido. Use formato como (88) 93412-1001 ou apenas números (até 20 caracteres).",
                parent=nova,
            )
            return False
        
        apenas_digitos = re.sub(r"\D", "", telefone)
        if not (8 <= len(apenas_digitos) <= 11):
            messagebox.showwarning(
                "Atenção",
                "Informe um telefone válido com 8 a 11 dígitos.",
                parent=nova,
            )
            return False

        return True

    def ler_campos():
            nome = entrada_nome.get().strip()
            tipo = combo_tipo.get()
            orgao = entrada_orgao.get().strip()
            endereco = entrada_endereco.get().strip()
            latitude = entrada_latitude.get().strip().replace(",", ".")
            longitude = entrada_longitude.get().strip().replace(",", ".")
            horario = entrada_horario.get().strip()
            telefone = entrada_telefone.get().strip()

            if not all([nome, tipo, orgao, endereco, latitude, longitude, telefone]):
                messagebox.showwarning("Atenção", "Preencha todos os campos obrigatórios.", parent=nova)
                return None

            try:
                lat_num = float(latitude)
                lon_num = float(longitude)
            except ValueError:
                messagebox.showwarning("Atenção", "Latitude e Longitude devem ser números válidos.", parent=nova)
                return None

            if not validar_dados_servico(nome, endereco, lat_num, lon_num, telefone):
                return None

            return nome, tipos[tipo], orgao, endereco, lat_num, lon_num, horario, telefone

    def editar():
        id_servico = entrada_id.get().strip()
        if not id_servico.isdigit():
            messagebox.showwarning("Atenção", "Informe o ID do serviço (ou clique em uma linha da tabela).", parent=nova)
            return
        dados = ler_campos()
        if dados is None:
            return
        if atualizar_servico(int(id_servico), *dados):
            messagebox.showinfo("Sucesso", "Serviço atualizado.", parent=nova)
            atualizar_tabela()
        else:
            messagebox.showerror("Erro", "Não foi possível atualizar. Verifique se o ID existe e se o serviço não está duplicado.", parent=nova)

    def excluir():
        id_servico = entrada_id.get().strip()
        if not id_servico.isdigit():
            messagebox.showwarning("Atenção", "Informe o ID do serviço (ou clique em uma linha da tabela).", parent=nova)
            return
        if not messagebox.askyesno("Confirmar", f"Excluir serviço {id_servico}?", parent=nova):
            return
        if deletar_servico(int(id_servico)):
            messagebox.showinfo("Sucesso", "Serviço excluído.", parent=nova)
            limpar()
        else:
            messagebox.showerror("Erro", "Não foi possível excluir. o ID pode não existir", parent=nova)

    def limpar():
        limpar_campos()
        atualizar_tabela()

    def limpar_campos():
        for campo in (
            entrada_id,
            entrada_nome,
            entrada_orgao,
            entrada_endereco,
            entrada_latitude,
            entrada_longitude,
            entrada_horario,
            entrada_telefone,
        ):
            campo.delete(0, tk.END)
        combo_tipo.set("")

    def selecionar(event):
        item = tabela.selection()
        if not item:
            return
        dados = buscar_servico(tabela.item(item[0])["values"][0])
        if dados is None:
            return
        limpar_campos()
        entrada_id.insert(0, dados.id_servico)
        entrada_nome.insert(0, dados.nome)
        entrada_orgao.insert(0, dados.orgao_responsavel)
        entrada_endereco.insert(0, dados.endereco)
        entrada_latitude.insert(0, str(dados.latitude))
        entrada_longitude.insert(0, str(dados.longitude))
        entrada_horario.insert(0, dados.horario_funcionamento or "")
        entrada_telefone.insert(0, dados.telefone)
        combo_tipo.set(dados.tipo)

    tabela.bind("<<TreeviewSelect>>", selecionar)

    botoes = tk.Frame(nova)
    botoes.grid(row=5, column=0, columnspan=4, sticky="ew", pady=8)
    botoes.columnconfigure((0, 1, 2, 3, 4), weight=1)
    
    tk.Button(botoes, text="INSERIR", font=fonte, command=inserir).grid(row=0, column=0)
    tk.Button(botoes, text="BUSCAR", font=fonte, command=buscar).grid(row=0, column=1)
    tk.Button(botoes, text="EDITAR", font=fonte, command=editar).grid(row=0, column=2)
    tk.Button(botoes, text="EXCLUIR", font=fonte, command=excluir).grid(row=0, column=3)
    tk.Button(botoes, text="LIMPAR", font=fonte, command=limpar).grid(row=0, column=4)
    
    atualizar_tabela()

def tela_avaliacoes(janela):
    nova = tk.Toplevel(janela)
    nova.title("Avaliações de Acessibilidade")
    nova.geometry("820x450")
    nova.columnconfigure((1, 3), weight=1)
    nova.rowconfigure(5, weight=1)

    fonte = ("Arial", 12, "bold")

    usuarios_map = {f"{u.id_user} - {u.nome}": u.id_user for u in ler_user()}
    servicos_map = {f"{s[0]} - {s[1]}": s[0] for s in ler_servicos()}
    notas_opcoes = ["1", "2", "3", "4", "5"]

    tk.Label(nova, text="ID:", font=fonte).grid(row=0, column=0, sticky="e", padx=5, pady=3)
    entrada_id = tk.Entry(nova, width=25)
    entrada_id.grid(row=0, column=1, sticky="ew", padx=5, pady=3)

    tk.Label(nova, text="Usuário:", font=fonte).grid(row=1, column=0, sticky="e", padx=5, pady=3)
    combo_usuario = ttk.Combobox(nova, values=list(usuarios_map.keys()), state="readonly")
    combo_usuario.grid(row=1, column=1, sticky="ew", padx=5, pady=3)

    tk.Label(nova, text="Serviço:", font=fonte).grid(row=1, column=2, sticky="e", padx=5, pady=3)
    combo_servico = ttk.Combobox(nova, values=list(servicos_map.keys()), state="readonly")
    combo_servico.grid(row=1, column=3, sticky="ew", padx=5, pady=3)

    tk.Label(nova, text="Nota:", font=fonte).grid(row=2, column=0, sticky="e", padx=5, pady=3)
    combo_nota = ttk.Combobox(nova, values=notas_opcoes, state="readonly")
    combo_nota.grid(row=2, column=1, sticky="ew", padx=5, pady=3)

    tk.Label(nova, text="Comentário:", font=fonte).grid(row=2, column=2, sticky="e", padx=5, pady=3)
    entrada_comentario = tk.Entry(nova, width=25)
    entrada_comentario.grid(row=2, column=3, sticky="ew", padx=5, pady=3)

    colunas = ("id", "usuario", "servico", "nota", "comentario", "data")
    tabela = ttk.Treeview(nova, columns=colunas, show="headings")
    for coluna in colunas:
        tabela.heading(coluna, text=coluna.capitalize())
        tabela.column(coluna, width=120)
    tabela.column("id", width=45, anchor="center")
    tabela.column("nota", width=65, anchor="center")
    tabela.column("data", width=100, anchor="center")
    tabela.grid(row=5, column=0, columnspan=4, sticky="nsew")

    def atualizar_tabela():
        tabela.delete(*tabela.get_children())
        for row in ler_avaliacoes():
            tabela.insert("", "end", values=tuple(row))

    def limpar_campos():
        entrada_id.delete(0, tk.END)
        entrada_comentario.delete(0, tk.END)
        combo_usuario.set("")
        combo_servico.set("")
        combo_nota.set("")

    def limpar():
        limpar_campos()
        atualizar_tabela()

    def ler_campos_avaliacao():
        user_rotulo = combo_usuario.get()
        serv_rotulo = combo_servico.get()
        nota_txt = combo_nota.get()
        comentario = entrada_comentario.get().strip()

        if not all([user_rotulo, serv_rotulo, nota_txt]):
            messagebox.showwarning("Atenção", "Selecione Usuário, Serviço e Nota.", parent=nova)
            return None

        return (
            usuarios_map[user_rotulo],
            servicos_map[serv_rotulo],
            int(nota_txt),
            comentario or None,
        )

    def inserir():
        dados = ler_campos_avaliacao()
        if dados is None:
            return
        if inserir_avaliacao(*dados):
            messagebox.showinfo("Sucesso", "Avaliação registrada.", parent=nova)
            limpar()
        else:
            messagebox.showerror(
                "Erro",
                "Não foi possível registrar. Verifique se este usuário já avaliou este serviço.",
                parent=nova,
            )

    def editar():
        id_aval = entrada_id.get().strip()
        if not id_aval.isdigit():
            messagebox.showwarning("Atenção", "Selecione uma avaliação na tabela ou informe o ID.", parent=nova)
            return
        dados = ler_campos_avaliacao()
        if dados is None:
            return
        if atualizar_avaliacao(int(id_aval), *dados):
            messagebox.showinfo("Sucesso", "Avaliação atualizada.", parent=nova)
            atualizar_tabela()
        else:
            messagebox.showerror(
                "Erro",
                "Não foi possível atualizar. Verifique se não há avaliação duplicada para o mesmo usuário e serviço.",
                parent=nova,
            )

    def excluir():
        id_aval = entrada_id.get().strip()
        if not id_aval.isdigit():
            messagebox.showwarning("Atenção", "Selecione uma avaliação na tabela ou informe o ID.", parent=nova)
            return
        if not messagebox.askyesno("Confirmar", f"Excluir avaliação {id_aval}?", parent=nova):
            return
        if deletar_avaliacao(int(id_aval)):
            messagebox.showinfo("Sucesso", "Avaliação excluída.", parent=nova)
            limpar()
        else:
            messagebox.showerror("Erro", "Não foi possível excluir.", parent=nova)

    def selecionar(event):
        item = tabela.selection()
        if not item:
            return
        dados = buscar_avaliacao(tabela.item(item[0])["values"][0])
        if dados is None:
            return
        limpar_campos()
        entrada_id.insert(0, dados.id_avaliacao)
        entrada_comentario.insert(0, dados.comentario or "")
        combo_nota.set(str(dados.nota))

        for rotulo, uid in usuarios_map.items():
            if uid == dados.id_user:
                combo_usuario.set(rotulo)
                break

        for rotulo, sid in servicos_map.items():
            if sid == dados.id_servico:
                combo_servico.set(rotulo)
                break

    tabela.bind("<<TreeviewSelect>>", selecionar)

    botoes = tk.Frame(nova)
    botoes.grid(row=4, column=0, columnspan=4, sticky="ew", pady=8)
    botoes.columnconfigure((0, 1, 2, 3), weight=1)

    tk.Button(botoes, text="INSERIR", font=fonte, command=inserir).grid(row=0, column=0)
    tk.Button(botoes, text="EDITAR", font=fonte, command=editar).grid(row=0, column=1)
    tk.Button(botoes, text="EXCLUIR", font=fonte, command=excluir).grid(row=0, column=2)
    tk.Button(botoes, text="LIMPAR", font=fonte, command=limpar).grid(row=0, column=3)

    atualizar_tabela()

#TELA PRINCIPAL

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
    bd=0,
    command=lambda: tela_avaliacoes(janela),
)

bt_aval.grid(row=2, column=0,columnspan=2, sticky="nsew", padx=10, pady=10)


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
    bd=0,
    command=lambda: tela_servicos(janela),
)
bt_serv.grid(row=1, column=1, sticky="nsew", padx=10, pady=10)

janela.mainloop()