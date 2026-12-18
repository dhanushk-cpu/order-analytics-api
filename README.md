Order Analytics and Customer API
Project Overview

This project is a Retail Order Analytics and Customer API developed as part of the Week 2 assessment.

The project focuses on analysing retail order data using PostgreSQL, improving database performance, implementing transaction-safe operations, integrating MongoDB, and building secure REST APIs using FastAPI.

Technologies Used
Python
PostgreSQL
SQL
SQLAlchemy ORM
Alembic
MongoDB
PyMongo
FastAPI
Pytest
Git and GitHub
Project Structure
text
order-analytics-api/
│
├── task1_sql/
│   └── analysis.sql
│
├── task2_performance/
│   └── performance.sql
│
├── task3_orm_transactions/
│   ├── models.py
│   ├── database.py
│   ├── place_order.py
│   └── mongodb.py
│
├── task4_fastapi/
│   └── (In progress)
│
├── screenshots/
├── requirements.txt
├── README.md
└── .gitignore


Note: Adjust the folder structure above to match the actual files in your repository.

Tasks Completed
Task 1 – SQL Analysis
Created customers, orders and products tables.
Inserted sample retail data.
Used JOIN and GROUP BY to calculate total sales per customer.
Used HAVING to filter customers with sales above 1000.
Identified customers who have never placed an order using LEFT JOIN.
Used CTEs to find the top customer per city.
Implemented ROW_NUMBER() and LAG() window functions.
Queried JSONB data using @>, ->> operators.
Task 2 – Performance and Database Safety
Loaded 200,000 rows using generate_series.
Analysed query performance using EXPLAIN ANALYZE.
Created indexes and compared query execution times.
Implemented parameterised SQL queries.
Tested SQL injection prevention.
Implemented NOT NULL, UNIQUE, FOREIGN KEY and CHECK constraints.
Task 3 – ORM, Migrations and Transactions
Created SQLAlchemy Customer, Order and Product models.
Configured database connection pooling.
Created and applied Alembic migrations.
Added a phone column using a second migration.
Implemented transaction-safe order placement.
Tested rollback behaviour when an error occurs.
Stored order events in MongoDB.
Used MongoDB aggregation with $group to calculate customer totals.
Task 4 – Secured API (In Progress)

Planned implementation:

FastAPI customer CRUD endpoints.
API key authentication using X-API-Key.
Environment-based secret management.
HMAC-SHA256 webhook signature validation.
Customer pagination.
Rate-limit handling.
OAuth 2.0 client credentials token refresh.
Automated integration testing using Pytest.
Test database configuration.
Installation and Setup
1. Clone the repository
bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd order-analytics-api

2. Create a virtual environment
bash
python -m venv venv


Activate it:

Windows:

bash
venv\Scripts\activate


Linux/macOS:

bash
source venv/bin/activate

3. Install dependencies
bash
pip install -r requirements.txt

4. Configure environment variables

Create a .env file in the project root.

Add your local database configuration and required secret keys.

Do not upload .env to GitHub.

5. Run the project

Run the relevant Python scripts and SQL files according to their task instructions.

FastAPI execution instructions will be added after Task 4 implementation.

Learning Outcomes
Writing advanced SQL queries.
Understanding relational database design.
Improving query performance with indexes.
Preventing SQL injection.
Managing database transactions.
Using SQLAlchemy and Alembic.
Working with PostgreSQL and MongoDB.
Building secure REST APIs.
Writing automated integration tests.
Project Status
Task 1 – SQL Analysis
Task 2 – Performance and Safety
Task 3 – ORM, Migrations and Transactions
Task 4 – Secured API and Integration Tests

Current Status: Tasks 1, 2 and 3 completed. Task 4 is in progress.

Author

Developed as an individual hands-on Week 2 Data and Backend Development assessment project.
