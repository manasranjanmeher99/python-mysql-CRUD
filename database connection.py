import mysql.connector

# Establishing a connection to the MySQL database
conn= mysql.connector.connect(host='localhost',port=3307, user='root', password='manas@99')

if conn.is_connected():
    print('connection established')

# CREATE DATABASE
mycursor = conn.cursor()
#mycursor.execute('create database studentdb')
print(mycursor)

# CREATE TABLE
conn= mysql.connector.connect(host='localhost',port=3307, user='root', password='manas@99',database='studentdb')
mycursor = conn.cursor()
mycursor.execute('create table students(name varchar(50),age int, city varchar(30))')
mycursor.execute('show tables')

for x in mycursor:
    print(x)

