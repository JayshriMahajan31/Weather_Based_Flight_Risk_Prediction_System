import mysql.connector
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Sql@password2004",
    database="school"
)
cursor=conn.cursor()
sql="INSERT INTO student(id,name) values (%s,%s)"
values=(1,"Rahul")
cursor.execute(sql,values)
conn.commit()
print("Data inserted")
conn.close()