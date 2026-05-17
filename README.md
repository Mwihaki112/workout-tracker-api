# Workout Tracker API

## Table of Contents
- [Project Description](#project-description)
- [Technologies Used](#technologies-used)
- [Setup Instructions](#setup-instructions)
- [Run Instructions](#run-instructions)
- [API Endpoints](#api-endpoints)
- [Folder Structure](#folder-structure)
- [Author](#author)

## Project Description
Workout Tracker API is a Flask-based REST API backend for a workout tracking application used by personal trainers. It enables trainers to create and manage workouts, build a reusable library of exercises, and associate exercises with specific workouts including sets, reps, and duration data.

The application demonstrates backend development concepts including RESTful APIs, SQLAlchemy ORM, Marshmallow serialization and validation, and database migrations.

## Technologies Used
- Python 3
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- Marshmallow
- SQLite

## Setup Instructions

1. Clone the repository
git clone https://github.com/Mwihaki112/workout-tracker-api.git

2. Navigate into the project folder
cd workout-tracker-api

3. Install dependencies
pipenv install
pipenv shell

4. Navigate into the server folder
cd server

5. Set the Flask app
export FLASK_APP=app

6. Run database migrations
flask db init
flask db migrate -m "Initial migration"
flask db upgrade

7. Seed the database
python3 seed.py

## Run Instructions
flask run -p 5555
The API will be available at: http://127.0.0.1:5555

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /workouts | Retrieve all workouts |
| GET | /workouts/\<id\> | Retrieve a single workout by ID |
| POST | /workouts | Create a new workout |
| DELETE | /workouts/\<id\> | Delete a workout |
| GET | /exercises | Retrieve all exercises |
| GET | /exercises/\<id\> | Retrieve a single exercise by ID |
| POST | /exercises | Create a new exercise |
| DELETE | /exercises/\<id\> | Delete an exercise |
| POST | /workouts/\<id\>/exercises | Add an exercise to a workout |

## Folder Structure
workout-tracker-api/
├── server/
│   ├── app.py          # Flask app and routes
│   ├── models.py       # SQLAlchemy models
│   ├── schemas.py      # Marshmallow schemas
│   ├── seed.py         # Database seed file
│   └── migrations/     # Flask-Migrate migrations
├── Pipfile
└── README.md

## Author
Agnes Ng'ang'a
GitHub: https://github.com/Mwihaki112