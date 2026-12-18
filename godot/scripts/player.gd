extends CharacterBody2D

const SPEED := 300.0
const JUMP_VELOCITY := -520.0
var gravity: float = ProjectSettings.get_setting("physics/2d/default_gravity")

func _physics_process(delta: float) -> void:
	if not is_on_floor():
		velocity.y += gravity * delta
	var direction := Input.get_axis("move_left", "move_right")
	velocity.x = direction * SPEED
	if Input.is_action_just_pressed("jump") and is_on_floor():
		velocity.y = JUMP_VELOCITY
	move_and_slide()
	queue_redraw()

func _draw() -> void:
	draw_circle(Vector2.ZERO, 22.0, Color("#75d5a5"))
	draw_circle(Vector2(-7, -4), 3.0, Color("#17221d"))
	draw_circle(Vector2(7, -4), 3.0, Color("#17221d"))
