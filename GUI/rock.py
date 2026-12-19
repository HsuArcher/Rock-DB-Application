
from coordinate import Location

class Rock(object):

    def __init__(
        self, sample_name, trip_name, collection_date, road_name, distance_category,
        state, distance_value, location_comments, latitude, longitude, elevation,
        formation, comments
    ): 
        
        self.sample_name = sample_name
        self.trip_name = trip_name
        self.collection_date = collection_date
        self.road_name = road_name
        self.distance_category = distance_category
        self.state = state
        self.distance_value = distance_value
        self.latitude = float(latitude)
        self.longitude = float(longitude)
        self.location = str(Location(latitude, longitude))
        self.elevation = elevation
        self.formation = formation
        self.comments = comments
        self.location_comments = location_comments
        

