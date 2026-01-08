from flask import (
    Blueprint, flash, redirect, request, session, render_template, url_for
)
from app.models import User, Post
from app import db
from flask_login import current_user, login_required
from datetime import datetime
from app.forms.profile import EditProfileForm

# Blueprint Variable
bp = Blueprint('profile', __name__)

# Before Request
@bp.before_request
def before_request():
    """
        Updates last seen field in database to current time
    """
    if current_user.is_authenticated:
        current_user.last_seen = datetime.utcnow()
        db.session.commit()

# After Request
"""@bp.after_request
def after_request():"""
        #Closes all database connections

# Username Profile Page
@bp.route('/profile/<username>/')
def user(username):
    """
        Queries database by username and posts
        Renders profile template
    """
    user = User.query.filter_by(username=username).first_or_404()
    posts = Post.query\
        .filter_by(visibility=True)\
        .join(User, Post.user_id==User.id)\
        .add_columns(Post.id, Post.title, Post.timestamp, User.username)\
        .filter_by(username=username)\
        .order_by(Post.timestamp.desc()).limit(5).all()
    interests = []
    if user.interests != None:
        interests = user.interests.split(' | ')
    for i in interests:
        if len(i) < 1:
            interests.remove(i)
    return render_template('profile/user.html', title='Profile', user=user,
                           posts=posts, interests=interests)

# Edit Profile Page
@bp.route('/profile/<username>/edit_profile', methods=['GET', 'POST'])
@login_required
def edit_profile(username):
    """
        Edit Profile Form
    """
    user = User.query.filter_by(username=username).first_or_404()
    if current_user.id != user.id:
        flash(f"Cannot edit other users' profile pages", 'error')
        return redirect(url_for('profile.user', username=username))
    
    form = EditProfileForm(current_user.username)
    if form.validate_on_submit():
        current_user.username = form.username.data
        current_user.about_me = form.about_me.data
        current_user.interests = (form.interest1.data.strip() + ' | ' + 
                                  form.interest2.data.strip() + ' | ' + 
                                  form.interest3.data.strip() + ' | ' + 
                                  form.interest4.data.strip() + ' | ' + 
                                  form.interest5.data.strip())
        db.session.commit()
        flash('Successfully updated profile!', 'info')
        return redirect(url_for('profile.user',
                                username=current_user.username))
    elif request.method == 'GET':
        form.username.data = current_user.username
        form.about_me.data = current_user.about_me
        if current_user.interests != None:
            data = current_user.interests.split(' | ')
            if data[0]:
                form.interest1.data = data[0]
            if data[1]:
                form.interest2.data = data[1]
            if data[2]:
                form.interest3.data = data[2]
            if data[3]:
                form.interest4.data = data[3]
            if data[4]:
                form.interest5.data = data[4]

    return render_template('profile/edit_profile.html', title="Edit Profile",
                           username=current_user.username, form=form)

# Delete Account Blueprint
@bp.route('/profile/<username>/delete')
def delete_profile(username):
    """
        Deletes user account
    """
    user = User.query.filter_by(username=username).first_or_404()
    if current_user.is_authenticated and current_user != user:
        flash("Cannot delete other users' accounts", 'error')
        return redirect(url_for('profile.user', username=user.username))
    elif current_user.is_authenticated and current_user == user:
        db.session.delete(user)
        db.session.commit()
        flash(f'{user.username} Successfully Deleted')
        return redirect(url_for('index.index'))
    else:
        flash("Cannot delete other users' accounts", 'error')
        return redirect(url_for('profile.user', username=user.username))

@bp.route('/profile/studio')
def studio():
    return render_template('profile/studio.html', title='Studio')
