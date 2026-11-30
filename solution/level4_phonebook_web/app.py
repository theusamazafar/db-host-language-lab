"""
Level 4 - A host (web) server for the telephone directory.

    Browser  --HTTP-->  Flask host server (this file)  --SQL-->  SQL Server

Run:   python app.py
Open:  http://127.0.0.1:5000
"""
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # find db_config.py

import pyodbc
from flask import Flask, render_template, request, redirect, url_for
from db_config import get_connection

app = Flask(__name__)


@app.route("/")
def index():
    q = request.args.get("q", "")                 # text typed in the search box
    conn = get_connection("PhoneBookDB")
    cursor = conn.cursor()
    cursor.execute(
        "SELECT ContactID, Name, Phone, Department FROM dbo.Contacts "
        "WHERE Name LIKE ? OR Department LIKE ? ORDER BY Name",
        f"%{q}%", f"%{q}%")
    contacts = cursor.fetchall()
    conn.close()
    message = request.args.get("msg", "")
    return render_template("index.html", contacts=contacts, q=q, message=message)


@app.route("/add", methods=["POST"])
def add():
    conn = get_connection("PhoneBookDB")
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO dbo.Contacts (Name, Phone, Department) VALUES (?, ?, ?)",
                       request.form["name"], request.form["phone"], request.form["department"])
        conn.commit()
        msg = "Contact added."
    except pyodbc.IntegrityError:
        conn.rollback()
        msg = "This phone number already exists."
    conn.close()
    return redirect(url_for("index", msg=msg))


# Exercise 4: delete a contact when its Delete button is pressed
@app.route("/delete/<int:contact_id>", methods=["POST"])
def delete(contact_id):
    sql = "DELETE FROM dbo.Contacts WHERE ContactID = ?"
    conn = get_connection("PhoneBookDB")
    cursor = conn.cursor()
    cursor.execute(sql, contact_id)
    conn.commit()
    conn.close()
    return redirect(url_for("index", msg="Contact deleted."))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
