import tkinter as tk
import tkinter.ttk as ttk
#from PIL import Image, ImageTk  # pip install pillow

#import pyautogui as pag # pip install pyautogui
from pynput import keyboard, mouse  # pip install pynput
import threading as thr
import time


class Clicker:
    __buttons = [mouse.Button.left, mouse.Button.middle, mouse.Button.right]
    def __init__(self):
        self.is_clicking = False
        self.__controller = mouse.Controller()

        self.mouse_button = 0

        self.click_interval = 1000
        self.click_duration = 1000

        self.click_count = -1

        self.click_location = None

    def start_clicker(self):
        self.is_clicking = True
        thr.Thread(target=self.__clicker, name="Clicker Thread").start()

    def stop_clicker(self):
        self.is_clicking = False

    def __clicker(self):
        dur = self.click_duration / 1000
        itv = self.click_interval / 1000
        count = 0
        while self.is_clicking and (self.click_count == -1 or count < self.click_count):
            #pag.mouseDown(self.click_location[0],
            #              self.click_location[1],
            #              self.mouse_button)
            if self.click_location is not None: self.__controller.position = self.click_location
            self.__controller.press(Clicker.__buttons[self.mouse_button])
            time.sleep(dur)
            #pag.mouseUp(self.click_location[0],
            #            self.click_location[1],
            #            self.mouse_button)
            self.__controller.release(Clicker.__buttons[self.mouse_button])
            count+=1
            time.sleep(itv)
        self.is_clicking = False


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.protocol("WM_DELETE_WINDOW", self.__destroy)

        self.title("Break Auto Clicker")

        self.help_image = tk.PhotoImage(file="assets/help_img.png")

        self.clicker = Clicker()
        self.klstnr = keyboard.Listener(on_press=self.__press)
        self.klstnr.start()
        self.binding = False
        self._bind = keyboard.Key.f6

        self.settings_frame = ttk.Labelframe(self, text="Settings")

        self.mbc_label = ttk.Label(self.settings_frame, text="Mouse button:")
        self.mbc_label.grid(row=0, column=0, padx=(0, 20), sticky="w")
        self.mbc_values = ["Left", "Middle", "Right"]
        self.mouse_button_choice = ttk.Combobox(self.settings_frame,
                                                values=self.mbc_values,
                                                width=10, state="readonly")
        self.mouse_button_choice.current(0)
        #self.mouse_button_choice.bind("<<ComboboxSelected>>", self.__mbc_value_reader)
        self.mouse_button_choice.grid(row=0, column=1, sticky="e")

        self.itv_label = ttk.Label(self.settings_frame, text="Click interval(ms):")
        self.itv_label.grid(row=1, column=0, padx=(0, 20), sticky="w")
        self.itv_entry = ttk.Entry(self.settings_frame, validate="key",
                                   width=13, justify="right")
        itv_vcmd = (self.itv_entry.register(self.__num_entry_validate), "%P")
        self.itv_entry.config(validatecommand=itv_vcmd)
        self.itv_entry.insert(0, "1000")
        self.itv_entry.grid(row=1, column=1, sticky="e")

        self.dur_label = ttk.Label(self.settings_frame, text="Click duration(ms):")
        self.dur_label.grid(row=2, column=0, padx=(0, 20), sticky="w")
        self.dur_entry = ttk.Entry(self.settings_frame, validate="key",
                                    width=13, justify="right")
        dur_vcmd = (self.dur_entry.register(self.__num_entry_validate), "%P")
        self.dur_entry.config(validatecommand=dur_vcmd)
        self.dur_entry.insert(0, "1000")
        self.dur_entry.grid(row=2, column=1, sticky="e")

        self.settings_frame.grid(padx=10, pady=10, row=0, column=0, columnspan=1, sticky="nsew")

        self.bind_button = ttk.Button(self, text="Bind start/stop button (F6)", command=self.__start_binding)
        self.bind_button.grid(row=1, column=0, sticky="nsew")

        self.help_img = ttk.Label(self, image=self.help_image)
        self.help_img.grid(row=2, column=0, sticky="nsew")

        self.after(10, self.__update_title)
        self.mainloop()
        #while True:
        #    self.title("Break Auto Clicker" + (" - Clicking" if self.clicker.is_clicking else ""))
        #    self.update()

    #def __mbc_value_reader(self, e):
    #    self.clicker.mouse_button = self.mbc_values.index(self.mouse_button_choice.get())

    def __num_entry_validate(self, c):
        return c=="" or c.isdigit()

    def __press(self, key):
        #print(self.__key2str(key).upper(), self.binding)
        if self.binding:
            self._bind = key
            self.binding = False
            self.bind_button.config(text=f"Bind start/stop button ({self.__key2str(key).upper()})")
        else:
            if key == self._bind:
                #print(self.clicker.is_clicking)
                if self.clicker.is_clicking:
                    #print("Stop")
                    self.clicker.stop_clicker()
                else:
                    #print("Start")
                    self.clicker.click_interval = int(self.itv_entry.get() or "0")
                    self.clicker.click_duration = int(self.dur_entry.get() or "0")
                    self.clicker.mouse_button = self.mbc_values.index(self.mouse_button_choice.get())
                    self.clicker.start_clicker()

    def __start_binding(self):
        self.binding = True
        self.bind_button.config(text="Press any key...")        
    
    def __key2str(self, key):
        if isinstance(key, keyboard.KeyCode):
            return key.char if key.char else key.name
        else:
            return key.name

    def __update_title(self):
        self.title("Break Auto Clicker" + (" - Clicking" if self.clicker.is_clicking else ""))
        self.after(10, self.__update_title)

    def __destroy(self):
        self.klstnr.stop()
        self.clicker.stop_clicker()
        super().destroy()


if __name__ == "__main__":
    App()
