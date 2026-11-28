FROM mcr.microsoft.com/devcontainers/python:1-3.12-bookworm

# Microsoft ODBC Driver 18 for SQL Server and the sqlcmd tool
# (the base image's yarn repository has an expired key, so it is removed first)
RUN rm -f /etc/apt/sources.list.d/yarn.list \
 && curl -fsSL https://packages.microsoft.com/keys/microsoft.asc | gpg --dearmor -o /usr/share/keyrings/microsoft-prod.gpg \
 && curl -fsSL https://packages.microsoft.com/config/debian/12/prod.list > /etc/apt/sources.list.d/mssql-release.list \
 && apt-get update \
 && ACCEPT_EULA=Y apt-get install -y msodbcsql18 mssql-tools18 unixodbc-dev \
 && rm -rf /var/lib/apt/lists/*

ENV PATH="${PATH}:/opt/mssql-tools18/bin"

RUN pip install --no-cache-dir pyodbc flask
