from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, BooleanField, SubmitField
from wtforms.validators import DataRequired, ValidationError, Length
from app.models import Post
from sqlalchemy import func

# Post Form
class PostForm(FlaskForm):
    """
        Form to submit a post: title, body, submit
    """
    title = StringField('Title', validators=[DataRequired(), 
                                            Length(min=1, max=140)],
                                            render_kw={'autofocus': True})
    body = TextAreaField('Body', validators=[DataRequired()])
    submit = SubmitField('Submit')

    # Validate Title Function
    def validate_title(self, title):
        """
            Validates title
        """
        post_title = Post.query.filter(func.lower(Post.title)==title.data.lower()).first()

        if post_title is not None:
            raise ValidationError('Title has to be unique')

# Edit Post Form
class EditPostForm(FlaskForm):
    """
        Form to edit post: title, body, submit
    """
    title = StringField('Title', validators=[DataRequired(), 
                                            Length(min=1, max=140)])
    body = TextAreaField('Body', validators=[DataRequired()])
    submit = SubmitField('Save')

    # Validate Title Function
    def validate_title(self, title):
        """
            Validates title
        """
        post_title = Post.query.filter(func.lower(Post.title)==title.data.lower()).first()

        if post_title is not None and post_title.title.lower() != title.data.lower():
            raise ValidationError('Title has to be unique')
