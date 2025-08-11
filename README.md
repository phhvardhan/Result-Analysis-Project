# Result Analysis (Django + MySQL, original stack)

This project preserves your original stack and flow: **Django backend** with **MySQL** and **Django Admin** at `/admin/webstudent/semester/`. It also includes a Docker option for cleaner setup.

---
## Option A — XAMPP / Local MySQL (matches your original steps)

1. **Install XAMPP** and start **Apache** and **MySQL**.
2. Ensure no conflicting MySQL instances are running.
3. In XAMPP, click **MySQL Admin** and **import** your `result2.sql` into a DB (default name here is `resultdb`).
4. Open a terminal in `backend/` and create a virtualenv (recommended):
   ```bash
   python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   cp ../.env.example ../.env  # and adjust DB credentials to match your XAMPP MySQL
   ```
5. Run the server:
   ```bash
   python manage.py runserver
   ```
6. Visit:
   - Backend: http://127.0.0.1:8000/
   - Django Admin: http://127.0.0.1:8000/admin/webstudent/semester/

> **Note:** If your `result2.sql` already contains tables, you may skip migrations or run `python manage.py makemigrations && python manage.py migrate` to sync model changes.

---
## Option B — Docker (cleaner, production-style)

1. Install Docker and Docker Compose.
2. Copy env and start:
   ```bash
   cp .env.example .env
   docker compose up --build
   ```
3. (Optional) Place your `result2.sql` into `db/sql/` before starting. It will auto-import into the MySQL container.
4. Visit:
   - Backend: http://localhost:8000/
   - Django Admin: http://localhost:8000/admin/webstudent/semester/

---
## Frontend
You can plug in any frontend (React/Vite). The old flow only relied on Django Admin. A minimal placeholder is included.

---
## What’s inside
```
result-analysis-django/
├─ docker-compose.yml
├─ .env.example
├─ backend/             # Django project (result) + app (webstudent)
├─ db/sql/              # place result2.sql here for auto-import (Docker)
└─ frontend/            # placeholder (optional)
```

---
## Admin Login
Create a superuser to access Django Admin:
```bash
cd backend
python manage.py createsuperuser
```

---
## Notes
- **Model**: `webstudent.Semester` keeps fields compatible with your original CSV/SQL (student_id, student_name, subject, score, max_score, exam_date).
- **Admin path**: `/admin/webstudent/semester/` preserved.
- For production, deploy behind gunicorn/uwsgi + nginx and a managed MySQL (RDS, Cloud SQL).
