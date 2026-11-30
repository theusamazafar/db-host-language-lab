"""
Level 2 - Use input from the user in a query (safely).
Run:  python level2_search.py
Try the name:   Da
Then try:       ' OR '1'='1
"""
from db_config import get_connection

conn = get_connection("PhoneBookDB")
cursor = conn.cursor()

keyword = input("Search name: ")

# WRONG: the user's text becomes part of the SQL command (SQL injection)
unsafe_sql = "SELECT Name, Phone FROM dbo.Contacts WHERE Name = '" + keyword + "'"
print("\nUnsafe SQL sent to the server:\n  ", unsafe_sql)
cursor.execute(unsafe_sql)
print("Unsafe result:", cursor.fetchall())

# RIGHT: a parameter (?). The server treats the input as a value, never as SQL.
# Exercise 2: names OR departments that contain the keyword (two ? parameters)
safe_sql = "SELECT Name, Phone FROM dbo.Contacts WHERE 1 = 0 AND ? = ?"   # write your query
pattern = "%" + keyword + "%"
cursor.execute(safe_sql, pattern, pattern)
print("\nSafe result:")
for row in cursor.fetchall():
    print(f"  {row.Name:<18} {row.Phone}")

conn.close()
