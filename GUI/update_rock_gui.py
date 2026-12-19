
import tkinter as tk

from tkinter import ttk
from tkinter import messagebox

from rock import Rock


class UpdateRockGUI:

    def __init__(self, parent, database):

        self.database = database

        self.window = tk.Toplevel(parent)

        self.window.title("Update Rock")

        self.window.columnconfigure(
            0,
            weight=1
        )

        self.create_widgets()


    def create_widgets(self):

        title = tk.Label(
            self.window,
            text="UPDATE A ROCK",
            font=("Arial", 20, "bold")
        )

        title.grid(
            row=0,
            column=0,
            padx=50,
            pady=30
        )