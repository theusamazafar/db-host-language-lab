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

Work in the `lab` folder. The `solution` folder has the finished code.

| Level | Command (in the terminal) | Exercise |
|---|---|---|
| 1 | `cd lab` then `python level1_connect.py` | print the number of contacts |
| 2 | `python level2_search.py` | safe LIKE search with a `?` parameter |
| 3 | `python level3_crud.py` | finish `update_phone()` |
| 4 | `cd level4_phonebook_web` then `python app.py`, open port 5000 | finish the Delete button |
| 5 | `cd ../level5_library_web` then `python app.py`, open port 5001 | return a book; overdue list |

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
