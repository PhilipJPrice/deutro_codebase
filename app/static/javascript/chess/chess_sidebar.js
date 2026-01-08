// Chess Sidebar Elements
let sidebar_elements = ['ECO', 'MCO-1'];

// ECO Elements
let eco_elements = {
	'flank': ['A00-A99', 'Flank Openings'], 
	'semi': ['B00-B99', 'Semi-Open Games Excluding the French Defense'], 
	'open': ['C00-C99', 'Open Games and the French Defense'], 
	'closed': ['D00-D99', 'Closed Games and Semi-Closed Games'], 
	'indian': ['E00-E99', 'Indian Defenses'],
}

// MCO-1 Elements
let mco1_elements = {
	"birds": ["Bird's Opening"],
  "bishops": ["Bishop's Opening"], 
  "caro-kann": ["Caro-Kann Opening"], 
  "center": ["Center Opening"], 
  "center-counter": ["Center Counter Opening"],
  "danish": ["Danish Gambit Opening"], 
  "english": ["English Opening"], 
  "evans": ["Evan's Gambit Opening"],
	"evans-declined": ["Evan's Gambit Declined Opening"], 
  "fianchetto": ["Fianchetto Defense Opening"], 
  "four-knights": ["Four Knight's Opening"],
  "french": ["French Defense Opening"], 
  "giuco": ["Giuco Piano Opening"], 
  "greco-counter": ["Greco Counter Gambit Opening"],
  "kings": ["King's Gambit Opening"],
  "kings-declined": ["King's Gambit Declined Opening"], 
  "max-lange": ["Max Lange Opening"], 
  "miscellaneous": ["Miscellaneous Opening"], 
  "petroff": ["Petroff's Opening Defense"],
  "philidor": ["Philidor's Opening Defense"], 
  "ponziani": ["Ponziani's Opening"],
  "queens-gambit": ["Queen's Gambit Opening"], 
  "queens-knight": ["Queen's Knight Defense Opening"], 
  "queens-pawn": ["Queen's Pawn Opening"],
  "ruy-lopez": ["Ruy Lopez Opening"], 
  "scotch": ["Scotch Opening"], 
	"sicilian": ["Sicilian Defense Opening"],
	"three-knights": ["Three Knight's Game Opening"], 
  "two-knights": ["Two Knight's Defense Opening"], 
  "vienna": ["Vienna Game Opening"],
}

// Menu and Sub-Menu Click Function
$('#sidebar-icon').on('click', function() {
	// Toggle sidebar-width class
	$('#sidebar').toggleClass('sidebar-width');

	// Create sidebar elements li elements
	sidebar(sidebar_elements);

	// Click function to append sub-menu elements to menu
	for (let i = 0; i < sidebar_elements.length; i++) {
		$('#'+sidebar_elements[i]).on('click', function() {
			if (i == 0) {
				subSidebar(sidebar_elements[i], eco_elements);
			} else if (i == 1) {
				subSidebar(sidebar_elements[i], mco1_elements);
			}
		})
	};
});

// Sidebar Menu Function (elements parameter is a list)
function sidebar(elements) {
	// Clear ul HTML
	$('#sidebar-ul').html('');

	// Declare variables for HTML String
	let first = '<li class="sb-li" id="';
	let second = '"><a class="sb-text">';
	let third = '</a></li><ul class="sub-menu" id="';
	let fourth = '-sub-menu"></ul>';

	// Append list elements from function paramter to sidebar-ul HTML
	for (let i = 0; i < elements.length; i++){
		$('#sidebar-ul').append(first+elements[i]+second+elements[i]+third+elements[i]+fourth);
	}
};

// Sidebar Submenu Function
function subSidebar(id, elements){
	// Clear Sub-Menu HTML
	$('#'+id+'-sub-menu').html('');

	// Declare variables for HTML String
	let first = '<li class="sub-li" id="';
	let second = '"><a>';
	let third = '</a></li>';

	// Declare default variable for height
	let height = 0;

	// Loop through elements, calculating height from element[key][index] and 
	// appending HTML string to Sub-Menu
	for (var key in elements) {
		if (elements[key].length == 2) {
			// ECO Menu Elements
			// 33 characters across + 1 to avoid Math.ceil() overflow
			// 1.5 rem per line
			height += 1+(Math.ceil(elements[key][1].length/34));
			$('#'+id+'-sub-menu').append(
				`<li class="sub-li" id=${key}>
					<a>${elements[key][0]}<br />${elements[key][1]}</a>
				</li>`)
					//first+key+second+elements[key][0]+'<br />'+elements[key][1]+third);
		} else if (elements[key].length == 1) {
			// MCO1 Menu Elements
			height += (Math.ceil(elements[key][0].length/34));
			$('#'+id+'-sub-menu').append(
				first+key+second+elements[key][0]+third);
		}
	}

	// Declare variables for Sub-Menu to toggle height
	// and toggle the height of Sub-Menu when clicked
	let sub_menu = $('#'+id+'-sub-menu');
	let menu_height = $('#'+id+'-sub-menu').css('height');
	if (menu_height.substring(0, menu_height.length - 2) > 0){
		sub_menu.css('height', '0');
	} else {
		sub_menu.css('height', height*1.51+'rem');
	}
}

// Toggle sidebar-width class if clicked outside of sidebar and sidebar-icon elements
window.addEventListener('click', function(e){
	if (!document.getElementById('sidebar').contains(e.target) &&
	!document.getElementById('sidebar-icon').contains(e.target) ) {
		document.getElementById('sidebar').classList.remove('sidebar-width');
	}
});
