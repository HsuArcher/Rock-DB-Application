########################################################################
#   Import modules
########################################################################

import re

########################################################################
#   Define Coordinate class
########################################################################

class Coordinate(float):

    SIGN = dict(N=1, S=-1, E=1, W=-1)
    SYMBOL = {1:'+', -1:'-'}
    PATTERN = re.compile(
        r'''\s*(\d+)\°\s*(\d+)\'\s*((\d+)(\.\d+)?)\"\s*([NnSsEeWw])\s*'''
    )
    FORMAT = r'''%02d°%02d'%04.1f"%s'''
    
    def __new__(cls, value):

        if value is None:
            value = 0.0
        
        try:
            value = float(value)
        except ValueError:
            pass
        
        if isinstance(value, str):
            match = cls.PATTERN.match(value)
            if match:
                (degrees, minutes, seconds, null1, null2, direction) = match.groups()
                if float(degrees) >= 180.0:
                    message = f"invalid value for degrees ({degrees} >= 180)"
                    raise ValueError(message)
                if float(minutes) >= 60.0:
                    message = f"invalid value for minutes ({minutes} >= 60)"
                    raise ValueError(message)
                if float(seconds) >= 60.0:
                    message = f"invalid value for seconds ({seconds} >= 60)"
                    raise ValueError(message)
                degrees = float(degrees)
                minutes = float(minutes)/60.0
                seconds = float(seconds)/(60.0*60.0)
                direction = direction.upper()
                value = cls.SIGN[direction]*(degrees + minutes + seconds)
            else:
                message = f"invalid {cls.__name__.lower()} string {value}"
                raise ValueError(message)
        
        if not isinstance(value, float):
            message = f"unrecognized coordinate type '{value}'"
            raise TypeError(message)

        return super().__new__(cls, float("%11.6f" % value))

    def __str__(self):

        value = float(self)
        if value >= 0.0:
            direction = self.SYMBOL[1]
        else:
            direction = self.SYMBOL[-1]
        value = abs(value)
        degrees = int(value)
        value = 60.0*(value - degrees)
        minutes = int(value)
        value = 60.0*(value - minutes)
        seconds = value

        stack = (degrees, minutes, seconds, direction)
        return (self.FORMAT % stack)

    def __repr__(self):

        name = self.__class__.__name__
        body = super().__repr__()
        return (f"{name}({body})")

########################################################################
#   Define Latitude class
########################################################################

class Latitude(Coordinate):

    SIGN = dict(N=1, S=-1)
    SYMBOL = {1:'N', -1:'S'}
    PATTERN = re.compile(
        r'''\s*(\d+)\°\s*(\d+)\'\s*((\d+)(\.\d+)?)\"\s*([NnSs])\s*'''
    )
    FORMAT = r'''%02d°%02d'%04.1f"%s'''

########################################################################
#   Define Longitude class
########################################################################

class Longitude(Coordinate):

    SIGN = dict(E=1, W=-1)
    SYMBOL = {1:'E', -1:'W'}
    PATTERN = re.compile(
        r'''\s*(\d+)\°\s*(\d+)\'\s*((\d+)(\.\d+)?)\"\s*([EeWw])\s*'''
    )
    FORMAT = r'''%02d°%02d'%04.1f"%s'''

########################################################################
#   Define Location class
########################################################################

class Location(tuple):

    def __new__(cls, value1, value2):

        pair = (Latitude(value1), Longitude(value2))
        return super().__new__(cls, pair)

    def __str__(self):

        (latitude, longitude) = self
        if (latitude != 0.0) and (longitude != 0.0):
            format = "%12s, %13s"
            return (format % self)
        else:
            return 'unknown'
    
    def __repr__(self):

        name = self.__class__.__name__
        body = (",".join([str(float(c)) for c in self]))
        return (f"{name}({body})")
