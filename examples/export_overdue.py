"""
Export overdue loans to a CSV file (for example, to e-mail reminders).
Run:  python export_overdue.py
"""
import csv
from db_config import get_connection

conn = get_connection("LibraryDB")
cursor = conn.cursor()
cursor.execute("""
    SELECT M.Name, M.Email, B.Title, L.DueDate,
           DATEDIFF(DAY, L.DueDate, GETDATE()) AS DaysLate
    FROM dbo.Loans L
    JOIN dbo.Members M ON M.MemberID = L.MemberID
    JOIN dbo.Books   B ON B.BookID   = L.BookID
    WHERE L.ReturnDate IS NULL AND L.DueDate < CAST(GETDATE() AS DATE)""")

with open("overdue.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow([col[0] for col in cursor.description])   # column names
    count = 0
    for row in cursor:
        w.writerow(row)
        count += 1
conn.close()
print(f"Wrote {count} row(s) to overdue.csv")
