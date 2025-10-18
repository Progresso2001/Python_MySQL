import mysql.connector
import matplotlib.pyplot as plt

# Conectar ao MySQL
conn = mysql.connector.connect(
    host='127.0.0.1',
    user='root',
    password='1234',
    database='biblioteca'
)
cursor = conn.cursor()

# Executar consulta (exemplo de vendas por produto)
cursor.execute("SELECT Status_Emprestimo, SUM(Multa) FROM usuario GROUP BY usuario")
dados = cursor.fetchall()

# Separar dados para gráfico
usuario = [item[0] for item in dados]
Multa = [item[1] for item in dados]

# Criar gráfico de barras
plt.bar('Status_Emprestimo', Multa)
plt.xlabel(' Status_Emprestimo')
plt.ylabel('Multa')
plt.title('Sistema de Biblioteca')
plt.show()

# Fechar conexão
cursor.close()
conn.close()
