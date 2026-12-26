import tkinter as tk
import tkinter.ttk as ttk

import pyautogui as pag
import time


class Clicker:
    def __init__(self):
        self.__is_clicking = False

    def start_clicker(self):
        self.__is_clicking = True

    def stop_clicker(self):
        self.__is_clicking = False