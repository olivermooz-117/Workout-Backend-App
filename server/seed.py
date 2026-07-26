#!/usr/bin/env python3

from app import app
from models import db

with app.app_context():
    print('Clearing existing data...')
    # Delete existing rows here once models are defined, e.g.:
    # WorkoutExercise.query.delete()
    # Workout.query.delete()
    # Exercise.query.delete()

    print('Seeding data...')
    # Create example Exercise, Workout, and WorkoutExercise
    # records here, then add + commit, e.g.:
    #
    # exercise_1 = Exercise(name='Push-up', category='Strength', equipment_needed=False)
    # db.session.add(exercise_1)
    # db.session.commit()

    print('Seeding complete!')