"""
Level 3 - Change data: INSERT, UPDATE, DELETE, COMMIT.
Run:  python level3_crud.py
"""
import pyodbc
from db_config import get_connection

conn = get_connection("PhoneBookDB")
cursor = conn.cursor()


def show_all():
    cursor.execute("SELECT ContactID, Name, Phone FROM dbo.Contacts ORDER BY ContactID")
    for row in cursor.fetchall():
        print(f"  {row.ContactID:>3}  {row.Name:<18} {row.Phone}")


def add_contact():
    name = input("Name: ")
    phone = input("Phone: ")
    dept = input("Department: ")
    try:
        cursor.execute("INSERT INTO dbo.Contacts (Name, Phone, Department) VALUES (?, ?, ?)",
                       name, phone, dept)
        conn.commit()                      # make the change permanent
        print("Added.")
    except pyodbc.IntegrityError:          # Phone is UNIQUE
        conn.rollback()
        print("This phone number already exists.")


def update_phone():
    contact_id = int(input("ContactID: "))
    new_phone = input("New phone: ")
    # Exercise 3: change the phone of this contact, then commit
    sql = "UPDATE dbo.Contacts SET Phone = ? WHERE ContactID = ?"
    cursor.execute(sql, new_phone, contact_id)
    conn.commit()
    print(cursor.rowcount, "row(s) updated.")


def delete_contact():
    contact_id = int(input("ContactID: "))
    cursor.execute("DELETE FROM dbo.Contacts WHERE ContactID = ?", contact_id)
    conn.commit()
    print(cursor.rowcount, "row(s) deleted.")


menu = {"1": show_all, "2": add_contact, "3": update_phone, "4": delete_contact}
while True:
    choice = input("\n1 Show  2 Add  3 Update phone  4 Delete  0 Quit > ")
    if choice == "0":
        break
    if choice in menu:
        menu[choice]()

conn.close()
