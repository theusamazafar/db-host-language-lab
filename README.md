# Database Management Lab: Accessing SQL Server from a Host Language

Python + Flask host server + SQL Server, all running in GitHub Codespaces.

## Start

1. Sign in to GitHub.
2. On this page click **Code** > **Codespaces** > **Create codespace on main**.
3. Wait 3 to 6 minutes. GitHub builds two containers: Python (the host) and SQL Server (`db`).
4. If VS Code asks **Do you trust the authors of the files in this folder?**, click **Trust Folder & Continue**.
5. The codespace is ready when the bottom-left corner shows **Codespaces: your-codespace-name**.
6. Check the database: in the terminal type `cd lab` then `python level1_connect.py`. You should see 8 contacts.

## Levels

Work in the `lab` folder. The Python code is given; each exercise is the SQL marked `# Exercise`. The `solution` folder has the answers.

| Level | Command (in the terminal) | SQL to write |
|---|---|---|
| 1 | `cd lab` then `python level1_connect.py` | contacts per department: `GROUP BY`, `COUNT` |
| 2 | `python level2_search.py` | `LIKE` on two columns with `?` parameters |
| 3 | `python level3_crud.py` | `UPDATE ... WHERE` with parameters |
| 4 | `cd level4_phonebook_web` then `python app.py` (port 5000) | `DELETE ... WHERE` |
| 5 | `cd ../level5_library_web` then `python app.py` (port 5001) | overdue loans: `JOIN`, `DATEDIFF` |
| 6a | run `level6_sql/6a_view.sql`, then `python run_6a.py` | `CREATE VIEW` |
| 6b | run `6b_procedure.sql`, then `python run_6b.py "Learning SQL" "Beaulieu" 2` | `CREATE PROCEDURE` |
| 6c | run `6c_trigger.sql`, then `python run_6c.py 1002 1` | `CREATE TRIGGER` |

Run a `.sql` file: `sqlcmd -S db -U sa -P "$DB_PASSWORD" -C -i 6a_view.sql`, or open it and press **Ctrl+Shift+E**.

Stop a web server with **Ctrl+C**.

## Run SQL yourself

Click the **SQL Server** icon on the left, connect to **Lab SQL Server**, then right-click it and choose **New Query**.

## Reset the data

```
bash .devcontainer/setup.sh
```

## Stop the codespace when you finish

github.com/codespaces > the codespace's **...** menu > **Stop codespace**. A stopped codespace does not use your free hours.

When you open a stopped codespace again, SQL Server needs 1 to 2 minutes to start. If a program says `Login timeout expired`, wait and run it again.
