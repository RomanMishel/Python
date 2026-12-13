def converter(mpg):
    gallon = float(4.54609188)
    mile_km = float(1.609344)
    return round(mpg * mile_km / gallon, 2)