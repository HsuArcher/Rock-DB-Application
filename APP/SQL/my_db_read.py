import sqlite3

from pathlib import Path

projectFolder = Path(__file__).resolve().parent.parent
databaseFile = projectFolder / "Geology Field Notes.db"
connection = sqlite3.connect(databaseFile)

try:
    cursor = connection.cursor()
    cursor.execute("SELECT RockID FROM Rocks ORDER BY RockID")
    for row in cursor.fetchall():
        rock = row[0]
        cursor.execute(
             "SELECT MapLocation FROM Rocks WHERE RockID = ?",
             (rock,)
        )
        row = cursor.fetchone()
        location = row[0] if row else None
        print("%-12s:  |%s|" % (rock, location)) 
finally:
    connection.close()