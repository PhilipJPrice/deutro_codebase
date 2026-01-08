import os
basedir = os.path.abspath(os.path.dirname(__file__))

# Config Class
class Config(object):
    """
        Base Config Class
    """
    SECRET_KEY = os.environ.get('SECRET_KEY')

    ADMIN_KEY = os.environ.get('ADMIN_KEY')

    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
            'sqlite:///' + os.path.join(basedir, 'deutro.db')

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    POSTS_PER_PAGE = 5

    WEATHER_KEY = os.environ.get('WEATHER_KEY')

    RECAPTCHA_KEY = os.environ.get('RECAPTCHA_KEY')

    #TRAVEL_KEY = os.environ.get('TRAVEL_KEY')


# Production Configuration
class ProductionConfig(Config):
    MAIL_SERVER = 'smtp.sendgrid.net'
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USERNAME = 'apikey'
    MAIL_PASSWORD = os.environ.get('SENDGRID_API_KEY')
    MAIL_DEFAULT_SENDER = os.environ.get('MAIL_DEFAULT_SENDER')
    CAPTCHA_KEY=os.environ.get('CAPTCHA_KEY')

# Development Configuration
class DevelopmentConfig(Config):
    MAIL_SERVER = 'localhost'
    MAIL_PORT = 8025
    MAIL_USE_TLS = False
    MAIL_USERNAME = ''
    MAIL_PASSWORD = ''
    MAIL_DEFAULT_SENDER = 'philip@email.com'
    DEBUG = True

# Testing Configuration
class TestingConfig(Config):
    TESTING = True
