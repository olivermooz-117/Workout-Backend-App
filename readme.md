# Workout Tracking Application Backend

A Flask + SQLAlchemy + Marshmallow REST API for a workout tracking
application used by personal trainers to log workouts, manage a
library of reusable exercises, and record reps/sets/duration for
each exercise performed within a workout.

## Description

The API supports three core resources:

- **Exercise** — a reusable exercise definition (name, category,
  whether equipment is needed).
- **Workout** — a single logged workout session (date, duration,
  notes).
- **WorkoutExercise** — a join record linking a `Workout` to an
  `Exercise`, storing the reps, sets, and/or duration performed.

A `Workout` has many `Exercises` through `WorkoutExercise`, and an
`Exercise` has many `Workouts` through `WorkoutExercise`.

## Installation

1. Clone the repo:
   ```bash
   git clone <your-repo-url>
   cd workout-app
   ```
2. Install dependencies:
   ```bash
   pipenv install
   pipenv shell
   ```
3. Move into the `server/` directory:
   ```bash
   cd server
   ```
4. Initialize and run migrations:
   ```bash
   flask db init
   flask db migrate -m "initial migration"
   flask db upgrade head
   ```
5. Seed the database:
   ```bash
   python seed.py
   ```

## Running the App

From the `server/` directory:

```bash
python app.py
```

The API will run at `http://localhost:5555`.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/workouts` | List all workouts |
| GET | `/workouts/<id>` | Show a single workout with its associated exercises |
| POST | `/workouts` | Create a workout |
| DELETE | `/workouts/<id>` | Delete a workout |
| GET | `/exercises` | List all exercises |
| GET | `/exercises/<id>` | Show an exercise and its associated workouts |
| POST | `/exercises` | Create an exercise |
| DELETE | `/exercises/<id>` | Delete an exercise |
| POST | `/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises` | Add an exercise to a workout, including reps/sets/duration |

## Tech Stack

- Flask 2.2.2
- Flask-Migrate 3.1.0
- Flask-SQLAlchemy 3.0.3
- Marshmallow 3.20.1
- SQLite