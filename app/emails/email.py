from flask import current_app
from flask_mail import Message
from app import mail
from flask import render_template
from threading import Thread

# Async Email Function
def send_async_email(app, msg):
    """
        Sends email asyncronously
    """
    with app.app_context():
        mail.send(msg)

# Send Email Function
def send_email(subject, sender, recipients, text_body, html_body):
    """
        Sends Email
        Parameters:
            subject, sender, recipients, text_body, html_body
    """
    msg = Message(subject, sender=sender, recipients=recipients)
    msg.body = text_body
    msg.html = html_body
    Thread(target=send_async_email, args=(current_app._get_current_object(), msg)).start()

# Send Password Reset Email Function
def send_password_reset_email(user):
    """
        Sends password reset link to email
        Uses get_reset_password_token() function from models.py
    """
    token = user.get_reset_password_token()
    email_str = "https://deutro.com/reset_password/"+token
    send_email('[Deutro] Reset Your Password for '+user.username, 
               sender=current_app.config['MAIL_DEFAULT_SENDER'],
               recipients=[user.email],
               text_body=render_template('email/reset_password.txt', 
                                         user=user,
                                         token=token,
                                         email_str=email_str),
               html_body=render_template('email/reset_password.html',
                                         user=user, token=token, 
                                         email_str=email_str))

# Send Email Confirmation Link Function
def send_email_confirmation_link(user):
    """
        Sends email confirmation link to email
        Uses get_email_confirmation_token() function from models.py
    """
    token = user.get_email_confirmation_token()
    email_str = "https://deutro.com/confirm/"+token
    send_email('[Deutro] Email Confirmation for '+user.username,
               sender=current_app.config['MAIL_DEFAULT_SENDER'], 
               recipients=[user.email],
               text_body=render_template('email/email_confirmation.txt',
                                         user=user, token=token,
                                         email_str=email_str),
               html_body=render_template('email/email_confirmation.html',
                                         user=user, token=token, 
                                         email_str=email_str))
