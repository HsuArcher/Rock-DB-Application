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
#   Define rock functions
########################################################################

def get_sample_name(photoPath):

    return photoPath.name.replace(",", " ").split(" ").pop(0)

########################################################################
#   Define path functions
########################################################################

def get_photos_folder_path(sampleName=None):

    global PHOTOS_FOLDER

    if sampleName is not None:
        return (PHOTOS_FOLDER / sampleName)
    else:
        return  PHOTOS_FOLDER

def make_rock_folder(photoPath):

    sampleName = get_sample_name(photoPath)
    path = get_photos_folder_path(sampleName)
    path.mkdir(parents=True, exist_ok=True)

def link_rock_photo(photoPath, label):

    sampleName = get_sample_name(photoPath)
    picture = f"{sampleName}_{label}.JPEG"
    path = get_photos_folder_path(sampleName) / picture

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
    label = ['master', 'portrait', 'closeup', 'field']

    for (i, s) in enumerate(name):
        photoPath = root / site / s
        if photoPath.is_file():
            make_rock_folder(photoPath)
            link_rock_photo(photoPath, label[i])

#run_test()

