from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length, ValidationError, Regexp
from sqlalchemy import func
from app.models import User

# Edit Profile Form
class EditProfileForm(FlaskForm):
    """
        Edits profile: username, about_me, submit
    """
    username = StringField('Username', validators=[DataRequired(),
                                                   Regexp("^[A-Za-z0-9_-]*$", 
                                                          message="""Username can 
                                                          only contain letters, 
                                                          numbers, underscores, 
                                                          and hypens""")])
    about_me = TextAreaField('About Me', validators=[Length(max=1000)])
    interest1 = StringField('Interests', validators=[Length(max=50)])
    interest2 = StringField(validators=[Length(max=50)])
    interest3 = StringField(validators=[Length(max=50)])
    interest4 = StringField(validators=[Length(max=50)])
    interest5 = StringField(validators=[Length(max=50)])
    submit = SubmitField('Save')

    # Init Function
    def __init__(self, original_username, *args, **kwargs):
        """
            Init function: inherits username to display on page
        """
        super(EditProfileForm, self).__init__(*args, **kwargs)
        self.original_username = original_username

    # Validate Username Function
    def validate_username(self, username):
        """
            Validates submitted username against other usernames in database
        """
        if username.data != self.original_username:
            user = User.query.filter(func.lower(User.username)==self.username.data.lower()).first()
            if user is not None:
                raise ValidationError('Username already taken')
