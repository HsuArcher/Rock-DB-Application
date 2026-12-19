import tkinter as tk

from tkinter import ttk
from tkinter import messagebox
from coordinate import Latitude, Longitude
from rock import Rock

class AddRockGUI:

    def __init__(self, parent, database):

        self.database = database

        self.window = tk.Toplevel(parent)

        self.window.title("Add Rock")

        self.window.columnconfigure(
            0,
            weight=1
        )

        self.create_widgets()
        
    def create_widgets(self):

        # =================================================
        # TITLE
        # =================================================

        title = tk.Label(
            self.window,
            text="ADD A ROCK",
            font=("Arial", 20, "bold")
        )

        title.grid(
            row=0,
            column=0,
            pady=(5, 1)
        )


        # =================================================
        # TRIP INFORMATION
        # =================================================

        trip_frame = ttk.LabelFrame(
            self.window,
            text="Trip Information",
            padding=15
        )

        trip_frame.grid(
            row=1,
            column=0,
            padx=25,
            pady=5,
            sticky="ew"
        )


        # Trip Name

        tk.Label(
            trip_frame,
            text="Trip Name"
        ).grid(
            row=0,
            column=0,
            sticky="w",
            pady=5
        )

        self.trip_combo = ttk.Combobox(
            trip_frame,
            values=self.database.get_trips(),
            width=35,
            state="readonly"
        )

        self.trip_combo.grid(
            row=0,
            column=1,
            padx=25,
            pady=5
        )


        self.trip_combo.bind(
            "<<ComboboxSelected>>",
            self.update_trip_date
        )


        trip_add_button = tk.Button(
            trip_frame,
            text="+",
            width=3,
            command=self.add_trip_window
        )

        trip_add_button.grid(
            row=0,
            column=2,
            padx=25
        )


        # Collection Date

        tk.Label(
            trip_frame,
            text="Collection Date \n (YYYY-MM-DD)"
        ).grid(
            row=1,
            column=0,
            sticky="w",
            pady=5
        )


        self.date_entry = tk.Entry(
            trip_frame,
            width=38,
            state="readonly"
        )

        self.date_entry.grid(
            row=1,
            column=1,
            padx=25,
            pady=5
        )


        # =================================================
        # ROCK
        # =================================================

        rock_frame = ttk.LabelFrame(
            self.window,
            text="Rock",
            padding=15
        )

        rock_frame.grid(
            row=2,
            column=0,
            padx=25,
            pady=5,
            sticky="ew"
        )


        tk.Label(
            rock_frame,
            text="Sample Name"
        ).grid(
            row=0,
            column=0,
            sticky="w"
        )


        self.sample_name_entry = tk.Entry(
            rock_frame,
            width=38
        )

        self.sample_name_entry.grid(
            row=0,
            column=1,
            padx=25
        )


        # =================================================
        # LOCATION
        # =================================================

        location_frame = ttk.LabelFrame(
            self.window,
            text="Location",
            padding=15
        )

        location_frame.grid(
            row=3,
            column=0,
            padx=25,
            pady=5,
            sticky="ew"
        )


        # -------------------------------------------------
        # ROAD
        # -------------------------------------------------

        tk.Label(
            location_frame,
            text="Road"
        ).grid(
            row=0,
            column=0,
            sticky="w",
            pady=5
        )


        self.road_combo = ttk.Combobox(
            location_frame,
            values=self.database.get_roads(),
            width=35,
            state="readonly"
        )

        self.road_combo.bind(
            "<<ComboboxSelected>>",
            self.update_location_comments
        )

        self.road_combo.grid(
            row=0,
            column=1,
            padx=25,
            pady=5
        )


        road_add_button = tk.Button(
            location_frame,
            text="+",
            width=3,
            command=self.add_road_window
        )

        road_add_button.grid(
            row=0,
            column=2,
            padx=25
        )


        # -------------------------------------------------
        # DISTANCE CATEGORY
        # -------------------------------------------------

        tk.Label(
            location_frame,
            text="Distance Category"
        ).grid(
            row=1,
            column=0,
            sticky="w",
            pady=5
        )


        self.distance_combo = ttk.Combobox(
            location_frame,
            values=self.database.get_distance_categories(),
            width=35,
            state="readonly"
        )

        self.distance_combo.grid(
            row=1,
            column=1,
            padx=25,
            pady=5
        )

        self.distance_combo.bind(
            "<<ComboboxSelected>>",
            self.update_location_comments
        )


        distance_add_button = tk.Button(
            location_frame,
            text="+",
            width=3,
            command=self.add_distance_window
        )

        distance_add_button.grid(
            row=1,
            column=2,
            padx=25
        )


        # -------------------------------------------------
        # DISTANCE VALUE
        # -------------------------------------------------

        tk.Label(
            location_frame,
            text="Distance Value"
        ).grid(
            row=2,
            column=0,
            sticky="w",
            pady=5
        )


        self.distance_value_entry = tk.Entry(
            location_frame,
            width=38
        )

        self.distance_value_entry.grid(
            row=2,
            column=1,
            padx=25,
            pady=5
        )

        self.distance_value_entry.bind(
            "<FocusOut>",
            self.update_location_comments
        )

        self.distance_value_entry.bind(
            "<Return>",
            self.update_location_comments
        )

        # -------------------------------------------------
        # LATITUDE and LONGITUDE
        # -------------------------------------------------

        tk.Label(
            location_frame,
            text="Latitude and Longitude"
        ).grid(
            row=3,
            column=0,
            sticky="w",
            pady=5
        )

        self.coordinates_entry = tk.Entry(
            location_frame,
            width=38
        )

        self.coordinates_entry.grid(
            row=3,
            column=1,
            padx=25,
            pady=5
        )

        # -------------------------------------------------
        # ELEVATION
        # -------------------------------------------------

        tk.Label(
            location_frame,
            text="Elevation (ft)"
        ).grid(
            row=4,
            column=0,
            sticky="w",
            pady=5
        )

        self.elevation_entry = tk.Entry(
            location_frame,
            width=38
        )

        self.elevation_entry.grid(
            row=4,
            column=1,
            padx=25,
            pady=5
        )

        # -------------------------------------------------
        # Location Comments
        # -------------------------------------------------

        tk.Label(
            location_frame,
            text="Location Comments"
        ).grid(
            row=5,
            column=0,
            sticky="w",
            pady=5
        )
        
        self.location_comments_combo = ttk.Combobox(
            location_frame,
            value = self.database.get_all_location_comments(),
            width=55,
            state="normal"
        )
        
        self.location_comments_combo.grid(
            row=5,
            column=1,
            sticky = "w",
            padx=25,
            pady=5
        )

        # =================================================
        # GEOLOGY
        # =================================================

        geology_frame = ttk.LabelFrame(
            self.window,
            text="Geology",
            padding=15
        )

        geology_frame.grid(
            row=4,
            column=0,
            padx=25,
            pady=5,
            sticky="ew"
        )


        # -------------------------------------------------
        # FORMATION
        # -------------------------------------------------

        tk.Label(
            geology_frame,
            text="Formation"
        ).grid(
            row=0,
            column=0,
            sticky="w",
            pady=5
        )


        self.formation_combo = ttk.Combobox(
            geology_frame,
            values=self.database.get_formations(),
            width=35,
            state="readonly"
        )

        self.formation_combo.grid(
            row=0,
            column=1,
            padx=25,
            pady=5
        )


        self.formation_combo.bind(
            "<<ComboboxSelected>>",
            self.update_period
        )


        formation_add_button = tk.Button(
            geology_frame,
            text="+",
            width=3,
            command=self.add_formation_window
        )

        formation_add_button.grid(
            row=0,
            column=2,
            padx=5
        )


        # -------------------------------------------------
        # PERIOD
        # -------------------------------------------------

        tk.Label(
            geology_frame,
            text="Period"
        ).grid(
            row=1,
            column=0,
            sticky="w",
            pady=5
        )


        self.period_entry = tk.Entry(
            geology_frame,
            width=38,
            state="readonly"
        )

        self.period_entry.grid(
            row=1,
            column=1,
            padx=25,
            pady=5
        )


        # =================================================
        # COMMENTS
        # =================================================

        comments_frame = ttk.LabelFrame(
            self.window,
            text="Comments",
            padding=15
        )

        comments_frame.grid(
            row=5,
            column=0,
            padx=25,
            pady=5,
            sticky="ew"
        )


        self.comments_text = tk.Text(
            comments_frame,
            width=55,
            height=4
        )

        self.comments_text.pack()


        # =================================================
        # ADD ROCK BUTTON
        # =================================================

        add_button = tk.Button(
            self.window,
            text="ADD ROCK",
            font=("Arial", 12, "bold"),
            width=20,
            height=2,
            command=self.add_rock
        )

        add_button.grid(
            row=7,
            column=0,
            pady=5
        )

    # =====================================================
    # UPDATE LOCATION COMMENTS
    # =====================================================

    def update_location_comments(self, event=None):

        road = self.road_combo.get().strip()
        distance_category = self.distance_combo.get().strip()
        distance_value = self.distance_value_entry.get().strip()

        if road == "" or distance_category == "" or distance_value == "":
            return

        comments = self.database.get_location_comments(
            road,
            distance_category,
            distance_value
        )

        self.location_comments_combo.delete(0, tk.END)

        if comments:
            self.location_comments_combo.insert(0, comments)

    # =====================================================
    # UPDATE PERIOD
    # =====================================================

    def update_period(self, event=None):

        formation = self.formation_combo.get()

        period = self.database.get_period_from_formation(formation)

        self.period_entry.config(state="normal" )
        self.period_entry.delete(0,tk.END)


        if period:
            self.period_entry.insert(0,period)

        self.period_entry.config(state="readonly")


    # =====================================================
    # UPDATE TRIP DATE
    # =====================================================

    def update_trip_date(self, event=None):

        trip = self.trip_combo.get()

        date = self.database.get_trip_date(trip)

        self.date_entry.config(state="normal")
        self.date_entry.delete(0, tk.END)

        if date:
            self.date_entry.insert(0, date)

        self.date_entry.config(state="readonly")

    # =====================================================
    # ADD PERIOD WINDOW
    # =====================================================

    def add_period_window(
        self,
        parent,
        period_combo
    ):

        popup = tk.Toplevel(parent)

        popup.title("Add New Period")
        popup.geometry("380x160")

        popup.transient(parent)
        popup.grab_set()


        tk.Label(
            popup,
            text="Period Name"
        ).grid(
            row=0,
            column=0,
            padx=15,
            pady=5
        )


        period_entry = tk.Entry(
            popup,
            width=25
        )

        period_entry.grid(
            row=0,
            column=1,
            padx=10,
            pady=5
        )

        period_entry.focus()


        def save():

            name = period_entry.get().strip()

            if name == "":

                messagebox.showerror(
                    "Error",
                    "Period name cannot be empty."
                )

                return


            self.database.add_period(name)


            period_combo["values"] = (
                self.database.get_periods()
            )

            period_combo.set(name)


            popup.destroy()


        button = tk.Button(
            popup,
            text="Add Period",
            width=15,
            command=save
        )

        button.grid(
            row=1,
            column=1,
            pady=5
        )


    # =====================================================
    # ADD FORMATION WINDOW
    # =====================================================

    def add_formation_window(self):

        popup = tk.Toplevel(self.window)

        popup.title("Add New Formation")
        popup.geometry("470x220")

        popup.transient(self.window)
        popup.grab_set()


        # Formation name

        tk.Label(
            popup,
            text="Formation Name"
        ).grid(
            row=0,
            column=0,
            padx=15,
            pady=5
        )


        formation_entry = tk.Entry(
            popup,
            width=30
        )

        formation_entry.grid(
            row=0,
            column=1,
            padx=10,
            pady=5
        )


        # Period

        tk.Label(
            popup,
            text="Period"
        ).grid(
            row=1,
            column=0,
            padx=15,
            pady=5
        )


        period_combo = ttk.Combobox(
            popup,
            values=self.database.get_periods(),
            width=27,
            state="readonly"
        )

        period_combo.grid(
            row=1,
            column=1,
            padx=10,
            pady=5
        )


        period_plus = tk.Button(
            popup,
            text="+",
            width=3,
            command=lambda:
                self.add_period_window(
                    popup,
                    period_combo
                )
        )

        period_plus.grid(
            row=1,
            column=2
        )


        def save():

            formation = (
                formation_entry.get().strip()
            )

            period = period_combo.get()


            if formation == "":

                messagebox.showerror(
                    "Error",
                    "Formation name is required."
                )

                return


            if period == "":

                messagebox.showerror(
                    "Error",
                    "Select a Period."
                )

                return


            self.database.add_formation(
                formation,
                period
            )


            self.formation_combo["values"] = (
                self.database.get_formations()
            )

            self.formation_combo.set(
                formation
            )

            self.update_period()


            popup.destroy()


        save_button = tk.Button(
            popup,
            text="Add Formation",
            width=18,
            command=save
        )

        save_button.grid(
            row=2,
            column=1,
            pady=5
        )


    # =====================================================
    # ADD DISTANCE CATEGORY WINDOW
    # =====================================================

    def add_distance_window(self):

        popup = tk.Toplevel(self.window)

        popup.title("Add Distance Category")
        popup.geometry("400x160")

        popup.transient(self.window)
        popup.grab_set()


        tk.Label(
            popup,
            text="Distance Category"
        ).grid(
            row=0,
            column=0,
            padx=15,
            pady=5
        )


        entry = tk.Entry(
            popup,
            width=25
        )

        entry.grid(
            row=0,
            column=1,
            padx=10,
            pady=5
        )


        def save():

            category = entry.get().strip()

            if category == "":

                messagebox.showerror(
                    "Error",
                    "Distance Category is required."
                )

                return


            self.database.add_distance_category(
                category
            )


            self.distance_combo["values"] = (
                self.database.get_distance_categories()
            )

            self.distance_combo.set(
                category
            )


            popup.destroy()


        button = tk.Button(
            popup,
            text="Add Category",
            command=save
        )

        button.grid(
            row=1,
            column=1,
            pady=5
        )


    # =====================================================
    # ADD TRIP WINDOW
    # =====================================================

    def add_trip_window(self):

        popup = tk.Toplevel(self.window)

        popup.title("Add New Trip")
        popup.geometry("430x200")

        popup.transient(self.window)
        popup.grab_set()


        tk.Label(
            popup,
            text="Trip Name"
        ).grid(
            row=0,
            column=0,
            padx=15,
            pady=5
        )


        trip_entry = tk.Entry(
            popup,
            width=28
        )

        trip_entry.grid(
            row=0,
            column=1,
            padx=10,
            pady=5
        )


        tk.Label(
            popup,
            text="Collection Date"
        ).grid(
            row=1,
            column=0,
            padx=15,
            pady=5
        )


        date_entry = tk.Entry(
            popup,
            width=28
        )

        date_entry.grid(
            row=1,
            column=1,
            padx=10,
            pady=5
        )


        def save():

            trip = trip_entry.get().strip()
            date = date_entry.get().strip()


            if trip == "" or date == "":

                messagebox.showerror(
                    "Error",
                    "Trip Name and Collection Date are required."
                )

                return


            self.database.add_trip(
                trip,
                date
            )


            self.trip_combo["values"] = (
                self.database.get_trips()
            )

            self.trip_combo.set(trip)

            self.update_trip_date()


            popup.destroy()


        button = tk.Button(
            popup,
            text="Add Trip",
            command=save
        )

        button.grid(
            row=2,
            column=1,
            pady=5
        )


    # =====================================================
    # ADD REGION WINDOW
    # =====================================================

    def add_region_window(
        self,
        parent,
        region_combo
    ):

        popup = tk.Toplevel(parent)

        popup.title("Add Region")
        popup.geometry("380x160")

        popup.transient(parent)
        popup.grab_set()


        tk.Label(
            popup,
            text="Region Name"
        ).grid(
            row=0,
            column=0,
            padx=15,
            pady=5
        )


        entry = tk.Entry(
            popup,
            width=25
        )

        entry.grid(
            row=0,
            column=1,
            padx=10,
            pady=5
        )


        def save():

            region = entry.get().strip()

            if region == "":

                messagebox.showerror(
                    "Error",
                    "Region name is required."
                )

                return


            self.database.add_region(
                region
            )


            region_combo["values"] = (
                self.database.get_regions()
            )

            region_combo.set(region)

            popup.destroy()


        button = tk.Button(
            popup,
            text="Add Region",
            command=save
        )

        button.grid(
            row=1,
            column=1,
            pady=5
        )


    # =====================================================
    # ADD ROAD WINDOW
    # =====================================================

    def add_road_window(self):

        popup = tk.Toplevel(self.window)

        popup.title("Add New Road")
        popup.geometry("470x260")

        popup.transient(self.window)
        popup.grab_set()


        # Road Name

        tk.Label(
            popup,
            text="Road Name"
        ).grid(
            row=0,
            column=0,
            padx=15,
            pady=5
        )


        road_entry = tk.Entry(
            popup,
            width=30
        )

        road_entry.grid(
            row=0,
            column=1,
            padx=10,
            pady=5
        )


        # Location

        tk.Label(
            popup,
            text="Location"
        ).grid(
            row=1,
            column=0,
            padx=15,
            pady=5
        )


        location_entry = tk.Entry(
            popup,
            width=30
        )

        location_entry.grid(
            row=1,
            column=1,
            padx=10,
            pady=5
        )


        # Region

        tk.Label(
            popup,
            text="Region"
        ).grid(
            row=2,
            column=0,
            padx=15,
            pady=5
        )


        region_combo = ttk.Combobox(
            popup,
            values=self.database.get_regions(),
            width=27,
            state="readonly"
        )

        region_combo.grid(
            row=2,
            column=1,
            padx=10,
            pady=5
        )


        region_plus = tk.Button(
            popup,
            text="+",
            width=3,
            command=lambda:
                self.add_region_window(
                    popup,
                    region_combo
                )
        )

        region_plus.grid(
            row=2,
            column=2
        )


        def save():

            road = road_entry.get().strip()
            location = location_entry.get().strip()
            region = region_combo.get()


            if road == "":

                messagebox.showerror(
                    "Error",
                    "Road Name is required."
                )

                return


            if region == "":

                messagebox.showerror(
                    "Error",
                    "Select a Region."
                )

                return


            self.database.add_road(
                road,
                region,
                location
            )


            self.road_combo["values"] = (
                self.database.get_roads()
            )

            self.road_combo.set(
                road
            )


            popup.destroy()


        button = tk.Button(
            popup,
            text="Add Road",
            command=save
        )

        button.grid(
            row=3,
            column=1,
            pady=5
        )


    # =====================================================
    # ADD ROCK
    # =====================================================

    def add_rock(self):

        try:

            # ---------------------------------------------
            # REQUIRED FIELDS
            # ---------------------------------------------

            sample_name = self.sample_name_entry.get().strip()
            trip = self.trip_combo.get()
            road = self.road_combo.get()
            distance_category = self.distance_combo.get()
            distance_value = self.distance_value_entry.get().strip()
            formation = self.formation_combo.get()

            if sample_name == "":
                raise ValueError("Rock sample name is required.")
            if trip == "":
                raise ValueError("Select a Trip.")
            if road == "":
                raise ValueError("Select a Road.")
            if distance_category == "":
                raise ValueError("Select a Distance Category.")
            if distance_value == "":
                raise ValueError("Distance Value is required.")
            if formation == "":
                raise ValueError("Select a Formation.")

            # ---------------------------------------------
            # OPTIONAL NUMBERS
            # ---------------------------------------------

            coordinates_text = self.coordinates_entry.get().strip()
            elevation_text = self.elevation_entry.get().strip()

            if coordinates_text:
                coordinates = coordinates_text.split(" ")
                if   len(coordinates) == 2:
                    latitude  = Latitude(coordinates[0])
                    longitude = Longitude(coordinates[1])
                elif len(coordinates) == 1:
                    latitude  = Latitude(coordinates[0])
                    longitude = Longitude(None)
                else:
                    latitude  = Latitude(None)
                    longitude = Longitude(None)
            else:
                latitude  = Latitude(None)
                longitude = Longitude(None)
            elevation = float(elevation_text) if elevation_text else None

            # ---------------------------------------------
            # CREATE ROCK OBJECT
            # ---------------------------------------------

            rock = Rock(
                sample_name = sample_name,
                trip_name = trip,
                collection_date = self.date_entry.get(),
                road_name = road,
                distance_category = distance_category,
                state = 'AZ',
                distance_value = distance_value,
                location_comments = self.location_comments_combo.get().strip(),
                latitude = latitude,
                longitude = longitude,
                elevation = elevation,
                formation = formation,
                comments = self.comments_text.get("1.0", tk.END).strip()
            )
            
            # ---------------------------------------------
            # INSERT INTO DATABASE
            # ---------------------------------------------

            self.database.add_rock(rock)

            messagebox.showinfo(
                "Success",
                f"Rock sample '{sample_name}' was successfully added."
            )

            self.clear_rock_fields()

        except ValueError as error:
            messagebox.showerror(
                "Invalid Entry",
                str(error)
            )
        

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                str(error)
            )

    # =====================================================
    # CLEAR FORM
    # =====================================================

    def clear_rock_fields(self):

        self.sample_name_entry.delete(0, tk.END)
        self.distance_value_entry.delete(0, tk.END)
        self.location_comments_combo.delete(0, tk.END)
        self.coordinates_entry.delete(0, tk.END)
        self.elevation_entry.delete(0, tk.END)
        self.comments_text.delete("1.0", tk.END)

        # Put cursor back into sample name
        self.sample_name_entry.focus()

    # =====================================================
    # RUN
    # =====================================================

    def run(self):

        self.window.mainloop()