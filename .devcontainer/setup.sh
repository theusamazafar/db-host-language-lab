#!/bin/bash
# Waits for SQL Server to start, then creates PhoneBookDB and LibraryDB.
# Run it again at any time to reset the lab data:  bash .devcontainer/setup.sh
cd "$(dirname "$0")/.."
run() {   # run one .sql file; retry while SQL Server is still starting
  for i in $(seq 1 30); do
    sqlcmd -S db -U sa -P "$DB_PASSWORD" -C -b -i "$1" > /dev/null 2>&1 && echo "$2 ready" && return 0
    sleep 3
  done
  echo "$2 FAILED: run  bash .devcontainer/setup.sh  again"; return 1
}
echo "Waiting for SQL Server..."
for i in $(seq 1 90); do
  sqlcmd -S db -U sa -P "$DB_PASSWORD" -C -Q "SELECT 1" > /dev/null 2>&1 && break
  sleep 2
done
run 00_setup/01_PhoneBookDB.sql PhoneBookDB
run 00_setup/02_LibraryDB.sql LibraryDB
