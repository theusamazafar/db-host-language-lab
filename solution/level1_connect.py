"""
Level 1 - Connect to SQL Server and read rows.
Run:  python level1_connect.py
"""
from db_config import get_connection

# 1. Connect to the database server
conn = get_connection("PhoneBookDB")
print("Connected to PhoneBookDB")

# 2. Create a cursor (it carries SQL to the server and results back)
cursor = conn.cursor()

# 3. Send a SQL statement
cursor.execute("SELECT ContactID, Name, Phone, Department FROM dbo.Contacts ORDER BY Name")

# 4. Fetch the result, one row at a time
for row in cursor.fetchall():
    print(f"{row.ContactID:>3}  {row.Name:<18} {row.Phone:<12} {row.Department}")

# Exercise 1: number of contacts per department, largest first
sql = """SELECT Department, COUNT(*) AS Total
         FROM dbo.Contacts
         GROUP BY Department
         ORDER BY Total DESC, Department"""
print()
for row in cursor.execute(sql).fetchall():
    print(f"{row.Department:<25} {row.Total}")

# 5. Close the connection
conn.close()
