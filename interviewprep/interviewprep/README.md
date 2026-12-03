# InterviewPrep - Mock Interview Practice App

Django app to practise technical interview questions (Python, Django, SQL, Testing).
Answers are scored by keyword matching, attempts are saved, and the progress page
shows your weakest topics first.

## Run
```
py -m pip install Django
py manage.py makemigrations prep
py manage.py migrate
py manage.py seed_questions
py manage.py runserver
```
Open http://127.0.0.1:8000/

Add your own questions at http://127.0.0.1:8000/admin/ (create admin: `py manage.py createsuperuser`).

## Tests
```
py manage.py test
```
