"""
Level 5 - Library system: the host server calls stored procedures.

    Browser --HTTP--> Flask host server --EXEC sp_BorrowBook--> SQL Server

Run:   python app.py
Open:  http://127.0.0.1:5001
"""
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # find db_config.py

from flask import Flask, render_template, request, redirect, url_for
from db_config import get_connection

app = Flask(__name__)


def db():
    # autocommit=True: the stored procedures BEGIN/COMMIT their own transactions
    return get_connection("LibraryDB", autocommit=True)


@app.route("/")
def index():
    conn = db()
    cursor = conn.cursor()
    cursor.execute("SELECT BookID, Title, Author, Copies, Available FROM dbo.Books ORDER BY BookID")
    books = cursor.fetchall()
    cursor.execute("""
        SELECT L.LoanID, M.Name, B.Title, L.LoanDate, L.DueDate
        FROM dbo.Loans L
        JOIN dbo.Members M ON M.MemberID = L.MemberID
        JOIN dbo.Books   B ON B.BookID   = L.BookID
        WHERE L.ReturnDate IS NULL
        ORDER BY L.DueDate""")
    loans = cursor.fetchall()
    conn.close()
    return render_template("index.html", books=books, loans=loans,
                           message=request.args.get("msg", ""))


@app.route("/borrow", methods=["POST"])
def borrow():
    conn = db()
    cursor = conn.cursor()
    cursor.execute("EXEC dbo.sp_BorrowBook @MemberID = ?, @BookID = ?",
                   int(request.form["member_id"]), int(request.form["book_id"]))
    result = cursor.fetchone()            # one row: Success, Message
    conn.close()
    return redirect(url_for("index", msg=result.Message))


# Exercise 5a: return a book by calling dbo.sp_ReturnBook
@app.route("/return/<int:loan_id>", methods=["POST"])
def return_book(loan_id):
    conn = db()
    cursor = conn.cursor()
    cursor.execute("EXEC dbo.sp_ReturnBook @LoanID = ?", loan_id)
    result = cursor.fetchone()
    conn.close()
    msg = result.Message
    return redirect(url_for("index", msg=msg))


# Exercise 5b: list loans that are not returned and are past their due date
@app.route("/overdue")
def overdue():
    conn = db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT L.LoanID, M.Name, B.Title, L.DueDate,
               DATEDIFF(DAY, L.DueDate, GETDATE()) AS DaysLate
        FROM dbo.Loans L
        JOIN dbo.Members M ON M.MemberID = L.MemberID
        JOIN dbo.Books   B ON B.BookID   = L.BookID
        WHERE L.ReturnDate IS NULL AND L.DueDate < CAST(GETDATE() AS DATE)
        ORDER BY DaysLate DESC""")
    rows = cursor.fetchall()
    conn.close()
    return render_template("overdue.html", rows=rows)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=True)
