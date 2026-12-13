# Construction Project Management System — MySQL Edition

A modular REST API using Python, FastAPI, SQLAlchemy, Pydantic and MySQL.

## 1. Requirements

- Python 3.10+
- MySQL Server running locally
- MySQL Workbench
- VS Code (recommended)

## 2. Create the MySQL database in Workbench

1. Open MySQL Workbench.
2. Connect to your local MySQL Server connection (often `Local instance MySQL`).
3. Open a new SQL tab.
4. Open `database_setup.sql` from this project, or paste the SQL below.
5. Click the lightning-bolt Execute button.

```sql
CREATE DATABASE IF NOT EXISTS construction_db
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE construction_db;
```

The database/schema is now created. The API will create the `construction_projects` table automatically at startup using SQLAlchemy. Alternatively, run the complete `database_setup.sql` file to create the table manually too.

To verify:

```sql
USE construction_db;
SHOW TABLES;
DESCRIBE construction_projects;
```

If you ran only the CREATE DATABASE statements, `SHOW TABLES` will show no table until you start the API for the first time.

## 3. Open the project in VS Code

Extract the ZIP and open the `construction_project_management_mysql` folder in VS Code.

## 4. Create a virtual environment

Windows PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

Windows Command Prompt:

```bat
py -m venv .venv
.venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 5. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 6. Configure your MySQL password

1. In VS Code, copy `.env.example`.
2. Rename the copy to `.env` (exactly `.env`, not `.env.txt`).
3. Edit `.env` and enter the password you use for your MySQL Workbench connection.

Example:

```env
DB_USER=root
DB_PASSWORD=MyActualMySQLPassword
DB_HOST=localhost
DB_PORT=3306
DB_NAME=construction_db
```

Use your actual MySQL username/password. If your MySQL account is not `root`, change `DB_USER` too. Do not put angle brackets or quotes around the password. Keep `.env` private; it is excluded by `.gitignore`.

## 7. Start the API

Run from the project root (the folder containing `app`):

```bash
uvicorn app.main:app --reload
```

The application connects to the `construction_db` database and creates the `construction_projects` table if it does not exist.

Open:

- http://127.0.0.1:8000/docs
- http://127.0.0.1:8000/redoc

## 8. Test the APIs in Swagger

### Create a project — POST `/projects`

```json
{
  "project_name": "Shopping Mall",
  "location": "Mathura",
  "project_manager": "Rahul Sharma",
  "budget": 5000000.0,
  "completion_percentage": 45
}
```

Expected: HTTP 201 and a response containing the generated `project_id`.

### Retrieve all projects — GET `/projects`

Returns every project.

### Retrieve one project — GET `/projects/{project_id}`

Example: `/projects/1`.

### Update a project — PUT `/projects/{project_id}`

PUT requires all editable fields:

```json
{
  "project_name": "Shopping Mall Extension",
  "location": "Mathura",
  "project_manager": "Aman Verma",
  "budget": 6500000.0,
  "completion_percentage": 60
}
```

### Delete a project — DELETE `/projects/{project_id}`

Example: `/projects/1`.

### Additional task — GET `/projects/incomplete`

Returns only projects with `completion_percentage < 50`. A project at exactly 50% is excluded.

## 9. Validation and errors

- `budget` must be greater than zero.
- `completion_percentage` must be an integer from 0 through 100.
- Invalid request data is rejected by Pydantic with HTTP 422.
- A project ID that does not exist on GET, PUT or DELETE returns HTTP 404:
  `{"detail":"Project not found"}`.
- A database write failure is rolled back and returned as HTTP 500.

The SQL table also includes CHECK constraints for budget and completion percentage. MySQL 8.0.16+ enforces CHECK constraints.

## 10. Project structure

```text
construction_project_management_mysql/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── crud.py
├── database_setup.sql
├── .env.example
├── requirements.txt
├── README.md
└── .gitignore
```

## 11. Common connection errors

- **Access denied for user**: Check `DB_USER` and `DB_PASSWORD` in `.env`.
- **Unknown database `construction_db`**: Run the CREATE DATABASE script in Workbench.
- **Can't connect to MySQL server**: Start the MySQL Server service and verify `DB_HOST` and `DB_PORT`.
- **No module named pymysql**: Activate the virtual environment and run `pip install -r requirements.txt`.

## 12. Confirm the table and records in Workbench

After starting the API and creating a project, run:

```sql
USE construction_db;
SELECT * FROM construction_projects;
```
