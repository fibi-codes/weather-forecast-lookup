import requests
import json
import csv
import re


def main():
    try:
        current_temp, uv, sunrise, sunset, timezone, six_day_temp_max, six_day_temp_min = connect_to_weather_site()

        print(f"Current Temperature: {current_temp:,}℉")
        weather_forecast_for_week(six_day_temp_max, six_day_temp_min)
        print(f"Max UV: {uv:,}")
        print(f"Sunrise: {sunrise}")
        print(f"Sunset: {sunset}")
        print(f"Timezone: {timezone}")

    except:
        print("City/Country not found. Please try again")


def connect_to_weather_site():
    longitude, latitude = city_lookup()
    
    url = f'https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&daily=sunrise,sunset,uv_index_max,temperature_2m_max,temperature_2m_min&current=temperature_2m,relative_humidity_2m&timezone=auto&wind_speed_unit=mph&temperature_unit=fahrenheit&precipitation_unit=inch'
    data = requests.get(url)
    weather_data = data.json()
    
    current_temp = int(weather_data['current']['temperature_2m'])
    six_day_temp_max = weather_data['daily']['temperature_2m_max']
    six_day_temp_min = weather_data['daily']['temperature_2m_min']
    uv = int(weather_data['daily']['uv_index_max'][0])
    sunrise = weather_data['daily']['sunrise'][0].split("T")[1]
    sunset = weather_data['daily']['sunset'][0].split("T")[1]
    timezone = weather_data['timezone']
    
    return current_temp, uv, sunrise, sunset, timezone, six_day_temp_max, six_day_temp_min


def weather_forecast_for_week(six_day_temp_max, six_day_temp_min):
    day_count = 1
    bracket_slicing = 0

    for _ in range(6):
        if day_count <= 7:
            day_count += 1
            bracket_slicing += 1
            print(f"Day: {day_count}, Max Temp: {six_day_temp_max[bracket_slicing]}, Min Temp: {six_day_temp_min[bracket_slicing]}")


def city_lookup():
    city_search = requests.get(f"https://api.api-ninjas.com/v1/geocoding?city={user_city()}&country={user_country()}", 
                            headers={"X-Api-Key": "9ZBWNyqoWqj4p5mZfNH8rxuWngo0WiiskuU5Mdsn"},
                            timeout=10
                            )
    city_search.raise_for_status()
    city_data = city_search.json()
    longitude = city_data[0]['longitude']
    latitude = city_data[0]['latitude']

    return longitude, latitude


def user_country():
    country = input("Country: ").title()
    country_regex_validation = r"^([a-zA-Z\s-]+)$"

    while not re.search(country_regex_validation, country):
        print("please enter city")
        country = input("City: ").title().strip()

    with open('data.csv', newline="") as file:
        country_data = csv.DictReader(file)
        for row in country_data:
            if country in row['Name']:
                return(row['Code']).lower()
            else:
                pass


def user_city():
    city = input("City: ").title().strip()
    city_regex_validation = r"^([a-zA-Z\s-]+)$"

    while not re.search(city_regex_validation, city):
        print("please enter city")
        city = input("City: ").title().strip()

    city_hyphen = r"^[a-zA-Z]+(\s?-?)[a-zA-Z]+(\s?-?)*([a-zA-Z]+)*"

    if re.search(city_hyphen, city):
        return(city.replace(" ", "%20"))
    else:
        return city
  

if __name__ == "__main__":
    main()
