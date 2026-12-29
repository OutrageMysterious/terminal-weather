import datetime
import requests
import time
import os

os.system('cls' if os.name == 'nt' else 'clear')

long_lat_api_call = "http://api.openweathermap.org/geo/1.0/direct?"
long_lat_api_call_zip = "http://api.openweathermap.org/geo/1.0/zip?"

try:
    API_KEY = open('api_key.txt', 'r').read()
except FileNotFoundError:
    API_KEY = input("Please provide an API key. To get an API key, go to https://home.openweathermap.org/api_keys and put the key here. Or, create a file named \"api_key.txt\" and paste the key there. \n > ")

print("API_KEY found.")
time.sleep(1)

while True:
    try:
        CITY = input("What city would you like weather data from? \n > ")

        # ZIP_CODE = "######"
        url = long_lat_api_call + "&q=" + CITY + "," + "MA" + "," + "US" + "&limit=1&appid=" + API_KEY
        # for zip_code url = long_lat_api_call_zip + "&zip=" + ZIP_CODE + "," + "US" + "&limit=1&appid=" + API_KEY
        response = requests.get(url).json()
        lat = response[0]["lat"]
        lon = response[0]["lon"]
    except IndexError:
        print("Please try again. Please input a vaild city name.")
        time.sleep(2)
        os.system('cls' if os.name == 'nt' else 'clear')
    else:
        break



base_url = "https://api.openweathermap.org/data/2.5/weather?"

url = base_url + "lat=" + str(lat) + "&lon=" + str(lon) + "&appid=" + API_KEY + "&units=imperial"

time.sleep(2)
os.system('cls' if os.name == 'nt' else 'clear')

while True:
    response = requests.get(url).json()

    # print(response)

    print(f"Weather in {CITY} at {lon} lon, {lat} lat")

    if response["weather"][0]["main"].lower() != response["weather"][0]["description"].lower():
        print(f"It is currently {response["weather"][0]["main"].lower()}y.")
        print(f"There is {response["weather"][0]["description"].lower()}.")
    else:
        print(f"It is currently {response["weather"][0]["main"].lower()}y.")

    print(f"The temperature is currently {response["main"]["temp"]}°C. It currently feels like {response["main"]["feels_like"]}°C.")
    print(f"The humidity is currently {response["main"]["humidity"]}%.")

    dt = datetime.datetime.now()
    print(f"Recorded at {dt.strftime("%c")}")


    print("Press any key to update or q to quit.")
    x = input("> ")
    if x.lower() == "q":
        break
    os.system('cls' if os.name == 'nt' else 'clear')
    




