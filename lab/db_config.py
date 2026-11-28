"""
db_config.py  -  where is the database server, and how do we log in?

In GitHub Codespaces, SQL Server runs in a second container whose
host name is "db". The user name and password are set in
.devcontainer/docker-compose.yml.
"""
import os
import pyodbc

SERVER   = os.environ.get("DB_SERVER", "db")             # host of the database server
USER     = os.environ.get("DB_USER", "sa")               # SQL Server login
PASSWORD = os.environ.get("DB_PASSWORD", "Lab@2026pass")


def get_connection(database, autocommit=False):
    """Open a connection to one database on the SQL Server host.
    autocommit=True: every statement is committed at once (used when a
    stored procedure controls its own transaction)."""
    conn_str = (
        "DRIVER={ODBC Driver 18 for SQL Server};"
        f"SERVER={SERVER};"
        f"DATABASE={database};"
        f"UID={USER};"
        f"PWD={PASSWORD};"
        "TrustServerCertificate=yes;"    # accept the lab server's certificate
    )
    return pyodbc.connect(conn_str, autocommit=autocommit)
