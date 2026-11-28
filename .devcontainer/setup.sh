#!/bin/bash
# Waits for SQL Server to start, then creates PhoneBookDB and LibraryDB.
# Run it again at any time to reset the lab data:  bash .devcontainer/setup.sh
cd "$(dirname "$0")/.."
echo "Waiting for SQL Server..."
for i in $(seq 1 90); do
  sqlcmd -S db -U sa -P "$DB_PASSWORD" -C -Q "SELECT 1" > /dev/null 2>&1 && break
  sleep 2
done
sqlcmd -S db -U sa -P "$DB_PASSWORD" -C -b -i 00_setup/01_PhoneBookDB.sql > /dev/null && echo "PhoneBookDB ready"
sqlcmd -S db -U sa -P "$DB_PASSWORD" -C -b -i 00_setup/02_LibraryDB.sql > /dev/null && echo "LibraryDB ready"
