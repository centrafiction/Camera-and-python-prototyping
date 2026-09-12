import vgamepad as vg

gamepad = vg.VDS4Gamepad()

def press_cross():
    gamepad.press_button(
        button=vg.DS4_BUTTONS.DS4_BUTTON_CIRCLE
    )
    gamepad.update()
def release_cross():
    gamepad.release_button(
        button=vg.DS4_BUTTONS.DS4_BUTTON_CIRCLE
    )
    gamepad.update()
def press_r1():
    gamepad.press_button(
        button=vg.DS4_BUTTONS.DS4_BUTTON_SHOULDER_RIGHT
    )
    gamepad.update()
def release_r1():
    gamepad.release_button(
        button=vg.DS4_BUTTONS.DS4_BUTTON_SHOULDER_RIGHT
    )
    gamepad.update()
def left_stick_motion(value):
    gamepad.left_joystick(
        x_value=value,
        y_value=0
    )
    gamepad.update()
    
