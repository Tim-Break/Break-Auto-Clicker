import tkinter as tk
import tkinter.ttk as ttk
import tkinter.messagebox as msb

from pynput import keyboard, mouse  # pip install pynput
import threading as thr
import time, webbrowser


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


class Clicker:
    def __init__(self):
        self.is_clicking = False
        self.__mouse_controller = mouse.Controller()
        self.__keyboard_controller = keyboard.Controller()

        #self.mouse_button = 0
        self.button = mouse.Button.left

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
        # TODO: implement ±
        if isinstance(self.button, mouse.Button):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                if self.click_location is not None: self.__mouse_controller.position = self.click_location
                self.__mouse_controller.press(self.button)
                time.sleep(dur)
                self.__mouse_controller.release(self.button)
                count+=1
                time.sleep(itv)
        elif isinstance(self.button, keyboard.Key) or isinstance(self.button, keyboard.KeyCode):
            while self.is_clicking and (self.click_count == -1 or count < self.click_count):
                self.__keyboard_controller.press(self.button)
                time.sleep(dur)
                self.__keyboard_controller.release(self.button)
                count+=1
                time.sleep(itv)
        
        self.is_clicking = False


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.protocol("WM_DELETE_WINDOW", self.destroy)

        self.title("Break Auto Clicker")
        self.resizable(False, False)

        self.help_image = tk.PhotoImage(file="assets/help-img-adjusted.png")
        self.n_icon_16 = tk.PhotoImage(file="assets/icon-normal-16.png")
        self.n_icon_32 = tk.PhotoImage(file="assets/icon-normal-32.png")
        self.n_icon_64 = tk.PhotoImage(file="assets/icon-normal-64.png")
        self.c_icon_16 = tk.PhotoImage(file="assets/icon-clicking-16.png")
        self.c_icon_32 = tk.PhotoImage(file="assets/icon-clicking-32.png")
        self.c_icon_64 = tk.PhotoImage(file="assets/icon-clicking-64.png")

        self.iconphoto(True, self.n_icon_16, self.n_icon_32, self.n_icon_64)
        self.is_iconNtitle_clicking = False

        self.clicker = Clicker()
        self.klstnr = keyboard.Listener(on_press=self.press)
        self.klstnr.start()
        self.mlstnr = mouse.Listener(on_click=self.click)
        self.mlstnr.start()
        self.binding = 0
        self._bind = keyboard.Key.f6

        self.settings_frame = ttk.Labelframe(self, text="Settings")

        self.bc_label = ttk.Label(self.settings_frame, text="Button:")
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
        self.itv_entry.grid(row=1, column=1, sticky="nsew")

        self.dur_label = ttk.Label(self.settings_frame, text="Click duration (ms):")
        self.dur_label.grid(row=2, column=0, padx=(0, 20), sticky="w")
        self.dur_entry = ttk.Entry(self.settings_frame, validate="key", justify="center")
        dur_vcmd = (self.dur_entry.register(self.num_entry_validate), "%P")
        self.dur_entry.config(validatecommand=dur_vcmd)
        self.dur_entry.insert(0, "1000")
        self.dur_entry.grid(row=2, column=1, sticky="nsew")

        self.itv_var_label = ttk.Label(self.settings_frame, text="±")
        self.itv_var_label.grid(row=1, column=2, sticky="nsew")
        self.itv_var_entry = ttk.Entry(self.settings_frame, validate="key", justify="center")
        itv_var_vcmd = (self.itv_var_entry.register(self.num_entry_validate), "%P")
        self.itv_var_entry.config(validatecommand=itv_var_vcmd)
        self.itv_var_entry.insert(0, "0")
        self.itv_var_entry.grid(row=1, column=3, sticky="nsew")

        self.dur_var_label = ttk.Label(self.settings_frame, text="±")
        self.dur_var_label.grid(row=2, column=2, sticky="nsew")
        self.dur_var_entry = ttk.Entry(self.settings_frame, validate="key", justify="center")
        dur_var_vcmd = (self.dur_entry.register(self.num_entry_validate), "%P")
        self.dur_var_entry.config(validatecommand=dur_var_vcmd)
        self.dur_var_entry.insert(0, "0")
        self.dur_var_entry.grid(row=2, column=3, sticky="nsew")

        self.settings_frame.grid(row=0, column=0, sticky="nsew")

        self.bind_button = ttk.Button(self, text="Bind start/stop key (F6)",
                                      command=self.start_binding)
        self.bind_button.grid(row=1, column=0, sticky="nsew")

        self.help_img = ttk.Label(self, image=self.help_image)
        self.help_img.grid(row=2, column=0, sticky="nsew")

        self.author_lbl = ttk.Label(self, text="Created by Tim Break",
                                    justify="center", anchor="center")
        self.author_lbl.grid(row=3, column=0, sticky="nsew")

        self.github_link_lbl = tk.Label(self, text="View on GitHub",
                                        justify="center", anchor="center",
                                        fg="#0000EE",
                                        font=("Arial", 10, "underline"),
                                        cursor="hand2")
        self.github_link_lbl.bind("<Button-1>", self.open_github_link)
        self.github_link_lbl.grid(row=4, column=0, sticky="nsew")

        self.license_lbl = tk.Label(self, text="License", justify="center", anchor="center",
                                     fg="#0000EE",
                                     font=("Arial", 10, "underline"),
                                     cursor="hand2")
        self.license_lbl.bind("<Button-1>", self.show_license)
        self.license_lbl.grid(row=5, column=0, sticky="nsew")

        self.after(10, self.update_title)
        self.mainloop()

    def num_entry_validate(self, c):
        return c=="" or c.isdigit()

    def press(self, key):
        if self.binding == 1:
            self._bind = key
            self.binding = 0
            self.bind_button.config(text=f"Bind start/stop key ({self.__key2str(key).upper()})")
            self.__set_widgets_state("normal")
        elif self.binding == 2:
            self.clicker.button = key
            self.binding = 0
            self.bc_button.config(text=f"Choose key/button ({self.__key2str(key).upper()})")
            self.__set_widgets_state("normal")
        else:
            if key == self._bind:
                if self.clicker.is_clicking:
                    self.clicker.stop_clicker()
                else:
                    self.clicker.click_interval = int(self.itv_entry.get() or "0")
                    self.clicker.click_duration = int(self.dur_entry.get() or "0")
                    self.clicker.start_clicker()

    def click(self, i1, i2, button, pressed):
        if pressed: return
        if self.binding == 2:
            self.clicker.button = button
            self.binding = 0
            self.bc_button.config(text=f"Choose key/button ({self.__button2str(button)})")
            self.__set_widgets_state("normal")
        else:
            if button == self._bind:
                if self.clicker.is_clicking:
                    self.clicker.stop_clicker()
                else:
                    self.clicker.click_interval = int(self.itv_entry.get() or "0")
                    self.clicker.click_duration = int(self.dur_entry.get() or "0")
                    self.clicker.start_clicker()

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
            print(hasattr(key, "name"))
            if key.char:
                return key.char
            if hasattr(key, "name"):
                return key.name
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
        self.after(10, self.update_title)

    def open_github_link(self, e):
        if not webbrowser.open("https://github.com/Tim-Break/Break-Auto-Clicker"):
            msb.showerror("Unable to open link", "Something went wrong. Try open this link manually\nhttps://github.com/Tim-Break/Break-Auto-Clicker")

    def show_license(self, e):
        msb.showinfo("License", LICENSE)

    def destroy(self):
        self.klstnr.stop()
        self.mlstnr.stop()
        self.clicker.stop_clicker()
        super().destroy()


if __name__ == "__main__":
    App()
