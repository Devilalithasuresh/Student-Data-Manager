# Student Data Manager — Cloud-ready version

## Features
- Flask web application
- SQLAlchemy database layer
- SQLite locally; PostgreSQL when DATABASE_URL is configured
- Ten student attributes
- CSV and JSON exports
- Suitable for deployment as a Render web service

## Run locally
```bash
pip install -r requirements.txt
python app.py
```
Open https://student-data-manager-tqua.onrender.com/

## Deploy on Render
1. Push this folder to a GitHub repository.
2. Create a PostgreSQL database on Render.
3. Create a Python Web Service connected to the GitHub repository.
4. Build command: `pip install -r requirements.txt`
5. Start command: `gunicorn app:app`
6. Add environment variable `DATABASE_URL` using the database's **Internal Database URL**.
7. Add `SECRET_KEY` with a long random value.
8. Deploy.

Use the same region for the web service and database. Do not commit database credentials or secret keys to GitHub.

Note: Render's free PostgreSQL databases currently expire after 30 days. Choose a suitable paid database plan or another persistent PostgreSQL provider if you need long-term data retention.
