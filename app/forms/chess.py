from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length, ValidationError, Regexp
from sqlalchemy import func
from app.models import User

# Edit Profile Form
class ChessForm(FlaskForm):
    """
        Chess PGN Text Form
    """
    name = StringField('Name', validators=[DataRequired()])
    stage = SelectField(u'Type', choices=[('open', 'Opening'),
                                          ('middle', 'Middlegame'),
                                          ('end', 'Endgame'),
                                          ('tactic', 'Tactics'),
                                          ('positional', 'Positional'),
                                          ('other', 'Other')],
                       validators=[DataRequired()])
    pgn = TextAreaField('PGN', validators=[Length(max=1000)])
    submit = SubmitField('Save')

class FENForm(FlaskForm):
    """
        Chess PGN Text Form
    """
    fen_field = StringField('FEN', validators=[DataRequired()])
    send = SubmitField('Load')
