from Conexao_Banco import db
from Conexao_Banco import banco
from Main import Menuu
import os

print("***************************************")
print("                CRUD                   ")
print("***************************************")

#Cadastra os dados do usuário
def cadastro():
    os.system('cls' if os.name == 'nt' else 'clear')

    print("***************************************")
    print("    Cadastro Para Entrar no Sistema    ")
    print("\n*************************************")
    usuario = input("Cadastro de Login: ")
    senha = int(input("Cadastro de Senha: "))

    sql = "insert into login (nome, senha) values (%s, %s)"
    valores = (usuario, senha)

    banco.execute(sql, valores)
    db.commit()

    #banco.execute("select * from login")

#Confere os dados do usuário
def login(callback_Menuu): 

    usuario = input("Login: ")
    senha = int(input("Senha: "))
    
    banco.execute("select * from login")
    
    acesso = False
    for c in banco:
        if usuario == c[0] and senha == c[1]:
            acesso = True
            break

    if acesso:
        print("Liberado")
        callback_Menuu()
    else:
        
        print("Negado")
        

while True: 

   
    opcao = input("(1) Entrar no Sistema\n(2) Realizar Cadastro\n(3) Sair\nEscolha uma opção: ")

    if opcao == "1":
        login(Menuu)
        

    elif opcao == "2":
        os.system('cls' if os.name == 'nt' else 'clear')
        cadastro()
    
    elif opcao == "3":
        print("Programa Finalizado")
        banco.close()
        db.close()
        break

    else:
        print("Opção Inválida")