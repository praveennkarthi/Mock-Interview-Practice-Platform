# InterviewPrep 🎤 – Mock Interview Practice Platform

A Django-based mock interview practice web application where users can answer interview questions and get instant feedback through keyword-based answer scoring.

## Features

- User signup, login and logout
- Interview questions for practice
- Keyword-based automatic answer scoring
- Instant score and feedback after each answer
- Admin panel to add and manage questions and keywords

## Tech Stack

- **Backend:** Python, Django
- **Database:** SQLite
- **Frontend:** HTML, CSS, JavaScript, Bootstrap

## How Scoring Works

Each question has a set of expected keywords. When a user submits an answer, the app checks how many of those keywords appear in the answer and calculates a score based on the matches.

## Project Structure

```
Mock-Interview-Practice-Platform/
├── interviewprep/
│   ├── interviewprep/   # project settings and urls
│   ├── practice/        # main app (models, views, templates)
│   └── manage.py
└── README.md
```

## Installation and Setup

1. Clone the repository
   ```bash
   git clone https://github.com/praveennkarthi/Mock-Interview-Practice-Platform.git
   cd Mock-Interview-Practice-Platform/interviewprep
   ```

2. Create and activate a virtual environment
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. Install Django
   ```bash
   pip install django
   ```

4. Run migrations
   ```bash
   python manage.py migrate
   ```

5. Create a superuser for the admin panel
   ```bash
   python manage.py createsuperuser
   ```

6. Start the server
   ```bash
   python manage.py runserver
   ```

7. Open `http://127.0.0.1:8000/` in your browser

## Admin Panel

Go to `http://127.0.0.1:8000/admin/` and log in with the superuser account to add interview questions and expected keywords.

## Author

**Praveen K** – Bangalore
GitHub: [praveennkarthi](https://github.com/praveennkarthi)
