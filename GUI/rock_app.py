from copy import error
import tkinter as tk

from tkinter import ttk
from tkinter import messagebox

from add_rock_gui_test import AddRockGUITEST
from delete_rock_gui_test import DeleteRockGUITEST
from rock import Rock
from add_rock_gui import AddRockGUI
from update_rock_gui import UpdateRockGUI
from delete_rock_gui import DeleteRockGUI

class RockApp:

    def __init__(self, database):

        self.database = database


        # =================================================
        # WINDOW
        # =================================================

        self.window = tk.Tk()

        self.window.title("Geology Field Notes")

        self.window.columnconfigure(
            0,
            weight=1
        )


        # Build start page
        self.create_start_page()


# =====================================================
# START PAGE
# =====================================================

    def create_start_page(self):

        title = tk.Label(
            self.window,
            text="GEOLOGY FIELD NOTES",
            font=("Arial", 20, "bold")
        )

        title.grid(
            row=0,
            column=0,
            padx=50,
            pady=(30, 25)
        )


        add_button = tk.Button(
            self.window,
            text="ADD ROCK",
            font=("Arial", 12, "bold"),
            width=25,
            height=2,
            command=self.open_add_rock
        )

        add_button.grid(
            row=1,
            column=0,
            pady=10
        )

#
#        update_button = tk.Button(
#            self.window,
#            text="UPDATE ROCK",
#            font=("Arial", 12, "bold"),
#            width=25,
#            height=2,
#            command=self.open_update_rock
#        )

#        update_button.grid(
#            row=2,
#            column=0,
#            pady=10
#        )
#

        delete_button = tk.Button(
            self.window,
            text="DELETE ROCK",
            font=("Arial", 12, "bold"),
            width=25,
            height=2,
            command=self.open_delete_rock
        )

        delete_button.grid(
            row=2,
            column=0,
            pady=(10, 30)
        )

    def open_add_rock(self):

        AddRockGUITEST(
            self.window,
            self.database
        )


    def open_update_rock(self):

        UpdateRockGUI(
            self.window,
            self.database
        )


    def open_delete_rock(self):

        DeleteRockGUITEST(
            self.window,
            self.database
        )


    def run(self):

        self.window.mainloop()
