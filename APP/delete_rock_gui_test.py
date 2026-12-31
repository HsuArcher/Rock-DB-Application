from tkinter import messagebox
import customtkinter as ctk

import ui_kit_test as ui


class DeleteRockGUITEST:

    def __init__(self, parent, database):
        self.database = database
        self.window = ctk.CTkToplevel(parent)
        self.window.title("Delete Rock")
        self.window.configure(fg_color=ui.BG)
        self.window.geometry("540x470")
        self.window.columnconfigure(0, weight=1)
        self.create_widgets()
        ui.bring_forward(self.window)

    def create_widgets(self):
        ui.header(self.window, "Delete a rock",
                  "Deleting a sample is permanent").grid(
            row=0, column=0, sticky="ew", padx=24, pady=(24, 16))

        box = ui.card(self.window, "Find the sample")
        box.grid(row=1, column=0, sticky="ew", padx=24)
        ui.label(box, "Rock", 1)
        self.rock_field = ui.SuggestField(box, self.database.get_all_rocks)
        self.rock_field.grid(row=1, column=1, sticky="ew", padx=(0, 16), pady=(6, 16))

        ui.button(self.window, "Delete rock", self.delete_rock, danger=True,
                  width=220, height=44).grid(row=2, column=0, pady=20)

    def delete_rock(self):
        sample_name = self.rock_field.get()
        if not sample_name:
            messagebox.showerror("Error", "Select a rock from the list.",
                                 parent=self.window)
            return

        if not messagebox.askyesno(
                "Confirm Delete",
                f"Are you sure you want to delete rock sample '{sample_name}'?",
                parent=self.window):
            return

        try:
            self.database.delete_rock(sample_name)
            messagebox.showinfo(
                "Success", f"Rock '{sample_name}' was successfully deleted.",
                parent=self.window)
            self.rock_field.set("")
        except Exception as error:
            messagebox.showerror("Database Error", str(error), parent=self.window)
