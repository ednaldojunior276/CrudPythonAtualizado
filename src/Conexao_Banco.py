import mysql.connector

#host = input("Caminho do banco Ex. (Localhost): ")
#user = input("Usuário: ")
#password = input("Senha: ")

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Mestre@10",
    database="banco"
  
    )

banco = db.cursor(buffered=True)


#banco.execute("create database if not exists Banco")
#banco.execute("use Banco")
#banco.execute("create table if not exists Login(nome VARCHAR(50), senha int(10))")
#banco.execute("create table if not exists cadastro(id INT AUTO_INCREMENT, decricao VARCHAR(50), setor VARCHAR(50), preco float(10), PRIMARY KEY(id))")

#db.commit()
#print("Banco de dados conectado")
#db.close

#banco.execute("select * from login")
#for i in banco:
 #   print(i)