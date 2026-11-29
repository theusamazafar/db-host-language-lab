"""
A JSON API for the telephone directory (for a mobile app or JavaScript).
Run:   python api_server.py        then open  /api/contacts?q=Da
"""
from flask import Flask, jsonify, request
from db_config import get_connection

app = Flask(__name__)

@app.route("/api/contacts")
def contacts():
    q = request.args.get("q", "")
    conn = get_connection("PhoneBookDB")
    cursor = conn.cursor()
    cursor.execute("SELECT ContactID, Name, Phone, Department FROM dbo.Contacts "
                   "WHERE Name LIKE ? ORDER BY Name", f"%{q}%")
    cols = [c[0] for c in cursor.description]
    data = [dict(zip(cols, row)) for row in cursor.fetchall()]
    conn.close()
    return jsonify(data)

@app.route("/api/contacts/<int:contact_id>")
def contact(contact_id):
    conn = get_connection("PhoneBookDB")
    cursor = conn.cursor()
    cursor.execute("SELECT ContactID, Name, Phone, Department FROM dbo.Contacts "
                   "WHERE ContactID = ?", contact_id)
    row = cursor.fetchone()
    conn.close()
    if row is None:
        return jsonify({"error": "not found"}), 404
    return jsonify(dict(zip([c[0] for c in cursor.description], row)))

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
