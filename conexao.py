import mysql.connector 

conexao=mysql.connector.connect(
    host='127.0.0.1',
    user='root',
    password='1234',
    database='biblioteca'
)

cursor=conexao.cursor()

#ADICIONAR NOVA COLUNA

# cursor.execute("ALTER TABLE leitor ADD COLUMN idade INT")
# print("A coluna idade inserida co sucesso")
#APAGAR COLUNA
cursor.execute("ALTER TABLE leitor DROP COLUMN idade")
print("A coluna idade inserida co sucesso")




#CRIAR NOVA TABELA

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS leitor(
#     id INT AUTO_INCREMENT PRIMARY KEY,
#     nome VARCHAR(255)    
# )
# """)
# print("Tabela criada com sucesso.")

# INSERIR ELEMENTO NA TABELA
# sql= "INSERT INTO leitor (id, nome) VALUES (%s, %s)"
# valores=(2, "Beatriz Dala")
# cursor.execute(sql, valores)
# conexao.commit() #confirmar inserção

# print(f"{cursor.rowcount} registro inserido.")

#---------------------------------------------------------------

#INSERIR ELEMENTO NA TABELA
# sql= "INSERT INTO autor (IdAutor, NomeAutor, TipoLivro) VALUES (%s, %s, %s)"
# valores=(12, "Hadssa Miguel", "Programação Java")
# cursor.execute(sql, valores)
# conexao.commit() #confirmar inserção

# print(f"{cursor.rowcount} registro inserido.")

#EXECUTA SELECÃO
# cursor.execute("SELECT * FROM autor")

#criar uma lista de tuplas
# m=cursor.fetchall()
# print(m)

#selecionar por item
# for linha in cursor.fetchall():
#     for i in linha:
#         print(i)


        
cursor.close()
conexao.close()

