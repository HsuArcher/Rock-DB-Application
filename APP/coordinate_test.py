from coordinate import Latitude, Longitude, Location

FORMAT = "%20s:  %13.8f --> %13s --> %13s"

LATITUDES = [
    34.15832,
    r'''34°19'24.5"N''',
    r''' 11°  05'   24" S '''
]

LONGITUDES = [
    83.58293,
    r'''111°35'07.1"W''',
    r''' 13°  27'   18.3" E '''
]

def test_latitude():

    print("Latitude Test")

    for s in LATITUDES: 
        latitude = Latitude(s)
        line = (s, float(latitude), latitude, repr(latitude))
        print(FORMAT % line)
    print()

def test_longitude():

    print("Longitude Test")

    for s in LONGITUDES: 
        longitude = Longitude(s)
        line = (s, float(longitude), longitude, repr(longitude))
        print(FORMAT % line)
    print()

def test_location():

    print("Location Test")
    format = "%s --> %s"

    for i in range(len(LATITUDES)): 
        location = Location(LATITUDES[i], LONGITUDES[i])
        line = (location, repr(location))
        print(format % line)
    print()
