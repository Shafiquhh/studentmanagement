from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SubmitField
from wtforms.validators import DataRequired, NumberRange, Length, Regexp


class StudentForm(FlaskForm):
    name = StringField(
        'Name',
        validators=[
            DataRequired(message="Name is required"),
            Length(min=2, max=100),
            Regexp(
            r"^[A-Za-z ]+$",
            message="Name can contain only letters and spaces."
        )
        ]
        
    )

    age = IntegerField(
        'Age',
        validators=[
            DataRequired(message="Age is required"),
            NumberRange(min=1, max=120)
        ]
    )

    course = StringField(
        'Course',
        validators=[
            DataRequired(message="Course is required"),
            Length(min=2, max=100),
            Regexp(
    r"^(?=.*[A-Za-z0-9])[A-Za-z0-9\s+#/&.-]+$",
    message="Course must contain at least one letter or number and only valid characters."
)
        ]
    )

    submit = SubmitField('Save Student')
