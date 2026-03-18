import time

import pyautogui as gui


def capture_position():
    time.sleep(3)
    print(gui.position())
    gui.click(1245, 1052)
