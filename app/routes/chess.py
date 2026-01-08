from flask import (
    Blueprint, flash, redirect, request, session, render_template, url_for,
    jsonify, json
)
from werkzeug.exceptions import abort
from flask_login import current_user, login_required
from app import db
from app.models import User, Eco, Openings1913
from app.forms.chess import ChessForm, FENForm

# Blueprint variable
bp = Blueprint('chess', __name__)

# Chess Homepage
@bp.route('/chess/', methods=['GET'])
def chess():
    """
        Blueprint for Chess Homepage
    """
    form = ChessForm()
    fen_form = FENForm()
    return render_template("chess/chess.html", title="Chess", form=form,
                          fen_form=fen_form)

# ECO API JSON
@bp.route('/chess/api/eco')
def eco():
    return ecoParse()

# MCO-1 API JSON
@bp.route('/chess/api/mco-1')
def mco1():
    return mco1Parse()

# Eco Parse Function
def ecoParse():
    """
        Parses Eco data into JSON format and returns JSON
    """
    eco = Eco.query.all()

    eco_list = {"flank":[], "semi": [], "open": [], "closed": [], "indian": []}
    eco_dict = {"flank": "A", "semi": "B", "open": "C", "closed": "D",
                "indian": "E"}

    for k, v in eco_dict.items():
        for i in eco:
            if v in i.eco:
                eco_list[k].append(
                    {'id': i.id, 'eco': i.eco, 'category': i.category, 
                     'name': i.name, 'secondaryName': i.secondaryName, 
                     'pgn': i.pgn})
    return eco_list

# Openings1913 Parse Function
def mco1Parse():
    """
        Parses Openings1913 data into JSON format and returns JSON
    """
    openings1913 = Openings1913.query\
            .join(Eco, Openings1913.eco_id==Eco.id)\
            .add_columns(Openings1913.id, 
                         Eco.pgn.label('eco_pgn'), Eco.eco, Openings1913.name,
                         Openings1913.secondaryName, Openings1913.pgn)

    openings1913_dict = openings1913Names()

    openings_list = {"bishops":[], "caro-kann":[], "center-counter":[],
                     "center":[], "danish":[], "evans":[],
                     "evans-declined":[], "four-knights":[],
                     "french":[], "giuco":[], "kings":[],
                     "kings-declined":[], "max-lange":[], "petroff":[],
                     "philidor": [], "ponziani":[],
                     "queens-gambit":[], "queens-knight":[], "queens-pawn":[],
                     "ruy-lopez":[], "scotch": [], "sicilian":[],
                     "three-knights":[], "two-knights":[], "birds":[],
                     "english":[], "fianchetto":[], "greco-counter":[],
                     "miscellaneous":[], "vienna": []}

    for k, v in openings1913_dict.items():
        for i in openings1913:
            if v == i.name:
                openings_list[k].append({'id': i.id, 'name': i.name,
                                            'secondaryName': i.secondaryName,
                                            'pgn': i.pgn, 'eco': i.eco,
                                            'eco_pgn': i.eco_pgn})
    return openings_list

# Openings1913 Names Function
def openings1913Names():
    """
        Maps chess opening variable names with their respective database names
        Returns dictionary of opening names
    """
    openings1913 = {"birds": "Bird's Opening",
                    "bishops": "Bishop's Opening",
                    "caro-kann":"Caro-Kann Opening",
                    "center": "Center Opening",
                    "center-counter":"Center Counter Opening",
                    "danish": "Danish Gambit Opening",
                    "english": "English Opening",
                    "evans": "Evan's Gambit Opening",
                    "evans-declined": "Evan's Gambit Declined Opening",
                    "fianchetto": "Fianchetto Defense Opening",
                    "four-knights": "Four Knight's Opening",
                    "french": "French Defense Opening",
                    "giuco": "Giuco Piano Opening",
                    "greco-counter": "Greco Counter Gambit Opening",
                    "kings": "King's Gambit Opening",
                    "kings-declined": "King's Gambit Declined Opening",
                    "max-lange": "Max Lange Opening",
                    "miscellaneous": "Miscellaneous Opening",
                    "petroff": "Petroff's Opening Defense",
                    "philidor": "Philidor's Opening Defense",
                    "ponziani": "Ponziani's Opening",
                    "queens-gambit": "Queen's Gambit Opening",
                    "queens-knight": "Queen's Knight Defense Opening",
                    "queens-pawn": "Queen's Pawn Opening",
                    "ruy-lopez": "Ruy Lopez Opening",
                    "scotch": "Scotch Opening",
                    "sicilian": "Sicilian Defense Opening",
                    "three-knights": "Three Knight's Game Opening",
                    "two-knights": "Two Knight's Defense Opening",
                    "vienna": "Vienna Game Opening"}
    return openings1913
