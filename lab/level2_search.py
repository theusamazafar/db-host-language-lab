"""
Level 2 - Use input from the user in a query (safely).
Run:  python level2_search.py
Try the name:   Lin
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
# Exercise 2: search names that CONTAIN the keyword, using a parameter
# TODO: replace the next line with a LIKE query that uses a ? parameter
cursor.execute("SELECT Name, Phone FROM dbo.Contacts WHERE 1 = 0")
print("\nSafe result:")
for row in cursor.fetchall():
    print(f"  {row.Name:<15} {row.Phone}")

conn.close()
