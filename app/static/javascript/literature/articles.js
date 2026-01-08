var root = window.location.protocol + "//" + window.location.host + "/";

$(".index").on('click', function () {
	let page_number = $(this).attr('id').split('-');
	window.location.href = root + `literature?page=${page_number[1]}`;
});
