# Django Poll App

A simple **Poll Application** built using the **Django Web Framework**.
This project demonstrates the basic structure of a Django project including **models, views, URLs, templates, migrations, and admin panel**.

---

# Features

* Create poll questions
* Add multiple choices to a question
* Manage questions and choices through Django Admin
* Basic Django project structure
* Demonstrates Django request workflow

---

# Tech Stack

* Python
* Django
* SQLite (Default Django Database)
* HTML Templates

---

# Project Structure

```
mysite/  <!-- Root directory -->
├── manage.py              # Django CLI entry point
├── db.sqlite3             # Auto-created local database
├── .gitignore             # Git ignore file
├── README.md              # Project README
├── requirements.txt       # Python dependencies
├── ven/                   # Virtual environment (add to .gitignore)
│
├── mysite/                # Project settings package
│   ├── __init__.py
│   ├── settings.py        # Installed apps, DB, static files config
│   ├── urls.py            # Root URLs → include("polls.urls")
│   ├── asgi.py            # ASGI server entry
│   └── wsgi.py            # WSGI server entry
│
polls/                 # App package
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── views.py
    ├── urls.py
    ├── tests.py
    ├── migrations
    └── templates/
        └── polls/             # Namespace subfolder — required!
            ├── index.html
            ├── detail.html
            └── results.html

```

---

# Installation

### 1 Clone the repository

```
git clone <your-repository-url>

```

### 2 Create virtual environment

```
python -m venv venv
```

Activate virtual environment

Linux / Mac

```
source venv/bin/activate
```

---

### 3 Install dependencies

```
pip install django
```

---

### 4 Run migrations

```
python manage.py makemigrations
python manage.py migrate
```

---

### 5 Create admin user

```
python manage.py createsuperuser
```

Enter:

* Username
* Email
* Password

---

### 6 Run development server

```
python manage.py runserver
```

Open browser:

```
http://127.0.0.1:8000/
```

Admin panel:

```
http://127.0.0.1:8000/admin
```

Polls page:

```
http://127.0.0.1:8000/polls/
```

- Click a question to go to the **detail page**.
- Select a choice and click **Vote.**
- After voting, you will see the **results page** with vote counts.

---

# Django Workflow

```
User (Browser)
     │
     ▼
HTTP Request (e.g., /polls/)
     │
     ▼
URL Routing (urls.py)
     │
     ▼
View (views.py)
     │
     ├── Uses Model (models.py) to fetch data from Database
     ▼
Template (HTML + context)
     │
     ▼
Rendered HTML Response
     │
     ▼
User sees the page in Browser

```
---

### 7 Requirements

Install packages using:

```
pip install -r requirements.txt
```

---


















