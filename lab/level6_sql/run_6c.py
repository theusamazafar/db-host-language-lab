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
print(f"{'LogID':>5} {'LoanID':>6} {'MemberID':>8} {'BookID':>6}  LoggedAt")
for row in cursor.fetchall():
    print(f"{row.LogID:>5} {row.LoanID:>6} {row.MemberID:>8} {row.BookID:>6}  {row.LoggedAt:%Y-%m-%d %H:%M:%S}")
conn.close()
