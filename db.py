import  mysql.connector

# print(mysql.connector)

def get_connection():
    return mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="EmployeeManagementsystem"
)

print("db connected sucessfully")