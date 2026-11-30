"""Exercise 6b: the host program calls sp_AddBook.
Run: python run_6b.py "Learning SQL" "Beaulieu" 2"""
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from db_config import get_connection

title, author, copies = sys.argv[1], sys.argv[2], int(sys.argv[3])
conn = get_connection("LibraryDB", autocommit=True)
cursor = conn.cursor()
cursor.execute("EXEC dbo.sp_AddBook @Title = ?, @Author = ?, @Copies = ?", title, author, copies)
r = cursor.fetchone()
print(f"Success={r.Success}  BookID={r.BookID}  {r.Message}")
conn.close()
