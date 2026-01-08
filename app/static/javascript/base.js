$(document).on('click', '.contact', function() {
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
