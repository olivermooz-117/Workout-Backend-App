from flask import Flask, request, jsonify, make_response
from flask_migrate import Migrate

from models import *
from schemas import (
    ExerciseSchema,
    WorkoutSchema,
    WorkoutExerciseSchema,
    WorkoutWithExercisesSchema,
    ExerciseWithWorkoutsSchema,
)

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

migrate = Migrate(app, db)

db.init_app(app)

exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)
exercise_with_workouts_schema = ExerciseWithWorkoutsSchema()

workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)
workout_with_exercises_schema = WorkoutWithExercisesSchema()

workout_exercise_schema = WorkoutExerciseSchema()


# ---------------------------------------------------------------
# Workout routes
# ---------------------------------------------------------------
@app.route('/workouts', methods=['GET', 'POST'])
def workouts():
    if request.method == 'GET':
        workouts = Workout.query.all()
        return make_response(jsonify(workouts_schema.dump(workouts)), 200)

    elif request.method == 'POST':
        json_data = request.get_json()
        errors = workout_schema.validate(json_data)
        if errors:
            return make_response(jsonify(errors), 400)

        data = workout_schema.load(json_data)
        try:
            new_workout = Workout(**data)
            db.session.add(new_workout)
            db.session.commit()
        except ValueError as e:
            db.session.rollback()
            return make_response(jsonify({'error': str(e)}), 400)

        return make_response(jsonify(workout_schema.dump(new_workout)), 201)


@app.route('/workouts/<int:id>', methods=['GET', 'DELETE'])
def workout_by_id(id):
    workout = Workout.query.filter_by(id=id).first()

    if not workout:
        return make_response(jsonify({'error': 'Workout not found'}), 404)

    if request.method == 'GET':
        return make_response(jsonify(workout_with_exercises_schema.dump(workout)), 200)

    elif request.method == 'DELETE':
        db.session.delete(workout)
        db.session.commit()
        return make_response('', 204)


# ---------------------------------------------------------------
# Exercise routes
# ---------------------------------------------------------------
@app.route('/exercises', methods=['GET', 'POST'])
def exercises():
    if request.method == 'GET':
        exercises = Exercise.query.all()
        return make_response(jsonify(exercises_schema.dump(exercises)), 200)

    elif request.method == 'POST':
        json_data = request.get_json()
        errors = exercise_schema.validate(json_data)
        if errors:
            return make_response(jsonify(errors), 400)

        data = exercise_schema.load(json_data)
        try:
            new_exercise = Exercise(**data)
            db.session.add(new_exercise)
            db.session.commit()
        except ValueError as e:
            db.session.rollback()
            return make_response(jsonify({'error': str(e)}), 400)

        return make_response(jsonify(exercise_schema.dump(new_exercise)), 201)


@app.route('/exercises/<int:id>', methods=['GET', 'DELETE'])
def exercise_by_id(id):
    exercise = Exercise.query.filter_by(id=id).first()

    if not exercise:
        return make_response(jsonify({'error': 'Exercise not found'}), 404)

    if request.method == 'GET':
        return make_response(jsonify(exercise_with_workouts_schema.dump(exercise)), 200)

    elif request.method == 'DELETE':
        db.session.delete(exercise)
        db.session.commit()
        return make_response('', 204)


# ---------------------------------------------------------------
# WorkoutExercise route — add an exercise to a workout
# ---------------------------------------------------------------
@app.route('/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises', methods=['POST'])
def add_exercise_to_workout(workout_id, exercise_id):
    workout = Workout.query.filter_by(id=workout_id).first()
    exercise = Exercise.query.filter_by(id=exercise_id).first()

    if not workout or not exercise:
        return make_response(jsonify({'error': 'Workout or Exercise not found'}), 404)

    json_data = request.get_json() or {}
    errors = workout_exercise_schema.validate(json_data)
    if errors:
        return make_response(jsonify(errors), 400)

    data = workout_exercise_schema.load(json_data)
    try:
        new_workout_exercise = WorkoutExercise(
            workout_id=workout.id,
            exercise_id=exercise.id,
            **data
        )
        db.session.add(new_workout_exercise)
        db.session.commit()
    except ValueError as e:
        db.session.rollback()
        return make_response(jsonify({'error': str(e)}), 400)

    return make_response(jsonify(workout_exercise_schema.dump(new_workout_exercise)), 201)


if __name__ == '__main__':
    app.run(port=5555, debug=True)