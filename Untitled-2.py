import mysql.connector
con=mysql.connector.connect(host='localhost',password='Sql@password2004',user='root')
if con.is_connected():
    print("Connection is establish")
cursor=con.cursor()
#cursor.execute("Create database info")
cursor.execute("show databases")
for x in cursor:
    print(x)


