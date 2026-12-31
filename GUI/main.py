from pathlib import Path
from database import Database
from rock_app_test import RockApp

projectFolder = Path(__file__).resolve().parent.parent
databaseFile = projectFolder / "Geology Field Notes - Copy.db"
database = Database(databaseFile)

try:
    app = RockApp(database)
    app.run()
finally:
    database.close()