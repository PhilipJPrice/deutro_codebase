from flask import current_app
from datetime import datetime
from app import db, login
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from hashlib import md5
from time import time
import jwt
from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.orm import declarative_base
from datetime import datetime

Base = declarative_base()

@login.user_loader
def load_user(id):
    return User.query.get(int(id))

# User Model
class User(Base, UserMixin, db.Model):
    """
        User Model: 
            id, username, email, password_hash, about_me, last_seen,
            email_confirmed, is_admin, is_subscriber, date_created
    """
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(120), index=True, unique=True)
    email = db.Column(db.String(120), index=True, unique=True)
    password_hash = db.Column(db.String(128))
    about_me = db.Column(db.Text)
    last_seen = db.Column(db.DateTime, default=datetime.utcnow)
    email_confirmed = db.Column(db.Boolean, default=False)
    is_admin = db.Column(db.Boolean, default=False)
    is_subscriber = db.Column(db.Boolean, default=False)
    date_created = db.Column(db.DateTime, default=datetime.utcnow)
    interests = db.Column(db.Text)

    def __repr__(self):
        return '<User {}>'.format(self.username)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def check_admin(self):
        return self.is_admin

    def check_confirmed(self):
        return self.email_confirmed

    def avatar(self, size):
        digest = md5(self.email.lower().encode('utf-8')).hexdigest()
        return 'https://www.gravatar.com/avatar/{}?d=identicon&s={}'.format(digest,
                                                                     size)

    def get_reset_password_token(self, expires_in=900):
        return jwt.encode(
            {'reset_password': self.id, 'exp': time() + expires_in},
            current_app.config['SECRET_KEY'], algorithm='HS256')

    def get_email_confirmation_token(self, expires_in=900):
        return jwt.encode(
            {'email_confirmation': self.id, 'exp': time() + expires_in},
            current_app.config['SECRET_KEY'], algorithm='HS256')

    @staticmethod
    def verify_reset_password_token(token):
        try:
            id = jwt.decode(token, current_app.config['SECRET_KEY'],
                            algorithms=['HS256'])['reset_password']
        except:
            return
        return User.query.get(id)

    @staticmethod
    def verify_email_confirmation_token(token):
        try:
            id = jwt.decode(token, current_app.config['SECRET_KEY'],
                            algorithms=['HS256'])['email_confirmation']
        except:
            return
        return User.query.get(id)

# Post Model
class Post(Base, db.Model):
    """
        Post Model:
            id, title, body, timestamp, user_id
    """
    __tablename__ = "articles"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(140), unique=True)
    body = db.Column(db.Text)
    timestamp = db.Column(db.DateTime, index=True, default=datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    draft = db.Column(db.Boolean, default=False)
    archive = db.Column(db.Boolean, default=False)
    visibility = db.Column(db.Boolean, default=True)
    """categories"""
    """tags"""

    def __repr__(self):
        return '<Post {}>'.format(self.body)

# ECO Model
class Eco(Base, db.Model):
    """
        ECO Model:
            id, eco, category, name, secondaryName, pgn
    """
    __tablename__ = 'eco'

    id = db.Column(db.Integer, primary_key=True)
    eco = db.Column(db.String(3))
    category = db.Column(db.String())
    name = db.Column(db.String())
    secondaryName = db.Column(db.String())
    pgn = db.Column(db.String())

# Openings1913 Model
class Openings1913(Base, db.Model):
    """
        Openings1913 Model:
            id, name, secondaryName, pgn, eco_id
    """
    __tablename__ = 'openings1913'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String())
    secondaryName = db.Column(db.String())
    pgn = db.Column(db.String())
    eco_id = db.Column(db.Integer, db.ForeignKey('eco.id'))

# Moves
class Moves(Base, db.Model):
    """
        Moves Model:
            id, moveNumber, sideColor, move, fen, eco_id, openings1913_id
    """
    __tablename__ = "moves"

    id = db.Column(db.Integer, primary_key=True)
    moveNumber = db.Column(db.Integer)
    sideColor = db.Column(db.String(1))
    move = db.Column(db.String(10))
    fen = db.Column(db.String(100))
    eco_id = db.Column(db.Integer, db.ForeignKey('eco.id'))
    openings1913_id = db.Column(db.Integer, db.ForeignKey('openings1913.id'))

# Games
class Games(Base, db.Model):
    """
        3.45 Million Games from Rebel Website

        Games Model:
            id, event, site, date, round, white_player, black_player, result, 
            white_elo, black_elo, event_date, ply_count, setup, fen, eco, opening,
            variation, white_title, black_title, white_fide_id, black_fide_id,
            variant, event_type, white_team, black_team, annotator, pgn
    """
    __tablename__ = "games"

    id = db.Column(db.Integer, primary_key=True)
    event = db.Column(db.String())
    site = db.Column(db.String())
    date = db.Column(db.Date)
    round = db.Column(db.Integer)
    white_player = db.Column(db.String())
    black_player = db.Column(db.String())
    result = db.Column(db.String())
    white_elo = db.Column(db.Integer)
    black_elo = db.Column(db.Integer)
    event_date = db.Column(db.Date)
    ply_count = db.Column(db.Integer)
    setup = db.Column(db.Boolean, default=False)
    fen = db.Column(db.String())
    eco = db.Column(db.String())
    opening = db.Column(db.String())
    variation = db.Column(db.String())
    white_title = db.Column(db.String())
    black_title = db.Column(db.String())
    white_fide_id = db.Column(db.Integer)
    black_fide_id = db.Column(db.Integer)
    variant = db.Column(db.String())
    event_type = db.Column(db.String())
    white_team = db.Column(db.String())
    black_team = db.Column(db.String())
    annotator = db.Column(db.String())
    pgn = db.Column(db.String())
