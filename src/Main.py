from Conexao_Banco import db
from Conexao_Banco import banco
import os


#CADASTRAR ITEMS
def cadastro():
        
        os.system('cls' if os.name == 'nt' else 'clear')
        id = int(input("ID: "))
        descricao = str(input("Descricao: "))
        setor = str(input("Setor: "))
        preco = float(input("Preco: "))

        sql = "insert into cadastro (id, descricao, setor, preco) values (%s, %s, %s, %s)"
        valores = (id, descricao, setor, preco)

        banco.execute(sql, valores)
        db.commit()

#ATUALIZAR ITEMS
def atualizar():
    
        id = int(input("ID: "))
        nova_descricao = str(input("Novo Nome: "))
        novo_setor = str(input("Novo Setor: "))
        novo_preco = float(input("Novo Preco: "))

        sql = "update cadastro set descricao=%s, setor=%s, preco=%s where id=%s"
        banco.execute(sql, (nova_descricao, novo_setor, novo_preco, id))
        db.commit()

        print(f"{banco.rowcount} items(s) atualizados(s)")

#REMOVER ITEM
def remover():
    
        idremover = int(input("Informe o ID para remover o item: "))

        sql = "delete from cadastro where id = %s"
        banco.execute(sql, (idremover,))
        db.commit()

        if banco.rowcount > 0:
             print(f"ID Removido {idremover}")
        else:
            print(f"Nenhum item encontrado com ID {idremover}")       

def buscar():
      
    iditem = int(input("ID do Item: "))
    sql = "select * from cadastro where id = %s" 
    banco.execute(sql,(iditem,))
    
    resultado = banco.fetchone()
    
    if resultado:
        print(f"ID: {resultado[0]}, Descrição: {resultado[1]}, Setor: {resultado[2]}, Preco: {resultado[3]}")
    else:
         print("Nenhum Item encontrado")

#BUSCAR ITEM
def listar():

        banco.execute("select * from cadastro")

        for c in banco:
            print(c)
        
  
#LIMPA TELA
def limpar():
    os.system('cls' if os.name == 'nt' else 'clear')

def Menuu():
    os.system('cls' if os.name == 'nt' else 'clear')
    print("********************************************************************************")
    print("                                BEM VINDO AO SISTEMA                            ")
    print("                           Sistema de Controle de Estoque                       ")
    print("********************************************************************************")

    #DICIONÁRIO DE FUNÇÕES
    opcoes = {
        "Cadastrar": cadastro,
        "Remover": remover,
        "Atualizar": atualizar,
        "Clear": limpar,
        "Listar": listar,
        "Buscar": buscar
    }

    while True:
        
        
        opcao = input("Escolha uma opção: [Cadastar] [Remover] [Atualizar] [Listar] [Buscar] [Clear] [Sair]: ")

        if opcao == "Sair":
            break

        if opcao in opcoes:
            opcoes[opcao]()
        else:
            print("Opção inválida!")