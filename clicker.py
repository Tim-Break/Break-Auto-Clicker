import tkinter as tk
import tkinter.ttk as ttk

import pyautogui as pag # pip install pyautogui
import threading as thr
import time


class Clicker:
    def __init__(self):
        self.__is_clicking = False

        self.mouse_button = 0

        self.click_interval = 1000
        self.click_duration = 1000

        self.click_count = -1

        self.click_location = (None, None)

    def start_clicker(self):
        self.__is_clicking = True
        thr.Thread(target=self.__clicker(), name="Clicker Thread").start()

    def stop_clicker(self):
        self.__is_clicking = False

    def __clicker(self):
        dur = self.click_duration / 1000
        itv = self.click_interval / 1000
        count = 0
        while self.__is_clicking and (self.click_count == -1 or count < self.click_count):
            pag.mouseDown(self.click_location[0],
                          self.click_location[1],
                          self.mouse_button)
            time.sleep(dur)
            pag.mouseUp(self.click_location[0],
                        self.click_location[1],
                        self.mouse_button)
            time.sleep(itv)
        self.__is_clicking = False


class App(tk.Tk):
    def __init__(self):
        super().__init__()
