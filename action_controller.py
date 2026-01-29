import os
import time
import pyautogui

class ActionController:
    def __init__(self):
        self.last_action = 0
        self.cooldown = 1.2  # seconds

    def _ready(self):
        now = time.time()
        if now - self.last_action > self.cooldown:
            self.last_action = now
            return True
        return False

    def volume_up(self):
        pyautogui.press("volumeup")

    def volume_down(self):
        pyautogui.press("volumedown")

    def open_settings(self):
        if self._ready():
            os.system("start ms-settings:")

    def show_desktop(self):
        if self._ready():
            pyautogui.hotkey("win", "d")

    def screenshot(self):
        if self._ready():
            pyautogui.hotkey("win", "prtsc")
