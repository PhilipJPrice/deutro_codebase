from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import (DataRequired, ValidationError, Email, EqualTo,
                                Regexp, Length)
from sqlalchemy import func
from app.models import User
import re

# Password Message
message = '''Passwords must be at least 8 characters and include an uppercase
letter, a lowercase letter, a number, and a special character'''

# Login Form
class LoginForm(FlaskForm):
    """
        Logs user in: username, password, remember_me, submit
    """
    username = StringField('Username', validators=[DataRequired()],
                           render_kw={'autofocus': True})
    password = PasswordField('Password', validators=[DataRequired()])
    remember_me = BooleanField('Remember Me')
    submit = SubmitField('Login')

# Registration Form
class RegistrationForm(FlaskForm):
    """
        Registers user: username, email, password, password2, submit
    """
    username = StringField('Username', validators=[DataRequired(),
                                                   Length(min=3,
                                                          message="""Minimum
                                                          length is 3
                                                          characters"""), 
                                                   Regexp("^[A-Za-z0-9_-]*$", 
                                                          message="""Username can 
                                                          only contain letters, 
                                                          numbers, underscores, 
                                                          and hypens""")])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired(),
                                                     Regexp("^(?=.*?[A-Z])(?=.*?[a-z])(?=.*?[0-9])(?=.*?[#?!@$%^&*-]).{8,}$", message=message)])
    password2 = PasswordField(
        'Confirm Password', validators=[DataRequired(), EqualTo('password',
                                                            'Passwords must match')])
    submit = SubmitField('Register')

    # Validate Username Function
    def validate_username(self, username):
        """
            Validates username
        """
        user = User.query.filter(func.lower(User.username)==username.data.lower()).first()
        if user is not None:
            raise ValidationError('Username already taken')

    # Validate Email Function
    def validate_email(self, email):
        """
            Validates email
        """
        user = User.query.filter(func.lower(User.email)==email.data.lower()).first()
        if user is not None:
            raise ValidationError('Email address already registered')

# Reset Password Request Form
class ResetPasswordRequestForm(FlaskForm):
    """
        Requests a reset password link: email, submit
    """
    email = StringField('Email', validators=[DataRequired(), Email()],
                        render_kw={'autofocus': True})
    submit = SubmitField('Password Reset')

# Reset Password Form
class ResetPasswordForm(FlaskForm):
    """
        Resets password upon validation: password, password2, submit
    """
    password = PasswordField('Password', validators=[DataRequired(),                                                      Regexp("^(?=.*?[A-Z])(?=.*?[a-z])(?=.*?[0-9])(?=.*?[#?!@$%^&*-]).{8,}$", message=message)], render_kw={'autofocus': True})
    password2 = PasswordField(
        'Confirm Password', validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('Update Password')
