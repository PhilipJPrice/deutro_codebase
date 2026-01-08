$(document).ready(function() {
	$('#summernote').summernote({
		toolbar: [
			['style', ['style', 'bold', 'italic', 'underline', 'clear']],
			['font', ['strikethrough', 'superscript', 'subscript']],
			['fontname', ['fontname']],
			['fontsize', ['fontsize']],
			['fontsizeunit', ['fontsizeunit']],
			['color', ['color']],
			['para', ['ul', 'ol', 'paragraph']],
			['height', ['height']],
			['table', ['table']],
			['insert', ['link', 'picture', 'video']],
			['view', ['fullscreen', 'codeview', 'help']],
			['misc', ['undo', 'redo']],
		],
		height: 320,
		placeholder: 'Initialize text-editor by pressing backspace once to start on first line.',
	});
});

