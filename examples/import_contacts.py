"""
Import contacts from a CSV file in one transaction.
Run:  python import_contacts.py contacts.csv
"""
import csv, sys, pyodbc
from db_config import get_connection

rows = []
with open(sys.argv[1], newline="", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        rows.append((r["Name"], r["Phone"], r["Department"], r["Email"]))

conn = get_connection("PhoneBookDB")
cursor = conn.cursor()
cursor.fast_executemany = True          # send all rows in one batch
try:
    cursor.executemany(
        "INSERT INTO dbo.Contacts (Name, Phone, Department, Email) VALUES (?, ?, ?, ?)",
        rows)
    conn.commit()
    print(f"Imported {len(rows)} contacts.")
except pyodbc.IntegrityError as e:
    conn.rollback()                     # all or nothing
    print("Import cancelled, nothing was saved.")
    print("Reason:", str(e).split("]")[-1].split("(")[0].strip())
conn.close()
