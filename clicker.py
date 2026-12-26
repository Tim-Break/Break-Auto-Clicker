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

        self.title("Break Auto Clicker")

        self.clicker = Clicker()

        self.settings_frame = ttk.Labelframe(self, text="Settings")

        self.mbc_label = ttk.Label(self.settings_frame, text="Mouse button:")
        self.mbc_label.grid(row=0, column=0, padx=(0, 20), sticky="w")
        self.mbc_values = ["Left", "Middle", "Right"]
        self.mouse_button_choice = ttk.Combobox(self.settings_frame,
                                                values=self.mbc_values,
                                                width=10, state="readonly")
        self.mouse_button_choice.current(0)
        #self.mouse_button_choice.bind("<<ComboboxSelected>>", self.__mbc_value_reader)
        self.mouse_button_choice.grid(row=0, column=1)

        self.itv_label = ttk.Label(self.settings_frame, text="Click interval(ms):")
        self.itv_label.grid(row=1, column=0, padx=(0, 20), sticky="w")
        self.itv_entry = ttk.Entry(self.settings_frame, validate="key",
                                   width=13, justify="right")
        itv_vcmd = (self.itv_entry.register(self.__num_entry_validate), "%P")
        self.itv_entry.config(validatecommand=itv_vcmd)
        self.itv_entry.insert(0, "1000")
        self.itv_entry.grid(row=1, column=1)

        self.dur_label = ttk.Label(self.settings_frame, text="Click duration(ms):")
        self.dur_label.grid(row=2, column=0, padx=(0, 20), sticky="w")
        self.dur_entry = ttk.Entry(self.settings_frame, validate="key",
                                    width=13, justify="right")
        dur_vcmd = (self.dur_entry.register(self.__num_entry_validate), "%P")
        self.dur_entry.config(validatecommand=dur_vcmd)
        self.dur_entry.insert(0, "1000")
        self.dur_entry.grid(row=2, column=1)

        self.settings_frame.grid(padx=10, pady=10, row=0, column=0, columnspan=2)

        

        self.mainloop()

    #def __mbc_value_reader(self, e):
    #    self.clicker.mouse_button = self.mbc_values.index(self.mouse_button_choice.get())

    def __num_entry_validate(self, c):
        return c=="" or c.isdigit()


if __name__ == "__main__":
    App()
