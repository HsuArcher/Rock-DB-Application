import sqlite3

def sort_list(stack):

	return sorted([s for s in stack if s is not None])

class Database:
	def __init__(self, db_file):
		self.connection = sqlite3.connect(db_file)
		self.cursor = self.connection.cursor()

# =====================================================
# Getters
# =====================================================

	def get_formations(self):
		
		self.cursor.execute(" SELECT FormationName FROM Formations ORDER BY FormationID ")
		rows = self.cursor.fetchall()
		formations = []
		for row in rows:
			formations.append(row[0])
		return sort_list(formations)

	def get_periods(self):
		
		self.cursor.execute(" SELECT PeriodName FROM Periods ORDER By PeriodID")
		rows = self.cursor.fetchall()
		periods = []
		for row in rows:
			periods.append(row[0])
		return sort_list(periods)

	def get_regions(self):
		
		self.cursor.execute(" SELECT RegionName FROM Regions ORDER By RegionID" )
		rows = self.cursor.fetchall()
		regions = []
		for row in rows:
			regions.append(row[0])
		return sort_list(regions)

	def get_roads(self):
		
		self.cursor.execute(" SELECT RoadName FROM Roads ORDER BY RoadID ")
		rows = self.cursor.fetchall()
		roads = []
		for row in rows:
			roads.append(row[0])
		return sort_list(roads)

	def get_trips(self):
		self.cursor.execute(" SELECT TripName FROM Trips ORDER BY TripID ")
		rows = self.cursor.fetchall()
		trips = []
		for row in rows:
			trips.append(row[0])
		return sort_list(trips)

	def get_collection_dates(self):
		
		self.cursor.execute(" SELECT CollectionDate FROM Trips ORDER BY TripID ")
		rows = self.cursor.fetchall()
		dates = []
		for row in rows:
			dates.append(row[0])
		return sort_list(dates)

	def get_location_comments(self, roadName, distanceCategory, distanceValue):

		self.cursor.execute(
			" SELECT RoadID FROM Roads WHERE RoadName = ?",
			(roadName,)
		)
		roadID = self.cursor.fetchone()
		self.cursor.execute(
			" SELECT DistanceID FROM DistanceMarkers WHERE DistanceCategory = ?",
			(distanceCategory,)
		)
		distanceID = self.cursor.fetchone()
		self.cursor.execute(
			" SELECT LocationComments FROM CollectionSites Where RoadID = ? AND DistanceID = ? AND DistanceValue = ?", 
		    (roadID[0], distanceID[0], distanceValue)
		)

		result = self.cursor.fetchone()
		if result:
			return result[0]
		else:
			return None

	def get_all_location_comments(self):

		self.cursor.execute(""" SELECT DISTINCT LocationComments FROM CollectionSites 
								WHERE LocationComments IS NOT NULL AND LocationComments != '' ORDER BY LocationComments """)
		rows = self.cursor.fetchall()
		comments = []
		for row in rows:
			comments.append(row[0])
		return sort_list(comments)


	def get_distance_categories(self):
		
		self.cursor.execute(" SELECT DistanceCategory FROM DistanceMarkers ORDER BY DistanceID ")
		rows = self.cursor.fetchall()
		categories = []
		for row in rows:
			categories.append(row[0])
		return sort_list(categories)

	def get_period_from_formation(self, formation_name):
		
		self.cursor.execute(""" Select Periods.PeriodName FROM Formations 
		                    JOIN Periods ON Formations.PeriodID = Periods.PeriodID 
							WHERE Formations.FormationName = ?""", (formation_name,))
		row = self.cursor.fetchone()
		if row:
			return row[0]
		else:
			return None
	
	def get_trip_date(self, trip_name):
		
		self.cursor.execute(
			"SELECT CollectionDate FROM Trips WHERE TripName = ?",
			(trip_name,)
		)
		row = self.cursor.fetchone()
		if row:
			return row[0]
		else:
			return None

	def get_all_rocks(self):
		
		self.cursor.execute("SELECT SampleName FROM Rocks ORDER BY SampleName")
		rows = self.cursor.fetchall()
		rocks = []
		for row in rows:
			rocks.append(row[0])
		return sort_list(rocks)
	
# =====================================================
# Adders
# =====================================================

	def add_formation(self, formation_name, period_name):
		formation_name = formation_name.strip()
		period_name = period_name.strip()

		self.cursor.execute("SELECT PeriodID FROM Periods WHERE PeriodName = ?", (period_name,))
		period_id = self.cursor.fetchone()

		if period_id:
			period_id = period_id[0]
			self.cursor.execute("INSERT INTO Formations (FormationName, PeriodID) VALUES (?, ?)", (formation_name, period_id))
			self.connection.commit()
			return self.cursor.lastrowid
		else:
			raise ValueError(f"Period '{period_name}' not found in the database.")

	def add_period(self, period_name):
		period_name = period_name.strip()

		self.cursor.execute("INSERT INTO Periods (PeriodName) VALUES (?)", (period_name,))

		self.connection.commit()

		return self.cursor.lastrowid

	def add_region(self, region_name):
		region_name = region_name.strip()

		self.cursor.execute("INSERT INTO Regions (RegionName) VALUES (?)", (region_name,))

		self.connection.commit()

		return self.cursor.lastrowid

	def add_trip(self, trip_name, collection_date):
		trip_name = trip_name.strip()
		collection_date = collection_date.strip()

		self.cursor.execute("INSERT INTO Trips (TripName, CollectionDate) VALUES (?, ?)", (trip_name, collection_date))

		self.connection.commit()

		return self.cursor.lastrowid

	def add_distance_category(self, distance_category):
		distance_category = distance_category.strip()

		self.cursor.execute("INSERT INTO DistanceMarkers (DistanceCategory) VALUES (?)", (distance_category,))

		self.connection.commit()

		return self.cursor.lastrowid

	def add_road(self, road_name, region_name, location_name):
		road_name = road_name.strip()
		region_name = region_name.strip()
		location_name = location_name.strip()

		self.cursor.execute( "SELECT RegionID FROM Regions WHERE RegionName = ?", (region_name,))

		region_id = self.cursor.fetchone()

		region_id = region_id[0]

		self.cursor.execute("INSERT INTO Roads (Location, RoadName, RegionID) VALUES (?, ?, ?)", (location_name, road_name, region_id))
		self.connection.commit()

		return self.cursor.lastrowid
	

	def get_or_add_collection_site(
		self, road_name, distance_category, state, distance_value, location_comments
	):

		road_name = road_name.strip()
		distance_category = distance_category.strip()
		state = state.strip()
		distance_value = distance_value.strip()
		location_comments = location_comments.strip()

		# Find RoadID
		self.cursor.execute(
			"SELECT RoadID FROM Roads WHERE RoadName = ?",
			(road_name,)
		)
		road = self.cursor.fetchone()
		if not road:
			raise ValueError("Road not found.")
		road_id = road[0]

		# Find DistanceID
		self.cursor.execute(
			"SELECT DistanceID FROM DistanceMarkers WHERE DistanceCategory = ?",
			(distance_category,)
		)
		distance = self.cursor.fetchone()
		if not distance:
			raise ValueError("Distance category not found.")
		distance_id = distance[0]

		# Check whether CollectionSite already exists
		self.cursor.execute(
			"SELECT SiteID FROM CollectionSites WHERE RoadID = ? AND DistanceID = ? AND State = ? AND DistanceValue = ?",
			(road_id, distance_id, state, distance_value)
		)
		site = self.cursor.fetchone()

		# Existing site
		if site:
			print("Using existing CollectionSite:", site[0])
			return site[0]

		# Otherwise create a new site
		self.cursor.execute(
			"INSERT INTO CollectionSites (RoadID, DistanceID, State, DistanceValue, LocationComments) VALUES (?, ?, ?, ?, ?)",
			(road_id, distance_id, state, distance_value, location_comments)
		)

		site_id = self.cursor.lastrowid

		print("Created new CollectionSite:", site_id)

		return site_id

	def add_rock(self, rock):

		try: 
			# Checks if the rock already exists in the DB
			self.cursor.execute("SELECT SampleName FROM Rocks WHERE SampleName = ?", (rock.sample_name,))

			if self.cursor.fetchone():
				raise ValueError("Rock with this sample name already exists.")

			# Find Trip
			self.cursor.execute("SELECT TripID FROM Trips WHERE TripName= (?) AND CollectionDate= (?)", (rock.trip_name, rock.collection_date))
			trip = self.cursor.fetchone()

			if not trip:
				raise ValueError("Trip not found.")

			trip_id = trip[0]

			# Get or Add a Collection Site

			site_id = self.get_or_add_collection_site(
				rock.road_name, 
				rock.distance_category,
				rock.state,
				rock.distance_value, 
				rock.location_comments
			)

			# Find Formation
			self.cursor.execute("SELECT FormationID FROM Formations WHERE FormationName = (?)", (rock.formation,))
			formation_id = self.cursor.fetchone()

			formation_id = formation_id[0]

			# Add Rock	
			self.cursor.execute("INSERT INTO Rocks (SampleName, SiteID, FormationID, Latitude, Longitude, MapLocation, ElevationFt, TripID, Comments) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", 
				(rock.sample_name, site_id, formation_id, rock.latitude, rock.longitude, rock.location, rock.elevation, trip_id, rock.comments))
			self.connection.commit()

			return rock.sample_name
		
		except Exception :

			self.connection.rollback()

			raise

# =====================================================
# Delete
# =====================================================


	def delete_formation(self, formation_name, period_name):
		formation_name = formation_name.strip()
		period_name = period_name.strip()

		self.cursor.execute("SELECT PeriodID FROM Periods WHERE PeriodName = ?", (period_name,))
		period_id = self.cursor.fetchone()

		if period_id:
			period_id = period_id[0]
			self.cursor.execute("DELETE FROM Formations WHERE FormationName = ? AND PeriodID = ?", (formation_name, period_id))
			self.connection.commit()
			return True
		else:
			raise ValueError(f"Period '{period_name}' not found in the database.")

	def delete_period(self, period_name):
		period_name = period_name.strip()

		self.cursor.execute("DELETE FROM Periods WHERE PeriodName = ?", (period_name,))
		self.connection.commit()

		return True

	def delete_region(self, region_name):
		region_name = region_name.strip()

		self.cursor.execute("DELETE FROM Regions WHERE RegionName = ?", (region_name,))
		self.connection.commit()

		return True

	def delete_trip(self, trip_name, collection_date):
		trip_name = trip_name.strip()
		collection_date = collection_date.strip()

		self.cursor.execute("DELETE FROM Trips WHERE TripName = ? AND CollectionDate = ?", (trip_name, collection_date))

		self.connection.commit()

		return True

	def delete_distance_category(self, distance_category):
		distance_category = distance_category.strip()

		self.cursor.execute("DELETE FROM DistanceMarkers WHERE DistanceCategory = ?", (distance_category,))

		self.connection.commit()

		return True

	def delete_road(self, road_name, region_name, location_name):
		road_name = road_name.strip()
		region_name = region_name.strip()
		location_name = location_name.strip()

		self.cursor.execute("SELECT RegionID FROM Regions WHERE RegionName = ?", (region_name,))
	
		region_id = self.cursor.fetchone()

		region_id = region_id[0]

		self.cursor.execute("DELETE FROM Roads WHERE RoadName = ? AND RegionID = ?", (road_name, region_id))
		self.connection.commit()

		return True
	

	def delete_collection_site(self, road_name, distance_category, state, distance_value, location_comments):

		road_name = road_name.strip()
		distance_category = distance_category.strip()
		state = state.strip()
		distance_value = distance_value.strip()
		location_comments = location_comments.strip()

		# Find RoadID
		self.cursor.execute(
			"SELECT RoadID FROM Roads WHERE RoadName = ?", (road_name,)
		)

		road = self.cursor.fetchone()

		if not road:
			raise ValueError("Road not found.")

		road_id = road[0]

		# Find DistanceID
		self.cursor.execute(""" SELECT DistanceID FROM DistanceMarkers WHERE DistanceCategory = ? """,(distance_category,))

		distance = self.cursor.fetchone()

		if not distance:
			raise ValueError("Distance category not found.")

		distance_id = distance[0]

		# Otherwise create a new site
		self.cursor.execute(""" DELETE FROM CollectionSites WHERE RoadID = ? AND DistanceID = ? AND State = ? AND DistanceValue = ? """,
			(road_id, distance_id, state, distance_value)
		)

		return True

	def delete_rock(self, sample_name):
		self.delete_view()

		self.cursor.execute("SELECT SiteID FROM Rocks WHERE SampleName = ?", (sample_name,))	

		site_id = self.cursor.fetchone()[0]		

		self.cursor.execute("DELETE FROM Rocks WHERE SampleName = ?", (sample_name,))

		self.cursor.execute("SELECT COUNT(*) FROM Rocks WHERE SiteID = ?", (site_id,))
		rock_count = self.cursor.fetchone()[0]

		if rock_count == 0:
			self.cursor.execute("DELETE FROM CollectionSites WHERE SiteID = ?",(site_id,))

		self.connection.commit()

		self.create_view()

		return 

# =====================================================
# Updaters
# =====================================================



# =====================================================
# Views
# =====================================================

	def delete_view(self):
		self.cursor.execute("DROP VIEW IF EXISTS RockView")
		self.cursor.execute("DROP VIEW IF EXISTS ContentsView")
		 
	def create_view(self):
		with open("RockView.sql", "r") as file:
			sql_script = file.read()

		self.cursor.executescript(sql_script)

		self.connection.commit()

		with open("ContentsView.sql", "r") as file:
			sql_script = file.read()

		self.cursor.executescript(sql_script)

		self.connection.commit()

	def close(self):
		self.connection.close()



