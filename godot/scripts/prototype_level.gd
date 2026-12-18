extends Node2D

func _ready() -> void:
	_build_level_ui()

func _draw() -> void:
	draw_rect(Rect2(Vector2(0, 500), Vector2(1280, 220)), Color("#303944"))
	draw_rect(Rect2(Vector2(0, 0), Vector2(1280, 500)), Color("#1b2029"))
	for x in range(0, 1280, 80):
		draw_line(Vector2(x, 500), Vector2(x, 720), Color("#3c4652"), 1.0)

func _build_level_ui() -> void:
	var layer := CanvasLayer.new()
	add_child(layer)
	var back := Button.new()
	back.text = "MENU"
	back.position = Vector2(24, 24)
	back.custom_minimum_size = Vector2(110, 52)
	back.pressed.connect(func(): get_tree().change_scene_to_file("res://scenes/main_menu.tscn"))
	layer.add_child(back)

	var hint := Label.new()
	hint.text = "A / D or ← / → to move · SPACE to jump"
	hint.position = Vector2(24, 88)
	layer.add_child(hint)

	var controls := HBoxContainer.new()
	controls.set_anchors_preset(Control.PRESET_BOTTOM_RIGHT)
	controls.position = Vector2(-330, -105)
	controls.add_theme_constant_override("separation", 12)
	layer.add_child(controls)
	_add_touch_button(controls, "◀", "move_left")
	_add_touch_button(controls, "▶", "move_right")
	_add_touch_button(controls, "JUMP", "jump")

func _add_touch_button(parent: HBoxContainer, caption: String, action: String) -> void:
	var button := Button.new()
	button.text = caption
	button.custom_minimum_size = Vector2(92, 76)
	button.button_down.connect(func(): Input.action_press(action))
	button.button_up.connect(func(): Input.action_release(action))
	parent.add_child(button)
