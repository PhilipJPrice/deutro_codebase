from flask import (
    Flask, Blueprint, flash, redirect, request, session, render_template, url_for,
    jsonify
)
from flask import current_app as app

# Blueprint Variable
bp = Blueprint('index', __name__)

# Homepage
@bp.route('/')
def index():
    """
        Renders index homepage
    """
    return render_template('index.html', title='Home')

# Donate Link
@bp.route('/donate')
def donate():
    """
        Redirects to Stripe Payment Page
    """
    #return redirect("https://buy.stripe.com/test_14k9Csfsy3HU3Kg4gg")
    return redirect("https://www.paypal.com/donate/?hosted_button_id=C33V6M8R3E5YN")

# Example
@bp.route('/example')
def example():
    return render_template('example/example.html')

# Chess Example
@bp.route('/chess-example')
def chess_example():
    return render_template('example/chess_example.html')
