
import requests
from utils.config import station_ids, station_name_to_id
import datetime

# response = requests.get("https://gbfs.lyft.com/gbfs/2.3/bay/en/station_information.json")
response = requests.get("https://gbfs.lyft.com/gbfs/2.3/bay/en/station_status.json")
data = response.json()

def fetch_station_status():
    response = requests.get("https://gbfs.lyft.com/gbfs/2.3/bay/en/station_status.json")
    data = response.json()
    return data

# Currently hardcoded but will extend if using geolocation to find the station name
def get_station_name(station_id):
    return station_name_to_id[station_id]

def format_station_status(station_status):
    for i in station_status['data']['stations']:
        if i['station_id'] in station_ids:
            print(f"Station Name: {get_station_name(i['station_id'])}")
            print(f"Num Electric Bikes Available: {i['num_ebikes_available']}")
            print(f"Num Bikes Available (Total): {i['num_bikes_available']}")
            print(f"Num Docks Available: {i['num_docks_available']}")
            print(f"Last Reported: {datetime.datetime.fromtimestamp(i['last_reported'])}\n")

# print(data['data']['stations'][0])
def main():
    data = fetch_station_status()
    output = format_station_status(data)
    print(output)

if __name__ == "__main__":
    main()

# Relevant API links
# https://gbfs.lyft.com/gbfs/2.3/bay/en/station_information.json
# https://gbfs.lyft.com/gbfs/2.3/bay/en/station_status.json