from app import app
from models import db, Exercise, Workout, WorkoutExercise
from datetime import date

with app.app_context():

    db.session.query(WorkoutExercise).delete()
    db.session.query(Exercise).delete()
    db.session.query(Workout).delete()

    db.session.commit()

    # -------------------
    # EXERCISES
    # -------------------
    squat = Exercise(
        name="Squats",
        category="Strength",
        equipment_needed=True
    )

    pushups = Exercise(
        name="Push Ups",
        category="Strength",
        equipment_needed=False
    )

    running = Exercise(
        name="Running",
        category="Cardio",
        equipment_needed=False
    )

    db.session.add_all([squat, pushups, running])
    db.session.commit()

    # -------------------
    # WORKOUTS
    # -------------------
    leg_work = Workout(
        date=date.today(),
        duration_minutes=60,
        notes="Leg day workout"
    )

    cardio_day = Workout(
        date=date.today(),
        duration_minutes=30,
        notes="Light cardio session"
    )

    db.session.add_all([leg_work, cardio_day])
    db.session.commit()

    # -------------------
    # JOIN TABLE
    # -------------------
    we1 = WorkoutExercise(
        workout_id=leg_work.id,
        exercise_id=squat.id,
        sets=4,
        reps=12
    )

    we2 = WorkoutExercise(
        workout_id=leg_work.id,
        exercise_id=pushups.id,
        sets=3,
        reps=15
    )

    we3 = WorkoutExercise(
        workout_id=cardio_day.id,
        exercise_id=running.id,
        duration_seconds=1800
    )

    db.session.add_all([we1, we2, we3])
    db.session.commit()

    print("Database seeded successfully!")