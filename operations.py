from db import get_connection
connectionTODB=get_connection()
cur=connectionTODB.cursor()
def add_Employee():
    emp_name=input("enter emp name :--")
    emp_sal=float(input("enter emp sal :--"))
    emp_dept=input("enter emp dept :--")
    emp_loc=input("enter emp loc :--")
             # object which helps you to comunicate in better way with db from py file
    cur.execute("insert into employees (emp_name,emp_sal,emp_dept,"
    "emp_loc) values (%s,%s,%s,%s)",(emp_name, emp_sal,emp_dept,emp_loc))
    # print(emp_name)
    connectionTODB.commit()
    connectionTODB.close()
    print(f"{emp_name}added employee successfully....")

def view_Employee():   
    cur.execute("select* from employees")
    data=cur.fetchall()
    for i in data:
        for j in i:
            print(j)
    connectionTODB.close()
    print(f" employee data fetched successfully....")

# def update_Employee():


def delete_Employee():
    emp_id=int(input("enter emp_id"))
    cur.execute("delete from employee where emp_id = %s",(emp_id,))
    data=cur.fetchone()
    connectionTODB.commit()
    connectionTODB.close()