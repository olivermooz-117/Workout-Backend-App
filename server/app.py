from flask import Flask, request, jsonify, make_response
from flask_migrate import Migrate

from models import *

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

migrate = Migrate(app, db)

db.init_app(app)


# ---------------------------------------------------------------
# Temporary manual serializers — will be replaced by Marshmallow
# schemas in Step 10.
# ---------------------------------------------------------------
def exercise_to_dict(exercise):
    return {
        'id': exercise.id,
        'name': exercise.name,
        'category': exercise.category,
        'equipment_needed': exercise.equipment_needed,
    }


def workout_to_dict(workout):
    return {
        'id': workout.id,
        'date': str(workout.date),
        'duration_minutes': workout.duration_minutes,
        'notes': workout.notes,
    }


# ---------------------------------------------------------------
# Workout routes
# ---------------------------------------------------------------
@app.route('/workouts', methods=['GET', 'POST'])
def workouts():
    if request.method == 'GET':
        workouts = Workout.query.all()
        return make_response(jsonify([workout_to_dict(w) for w in workouts]), 200)

    elif request.method == 'POST':
        # TODO Step 10: validate/deserialize with schema
        return make_response(jsonify({'message': 'not yet implemented'}), 501)


@app.route('/workouts/<int:id>', methods=['GET', 'DELETE'])
def workout_by_id(id):
    workout = Workout.query.filter_by(id=id).first()

    if not workout:
        return make_response(jsonify({'error': 'Workout not found'}), 404)

    if request.method == 'GET':
        # TODO Step 10 (stretch): include exercises + reps/sets/duration
        return make_response(jsonify(workout_to_dict(workout)), 200)

    elif request.method == 'DELETE':
        # cascade='all, delete-orphan' on the relationship handles
        # deleting associated WorkoutExercises automatically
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
        return make_response(jsonify([exercise_to_dict(e) for e in exercises]), 200)

    elif request.method == 'POST':
        # TODO Step 10: validate/deserialize with schema
        return make_response(jsonify({'message': 'not yet implemented'}), 501)


@app.route('/exercises/<int:id>', methods=['GET', 'DELETE'])
def exercise_by_id(id):
    exercise = Exercise.query.filter_by(id=id).first()

    if not exercise:
        return make_response(jsonify({'error': 'Exercise not found'}), 404)

    if request.method == 'GET':
        # TODO Step 10: include associated workouts
        return make_response(jsonify(exercise_to_dict(exercise)), 200)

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

    # TODO Step 10: validate/deserialize reps/sets/duration_seconds with schema
    return make_response(jsonify({'message': 'not yet implemented'}), 501)


if __name__ == '__main__':
    app.run(port=5555, debug=True)