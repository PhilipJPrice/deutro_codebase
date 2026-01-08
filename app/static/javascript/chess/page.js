var root = window.location.protocol + "//" + window.location.host + "/";

// Chess Text Class
class ChessText {
	title = '';
	category = '';
	subcategory = '';
	text = '';

	constructor(title, category, subcategory, text) {
		this.title = title;
		this.category = category;
		this.subcategory = subcategory;
		this.text = text;
	}

	populateText(title, category, subcategory, text) {
		$('#title').html(title);
		$('#category').html(category);
		$('#subcategory').html(subcategory);
		$('#text').html(text);
	}
};

// Default text for Chess Page
$(document).ready(function() {
	let title = 'Deutro Chess Environment';
	let text = 'Chess-related information on openings, games, and positions';
	let chess = new ChessText();
	chess.populateText(title, '', '',text);
});

var identifier;

let pgn_indexer = 0;
/*----- Div Text -----*/
function pgn(text, head){
	let pgn = text.split(' ');
	const re = /(\d*)(-)/;
	let header = head.replace(re, "[$1]<br />");
	let move_counter = 0;
	$('#pgn-history').append(
		`<br /><p>${header}</p><p id="${pgn_indexer}">`);
	$('#pgn-history').append(
		`<p class="identifier${pgn_indexer} none">${text}</p>`);
	pgn.forEach((entry) => {
		if (entry.match(/^\d+/)){
			$('#'+pgn_indexer).append(`<span>${entry} `);
		} else {
			$('#'+pgn_indexer).append(
				`<a id="identifier${pgn_indexer}-${move_counter}" 
				class="pgn-select">${entry} </a></span>`);
			move_counter += 1;
		}
	});
	$('#pgn-history').append('</p>');
	$('.pgn_index').removeClass('pgn_index');
	$(`#identifier${pgn_indexer}-0`).addClass('pgn_index');
	identifier = `identifier${pgn_indexer}-0`;
	pgn_indexer += 1;
}

function chessInfo(title='', category='', subcategory='', text=''){
	$('#title').html(title);
	$('#category').html(category);
	$('#subcategory').html(subcategory);
	$('#text').html(text);
}

/*----- Chess Ajax Calls -----*/
function ajaxData(slug, name) {
	// Makes ajax call to chess api url to retrieve JSON data
	$.ajax(root+'chess/api/'+slug,
		{
			dataType: 'json',
			timeout: 1000000,
			success: function (data, status, xhr) {
				// Passes data, name, and type to chessData function
				chessData(slug, data, name);
			},
			error: function (jqXhr, textStatus, errorMessage) {
				console.log('Error: ' + errorMessage);
			}
		});
}

// Chess Data Function
function chessData(slug, data, name) {
	// Appends Chess Data to PGN List Section
	$('#pgn-list').html('');
	$('#category').html();
	var chess_data = data[name];
	let indexer = 1;

	const aTagRe = /<\w*>/g;
	const ecoTagRe = /(\w\d{2}-\w\d{2})/;
	$('#category').html(
		$(`#${name}`).html().replace(aTagRe, ' ').trim().replace(ecoTagRe, "$&:"));

	$.each(chess_data, function(entry) {
		$('#pgn-list').append(`<p>[${indexer}]</p>`);
		let id = chess_data[entry]['id'];
		let eco_name = chess_data[entry]['eco'];
		let op_name = chess_data[entry]['name'];
		let secondary_name = chess_data[entry]['secondaryName'];
		let pgn = chess_data[entry]['pgn'];

		if (slug == 'mco-1') {
			$('#category').html(op_name)
			let eco_pgn = chess_data[entry]['eco_pgn'];
			$('#pgn-list').append(
				`<p><span id=${eco_pgn} class="eco-text">${eco_name}</span></p>`);
			$('#pgn-list').append(`<p>${op_name}</p>`);
			$('#pgn-list').append(`<p>${secondary_name}</p>`);
			$('#pgn-list').append(
				`<p><a id="${indexer}-${op_name}" class="pgn-text">${pgn}</a></p>`);
		} else if (slug == 'eco') {
			$('#pgn-list').append(`<p>${eco_name}</p>`);
			$('#pgn-list').append(`<p>${op_name}</p>`);
			$('#pgn-list').append(`<p>${pgn}</p>`);
			$('#pgn-list').append(
				`<p><a id="${indexer}-${op_name}" class="pgn-text">${secondary_name}</a></p>`);
		}
		//$('#pgn-list').append(`<p>${op_name}</p>`);
		//$('#pgn-list').append(`<p>${secondary_name}</p>`);
		//$('#pgn-list').append(
			//`<p><a id="${indexer}-${op_name}" class="pgn-text">${pgn}</a></p>`);
		$('#pgn-list').append('<br />');
		indexer += 1;
	});
	$('#pgn-list').scrollTop(0);
}

// Closes Sidebar
function chessSidebar(){
	$("#sidebar").removeClass("sidebar-width");
}

/*----- Eco -----*/
var eco_names = ['flank', 'semi', 'open', 'closed', 'indian']

for (let i = 0; i < eco_names.length; i++) {
	$(document).on('click', `#${eco_names[i]}`, function(e) {
		e.preventDefault();
		$('#title').html('Encyclopedia of Chess Openings');
		ajaxData('eco', eco_names[i]);
		chessSidebar();
	});
}

/*----- MCO-1 -----*/
var opening_names = ["birds", "bishops", "caro-kann", "center", "center-counter", "danish", "english", "evans", "evans-declined", "fianchetto", "four-knights", "french", "giuco", "greco-counter", "kings", "kings-declined", "max-lange", "miscellaneous", "petroff", "philidor", "ponziani", "queens-gambit", "queens-knight", "queens-pawn", "ruy-lopez", "scotch", "sicilian", "three-knights", "two-knights", "vienna"]

for (let i = 0; i < opening_names.length; i++) {
	$(document).on('click', "#"+opening_names[i], function(e) {
		e.preventDefault();
		$('#title').html('Modern Chess Openings (Ed. 1, 1913)');
		ajaxData('mco-1', opening_names[i]);
		chessSidebar();
	});
}

let pgn_history_list = [];
/*----- PGN -----*/
$(document).on("click", '.pgn-text', function() {
	if (!pgn_history_list.includes($(this).attr('id'))) {
		pgn_history_list.push($(this).attr('id'));
		pgn($(this).html(), $(this).attr('id'));
	}
});

$(document).on("click", '.pgn-text', function() {
	if (!pgn_history_list.includes($(this).attr('id'))) {
		pgn_history_list.push($(this).attr('id'));
	}
});

/*----- Clear Divs ----- */
$('#clear').on("click", function() {
	pgn_history_list = [];
	$('#pgn-history').html('');
});

$('#hide').on("click", function() {
	$('#menu-header').html('');
	$('#menu-div').html('');
});

/*----- Copy FEN -----*/
$(document).on('click', '#fen', function() {
	let $temp = $("<input>");
	$("body").append($temp);
	$temp.val($(this).html()).select();
	document.execCommand("copy");
	$temp.remove();
	$('.flash-visibility').css({visibility: 'visible'});
	$('#flash-text').html('Copied FEN String to clipboard!');
	setTimeout(function() {
		$('.flash-visibility').css({
			visibility: 'hidden'
		});
	}, 2500);
});

export {identifier as pgn_index};
