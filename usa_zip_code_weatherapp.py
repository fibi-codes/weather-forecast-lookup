"""
building a weather app that pulls in weather data based on location
criterias (what you need):
- API to pull weather from
- user input asking for their location
"""


import requests
import json
import csv

def main():
    current_temp, uv, sunrise, sunset, state, city = connect_to_weather_site()

    print(f"State: {state}")
    print(f"City: {city}")
    print(f"Current Temperature: {current_temp:,}℉")
    print(f"Max UV: {uv:,}")
    print(f"Sunrise: {us_time_zone(state,sunrise)}")
    print(f"Sunset: {us_time_zone(state,sunset)}")


def us_time_zone(state, time):
    eastern = ["west virginia", "vermont", "north carolina", "south carolina", "rhode island","new jersey", "new hampshire", "maine", "maryland", "massachusetts", "deleware", "connecticut", "virginia", "new york", "georgia", "ohio", "pennsylvania", "district of columbia", "florida", "indiana", "kentucky", "michigan", "tennessee"]
    central = ["alabama", "arkansas", "illinois", "iowa", "kansas", "louisiana", "minnesota", "mississippi", "missouri", "nebraska", "north dakota", "oklahoma", "south dakota", "texas", "wisconsin"]
    alaska = ["alaska"]
    hawaii = ["hawaii"]
    mountain = ["colorado", "idaho", "montana", "new mexico", "utah", "wyoming"]
    pacific = ["california", "arizona", "nevada", "oregon", "washington"]

    if state.lower() in eastern:
        return(f"{time} ET")

    elif state.lower() in central:
        first, second = time.split(":")
        first_int = int(first)
        first_int -= 1
        return(f"{first_int}:{second} CT")

    elif state in alaska:
        first, second = time.split(":")
        first_int = int(first)
        first_int -= 4
        return(f"{first_int}:{second} AKST")

    elif state in hawaii:
        first, second = time.split(":")
        first_int = int(first)
        first_int -= 5
        return(f"{first_int}:{second} CT")

    elif state in mountain:
        first, second = time.split(":")
        first_int = int(first)
        first_int -= 2
        return(f"{first_int}:{second} CT")

    elif state.lower() in pacific:
        first, second = time.split(":")
        first_int = int(first)
        first_int -= 3
        return(f"{first_int}:{second} CT")

    else:
         return("enter US location")


def connect_to_weather_site():
    longitude, latitude, state, city, _ = zip_code_lookup()
    url = f'https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&daily=sunrise,sunset,uv_index_max&current=temperature_2m,relative_humidity_2m&timezone=America%2FNew_York&wind_speed_unit=mph&temperature_unit=fahrenheit&precipitation_unit=inch'
    data = requests.get(url)
    weather_data = data.json()
    
    current_temp = int(weather_data['current']['temperature_2m'])
    uv = int(weather_data['daily']['uv_index_max'][0])
    sunrise = weather_data['daily']['sunrise'][0].split("T")[1]
    sunset = weather_data['daily']['sunset'][0].split("T")[1]

    return current_temp, uv, sunrise, sunset, state, city


def zip_code_lookup():
    while True:
        try:
            zip_code = int(input("Zip Code: "))
            zip_code_list = f'https://zippopotam.us/US/{zip_code}'
            data = requests.get(zip_code_list)
            location_data = data.json()
            places = location_data['places']
            
            longitude = places[0]['longitude']
            latitude = places[0]['latitude']
            state = places[0]['state'].title()
            city = places[0]['place name'].title()
            country = location_data['country']

            return longitude, latitude, state, city, country

        except ValueError, KeyError:
            print("please enter valid zip code")
            continue


if __name__ == "__main__":
    main()
