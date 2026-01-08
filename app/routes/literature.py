from flask import (
    Blueprint, flash, redirect, request, session, render_template, url_for,
    current_app, jsonify, json
)
from werkzeug.exceptions import abort
from flask_login import current_user, login_required
from app import db
from app.forms.post import PostForm, EditPostForm
from app.models import User, Post
from app.forms.weather import WeatherForm
import requests

# Blueprint Variable
bp = Blueprint('literature', __name__)

# Articles Page
@bp.route('/literature')
def articles():
    """
        Queries database for articles
        Determines if user is an admin
        Renders articles template with admin variable passed into it
        Pagination:
            POSTS_PER_PAGE in config.py
    """
    page = request.args.get('page', 1, type=int)
    posts = Post.query\
            .filter_by(visibility=True)\
            .join(User, Post.user_id==User.id)\
            .add_columns(Post.id, Post.title, User.username, Post.timestamp)\
            .order_by(Post.timestamp.desc())\
            .paginate(page=page, 
                      per_page=current_app.config['POSTS_PER_PAGE'], 
                      error_out=False)
    if current_user.is_authenticated:
        check_admin = current_user.check_admin()
    else:
        check_admin = False

    # Pagination
    next_url = url_for('literature.articles', page=posts.next_num) \
            if posts.has_next else None
    prev_url = url_for('literature.articles', page=posts.prev_num) \
            if posts.has_prev else None
    return render_template('literature/literature.html',
                           title='Articles', 
                           pagination=posts,
                           posts=posts.items,
                           next_url=next_url,
                           prev_url=prev_url,
                           admin=check_admin)

# Create Page
@bp.route('/literature/create', methods=['GET', 'POST'])
@login_required
def create_article():
    """
        Only accessible to admins
        Form to create an article with title and body fields
    """
    if current_user.check_admin() != True:
        return redirect(url_for('literature.articles'))
    default_title = "Title"
    #default_body = "<h2>Heading</h2>\n<p>Paragraph Text</p>\n\n" +\
                #"<h2>Another Heading</h2>\n\n<h3>Subheading</h3>\n" +\
                #"<p>Paragraph Text</p><br/>\n\n<p>Paragraph Text</p>" +\
                #"\n<code><pre>programming = programming_code</pre></code>" +\
                #"\n\netc..."
    form = PostForm()
    if form.validate_on_submit():
        post = Post(title=form.title.data, body=form.body.data,
                    user_id=current_user.id)
        db.session.add(post)
        db.session.commit()
        flash('Post successfully created')
        return redirect(url_for('literature.articles'))
    return render_template("literature/create_article.html", 
                            title="Create Article", form=form,
                            default_title=default_title)

# Post Page
@bp.route('/literature/articles/<int:post_id>')
def post(post_id):
    """
        Gets article from database
        Renders post template from article data
    """
    article, user = get_article(post_id)

    return render_template("literature/article.html",
                           user=user.username,
                           article=article)

# Edit Page
@bp.route('/literature/articles/<int:post_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_article(post_id):
    """
        Renders edit article template
        Article is only editable by article author
    """
    article, user = get_article(post_id)

    post = Post.query.filter_by(id=post_id).first()

    if current_user.id != article.user_id:
        flash(f'Cannot edit articles not submitted by you', 'error')
        return redirect(url_for('literature.post', post_id=post_id))

    form = EditPostForm()
    if form.validate_on_submit():
        post.title = form.title.data
        post.body = form.body.data
        error = None

        if not post.title:
            error = 'Title is required.'
        if error is not None:
            flash(error, 'error')
        else:
            db.session.commit()
            flash('Successfully updated article!', 'info')
            return redirect(url_for('literature.post', post_id=post_id))
    elif request.method == 'GET':
        form.title.data = article.title
        form.body.data = article.body
    return render_template("literature/edit_article.html",
                           title="Edit "+article.title, 
                           article=article,
                           user=user.username,
                           form=form)

# Delete Article Route
@bp.route('/literature/articles/<int:post_id>/delete', methods=['GET', 'POST'])
@login_required
def delete_article(post_id):
    """
        Deletes article
    """
    article = Post.query.get(post_id)
    if current_user.id == article.user_id:
        db.session.delete(article)
        db.session.commit()
        flash(f"{article.title} Successfully Deleted")
    else:
        flash(f'Cannot delete articles not submitted by you', 'error')
        return redirect(url_for('literature.post', post_id=post_id))
    return redirect(url_for('literature.articles'))

# Get Article Function
def get_article(id):
    """
        Retrieves article and user by id
    """
    postID = int(id)
    article = db.get_or_404(Post, postID)

    userID = int(article.user_id)
    user = db.get_or_404(User, userID)

    return article, user

# Weather
@bp.route('/literature/weather', methods=['GET', 'POST'])
def weather():
    weather_key = current_app.config['WEATHER_KEY']
    weather = WeatherForm()
    json = None
    if weather.validate_on_submit():
        location = weather.location.data
        data = requests.get(
            'https://api.weatherapi.com/v1/current.json?key={}&q={}&aqi=no'.format(
            weather_key, location)
        )
        json = data.json()
    return render_template("weather/weather.html", title="Weather",
                           weather=weather, json=json)
