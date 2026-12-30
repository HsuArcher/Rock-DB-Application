import sqlite3

from pathlib import Path

projectFolder = Path(__file__).resolve().parent.parent
databaseFile = projectFolder / "Geology Field Notes.db"
connection = sqlite3.connect(databaseFile)

READY = True
TABLE = "Custom"

try:
    cursor = connection.cursor()
    if READY:
        if TABLE == "Sites":
            for site in [322]:
                value = 124
                cursor.execute(
                    "UPDATE CollectionSites SET RoadID = ? WHERE SiteID = ?",
                    (value, site)
                )
        elif TABLE == "Distance":
            value = 0
            for site in [230]:
                value = 2
                cursor.execute(
                    "UPDATE CollectionSites SET DistanceID = ? WHERE SiteID = ?",
                    (2, site)
                )
                cursor.execute(
                    "UPDATE CollectionSites SET DistanceValue = ? WHERE SiteID = ?",
                    (value, site)
                )
        elif TABLE == 'Roads':
            location = "Onion Creek"
            roadName = f"UT 128, {location}"
            regionID = 18
            cursor.execute(
                "INSERT INTO Roads (Location, RoadName, RegionID) VALUES (?, ?, ?)",
                (location, roadName, regionID)
            )
        elif TABLE == "Rocks":
            for rock in range(659, 670):
                value = 345
                cursor.execute(
                    "UPDATE Rocks SET SiteID = ? WHERE RockID = ?",
                    (value, rock)
                )
        elif TABLE == 'Custom':
            cursor.execute(
                "UPDATE Roads SET Location = ? WHERE RoadID = ?",
                ("Billy Lawrence trailhead", 109)
            )
finally:
    if READY:
        connection.commit()
    connection.close()