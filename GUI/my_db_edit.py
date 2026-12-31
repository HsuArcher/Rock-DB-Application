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
        elif TABLE == "AllRocks":
            cursor.execute("SELECT RockID FROM Rocks ORDER BY RockID")
            for row in cursor.fetchall():
                rockID = row[0]
                cursor.execute(
                    "SELECT SampleName, SiteID FROM Rocks WHERE RockID = ?",
                    (rockID,)
                )
                (sampleName, siteID) = cursor.fetchone()
                cursor.execute(
                    "SELECT RoadID FROM CollectionSites WHERE SiteID = ?",
                    (siteID,)
                )
                (roadID,) = cursor.fetchone()
                cursor.execute(
                    "SELECT RoadName FROM Roads WHERE RoadID = ?",
                    (roadID,)
                )
                (roadName,) = cursor.fetchone()
                words = roadName.split(",").pop(0).split(" ")
                if len(words) > 1:
                    prefix = words[-2]
                    newName = f"{prefix} {sampleName}"
                else:
                    newName = sampleName
                print(f"{rockID}: {sampleName} --> {newName}")
                cursor.execute(
                    "UPDATE Rocks SET SampleName = ? WHERE RockID = ?",
                    (newName, rockID)
                )
        elif TABLE == 'Custom':
            cursor.execute(
                "UPDATE Roads SET RoadName = ? WHERE RoadID = ?",
                ("N Spur Cross Road, Cave Creek, AZ", 84)
            )
finally:
    if READY:
        connection.commit()
    connection.close()