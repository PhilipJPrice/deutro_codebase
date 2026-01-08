from flask import Flask, render_template, Blueprint
from app import db

# Blueprint variable
bp = Blueprint("errors", __name__)

# 403 Page
@bp.app_errorhandler(403)
def forbidden_error(error):
    return render_template('errors/403.html'), 403

# 404 Page
@bp.app_errorhandler(404)
def not_found_error(error):
    return render_template('errors/404.html'), 404

# 405 Page
@bp.app_errorhandler(405)
def not_found_error(error):
    return render_template('errors/405.html'), 405

# 500 Page
@bp.app_errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return render_template('errors/500.html'), 500
