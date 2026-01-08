from flask import (
    Blueprint, flash, redirect, request, session, render_template, url_for,
    json
)
from werkzeug.exceptions import abort
from flask_login import current_user, login_required
from app import db
from app.models import User
import os

# Blueprint Variable
bp = Blueprint('design', __name__)

# Design Homepage
@bp.route('/design/')
def design():
    """
        Renders design homepage
    """
    return render_template("design/design.html", title="Design")

# Colorways API Page
@bp.route('/design/colors/api/colorways')
def colorJSON():
    """
        Parses colorways.json from javascript pathway
        Returns JSON to colorways API URL
    """
    SITE_ROOT = os.path.realpath(os.path.dirname(__file__))
    json_url = os.path.join(SITE_ROOT, "../static/javascript/design",
                            "colorways.json")
    data = json.load(open(json_url))
    return data

# Portfolio Page
@bp.route('/design/portfolio')
def portfolio():
    return render_template("design/portfolio.html", title="Portfolio")
