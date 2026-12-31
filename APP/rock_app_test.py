import customtkinter as ctk

import ui_kit_test as ui
from add_rock_gui_test import AddRockGUITEST
from delete_rock_gui_test import DeleteRockGUITEST


class RockApp:

    def __init__(self, database):
        self.database = database
        self.window = ctk.CTk()
        self.window.title("Geology Field Notes")
        self.window.configure(fg_color=ui.BG)
        self.window.columnconfigure(0, weight=1)
        self.create_start_page()

    def create_start_page(self):
        ui.header(self.window, "Geology Field Notes",
                  "Your rock sample log").grid(
            row=0, column=0, sticky="ew", padx=40, pady=(32, 24))

        ui.button(self.window, "Add rock", self.open_add_rock,
                  width=300, height=52).grid(row=1, column=0, pady=6)

        # To restore updating, uncomment:
        # ui.button(self.window, "Update rock", self.open_update_rock,
        #           width=300, height=52).grid(row=2, column=0, pady=6)

        ui.button(self.window, "Delete rock", self.open_delete_rock, danger=True,
                  width=300, height=52).grid(row=3, column=0, pady=(6, 36))

    def open_add_rock(self):
        AddRockGUITEST(self.window, self.database)

    def open_update_rock(self):
        from update_rock_gui import UpdateRockGUI
        UpdateRockGUI(self.window, self.database)

    def open_delete_rock(self):
        DeleteRockGUITEST(self.window, self.database)

    def run(self):
        self.window.mainloop()
