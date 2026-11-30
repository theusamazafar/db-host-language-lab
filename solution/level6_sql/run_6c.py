"""Exercise 6c: borrow a book, then read the log written by the trigger.
Run: python run_6c.py 1002 1"""
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from db_config import get_connection

member_id, book_id = int(sys.argv[1]), int(sys.argv[2])
conn = get_connection("LibraryDB", autocommit=True)
cursor = conn.cursor()
cursor.execute("EXEC dbo.sp_BorrowBook @MemberID = ?, @BookID = ?", member_id, book_id)
print(cursor.fetchone().Message)
cursor.execute("SELECT LogID, LoanID, MemberID, BookID, LoggedAt FROM dbo.LoanLog ORDER BY LogID")
for row in cursor.fetchall():
    print(row.LogID, row.LoanID, row.MemberID, row.BookID, row.LoggedAt.strftime("%Y-%m-%d %H:%M:%S"))
conn.close()
