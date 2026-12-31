import tkinter as tk
from tkinter import messagebox
import customtkinter as ctk

import ui_kit_test as ui
import image_upload as upload
from coordinate import Latitude, Longitude
from rock import Rock


class AddRockGUITEST:

    def __init__(self, parent, database):
        self.database = database
        self.window = ctk.CTkToplevel(parent)
        self.window.title("Add Rock")
        self.window.configure(fg_color=ui.BG)
        scale = ctk.ScalingTracker.get_window_scaling(self.window)
        height = min(860, int(self.window.winfo_screenheight() / scale) - 100)
        self.window.geometry(f"700x{height}")
        self.window.columnconfigure(0, weight=1)
        self.window.rowconfigure(1, weight=1)
        self.create_widgets()
        ui.bring_forward(self.window)

    # ---------------- layout ----------------
    def create_widgets(self):
        ui.header(self.window, "Add a rock", "Record a new field sample").grid(
            row=0, column=0, sticky="ew", padx=24, pady=(20, 8))

        self.body = ctk.CTkScrollableFrame(self.window, fg_color="transparent")
        self.body.grid(row=1, column=0, sticky="nsew", padx=10)
        self.body.columnconfigure(0, weight=1)

        def picture_changed(path):
            if not path:
                self.photo_status.configure(text="No picture")
                return
            location = upload.get_gps_data(path)
            if location is None:
                self.photo_status.configure(text="This photo has no location saved")
                return
            text = f"{location['latitude']}, {location['longitude']}"
            if location["altitude_feet"] is not None:
                text += f"\n{location['altitude_feet']} ft"
            self.photo_status.configure(text=text)

        self.photo_box = upload.ImageUploadBox(self.body, on_change=picture_changed, preview_size=(320, 220))
        self.photo_box.grid(row=0, column=0, padx=16, pady=16)
        self.photo_status = ctk.CTkLabel(self.body, text="No picture", text_color=ui.MUTED)
        self.photo_status.grid(row=1, column=0, pady=(0, 8))

        trip = self._section("Trip information", 2)
        self.trip_field = self._suggest(
            trip, "Trip name", 1, self.database.get_trips,
            self.add_trip_window, self.update_trip_date)
        self.date_entry = self._entry(trip, "Collection date", 2)
        self.date_entry.configure(state="readonly")

        rock = self._section("Rock", 3)
        self.sample_name_entry = self._entry(rock, "Sample name", 1)

        location = self._section("Location", 4)
        self.road_field = self._suggest(
            location, "Road", 1, self.database.get_roads,
            self.add_road_window, self.update_location_comments)
        self.distance_field = self._suggest(
            location, "Distance category", 2, self.database.get_distance_categories,
            self.add_distance_window, self.update_location_comments)
        self.distance_value_entry = self._entry(location, "Distance value", 3)
        self.distance_value_entry.bind("<FocusOut>", self.update_location_comments)
        self.distance_value_entry.bind("<Return>", self.update_location_comments)
        self.coordinates_entry = self._entry(
            location, "Latitude and longitude", 4, "Separate with one space")
        self.elevation_entry = self._entry(location, "Elevation (ft)", 5)
        self.location_comments_field = self._suggest(
            location, "Location comments", 6,
            self.database.get_all_location_comments, strict=False)

        geology = self._section("Geology", 5)
        self.formation_field = self._suggest(
            geology, "Formation", 1, self.database.get_formations,
            self.add_formation_window, self.update_period)
        self.period_entry = self._entry(geology, "Period", 2)
        self.period_entry.configure(state="readonly")

        comments = self._section("Comments", 6)
        self.comments_text = ctk.CTkTextbox(
            comments, height=100, border_width=2, border_color=ui.BORDER, wrap="word")
        self.comments_text.grid(row=1, column=0, columnspan=3, sticky="ew",
                                padx=16, pady=(4, 16))

        ui.button(self.window, "Add rock", self.add_rock, height=46, width=260).grid(
            row=2, column=0, pady=14)

    def _section(self, title, row):
        box = ui.card(self.body, title)
        box.grid(row=row, column=0, sticky="ew", padx=8, pady=6)
        box.columnconfigure(0, minsize=180)
        return box

    def _entry(self, box, text, row, placeholder=None):
        ui.label(box, text, row)
        widget = ui.entry(box, placeholder)
        widget.grid(row=row, column=1, sticky="ew", pady=6)
        return widget

    def _suggest(self, box, text, row, values, add=None, on_change=None, strict=True):
        ui.label(box, text, row)
        field = ui.SuggestField(box, values, strict=strict, on_change=on_change)
        field.grid(row=row, column=1, sticky="ew", pady=6)
        if add:
            ui.button(box, "+", add, width=34, height=34).grid(
                row=row, column=2, padx=(8, 16))
        else:
            ctk.CTkLabel(box, text="", width=58).grid(row=row, column=2)
        return field

    # ---------------- auto-filled fields ----------------
    def _fill_readonly(self, widget, value):
        widget.configure(state="normal")
        widget.delete(0, tk.END)
        if value:
            widget.insert(0, value)
        widget.configure(state="readonly")

    def update_location_comments(self, event=None):
        road = self.road_field.get()
        category = self.distance_field.get()
        value = self.distance_value_entry.get().strip()
        if not (road and category and value):
            return
        comments = self.database.get_location_comments(road, category, value)
        self.location_comments_field.set(comments or "")

    def update_period(self):
        formation = self.formation_field.get()
        self._fill_readonly(
            self.period_entry,
            formation and self.database.get_period_from_formation(formation))

    def update_trip_date(self):
        trip = self.trip_field.get()
        self._fill_readonly(
            self.date_entry, trip and self.database.get_trip_date(trip))

    # ---------------- pop-ups ----------------
    def _error(self, message, parent=None):
        messagebox.showerror("Error", message, parent=parent or self.window)
        return False

    def _with_add(self, get_values, add_window):
        """A search field with its own + button, for use inside a pop-up."""
        def factory(box):
            field = ui.SuggestField(box, get_values)
            row = len(box.grid_slaves(column=0))
            ui.button(box, "+", lambda: add_window(box.winfo_toplevel(), field),
                      width=34, height=34).grid(row=row - 1, column=2, padx=(0, 12))
            return field
        return factory

    def _simple_add(self, parent, title, text, save_value, field):
        def save(name):
            if not name:
                return self._error(f"{text} is required.", parent)
            save_value(name)
            field.set(name)
        ui.form_dialog(parent, title, [(text, ui.entry)], save)

    def add_period_window(self, parent, field):
        self._simple_add(parent, "Add period", "Period name",
                         self.database.add_period, field)

    def add_region_window(self, parent, field):
        self._simple_add(parent, "Add region", "Region name",
                         self.database.add_region, field)

    def add_distance_window(self):
        self._simple_add(self.window, "Add distance category", "Distance category",
                         self.database.add_distance_category, self.distance_field)

    def add_trip_window(self):
        def save(trip, date):
            if not (trip and date):
                return self._error("Trip name and collection date are required.")
            self.database.add_trip(trip, date)
            self.trip_field.set(trip)
            self.update_trip_date()

        ui.form_dialog(self.window, "Add trip", [
            ("Trip name", ui.entry),
            ("Collection date", lambda box: ui.entry(box, "YYYY-MM-DD"))], save)

    def add_formation_window(self):
        def save(formation, period):
            if not formation:
                return self._error("Formation name is required.")
            if not period:
                return self._error("Select a period.")
            self.database.add_formation(formation, period)
            self.formation_field.set(formation)
            self.update_period()

        ui.form_dialog(self.window, "Add formation", [
            ("Formation name", ui.entry),
            ("Period", self._with_add(self.database.get_periods,
                                      self.add_period_window))], save)

    def add_road_window(self):
        def save(road, location, region):
            if not road:
                return self._error("Road name is required.")
            if not region:
                return self._error("Select a region.")
            self.database.add_road(road, region, location)
            self.road_field.set(road)

        ui.form_dialog(self.window, "Add road", [
            ("Road name", ui.entry),
            ("Location", ui.entry),
            ("Region", self._with_add(self.database.get_regions,
                                      self.add_region_window))], save)

    # ---------------- save rock ----------------
    def add_rock(self):
        try:
            sample_name = self.sample_name_entry.get().strip()
            trip = self.trip_field.get()
            road = self.road_field.get()
            distance_category = self.distance_field.get()
            distance_value = self.distance_value_entry.get().strip()
            formation = self.formation_field.get()

            for value, message in (
                    (sample_name, "Rock sample name is required."),
                    (trip, "Select a Trip."),
                    (road, "Select a Road."),
                    (distance_category, "Select a Distance Category."),
                    (distance_value, "Distance Value is required."),
                    (formation, "Select a Formation.")):
                if not value:
                    raise ValueError(message)

            parts = self.coordinates_entry.get().strip().split(" ")
            lat = parts[0] if parts[0] and len(parts) <= 2 else None
            lon = parts[1] if len(parts) == 2 else None
            elevation_text = self.elevation_entry.get().strip()

            rock = Rock(
                sample_name=sample_name,
                trip_name=trip,
                collection_date=self.date_entry.get(),
                road_name=road,
                distance_category=distance_category,
                state="AZ",
                distance_value=distance_value,
                location_comments=self.location_comments_field.get(),
                latitude=Latitude(lat),
                longitude=Longitude(lon),
                elevation=float(elevation_text) if elevation_text else None,
                formation=formation,
                comments=self.comments_text.get("1.0", tk.END).strip())

            self.database.add_rock(rock)
            messagebox.showinfo(
                "Success", f"Rock sample '{sample_name}' was successfully added.",
                parent=self.window)
            self.clear_rock_fields()

        except ValueError as error:
            messagebox.showerror("Invalid Entry", str(error), parent=self.window)
        except Exception as error:
            messagebox.showerror("Database Error", str(error), parent=self.window)

    def clear_rock_fields(self):
        # Trip, road, category and formation stay filled for the next sample
        self.window.focus_set()
        for widget in (self.sample_name_entry, self.distance_value_entry,
                       self.coordinates_entry, self.elevation_entry):
            widget.delete(0, tk.END)
        self.location_comments_field.set("")
        self.comments_text.delete("1.0", tk.END)
        self.sample_name_entry.focus()

    def run(self):
        self.window.mainloop()
