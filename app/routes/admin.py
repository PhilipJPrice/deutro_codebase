from flask import (
    Blueprint, flash, redirect, request, session, render_template, url_for
)
from app.models import User
from app import db
from flask_login import current_user, login_required
from datetime import datetime

# Blueprint Variable
bp = Blueprint('admin', __name__)

# Admin Panel
@bp.route('/admin/')
@login_required
def admin():
    """
      Queries database for all users
      Renders admin template
    """
    if current_user.is_admin == True:
        return render_template("admin/admin.html", title="Admin")
    else:
        return redirect(url_for('index.index'))

@bp.route('/admin/users')
@login_required
def users():
    """
        Queries database for all users
        Renders admin template
    """
    users = User.query.order_by(User.id).all()
    if current_user.is_admin == True:
        return render_template("admin/users.html", title="Admin-Users",
                users=users)
    else:
        return redirect(url_for('index.index'))
