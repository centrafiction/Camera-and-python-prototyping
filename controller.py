import vgamepad as vg

gamepad = vg.VDS4Gamepad()

def press_cross():
    gamepad.press_button(
        button=vg.DS4_BUTTONS.DS4_BUTTON_CROSS
    )
    gamepad.update()
def release_cross():
    gamepad.release_button(
        button=vg.DS4_BUTTONS.DS4_BUTTON_CROSS
    )
    gamepad.update()