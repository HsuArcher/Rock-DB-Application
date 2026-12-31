import sqlite3

from pathlib import Path

projectFolder = Path(__file__).resolve().parent.parent
databaseFile = projectFolder / "Geology Field Notes.db"
connection = sqlite3.connect(databaseFile)

createSitesTable = '''
CREATE TABLE "CollectionSites" (
        "SiteID"        INTEGER,
        "RoadID"        INTEGER,
        "DistanceID"    INTEGER,
        "State"         TEXT,
        "DistanceValue" TEXT,
        "LocationComments"      TEXT,
        PRIMARY KEY("SiteID" AUTOINCREMENT),
        FOREIGN KEY("DistanceID") REFERENCES "DistanceMarkers"("DistanceID"),
        FOREIGN KEY("RoadID") REFERENCES "Roads"("RoadID")
)'''

createRocksTable = '''
CREATE TABLE "Rocks" (
        "RockID"        INTEGER,
        "SampleName"    TEXT,
        "SiteID"        INTEGER NOT NULL,
        "FormationID"   INTEGER NOT NULL,
        "Latitude"      REAL,
        "Longitude"     REAL,
        "MapLocation"   TEXT DEFAULT 'unknown',
        "ElevationFt"   REAL,
        "TripID"        TEXT,
        "Comments"      TEXT,
        PRIMARY KEY("RockID" AUTOINCREMENT),
        FOREIGN KEY("FormationID") REFERENCES "Formations"("FormationID"),
        FOREIGN KEY("SiteID") REFERENCES "CollectionSites"("SiteID"),
        FOREIGN KEY("TripID") REFERENCES "Trips"("TripID")
)
'''

READY = True

try:
    cursor = connection.cursor()
    cursor.execute("SELECT RockID FROM Rocks2 ORDER BY RockId")
    i = 0
    for row in cursor.fetchall():
        i = i + 1
        iRock2 = row[0]
        cursor.execute(
            "SELECT * FROM Rocks2 WHERE RockID = ?",
            (iRock2,)
        )
        iRecord2 = cursor.fetchone()
        (iSample, iSite, iFormation, iLatitude, iLongitude, iElevation, iTrip, iComments, iMap) = iRecord2
        if iLatitude:
            iLatitude = float("%13.6f" % iLatitude)
        if iLongitude:
            iLongitude = float("%13.6f" % iLongitude)
        if iElevation:
            iElevation = float("%6.1f" % iElevation)
        iRecord1 = (iSample, iSite, iFormation, iLatitude, iLongitude, iMap, iElevation, iTrip, iComments)
        print("%3d: %s" % (i, iRecord1))
        if READY:
            cursor.execute(
                "INSERT INTO Rocks (SampleName, SiteID, FormationID, Latitude, Longitude, MapLocation, ElevationFt, TripID, Comments) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                iRecord1
            )
    connection.commit()
finally:
    connection.close()