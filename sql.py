import sqlite3

##connect to sqqlite
connection=sqlite3.connect("student.db")

##create aa cursor to insert,record,create table,retrieve
cursor=connection.cursor()

##create table
table_info="""
Create table STUDENT(NAME VARCHAR(25),CLASS VARCHAR(25),SECTION VARCHAR(25),MARKS INT);

"""
cursor.execute(table_info)

##insert some more records
cursor.execute('''Insert Into STUDENT values('krish','Data Science','A',90)''')
cursor.execute('''Insert Into STUDENT values('Sudhanshu', 'Data Science', 'B', 100) ''')
cursor.execute('''Insert Into STUDENT values('Darius', 'Data Science', 'A', 86)''')
cursor.execute('''Insert Into STUDENT values('Vikash', 'DEVOPS', 'A', 50)''')
cursor.execute('''Insert Into STUDENT values('Deepesh', 'DEVOPS', 'A', 35)''')
#cursor.execute("INSERT INTO STUDENT (name, branch, section, marks) VALUES ('Dipesh', 'DEVOPS', 'A', 35)")


##Display
print("The inserted records are:")

data=cursor.execute('''Select * From STUDENT''')

for row in data:
    print(row)

##close the connecction
connection.commit()
connection.close()
