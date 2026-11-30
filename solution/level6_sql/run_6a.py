"""Exercise 6a: the host program reads the view.  Run: python run_6a.py"""
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from db_config import get_connection

conn = get_connection("LibraryDB")
cursor = conn.cursor()
cursor.execute("SELECT Name, Email, Title, DaysLate FROM dbo.vw_OverdueLoans ORDER BY DaysLate DESC")
for row in cursor.fetchall():
    print(f"{row.Name:<8} {row.Email:<20} {row.Title:<35} {row.DaysLate} days late")
conn.close()
