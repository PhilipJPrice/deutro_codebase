var root = window.location.protocol + "//" + window.location.host + "/";

var colors_name = ['red', 'orange', 'yellow', 'lightgreen', 'green', 'teal', 'turquoise', 'lightblue', 'blue', 'indigo', 'purple', 'pink'];

function colors(data, name) {
	var color_data = data[name];

	var capitalize_name = name.charAt(0).toUpperCase() + name.slice(1)
	$('#subcategory').html(capitalize_name);

	var looper = 17;
	var count = 0;

	for (let i = looper; i > 0; i--) {
		$('#'+looper).html('');
		for (let i = 0; i < looper; i++) {
			$('#'+looper).append(
			`<td><a id="${color_data[count]}" class="colors" draggable="true"
			ondragstart="drag(event)">
			<div style="background-color: #${color_data[count]};"
			class="circle" title="#${color_data[count]}"></div>`);
			//<span class="tooltiptext">#${color_data[count]}</span></div></a></td>`);
			count++;
		}
		looper--;
	};
}

function RGBToHex(rgb) {
	let rgb_split = rgb.split(',');

	let red = Number(rgb_split[0].substring(4, rgb_split[0].length));
	let green = Number(rgb_split[1]);
	let blue = Number(rgb_split[2].substring(0, rgb_split[2].length-1));

	const rgbToHex = (r, g, b) => [r, g, b]
		.map(x => x.toString(16).toUpperCase().padStart(2, '0')).join('')

  return rgbToHex(red, green, blue);
}

function allowDrop(ev) {
	ev.preventDefault();
}

function drag(ev) {
	ev.dataTransfer.setData("background", ev.target.id);
}

function drop(ev) {
	ev.preventDefault();
	let data = ev.dataTransfer.getData("background");
	if (data.length < 7){
		$(ev.target).css('background-color', '#'+data);
		$('.'+ev.target.id).html('#'+data);
		$('.'+ev.target.id).attr('id', '#'+data);
	}
}

function paletteDrag(ev){
	let background_color = $(ev.target).css('background-color');
	let rgb = RGBToHex(background_color);
	ev.dataTransfer.setData("background", rgb);
}

function addPalettes(num){
	$('#palette').html('');
	for (let i = 0; i < num; i++) {
		$('#palette').append(
		`<div class="palette-grid color-swathe" ondrop="drop(event)" ondragover="allowDrop(event)" id="palette-${i}" draggable="true" ondragstart="paletteDrag(event)"></div>
			<div><a class="colors palette-${i} palette-text"></a></div>`)
	}
}

let num_index = 6;
addPalettes(num_index);

$('#clear').on('click', function() {
	addPalettes(num_index)
});

$('#add').on('click', function() {
	$('#palette').append(
		`<div class="palette-grid color-swathe" ondrop="drop(event)" ondragover="allowDrop(event)" id="palette-${num_index}"></div>
			<div><a class="colors palette-${num_index} palette-text"></a></div>`);
	num_index += 1;
});

$('#delete').on('click', function() {
	if (num_index >= 0){
		num_index -= 1;
		$(`#palette-${num_index}`).remove();
		$(`.palette-${num_index}`).remove();
	}
});

var obj;
$.ajax(root+'design/colors/api/colorways',
	{
		dataType: 'json',
		async: false,
		timeout: 500,
		success: function (data, status, xhr) {
			obj = data
		},
		error: function (jqXhr, textStatus, errorMessage) {
			console.log('Error: ' + errorMessage);
		}
});

var counter = 0;

// Default Load
$(document).ready(function() {
	colors(obj, colors_name[counter]);
});

$(document).on('click', '.colors', function() {
	var $temp = $("<input>");
	$("body").append($temp);
	$temp.val($(this).attr('id')).select();
	document.execCommand("copy");
	$temp.remove();
	var this_id = $(this).attr('id');
	$('.flash-visibility').css({visibility: 'visible'});
	$('#flash-text').html('Copied '+this_id+' to clipboard!');

	setTimeout(function() {
		$('.flash-visibility').css({
			visibility: 'hidden'
		});
	}, 2500);
});

/*----- Prev and Next Buttons -----*/

function scrollColors(type){
	if (type == 'prev' && counter>0) {
		counter--;
		colors(obj, colors_name[counter]);
	} else if (type == 'next' && counter < colors_name.length-1) {
		counter++;
		colors(obj, colors_name[counter]);
	}
}

$(document).on('click', '#prev', function() {
	scrollColors('prev');
});

$(document).on('click', '#next', function() {
	scrollColors('next');
});

/*----- Key Events -----*/
$(document).keydown(function(e){
	if (e.keyCode == 37) {
		scrollColors('prev');
	} else if (e.keyCode == 39) {
		scrollColors('next');
	}
});

$('#title').html('Deutro Design Environment');
$('#category').html('Colors');
$('#right-text').html('Palette');
