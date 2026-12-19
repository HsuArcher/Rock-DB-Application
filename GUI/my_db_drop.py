import sqlite3

from pathlib import Path

projectFolder = Path(__file__).resolve().parent.parent
databaseFile = projectFolder / "Geology Field Notes.db"
connection = sqlite3.connect(databaseFile)

try:
    cursor = connection.cursor()
    cursor.execute("DROP TABLE IF EXISTS Rocks2")
    connection.commit()
finally:
    connection.close()