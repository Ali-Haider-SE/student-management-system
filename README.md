# Student Management System

Flask web app + JSON API for student records (SCD Lab CCA).

## Features
- Browser page to add, list, edit and delete students
- JSON API: GET/POST `/students`, PUT/DELETE `/students/<id>`
- `GET /process?mode=sequential|threaded|async` runs four simulated I/O jobs
- Unit tests (`unittest`) and a GitHub Actions workflow

## Local setup
    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt

## Run
    python app.py                    # http://127.0.0.1:5000

## Test
    python -m unittest discover -s tests -v
