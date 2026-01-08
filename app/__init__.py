import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import MetaData, create_engine, text
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_moment import Moment
from flask_mail import Mail
from logging.handlers import RotatingFileHandler
import logging
from flask.logging import default_handler
from flaskext.mysql import MySQL
from flask_wtf.csrf import CSRFProtect

def create_app():
    app = Flask(__name__)
    config_type = os.getenv('CONFIG_TYPE', default='config.DevelopmentConfig')
    app.config.from_object(config_type)

    from .routes import (
        index, auth, profile, errors, literature, chess, design, settings,
        admin, birthday) # information, travel )
    app.register_blueprint(index.bp)
    app.register_blueprint(auth.bp)
    app.register_blueprint(profile.bp)
    app.register_blueprint(errors.bp)
    app.register_blueprint(literature.bp)
    app.register_blueprint(chess.bp)
    app.register_blueprint(design.bp)
    app.register_blueprint(settings.bp)
    app.register_blueprint(admin.bp)
    app.register_blueprint(birthday.bp)
    #app.register_blueprint(information.bp)
    #app.register_blueprint(travel.bp)

    initialize_csrf(app)
    initialize_database(app)
    initialize_login(app)
    initialize_moment(app)
    initialize_mail(app)

    configure_logging(app)
    #register_app_callbacks(app)

    return app

""" CSRF Protection """
csrf = CSRFProtect()

def initialize_csrf(app):
    csrf.init_app(app)

""" Database Configuration """
convention = {
    "ix": "ix_%(column_0_label)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "pk": "pk_%(table_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
}
metadata = MetaData(naming_convention=convention)

db = SQLAlchemy(metadata=metadata)
migrate = Migrate()
mysql = MySQL()

def initialize_database(app):
    db.init_app(app)
    migrate.init_app(app, db, render_as_batch=True)
    mysql.init_app(app)

""" Login Configuration """
login = LoginManager()

def initialize_login(app):
    login.init_app(app)
    login.login_view = 'login'

""" Timestamp Configuration """
moment = Moment()

def initialize_moment(app):
    moment.init_app(app)

""" Email Configuration """
mail = Mail()

def initialize_mail(app):
    mail.init_app(app)

""" Logging Configuration """
def configure_logging(app):
    file_handler = RotatingFileHandler('instance/deutro.log', maxBytes=16384,
                                       backupCount=20)
    file_formatter = logging.Formatter(
        '%(asctime)s %(levelname)s: %(message)s [in %(filename)s:%(lineno)d]')
    file_handler.setFormatter(file_formatter)
    file_handler.setLevel(logging.INFO)
    app.logger.addHandler(file_handler)

    app.logger.removeHandler(default_handler)

    app.logger.info('Launching Deutro...')

""" Application Callbacks Configuration """
def register_app_callbacks(app):
    @app.before_request
    def app_before_request():
        app.logger.info('Calling before_request() for the Deutro application...')

    @app.after_request
    def app_after_request(response):
        app.logger.info('Calling after_request() for the Deutro application...')

    @app.teardown_request
    def app_teardown_request(error=None):
        app.logger.info('Calling teardown_request() for the Deutro application...')

    @app.teardown_appcontext
    def app_teardown_appcontext(error=None):
        app.logger.info('Calling teardown_appcontext() for the Deutro application...')
