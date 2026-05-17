from marshmallow import Schema, fields, validate, validates, ValidationError


class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(
        required=True,
        validate=validate.Length(min=1, error="Name cannot be empty")
    )
    category = fields.Str(
        required=True,
        validate=validate.OneOf(
            ["Strength", "Cardio", "Flexibility", "HIIT"],
            error="Category must be one of: Strength, Cardio, Flexibility, HIIT"
        )
    )
    equipment_needed = fields.Bool(load_default=False)

    # Schema-level validation
    @validates('name')
    def validate_name_no_numbers(self, value):
        if any(char.isdigit() for char in value):
            raise ValidationError("Exercise name cannot contain numbers")


class WorkoutExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    workout_id = fields.Int(dump_only=True)
    exercise_id = fields.Int(required=True)
    sets = fields.Int(load_default=None, validate=validate.Range(min=1, error="Sets must be at least 1"))
    reps = fields.Int(load_default=None, validate=validate.Range(min=1, error="Reps must be at least 1"))
    duration_seconds = fields.Int(load_default=None, validate=validate.Range(min=1, error="Duration must be at least 1 second"))

    # Schema-level validation: must provide either (sets + reps) or duration_seconds
    @validates('duration_seconds')
    def validate_duration_or_sets(self, value):
        pass  # cross-field validation handled below

    from marshmallow import validates_schema

    @validates_schema
    def validate_effort_fields(self, data, **kwargs):
        has_sets_reps = data.get('sets') is not None or data.get('reps') is not None
        has_duration = data.get('duration_seconds') is not None
        if not has_sets_reps and not has_duration:
            raise ValidationError(
                "Provide either sets/reps or duration_seconds",
                field_name="sets"
            )


class WorkoutSchema(Schema):
    id = fields.Int(dump_only=True)
    date = fields.Date(required=True, format="%Y-%m-%d")
    duration_minutes = fields.Int(
        required=True,
        validate=validate.Range(min=1, error="Duration must be at least 1 minute")
    )
    notes = fields.Str(load_default=None, validate=validate.Length(max=500, error="Notes must be under 500 characters"))

    # Nested relationships for serialization
    workout_exercises = fields.List(fields.Nested(WorkoutExerciseSchema), dump_only=True)
    exercises = fields.List(fields.Nested(ExerciseSchema), dump_only=True)