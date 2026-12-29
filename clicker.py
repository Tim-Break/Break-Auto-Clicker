import tkinter as tk
import tkinter.ttk as ttk
import tkinter.messagebox as msb

from pynput import keyboard, mouse  # pip install pynput
import threading as thr
import time, webbrowser, requests   # pip install requests
import random as rnd


GITHUB_URL = "https://github.com/Tim-Break/Break-Auto-Clicker"
RELEASES_URL = "https://github.com/Tim-Break/Break-Auto-Clicker/releases"
VERSION_URL = "https://raw.githubusercontent.com/Tim-Break/Break-Auto-Clicker/main/api-data/version.txt"
LICENSE = """MIT License

Copyright (c) 2026 Tim Break

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

VERSION = (0, "0.0.0")


class Clicker:
    def __init__(self):
        self.is_clicking = False
        self.__mouse_controller = mouse.Controller()
        self.__keyboard_controller = keyboard.Controller()

        #self.mouse_button = 0
        self.button = mouse.Button.left

        self.click_interval = 1000
        self.click_duration = 1000
        self.interval_variation = 0
        self.duration_variation = 0
        self.click_count = -1
        self.click_location = None

        self.idx = 0

        self.seedd = rnd.randint(1, 100000)
        self.seedi = rnd.randint(1, 100000)

        self.__stop_event = thr.Event()

    def start_clicker(self):
        if self.is_clicking: return
        self.__stop_event.clear()
        self.is_clicking = True
        thr.Thread(target=self.__clicker, name="Clicker Thread", daemon=True).start()

    def stop_clicker(self):
        self.__stop_event.set()
        self.is_clicking = False

    def __hash(self, seed):
        h = self.idx * 324611982475 + seed * 3471233858 + 123473642
        h ^= h << 12
        h *= 1247187
        h ^= h << 14
        h *= 8936232

        self.idx+=1

        return (h & 0xffff) / 32767.5 - 1

    def __clicker(self):
        if self.click_duration == 0:
            if self.click_interval == 0:
                if self.duration_variation == 0:
                    if self.interval_variation == 0:
                        self.__clicker0000()
                    else:
                        self.__clicker0001()
                else:
                    if self.interval_variation == 0:
                        self.__clicker0010()
                    else:
                        self.__clicker0011()
            else:
                if self.duration_variation == 0:
                    if self.interval_variation == 0:
                        self.__clicker0100()
                    else:
                        self.__clicker0101()
                else:
                    if self.interval_variation == 0:
                        self.__clicker0110()
                    else:
                        self.__clicker0111()
        else:
            if self.click_interval == 0:
                if self.duration_variation == 0:
                    if self.interval_variation == 0:
                        self.__clicker1000()
                    else:
                        self.__clicker1001()
                else:
                    if self.interval_variation == 0:
                        self.__clicker1010()
                    else:
                        self.__clicker1011()
            else:
                if self.duration_variation == 0:
                    if self.interval_variation == 0:
                        self.__clicker1100()
                    else:
                        self.__clicker1101()
                else:
                    if self.interval_variation == 0:
                        self.__clicker1110()
                    else:
                        self.__clicker1111()
        print("Done")
        if isinstance(self.button, mouse.Button):
            self.__mouse_controller.release(self.button)
        elif isinstance(self.button, keyboard.Key) or isinstance(self.button, keyboard.KeyCode):
            self.__keyboard_controller.release(self.button)
        self.is_clicking = False

    def __clamp_positive(self, x):
        return max(0, x)

    # for optimization
    # __clicker[click_duration==0][click_interval==0][duration_variation==0][interval_variation==0]
    def __clicker0000(self):
        count = 0
        if isinstance(self.button, mouse.Button):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                if self.click_location is not None: self.__mouse_controller.position = self.click_location
                self.__mouse_controller.press(self.button)
                self.__mouse_controller.release(self.button)
                count+=1
        elif isinstance(self.button, keyboard.Key) or isinstance(self.button, keyboard.KeyCode):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                self.__keyboard_controller.press(self.button)
                self.__keyboard_controller.release(self.button)
                count+=1

    def __clicker0001(self):
        itv_var = self.interval_variation / 1000
        count = 0
        if isinstance(self.button, mouse.Button):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                if self.click_location is not None: self.__mouse_controller.position = self.click_location
                self.__mouse_controller.press(self.button)
                self.__mouse_controller.release(self.button)
                count+=1
                if self.__stop_event.wait(abs(itv_var * self.__hash(self.seedi))):
                    break
        elif isinstance(self.button, keyboard.Key) or isinstance(self.button, keyboard.KeyCode):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                self.__keyboard_controller.press(self.button)
                self.__keyboard_controller.release(self.button)
                count+=1
                if self.__stop_event.wait(abs(itv_var * self.__hash(self.seedi))):
                    break

    def __clicker0010(self):
        dur_var = self.duration_variation / 1000
        count = 0
        if isinstance(self.button, mouse.Button):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                if self.click_location is not None: self.__mouse_controller.position = self.click_location
                self.__mouse_controller.press(self.button)
                if self.__stop_event.wait(abs(dur_var * self.__hash(self.seedd))):
                    break
                self.__mouse_controller.release(self.button)
                count+=1
        elif isinstance(self.button, keyboard.Key) or isinstance(self.button, keyboard.KeyCode):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                self.__keyboard_controller.press(self.button)
                if self.__stop_event.wait(abs(dur_var * self.__hash(self.seedd))):
                    break
                self.__keyboard_controller.release(self.button)
                count+=1

    def __clicker0011(self):
        dur_var = self.duration_variation / 1000
        itv_var = self.interval_variation / 1000
        count = 0
        if isinstance(self.button, mouse.Button):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                if self.click_location is not None: self.__mouse_controller.position = self.click_location
                self.__mouse_controller.press(self.button)
                if self.__stop_event.wait(abs(dur_var * self.__hash(self.seedd))):
                    break
                self.__mouse_controller.release(self.button)
                count+=1
                if self.__stop_event.wait(abs(itv_var * self.__hash(self.seedi))):
                    break
        elif isinstance(self.button, keyboard.Key) or isinstance(self.button, keyboard.KeyCode):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                self.__keyboard_controller.press(self.button)
                if self.__stop_event.wait(abs(dur_var * self.__hash(self.seedd))):
                    break
                self.__keyboard_controller.release(self.button)
                count+=1
                if self.__stop_event.wait(abs(itv_var * self.__hash(self.seedi))):
                    break

    def __clicker0100(self):
        itv = self.click_interval / 1000
        count = 0
        if isinstance(self.button, mouse.Button):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                if self.click_location is not None: self.__mouse_controller.position = self.click_location
                self.__mouse_controller.press(self.button)
                self.__mouse_controller.release(self.button)
                count+=1
                if self.__stop_event.wait(itv):
                    break
        elif isinstance(self.button, keyboard.Key) or isinstance(self.button, keyboard.KeyCode):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                self.__keyboard_controller.press(self.button)
                self.__keyboard_controller.release(self.button)
                count+=1
                if self.__stop_event.wait(itv):
                    break

    def __clicker0101(self):
        itv = self.click_interval / 1000
        itv_var = self.interval_variation / 1000
        count = 0
        if isinstance(self.button, mouse.Button):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                if self.click_location is not None: self.__mouse_controller.position = self.click_location
                self.__mouse_controller.press(self.button)
                self.__mouse_controller.release(self.button)
                count+=1
                if self.__stop_event.wait(self.__clamp_positive(itv + itv_var * self.__hash(self.seedi))):
                    break
        elif isinstance(self.button, keyboard.Key) or isinstance(self.button, keyboard.KeyCode):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                self.__keyboard_controller.press(self.button)
                self.__keyboard_controller.release(self.button)
                count+=1
                if self.__stop_event.wait(self.__clamp_positive(itv + itv_var * self.__hash(self.seedi))):
                    break

    def __clicker0110(self):
        itv = self.click_interval / 1000
        dur_var = self.duration_variation / 1000
        count = 0
        if isinstance(self.button, mouse.Button):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                if self.click_location is not None: self.__mouse_controller.position = self.click_location
                self.__mouse_controller.press(self.button)
                if self.__stop_event.wait(abs(dur_var * self.__hash(self.seedd))):
                    break
                self.__mouse_controller.release(self.button)
                count+=1
                if self.__stop_event.wait(itv):
                    break
        elif isinstance(self.button, keyboard.Key) or isinstance(self.button, keyboard.KeyCode):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                self.__keyboard_controller.press(self.button)
                if self.__stop_event.wait(abs(dur_var * self.__hash(self.seedd))):
                    break
                self.__keyboard_controller.release(self.button)
                count+=1
                if self.__stop_event.wait(itv):
                    break

    def __clicker0111(self):
        itv = self.click_interval / 1000
        dur_var = self.duration_variation / 1000
        itv_var = self.interval_variation / 1000
        count = 0
        if isinstance(self.button, mouse.Button):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                if self.click_location is not None: self.__mouse_controller.position = self.click_location
                self.__mouse_controller.press(self.button)
                if self.__stop_event.wait(abs(dur_var * self.__hash(self.seedd))):
                    break
                self.__mouse_controller.release(self.button)
                count+=1
                if self.__stop_event.wait(self.__clamp_positive(itv + itv_var * self.__hash(self.seedi))):
                    break
        elif isinstance(self.button, keyboard.Key) or isinstance(self.button, keyboard.KeyCode):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                self.__keyboard_controller.press(self.button)
                if self.__stop_event.wait(abs(dur_var * self.__hash(self.seedd))):
                    break
                self.__keyboard_controller.release(self.button)
                count+=1
                if self.__stop_event.wait(self.__clamp_positive(itv + itv_var * self.__hash(self.seedi))):
                    break

    def __clicker1000(self):
        dur = self.click_duration / 1000
        count = 0
        if isinstance(self.button, mouse.Button):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                if self.click_location is not None: self.__mouse_controller.position = self.click_location
                self.__mouse_controller.press(self.button)
                if self.__stop_event.wait(dur):
                    break
                self.__mouse_controller.release(self.button)
                count+=1
        elif isinstance(self.button, keyboard.Key) or isinstance(self.button, keyboard.KeyCode):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                self.__keyboard_controller.press(self.button)
                if self.__stop_event.wait(dur):
                    break
                self.__keyboard_controller.release(self.button)
                count+=1

    def __clicker1001(self):
        dur = self.click_duration / 1000
        itv_var = self.interval_variation / 1000
        count = 0
        if isinstance(self.button, mouse.Button):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                if self.click_location is not None: self.__mouse_controller.position = self.click_location
                self.__mouse_controller.press(self.button)
                if self.__stop_event.wait(dur):
                    break
                self.__mouse_controller.release(self.button)
                count+=1
                if self.__stop_event.wait(abs(itv_var * self.__hash(self.seedi))):
                    break
        elif isinstance(self.button, keyboard.Key) or isinstance(self.button, keyboard.KeyCode):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                self.__keyboard_controller.press(self.button)
                if self.__stop_event.wait(dur):
                    break
                self.__keyboard_controller.release(self.button)
                count+=1
                if self.__stop_event.wait(abs(itv_var * self.__hash(self.seedi))):
                    break

    def __clicker1010(self):
        dur = self.click_duration / 1000
        dur_var = self.duration_variation / 1000
        count = 0
        if isinstance(self.button, mouse.Button):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                if self.click_location is not None: self.__mouse_controller.position = self.click_location
                self.__mouse_controller.press(self.button)
                if self.__stop_event.wait(self.__clamp_positive(dur + dur_var * self.__hash(self.seedd))):
                    break
                self.__mouse_controller.release(self.button)
                count+=1
        elif isinstance(self.button, keyboard.Key) or isinstance(self.button, keyboard.KeyCode):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                self.__keyboard_controller.press(self.button)
                if self.__stop_event.wait(self.__clamp_positive(dur + dur_var * self.__hash(self.seedd))):
                    break
                self.__keyboard_controller.release(self.button)
                count+=1

    def __clicker1011(self):
        dur = self.click_duration / 1000
        dur_var = self.duration_variation / 1000
        itv_var = self.interval_variation / 1000
        count = 0
        if isinstance(self.button, mouse.Button):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                if self.click_location is not None: self.__mouse_controller.position = self.click_location
                self.__mouse_controller.press(self.button)
                if self.__stop_event.wait(self.__clamp_positive(dur + dur_var * self.__hash(self.seedd))):
                    break
                self.__mouse_controller.release(self.button)
                count+=1
                if self.__stop_event.wait(abs(itv_var * self.__hash(self.seedi))):
                    break
        elif isinstance(self.button, keyboard.Key) or isinstance(self.button, keyboard.KeyCode):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                self.__keyboard_controller.press(self.button)
                if self.__stop_event.wait(self.__clamp_positive(dur + dur_var * self.__hash(self.seedd))):
                    break
                self.__keyboard_controller.release(self.button)
                count+=1
                if self.__stop_event.wait(abs(itv_var * self.__hash(self.seedi))):
                    break

    def __clicker1100(self):
        dur = self.click_duration / 1000
        itv = self.click_interval / 1000
        count = 0
        if isinstance(self.button, mouse.Button):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                if self.click_location is not None: self.__mouse_controller.position = self.click_location
                self.__mouse_controller.press(self.button)
                if self.__stop_event.wait(dur):
                    break
                self.__mouse_controller.release(self.button)
                count+=1
                if self.__stop_event.wait(itv):
                    break
        elif isinstance(self.button, keyboard.Key) or isinstance(self.button, keyboard.KeyCode):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                self.__keyboard_controller.press(self.button)
                if self.__stop_event.wait(dur):
                    break
                self.__keyboard_controller.release(self.button)
                count+=1
                if self.__stop_event.wait(itv):
                    break

    def __clicker1101(self):
        dur = self.click_duration / 1000
        itv = self.click_interval / 1000
        itv_var = self.interval_variation / 1000
        count = 0
        if isinstance(self.button, mouse.Button):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                if self.click_location is not None: self.__mouse_controller.position = self.click_location
                self.__mouse_controller.press(self.button)
                if self.__stop_event.wait(dur):
                    break
                self.__mouse_controller.release(self.button)
                count+=1
                if self.__stop_event.wait(self.__clamp_positive(itv + itv_var * self.__hash(self.seedi))):
                    break
        elif isinstance(self.button, keyboard.Key) or isinstance(self.button, keyboard.KeyCode):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                self.__keyboard_controller.press(self.button)
                if self.__stop_event.wait(dur):
                    break
                self.__keyboard_controller.release(self.button)
                count+=1
                if self.__stop_event.wait(self.__clamp_positive(itv + itv_var * self.__hash(self.seedi))):
                    break

    def __clicker1110(self):
        dur = self.click_duration / 1000
        itv = self.click_interval / 1000
        dur_var = self.duration_variation / 1000
        count = 0
        if isinstance(self.button, mouse.Button):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                if self.click_location is not None: self.__mouse_controller.position = self.click_location
                self.__mouse_controller.press(self.button)
                if self.__stop_event.wait(self.__clamp_positive(dur + dur_var * self.__hash(self.seedd))):
                    break
                self.__mouse_controller.release(self.button)
                count+=1
                if self.__stop_event.wait(itv):
                    break
        elif isinstance(self.button, keyboard.Key) or isinstance(self.button, keyboard.KeyCode):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                self.__keyboard_controller.press(self.button)
                if self.__stop_event.wait(self.__clamp_positive(dur + dur_var * self.__hash(self.seedd))):
                    break
                self.__keyboard_controller.release(self.button)
                count+=1
                if self.__stop_event.wait(itv):
                    break

    def __clicker1111(self):
        dur = self.click_duration / 1000
        itv = self.click_interval / 1000
        dur_var = self.duration_variation / 1000
        itv_var = self.interval_variation / 1000
        count = 0
        if isinstance(self.button, mouse.Button):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                if self.click_location is not None: self.__mouse_controller.position = self.click_location
                self.__mouse_controller.press(self.button)
                if self.__stop_event.wait(self.__clamp_positive(dur + dur_var * self.__hash(self.seedd))):
                    break
                self.__mouse_controller.release(self.button)
                count+=1
                if self.__stop_event.wait(self.__clamp_positive(itv + itv_var * self.__hash(self.seedi))):
                    break
        elif isinstance(self.button, keyboard.Key) or isinstance(self.button, keyboard.KeyCode):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                self.__keyboard_controller.press(self.button)
                if self.__stop_event.wait(self.__clamp_positive(dur + dur_var * self.__hash(self.seedd))):
                    break
                self.__keyboard_controller.release(self.button)
                count+=1
                if self.__stop_event.wait(self.__clamp_positive(itv + itv_var * self.__hash(self.seedi))):
                    break


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.protocol("WM_DELETE_WINDOW", self.destroy_)

        self.title("Break Auto Clicker")
        self.resizable(False, False)

        try:
            self.help_image = tk.PhotoImage(file="assets/help-img-adjusted.png")
            self.n_icon_16 = tk.PhotoImage(file="assets/icon-normal-16.png")
            self.n_icon_32 = tk.PhotoImage(file="assets/icon-normal-32.png")
            self.n_icon_64 = tk.PhotoImage(file="assets/icon-normal-64.png")
            self.c_icon_16 = tk.PhotoImage(file="assets/icon-clicking-16.png")
            self.c_icon_32 = tk.PhotoImage(file="assets/icon-clicking-32.png")
            self.c_icon_64 = tk.PhotoImage(file="assets/icon-clicking-64.png")
        except:
            self.destroy()
            msb.showerror("Fatal error", "Assets cannot be found.")
            self.destroy_()

        self.iconphoto(True, self.n_icon_16, self.n_icon_32, self.n_icon_64)
        self.is_iconNtitle_clicking = False

        self.clicker = Clicker()
        self.klstnr = keyboard.Listener(on_release=self.keyboard_release)
        self.mlstnr = mouse.Listener(on_click=self.mouse_release)
        self.binding = 0
        self._bind = keyboard.Key.f6

        self.latest_version = None

        self.settings_frame = ttk.Labelframe(self, text="Settings")

        self.bc_label = ttk.Label(self.settings_frame, text="Key:")
        self.bc_label.grid(row=0, column=0, padx=(0, 20), sticky="w")
        self.bc_button = ttk.Button(self.settings_frame, text="Choose key/button (MOUSE LEFT)",
                                    width=40, command=self.start_choosing)
        self.bc_button.grid(row=0, column=1, columnspan=3, sticky="nsew")

        self.itv_label = ttk.Label(self.settings_frame, text="Click interval (ms):")
        self.itv_label.grid(row=1, column=0, padx=(0, 20), sticky="w")
        self.itv_entry = ttk.Entry(self.settings_frame, validate="key", justify="center")
        itv_vcmd = (self.itv_entry.register(self.num_entry_validate), "%P")
        self.itv_entry.config(validatecommand=itv_vcmd)
        self.itv_entry.insert(0, "1000")
        self.itv_entry.bind("<FocusOut>", lambda e: self.num_entry_final_validate(self.itv_entry))
        self.itv_entry.grid(row=1, column=1, sticky="nsew")

        self.dur_label = ttk.Label(self.settings_frame, text="Click duration (ms):")
        self.dur_label.grid(row=2, column=0, padx=(0, 20), sticky="w")
        self.dur_entry = ttk.Entry(self.settings_frame, validate="key", justify="center")
        dur_vcmd = (self.dur_entry.register(self.num_entry_validate), "%P")
        self.dur_entry.config(validatecommand=dur_vcmd)
        self.dur_entry.insert(0, "1000")
        self.dur_entry.bind("<FocusOut>", lambda e: self.num_entry_final_validate(self.dur_entry))
        self.dur_entry.grid(row=2, column=1, sticky="nsew")

        self.itv_var_label = ttk.Label(self.settings_frame, text="±")
        self.itv_var_label.grid(row=1, column=2, sticky="nsew")
        self.itv_var_entry = ttk.Entry(self.settings_frame, validate="key", justify="center")
        itv_var_vcmd = (self.itv_var_entry.register(self.num_entry_validate), "%P")
        self.itv_var_entry.config(validatecommand=itv_var_vcmd)
        self.itv_var_entry.insert(0, "0")
        self.itv_var_entry.bind("<FocusOut>", lambda e: self.num_entry_final_validate(self.itv_var_entry))
        self.itv_var_entry.grid(row=1, column=3, sticky="nsew")

        self.dur_var_label = ttk.Label(self.settings_frame, text="±")
        self.dur_var_label.grid(row=2, column=2, sticky="nsew")
        self.dur_var_entry = ttk.Entry(self.settings_frame, validate="key", justify="center")
        dur_var_vcmd = (self.dur_var_entry.register(self.num_entry_validate), "%P")
        self.dur_var_entry.config(validatecommand=dur_var_vcmd)
        self.dur_var_entry.insert(0, "0")
        self.dur_var_entry.bind("<FocusOut>", lambda e: self.num_entry_final_validate(self.dur_var_entry))
        self.dur_var_entry.grid(row=2, column=3, sticky="nsew")

        self.settings_frame.grid(row=0, column=0, sticky="nsew", columnspan=2)

        self.bind_button = ttk.Button(self, text="Bind start/stop key (F6)",
                                      command=self.start_binding)
        self.bind_button.grid(row=1, column=0, sticky="nsew", columnspan=2)

        self.help_img = ttk.Label(self, image=self.help_image)
        self.help_img.grid(row=2, column=0, sticky="nsew", columnspan=2)

        self.author_lbl = ttk.Label(self, text="Created by Tim Break",
                                    justify="center", anchor="center")
        self.author_lbl.grid(row=3, column=0, sticky="nsew", columnspan=2)

        self.github_link_lbl = tk.Label(self, text="View on GitHub",
                                        justify="center", anchor="center",
                                        fg="#0000EE",
                                        font=("Arial", 10, "underline"),
                                        cursor="hand2")
        self.github_link_lbl.bind("<Button-1>", lambda e: self.open_link(GITHUB_URL))
        self.github_link_lbl.grid(row=4, column=0, columnspan=2)

        self.license_lbl = tk.Label(self, text="License", justify="center", anchor="center",
                                     fg="#0000EE",
                                     font=("Arial", 10, "underline"),
                                     cursor="hand2")
        self.license_lbl.bind("<Button-1>", self.show_license)
        self.license_lbl.grid(row=5, column=0, columnspan=2)

        self.ver_lbl = ttk.Label(self, text=f"v{VERSION[1]}",
                                justify="right", anchor="e",
                                font=("Arial", 8))
        self.ver_lbl.grid(row=6, column=1, sticky="e")

        self.update_lbl = tk.Label(self, text="Version -1.-1.-1 available", anchor="w",
                                    fg="#0000EE",
                                    font=("Arial", 8, "underline"),
                                    cursor="hand2")
        self.update_lbl.bind("<Button-1>", lambda e: self.open_link(RELEASES_URL))

        thr.Thread(target=self.check_for_updates, name="Update Thread", daemon=True).start()
        self.after(100, self.check_for_version)
        self.after(50, self.update_title)

        self.klstnr.start()
        self.mlstnr.start()

        self.mainloop()

    def num_entry_validate(self, c):
        return c=="" or c.isdigit()

    def num_entry_final_validate(self, e:ttk.Entry):
        t = e.get()
        if t == "":
            e.insert(0, "0")
        else:
            e.delete(0, "end")
            try:
                t = min(3600000, abs(int(t)))
                e.insert(0, str(t))
            except:
                e.insert(0, "0")

    def keyboard_release(self, key):
        if self.binding == 1:
            self._bind = key
            self.binding = 0
            self.after(0, lambda: self.bind_button.config(text=f"Bind start/stop key ({self.__key2str(key).upper()})"))
            self.after(0, lambda: self.__set_widgets_state("normal"))
        elif self.binding == 2:
            self.clicker.button = key
            self.binding = 0
            self.after(0, lambda: self.bc_button.config(text=f"Choose key/button ({self.__key2str(key).upper()})"))
            self.after(0, lambda: self.__set_widgets_state("normal"))
        else:
            if key == self._bind:
                if self.clicker.is_clicking:
                    self.clicker.stop_clicker()
                else:
                    self.clicker.click_interval = int(self.itv_entry.get() or "0")
                    self.clicker.click_duration = int(self.dur_entry.get() or "0")
                    self.clicker.interval_variation = int(self.itv_var_entry.get() or "0")
                    self.clicker.duration_variation = int(self.dur_var_entry.get() or "0")
                    self.clicker.start_clicker()

    def mouse_release(self, i1, i2, button, pressed):
        if pressed: return
        if self.binding == 2:
            self.clicker.button = button
            self.binding = 0
            self.after(0, lambda: self.bc_button.config(text=f"Choose key/button ({self.__button2str(button)})"))
            self.after(0, lambda: self.__set_widgets_state("normal"))

    def start_binding(self):
        self.binding = 1
        self.bind_button.config(text="Press any key...")
        self.__set_widgets_state("disabled")

    def start_choosing(self):
        self.binding = 2
        self.bc_button.config(text="Press any key/button...")
        self.__set_widgets_state("disabled")
    
    def __key2str(self, key):
        if isinstance(key, keyboard.KeyCode):
            if key.char:
                return key.char
            else:
                return f"KEY #{str(key.vk)}"
        else:
            return key.name

    def __button2str(self, key):
        return f"MOUSE {key.name.upper()}"

    def __set_widgets_state(self, state):
        def apply(w):
            try:
                w.state(["disabled"] if state == "disabled" else ["!disabled"])
            except (AttributeError, tk.TclError):
                try:
                    w.configure(state=state)
                except tk.TclError:
                    pass
            for c in w.winfo_children():
                apply(c)
        for w in self.winfo_children():
            apply(w)

    def update_title(self):
        if self.clicker.is_clicking != self.is_iconNtitle_clicking:
            self.title("Break Auto Clicker" + (" - Clicking" if self.clicker.is_clicking else ""))
            if self.clicker.is_clicking:
                self.iconphoto(True, self.c_icon_16, self.c_icon_32, self.c_icon_64)
            else:
                self.iconphoto(True, self.n_icon_16, self.n_icon_32, self.n_icon_64)
            self.is_iconNtitle_clicking = not self.is_iconNtitle_clicking
        self.after(50, self.update_title)

    def open_link(self, link):
        if not webbrowser.open(link):
            msb.showerror("Unable to open link", f"Something went wrong. Try open this link manually\n{link}")

    def show_license(self, e):
        msb.showinfo("License", LICENSE)

    def check_for_updates(self):
        try:
            r = requests.get(VERSION_URL, timeout=10)
            r.raise_for_status()
            v = r.text.strip().split(" ")
            self.latest_version = (int(v[0]), v[1])
        except Exception as e:
            print(e)
            self.latest_version = (-1,"")

    def check_for_version(self):
        if self.latest_version is None:
            self.after(100, self.check_for_version)
            return
        if VERSION[0] < self.latest_version[0]:
            self.update_lbl.config(text=f"Version {self.latest_version[1]} available")
            self.update_lbl.grid(row=6, column=0, sticky="w")

    def destroy_(self):
        try:
            self.clicker.stop_clicker()
            self.klstnr.stop()
            self.mlstnr.stop()
            c = 0
            while self.klstnr.running and c < 1000:
                time.sleep(0.01)
                c+=1
            c = 0
            while self.mlstnr.running and c < 1000:
                time.sleep(0.01)
                c+=1
            super().destroy()
        except:
            exit()


if __name__ == "__main__":
    App()
