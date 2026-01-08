from flask import (
    Blueprint, flash, redirect, render_template, request, session, url_for
)
from app.forms.auth import (
    LoginForm, RegistrationForm, ResetPasswordRequestForm, ResetPasswordForm
)
from flask_login import current_user, login_user, logout_user
from app.emails.email import (send_password_reset_email,
                              send_email_confirmation_link)
from app.models import User
from app import db
from flask import current_app
#reCaptcha
import requests
from functools import wraps

# Blueprint Variable
bp = Blueprint('auth', __name__)

# Recaptcha
def check_recaptcha(f):
    """
    Checks Google reCAPTCHA.

    :param f: view function
    :return: Function
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        request.recaptcha_is_valid = None

        if request.method == 'POST':
            data = {
                'secret': current_app.config['RECAPTCHA_KEY'],
                'response': request.form.get('g-recaptcha-response'),
                'remoteip': request.access_route[0]
            }
            r = requests.post(
                "https://www.google.com/recaptcha/api/siteverify",
                data=data
            )
            result = r.json()

            if result['success']:
                request.recaptcha_is_valid = True
            else:
                request.recaptcha_is_valid = False
                flash('Invalid reCAPTCHA. Please try again.', 'error')

        return f(*args, **kwargs)

    return decorated_function

# Register Route
@bp.route('/register', methods=['GET', 'POST'])
@check_recaptcha
def register():
    """
        Registers the user
    """
    captcha_key = "6LeAF1YqAAAAAC0Th3xG9-rWIUnJMuqhwEwCk4Sa"

    if current_user.is_authenticated:
        current_app.logger.info(f'''{current_user} attempted to access registration page. 
                        Redirecting to index...''')
        return redirect(url_for('index.index'))

    register = RegistrationForm()
    if register.validate_on_submit() and request.recaptcha_is_valid:
        user = User(username=register.username.data, email=register.email.data)
        user.set_password(register.password.data)
        db.session.add(user)
        db.session.commit()
        send_email_confirmation_link(user)
        flash(f'''Thanks for registering with Deutro! 
              Email confirmation link sent. Check spam folder.''', 'success')
        current_app.logger.info(f'User: {user.username} successfully registered.')
        return redirect(url_for('auth.login'))

    return render_template('auth/register.html', title='Register',
                           register=register, site_key=captcha_key)

# Login Route
@bp.route('/login', methods=['GET', 'POST'])
@check_recaptcha
def login():
    '''
        User Login
    '''
    captcha_key = "6LeAF1YqAAAAAC0Th3xG9-rWIUnJMuqhwEwCk4Sa"

    if current_user.is_authenticated:
        return redirect(url_for('index.index'))

    login = LoginForm()
    if login.validate_on_submit() and request.recaptcha_is_valid:
        user = User.query.filter_by(username=login.username.data).first()
        if user is None:
            flash('Invalid username', 'error')
            return redirect(url_for('auth.login'))
        elif not user.check_password(login.password.data):
            flash('Invalid password', 'error')
            return redirect(url_for('auth.login'))
        login_user(user, remember=login.remember_me.data)
        if user.email_confirmed:
            flash(f'Logged in as {current_user.username}', 'success')
        else:
            send_email_confirmation_link(user)
            flash(f'''Email is not confirmed. Please check your email for email
                  confirmation link.''', 'error')
        current_app.logger.info(f'User: {current_user.username} logged in.')
        return redirect(url_for('index.index'))

    '''
        Request Password Reset
    '''
    reset = ResetPasswordRequestForm()
    if reset.validate_on_submit():
        user = User.query.filter_by(email=reset.email.data).first()
        if user:
            send_password_reset_email(user)
            flash('Password reset link sent to email')
            current_app.logger.info(
                f"User: {user.email} requested password reset.")
            return redirect(url_for('auth.login'))
        else:
            flash('Email address not registered', 'error')
            return redirect(url_for('auth.login'))

    return render_template('auth/login.html', title='Login', login=login, 
                           reset=reset, site_key=captcha_key)

# Request Password Reset Function
def request_reset():
    '''
        Resets the user password
    '''
    reset = ResetPasswordRequestForm()
    if reset.validate_on_submit():
        user = User.query.filter_by(email=reset.email.data).first()
        if user:
            send_password_reset_email(user)
            flash('Password reset link sent to email')
            current_app.logger.info(
                f"User: {user.email} requested password reset.")
            return redirect(url_for('auth.login'))
        else:
            flash('Email address not registered', 'error')
            return redirect(url_for('auth.login'))
    return reset

# Logout Route
@bp.route('/logout')
def logout():
    '''
        Logs the user out
    '''
    if current_user.is_authenticated:
        current_app.logger.info(f'User: {current_user.username} logged out.')
        logout_user()
        flash(f'Successfully logged out', 'success')
        return redirect(url_for('index.index'))
    
    return redirect(url_for('index.index'))

# Reset Password Route
@bp.route('/reset_password/<token>', methods=['GET', 'POST'])
def password_reset(token):
    """
        Allows user to change password
    """
    try:
        if current_user.is_authenticated:
            flash('Cannot reset password while logged in', 'error')
            return redirect(url_for('index.index'))
        user = User.verify_reset_password_token(token)
        if not user:
            flash('Cannot reset password for another user', 'error')
            return redirect(url_for('index.index'))
        form = ResetPasswordForm()
        if form.validate_on_submit():
            user.set_password(form.password.data)
            db.session.commit()
            flash('Your password has been reset.', 'success')
            current_app.logger.info(f'User: {user} reset password.')
            return redirect(url_for('auth.login'))
    except:
        flash('Link is no longer valid', 'error')
        return redirect(url_for('index.index'))

    return render_template('auth/password_reset.html', form=form)

# Email Confirmation Route
@bp.route('/confirm/<token>', methods=['GET'])
def confirm_email(token):
    """
        Confirms email account
    """
    try:
        user = User.verify_email_confirmation_token(token)
        if current_user.is_authenticated and current_user==user:
            if user.email_confirmed:
                flash('Your email is already confirmed', 'success')
                return redirect(url_for('index.index'))
            else:
                user_confirm_email(user)
                return redirect(url_for('index.index'))
        elif current_user.is_authenticated and current_user!=user:
            logout_user()
            user_confirm_email(user)
            return redirect(url_for('auth.login'))

        user_confirm_email(user)
        return redirect(url_for('auth.login'))
    except:
        flash('Link is no longer valid', 'error')
        return redirect(url_for('index.index'))

def user_confirm_email(user):
    user.email_confirmed = True
    db.session.commit()
    flash(f'{user.username} email confirmed', 'success')
    current_app.logger.info(f'User: {user.username} confirmed email.')

