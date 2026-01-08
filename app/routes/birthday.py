from flask import (
    Blueprint, flash, redirect, request, session, render_template, url_for,
    current_app, jsonify, json
)
from werkzeug.exceptions import abort
from flask_login import current_user, login_required
from app import db
from app.models import User, Post
import requests

# Blueprint Variable
bp = Blueprint('birthday', __name__)

@bp.route('/birthday')
def birthday():
    return render_template('birthday/birthday.html', title='Birthday')

