"""
Report: loans per member in a date range.
Run:  python loan_report.py 2026-01-01 2026-12-31
"""
import sys
from db_config import get_connection

start, end = sys.argv[1], sys.argv[2]
conn = get_connection("LibraryDB")
cursor = conn.cursor()
cursor.execute("""
    SELECT M.Name,
           COUNT(L.LoanID)                                   AS Loans,
           SUM(CASE WHEN L.ReturnDate IS NULL THEN 1 ELSE 0 END) AS OpenLoans
    FROM dbo.Members M
    LEFT JOIN dbo.Loans L
           ON L.MemberID = M.MemberID AND L.LoanDate BETWEEN ? AND ?
    GROUP BY M.Name
    ORDER BY Loans DESC, M.Name""", start, end)

print(f"{'Member':<10}{'Loans':>6}{'Open':>6}")
for row in cursor:
    print(f"{row.Name:<10}{row.Loans:>6}{row.OpenLoans:>6}")
conn.close()
