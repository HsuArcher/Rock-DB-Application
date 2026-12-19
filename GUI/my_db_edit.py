import sqlite3

from pathlib import Path

projectFolder = Path(__file__).resolve().parent.parent
databaseFile = projectFolder / "Geology Field Notes.db"
connection = sqlite3.connect(databaseFile)

READY = True
TABLE = "Sites"

try:
    cursor = connection.cursor()
    if READY:
        if TABLE == "Rocks":
            for s in ['A']:
                rock = f"406-BS01{s}"
                value = 340
                cursor.execute(
                    "UPDATE Rocks SET SiteID = ? WHERE RockID = ?",
                    (value, rock)
                )
        elif TABLE == "Sites":
            site = 343
            value = "Top of Juniper Mountain in the Gray unit"
            cursor.execute(
                "UPDATE CollectionSites SET LocationComments = ? WHERE SiteID = ?",
                (value, site)
            )
        elif TABLE == 'Roads':
            road = 86
            value = "AZ, Clarkdale"
            cursor.execute(
                "UPDATE Roads SET RoadName = ? WHERE RoadID = ?",
                (value, road)
            )
finally:
    if READY:
        connection.commit()
    connection.close()