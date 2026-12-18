extends Control

const GAME_SCENE := "res://scenes/prototype_level.tscn"

func _ready() -> void:
	_build_menu()

func _build_menu() -> void:
	var background := ColorRect.new()
	background.color = Color("#15171d")
	background.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	add_child(background)

	var center := CenterContainer.new()
	center.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	add_child(center)

	var column := VBoxContainer.new()
	column.custom_minimum_size = Vector2(420, 0)
	column.add_theme_constant_override("separation", 18)
	center.add_child(column)

	var title := Label.new()
	title.text = "THE RICK"
	title.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	title.add_theme_font_size_override("font_size", 52)
	column.add_child(title)

	var subtitle := Label.new()
	subtitle.text = "GODOT PORT · RECOVERY BUILD"
	subtitle.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	subtitle.add_theme_font_size_override("font_size", 16)
	column.add_child(subtitle)

	var start := Button.new()
	start.text = "START PROTOTYPE"
	start.custom_minimum_size = Vector2(0, 58)
	start.pressed.connect(_start_game)
	column.add_child(start)

	var note := Label.new()
	note.text = "Initial port scaffold — original gameplay is being reconstructed."
	note.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	note.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	column.add_child(note)

func _start_game() -> void:
	get_tree().change_scene_to_file(GAME_SCENE)
