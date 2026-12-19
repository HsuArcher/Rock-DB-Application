import tkinter as tk

from tkinter import ttk
from tkinter import messagebox


class DeleteRockGUI:

    def __init__(self, parent, database):

        self.database = database

        self.window = tk.Toplevel(parent)

        self.window.title("Delete Rock")

        self.window.columnconfigure(
            0,
            weight=1
        )

        self.create_widgets()


    def create_widgets(self):

        title = tk.Label(
            self.window,
            text="DELETE A ROCK",
            font=("Arial", 20, "bold")
        )

        title.grid(
            row=0,
            column=0,
            padx=50,
            pady=30
        )

        rock_frame = ttk.LabelFrame(
            self.window,
            text="Rocks",
            padding=15
        )

        rock_frame.grid(
            row=1,
            column=0,
            padx=25,
            pady=5,
            sticky="ew"
        )

        tk.Label(
            rock_frame,
            text="Rocks"
        ).grid(
            row=1,
            column=0,
            sticky="w",
            pady=5
        )

        delete_button = tk.Button(
            self.window,
            text="DELETE ROCK",
            font=("Arial", 12, "bold"),
            width=20,
            height=2,
            command=self.delete_rock
        )

        delete_button.grid(
            row=3,
            column=0,
            pady=20
        )
 
        self.rock_combo = ttk.Combobox(
            rock_frame,
            value = self.database.get_all_rocks(),
            width=55,
            state="normal"
        )
        
        self.rock_combo.grid(
            row=3,
            column=1,
            sticky = "w",
            padx=25,
            pady=5
        )

        self.rock_combo.bind(
            "<KeyRelease>",
            self.filter_rocks
        )

    def filter_rocks(self, event=None):

        typed = self.rock_combo.get().strip().lower()

        all_rocks = self.database.get_all_rocks()

        if typed == "":
            matches = all_rocks
        else:
            matches = []

            for rock in all_rocks:
                if typed in str(rock).lower():
                    matches.append(rock)

        self.rock_combo["values"] = matches

    def delete_rock(self):

        sample_name = self.rock_combo.get().strip()

        if sample_name == "":
            messagebox.showerror(
                "Error",
                "Select a Rock."
            )

            return


        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete rock sample '{sample_name}'?"
        )

        if not confirm:
            return
        
        try:

            self.database.delete_rock(
                sample_name
            )

            messagebox.showinfo(
                "Success",
                f"Rock '{sample_name}' was successfully deleted."
            )

            # Refresh dropdown
            self.rock_combo["values"] = (
                self.database.get_all_rocks()
            )

            self.rock_combo.set("")


        except Exception as error:

            messagebox.showerror(
                "Database Error",
                str(error)
            )