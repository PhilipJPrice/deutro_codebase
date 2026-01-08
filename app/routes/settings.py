from flask import (
    Blueprint, flash, redirect, render_template, request, session, url_for
)
from werkzeug.exceptions import abort
from flask_login import current_user, login_required
from app import db
from app.models import User

# Settings Blueprint
bp = Blueprint('settings', __name__)

# Settings Blueprint
@bp.route('/settings/<username>/')
@login_required
def settings(username):
    """
        Renders settings page
    """
    user = User.query.filter_by(username=username).first_or_404()

    if current_user == user:
        return render_template("settings/settings.html", title="Settings", user=user)
    else:
        return redirect(url_for('index.index'))
