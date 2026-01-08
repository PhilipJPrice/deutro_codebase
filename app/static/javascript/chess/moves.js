// NOTE: this example uses the chess.js library:
// https://github.com/jhlywa/chess.js
"use strict";
//import Chess from './chess.js'
import Chess from '../lib/chess.js'
import {pgn_index} from "./page.js";

var board = null
var game = new Chess()
var $status = $('#status')
var $fen = $('#fen')
var $pgn = $('#pgn')
var moves = [];
var counter = 0;

function onDragStart (source, piece, position, orientation) {
  // do not pick up pieces if the game is over
  if (game.isGameOver()) return false

  // only pick up pieces for the side to move
  if ((game.turn() === 'w' && piece.search(/^b/) !== -1) ||
      (game.turn() === 'b' && piece.search(/^w/) !== -1)) {
    return false
  }
}

function onDrop (source, target) {
  // see if the move is legal
  var move = game.move({
		from: source,
		to: target, 
		promotion: 'q' // NOTE: always promote to a queen for example simplicity
	})

  // illegal move
  if (move === null) return 'snapback'

  updateStatus()
}

// update the board position after the piece snap
// for castling, en passant, pawn promotion
function onSnapEnd () {
  board.position(game.fen())
}

function updateStatus () {
  var status = ''

  var moveColor = 'White'
  if (game.turn() === 'b') {
    moveColor = 'Black'
  }

  // checkmate?
  if (game.isCheckmate()) {
    status = 'Game over, ' + moveColor + ' is in checkmate.'
  }

  // draw?
  else if (game.isDraw()) {
    status = 'Game over, drawn position'
  }

  // game still on
  else {
    status = moveColor + ' to move'

    // check?
    if (game.inCheck()) {
      status += ', ' + moveColor + ' is in check'
    }
  }

  $status.html(status)
  $fen.html(game.fen())
  $pgn.html(game.pgn())
	$('#pgn-text').html(game.pgn())
}

var config = {
  draggable: true,
  position: 'start',
  onDragStart: onDragStart,
  onDrop: onDrop,
  onSnapEnd: onSnapEnd
}

/*----- Load and Make Moves -----*/
function moveSplice(moves){
	for (let i = 0; i < moves.length; i++){
		if (!isNaN(moves[i])){
			moves.splice(i, 1);
		}
	}
	return moves
}

let pgn;
function loadMoves() {
	let moves_list = $(this).html().split(' ');
	moves = moveSplice(moves_list);
	game = new Chess();
	var move_obj = game.move(moves[0]);
	board.position(game.fen());
	$fen.html(game.fen());
	counter = 1;
	pgn = pgn_index.split('-');
}

function historyMoves() {
	$('.pgn_index').removeClass('pgn_index');
  let identifier = $(this).attr('id').split('-');
	let moves_list = $('.'+identifier[0]).html().split(' ');
	moves = moveSplice(moves_list);
	game = new Chess();
	for (let i = 0; i <= identifier[1]; i++){
		var move_obj = game.move(moves[i]);
	}
	board.position(game.fen());
	$fen.html(game.fen());
	counter = Number(identifier[1]) + 1;
	$(this).addClass('pgn_index');
	pgn[0] = $(this).attr('id').split('-')[0];
}

$(document).on('click', '.pgn-text', loadMoves);
$(document).on('click', '.pgn-select', historyMoves);

function makeMove(type) {
	//$(`#${pgn[0]}-${counter}`).removeClass('pgn_index');
	if (type == 'prev' && counter>0){
		var move_obj = game.undo();
		board.position(game.fen());
		$fen.html(game.fen());
		$(`#${pgn[0]}-${counter-1}`).removeClass('pgn_index');
		$(`#${pgn[0]}-${counter-2}`).addClass('pgn_index');
		counter--;
	} else if (type == 'next' && counter<moves.length) {
		var move_obj = game.move(moves[counter]);
		board.position(game.fen());
		$fen.html(game.fen());
		$(`#${pgn[0]}-${counter-1}`).removeClass('pgn_index');
		$(`#${pgn[0]}-${counter}`).addClass('pgn_index');
		counter++;
	}
}

board = Chessboard('myBoard', config)
$('#flipOrientationBtn').on('click', board.flip)
$('#startBtn').on('click', function() {
	game = new Chess();
	$fen.html(game.fen());
	board.position(game.fen());
	counter = 1;
});

$(document).on('click', '#prevBtn', function() {
	makeMove('prev');
});

$(document).on('click', '#nextBtn', function() {
	makeMove('next');
});

$('#new-pgn').on('click', board.start)

$(document).keydown(function(e){
	if (e.keyCode == 37) {
		makeMove('prev');
	} else if (e.keyCode == 39) {
		makeMove('next');
	}
});

updateStatus()
