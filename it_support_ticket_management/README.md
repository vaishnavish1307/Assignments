# IT Support Ticket Management System — MySQL

REST API using Python, FastAPI, SQLAlchemy, Pydantic and MySQL.

## 1. Create database and table in MySQL Workbench
Connect to your local MySQL Server, open a new SQL tab, paste and execute:

```sql
CREATE DATABASE IF NOT EXISTS it_support_db
CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE it_support_db;
CREATE TABLE IF NOT EXISTS support_tickets (
    ticket_id INT AUTO_INCREMENT PRIMARY KEY,
    employee_name VARCHAR(150) NOT NULL,
    issue_category VARCHAR(100) NOT NULL,
    description VARCHAR(1000) NOT NULL,
    priority ENUM('Low', 'Medium', 'High') NOT NULL,
    status ENUM('Open', 'In Progress', 'Resolved') NOT NULL
);
```

Verify:
```sql
SHOW DATABASES;
USE it_support_db;
SHOW TABLES;
DESCRIBE support_tickets;
```

## 2. Set up Python
Extract the ZIP and open this project folder in VS Code. Open a terminal in the folder containing `app`.

Windows PowerShell:
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```
Windows CMD:
```bat
py -m venv .venv
.venv\Scripts\activate
```
macOS/Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 3. Configure MySQL login
Copy `.env.example` to a new file named `.env`. Update it with your Workbench connection credentials:

```env
DB_USER=root
DB_PASSWORD=your_actual_mysql_password
DB_HOST=localhost
DB_PORT=3306
DB_NAME=it_support_db
```

Change the username if your MySQL account is not `root`. Keep `.env` private.

## 4. Run the API
From the project root:
```bash
uvicorn app.main:app --reload
```

The database must exist first. SQLAlchemy creates the table if it does not exist.
Open Swagger: http://127.0.0.1:8000/docs

## 5. API endpoints
| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/tickets` | Create ticket |
| GET | `/tickets` | Retrieve all tickets |
| GET | `/tickets/{ticket_id}` | Retrieve ticket details |
| PUT | `/tickets/{ticket_id}` | Update ticket status |
| DELETE | `/tickets/{ticket_id}` | Delete ticket |
| GET | `/tickets/high-priority` | Retrieve all High priority tickets |

## 6. Swagger examples
POST `/tickets` body:
```json
{
  "employee_name": "Aarav Sharma",
  "issue_category": "Hardware",
  "description": "Laptop is not turning on",
  "priority": "High",
  "status": "Open"
}
```
PUT `/tickets/1` body (updates status only):
```json
{"status": "In Progress"}
```
GET `/tickets/high-priority` returns only tickets with priority `High`.

## 7. Validation and exception handling
Priority must be exactly `Low`, `Medium`, or `High`. Status must be exactly `Open`, `In Progress`, or `Resolved`. Pydantic rejects invalid values with HTTP 422. Missing IDs on GET, PUT or DELETE return HTTP 404 with `{"detail":"Ticket not found"}`. Database write errors are rolled back and return HTTP 500.

## 8. Verify data in Workbench
```sql
USE it_support_db;
SELECT * FROM support_tickets;
SELECT * FROM support_tickets WHERE priority = 'High';
```

## Project layout
```text
it_support_ticket_management_mysql/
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

Common errors: check `.env` for access-denied errors; run `database_setup.sql` for unknown-database errors; ensure MySQL Server is running for connection errors; activate `.venv` and reinstall requirements if `pymysql` is missing.
