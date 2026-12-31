########################################################################
#   Import modules
########################################################################

import os

from pathlib import Path

########################################################################
#   Define global variables
########################################################################

PROJECT_FOLDER = Path(__file__).resolve().parent.parent
PHOTOS_FOLDER = PROJECT_FOLDER / 'Photos'

########################################################################
#   Define path functions
########################################################################

def get_photos_folder_path(sampleName=None):

    global PHOTOS_FOLDER

    if sampleName is not None:
        return (PHOTOS_FOLDER / sampleName)
    else:
        return  PHOTOS_FOLDER

def make_rock_folder(sampleName):

    path = get_photos_folder_path(sampleName)
    
    if not path.is_dir():
        path.mkdir(parents=True, exist_ok=True)

def link_rock_photo(photoPath, sampleName, label):

    picture = f"{sampleName} {label}.JPEG"
    path = get_photos_folder_path(sampleName) / picture

    make_rock_folder(sampleName)
    if not path.exists():
        path.symlink_to(photoPath)

########################################################################
#   Test
########################################################################

def run_test():

    root = Path("/Users/garyloechelt/Documents/Science/Geology/Field Studies")
    site = "Tonto NF 203, Devils Chasm, AZ"
    name = [
        "203-22A Pioneer Shale (1).JPEG",
        "203-22A Pioneer Shale (4).JPG",
        "203-22A Pioneer Shale (6).JPG",
        "203-22A Pioneer Shale Field01.JPG"
    ]
    label = ['master', 'portrait', 'closeup', 'environment']

    for (i, s) in enumerate(name):
        photoPath = root / site / s
        if photoPath.is_file():
            base = photoPath.name.replace(",", " ").split(" ").pop(0)
            sampleName = f"NF {base}"
            link_rock_photo(photoPath, sampleName, label[i])

run_test()
