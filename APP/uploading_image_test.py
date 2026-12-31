from PIL import Image, ExifTags

def dms_to_decimal(dms, ref):
    degrees = float(dms[0])
    minutes = float(dms[1]) / 60.0
    seconds = float(dms[2]) / 3600.0
    decimal = degrees + minutes + seconds
    if ref in ['S', 'W']:
        decimal = -decimal
    return round(decimal, 6)

def meter_to_feet(meters):
    return round(meters * 3.28084, 2)   

def get_gps_data(image_path):
    with Image.open(image_path) as img:
        exif = img.getexif()
        # 34853 (0x8825) is the standard tag ID for GPSInfo
        gps_ifd = exif.get_ifd(0x8825)
        
        if not gps_ifd:
            return None

        gps_data = {
            ExifTags.GPSTAGS.get(tag, tag): val 
            for tag, val in gps_ifd.items()
        }

        lat = gps_data['GPSLatitude']
        lon = gps_data['GPSLongitude']

        latd = dms_to_decimal(lat, gps_data['GPSLatitudeRef'])
        lond = dms_to_decimal(lon, gps_data['GPSLongitudeRef'])

        alt = float(gps_data.get('GPSAltitude', 0))
        alt_feet = meter_to_feet(alt)

        return {"latitude": lat, "longitude": lon, "altitude": alt, "altitude_feet": alt_feet, "latitude_decimal": latd, "longitude_decimal": lond}

print(get_gps_data("502-03C Larson Spring Formation.jpeg"))
