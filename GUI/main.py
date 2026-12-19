from pathlib import Path
from database import Database
from rock_app import RockApp

projectFolder = Path(__file__).resolve().parent.parent
databaseFile = projectFolder / "Geology Field Notes.db"
database = Database(databaseFile)

try:
    app = RockApp(database)
    app.run()
finally:
    database.close()