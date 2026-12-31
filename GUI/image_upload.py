"""Image upload box for CustomTkinter.

Needs:    ui_kit.py in the same folder
          pip install customtkinter pillow
          pip install pillow-heif tkinterdnd2
Optional: pip install tkinterdnd2   (enables drag and drop)
"""
import os
from tkinter import filedialog

import customtkinter as ctk
from PIL import Image, ImageOps, ExifTags

import ui_kit as ui

try:
    from pillow_heif import register_heif_opener
    register_heif_opener()          # lets Pillow open iPhone .heic photos
except ImportError:
    pass

try:
    from tkinterdnd2 import DND_FILES, TkinterDnD
except ImportError:
    TkinterDnD = None

# The two colors the UI kit doesn't have: (light mode, dark mode)
WELL = ("#F1F0EC", "#1F2427")
HOVER = ("#E3EEEA", "#24352F")

EXTENSIONS = (".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif", ".tif", ".tiff", ".heic")


class ImageUploadBox(ctk.CTkFrame):
    def __init__(self, master, preview_size=(320, 220), on_change=None, **kwargs):
        kwargs.setdefault("fg_color", "transparent")
        super().__init__(master, **kwargs)
        self.preview_size = preview_size
        self.on_change = on_change      # called with the new path, or None
        self.file_path = None
        self.preview_label = None
        self.drop_enabled = self._load_dnd()

        box = ui.card(self, "Photo")    # row 0 holds the card's title
        box.pack(fill="both", expand=True)

        width, height = preview_size
        self.well = ctk.CTkFrame(
            box, width=width + 16, height=height + 16, fg_color=WELL,
            border_width=2, border_color=ui.BORDER, corner_radius=12)
        self.well.grid(row=1, column=0, columnspan=3, padx=16, pady=(4, 8))
        self.well.pack_propagate(False)   # preview area stays the same size

        self.name_label = ctk.CTkLabel(
            box, text="", text_color=ui.TEXT, font=ui.font(13, True))
        self.name_label.grid(row=2, column=0, columnspan=3, padx=16)
        self.info_label = ctk.CTkLabel(
            box, text="", text_color=ui.MUTED, font=ui.font(12), wraplength=width)
        self.info_label.grid(row=3, column=0, columnspan=3, padx=16)

        row = ctk.CTkFrame(box, fg_color="transparent")
        row.grid(row=4, column=0, columnspan=3, padx=16, pady=(8, 16))
        self.choose_btn = ui.button(row, "Choose image", self.select_image, width=140)
        self.choose_btn.pack(side="left", padx=(0, 8))
        self.clear_btn = ui.button(row, "Remove", self.clear_image,
                                   danger=True, width=100)
        self.clear_btn.pack(side="left")

        self._register_drop(self.well)
        self.clear_image()

    # ---------- public ----------
    def get_path(self):
        return self.file_path

    def select_image(self):
        patterns = " ".join(f"*{ext} *{ext.upper()}" for ext in EXTENSIONS)
        path = filedialog.askopenfilename(
            parent=self.winfo_toplevel(), title="Select an image",
            filetypes=[("Image files", patterns)])
        if path:
            self.set_path(path)

    def set_path(self, path):
        """Load an image. Returns False and keeps the old one if it fails."""
        try:
            if not path.lower().endswith(EXTENSIONS):
                raise ValueError("unsupported type")
            with Image.open(path) as source:
                image = ImageOps.exif_transpose(source)   # fix sideways photos
                width, height = image.size
                image = image.convert("RGBA")
            # Keep extra pixels so the preview stays sharp on high-DPI screens
            image.thumbnail((self.preview_size[0] * 3, self.preview_size[1] * 3))
            megabytes = os.path.getsize(path) / 1_000_000
        except Exception:
            self.info_label.configure(
                text="Couldn't open that file. Try a PNG or JPG.", text_color=ui.DANGER)
            return False

        scale = min(self.preview_size[0] / image.width,
                    self.preview_size[1] / image.height, 1)
        size = (round(image.width * scale), round(image.height * scale))
        self._show_preview(image=ctk.CTkImage(image, image, size=size), text="")

        name = os.path.basename(path)
        self.name_label.configure(text=name if len(name) <= 34
                                  else f"{name[:20]}…{name[-12:]}")
        self.info_label.configure(
            text=f"{width} × {height} px, {megabytes:.1f} MB", text_color=ui.MUTED)
        self.choose_btn.configure(text="Replace image")
        self.clear_btn.configure(state="normal")
        self.well.configure(border_color=ui.ACCENT)
        self.file_path = path
        self._notify()
        return True

    def clear_image(self):
        had_image = self.file_path is not None
        self.file_path = None
        hint = "Drop an image here\nor click to browse" if self.drop_enabled \
            else "Click to choose an image"
        self._show_preview(text=hint)
        self.name_label.configure(text="No image selected")
        self.info_label.configure(text="PNG, JPG, WEBP, BMP, GIF, TIFF or HEIC",
                                  text_color=ui.MUTED)
        self.choose_btn.configure(text="Choose image")
        self.clear_btn.configure(state="disabled")
        self.well.configure(border_color=ui.BORDER)
        if had_image:
            self._notify()

    # ---------- internals ----------
    def _show_preview(self, **options):
        # A fresh label each time: configure(image=None) can leave the old picture
        if self.preview_label is not None:
            self.preview_label.destroy()
        self.preview_label = ctk.CTkLabel(
            self.well, text_color=ui.MUTED, fg_color="transparent",
            cursor="hand2", **options)
        self.preview_label.pack(expand=True, fill="both", padx=6, pady=6)
        self.preview_label.bind("<Button-1>", lambda e: self.select_image())
        self.preview_label.bind("<Enter>", lambda e: self.well.configure(fg_color=HOVER))
        self.preview_label.bind("<Leave>", lambda e: self.well.configure(fg_color=WELL))
        self._register_drop(self.preview_label)

    def _notify(self):
        if self.on_change:
            self.on_change(self.file_path)

    def _load_dnd(self):
        if TkinterDnD is None:
            return False
        try:
            TkinterDnD._require(self.winfo_toplevel())
            return True
        except Exception:
            return False

    def _register_drop(self, widget):
        if self.drop_enabled:
            widget.drop_target_register(DND_FILES)
            widget.dnd_bind("<<Drop>>", self._drop)

    def _drop(self, event):
        paths = self.tk.splitlist(event.data)   # handles spaces in paths
        if paths:
            # wait, so the widget isn't destroyed during its own drop event
            self.after(10, lambda: self.set_path(paths[0]))
        return event.action


# ---------- GPS location stored inside a photo ----------
def dms_to_decimal(dms, ref):
    """Turn degrees, minutes, seconds into one decimal number."""
    decimal = float(dms[0]) + float(dms[1]) / 60 + float(dms[2]) / 3600
    if ref in ["S", "W"]:
        decimal = -decimal
    return round(decimal, 6)


def meter_to_feet(meters):
    return round(meters * 3.28084, 2)


def get_gps_data(image_path):
    """Return the photo's location, or None if it doesn't have one."""
    with Image.open(image_path) as img:
        gps_ifd = img.getexif().get_ifd(0x8825)   # 0x8825 = GPS info

    gps = {ExifTags.GPSTAGS.get(tag, tag): value for tag, value in gps_ifd.items()}
    needed = ("GPSLatitude", "GPSLatitudeRef", "GPSLongitude", "GPSLongitudeRef")
    if not all(key in gps for key in needed):
        return None

    altitude_feet = None                          # None means "not recorded"
    if "GPSAltitude" in gps:
        meters = float(gps["GPSAltitude"])
        if gps.get("GPSAltitudeRef") in (1, b"\x01"):   # below sea level
            meters = -meters
        altitude_feet = meter_to_feet(meters)

    return {
        "latitude": dms_to_decimal(gps["GPSLatitude"], gps["GPSLatitudeRef"]),
        "longitude": dms_to_decimal(gps["GPSLongitude"], gps["GPSLongitudeRef"]),
        "altitude_feet": altitude_feet,
    }


# ---------- test window (only when you run this file) ----------
if __name__ == "__main__":
    def picture_changed(path):
        if not path:
            status.configure(text="No picture")
            return
        location = get_gps_data(path)
        if location is None:
            status.configure(text="This photo has no location saved")
            return
        text = f"{location['latitude']}, {location['longitude']}"
        if location["altitude_feet"] is not None:
            text += f"\n{location['altitude_feet']} ft"
        status.configure(text=text)

    app = ctk.CTk()
    app.title("Upload box test")
    app.configure(fg_color=ui.BG)
    ui.header(app, "Rock photo", "Choose a picture of your sample").pack(
        fill="x", padx=30, pady=(24, 12))
    ImageUploadBox(app, on_change=picture_changed).pack(padx=30)
    status = ctk.CTkLabel(app, text="No picture", text_color=ui.MUTED)
    status.pack(pady=(8, 24))
    app.mainloop()