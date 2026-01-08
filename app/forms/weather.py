from flask_wtf import FlaskForm
from wtforms import StringField, BooleanField, SubmitField
from wtforms.validators import (DataRequired, ValidationError)

#Weather Form
class WeatherForm(FlaskForm):
    location = StringField('Location', validators=[DataRequired()],
                           render_kw={'autofocus': True})
    submit = SubmitField('Search')
