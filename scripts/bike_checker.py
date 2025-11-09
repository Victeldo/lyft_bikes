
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
    output = []
    for i in station_status['data']['stations']:
        if i['station_id'] in station_ids:
            output.append({
                'station_name': get_station_name(i['station_id']),
                'num_ebikes_available': i['num_ebikes_available'],
                'num_bikes_available': i['num_bikes_available'],
                'num_docks_available': i['num_docks_available'],
                'last_reported': datetime.datetime.fromtimestamp(i['last_reported'])
            })
    return output

def print_station_status(station_status):
    print(f"Station Name: {station_status['station_name']}")
    print(f"Num Electric Bikes Available: {station_status['num_ebikes_available']}")
    print(f"Num Bikes Available (Total): {station_status['num_bikes_available']}")
    print(f"Num Docks Available: {station_status['num_docks_available']}")
    print(f"Last Reported: {station_status['last_reported']}\n")

def format_display(stations_list):
    """
    Takes the list of station dicts and returns formatted string for GUI
    """
    lines = []
    
    for station in stations_list:
        lines.append(f"{station['station_name']}")
        lines.append(f"  🚲 Total Bikes: {station['num_bikes_available']}")
        lines.append(f"  ⚡ E-bikes: {station['num_ebikes_available']}")
        lines.append(f"  🅿️  Docks: {station['num_docks_available']}")
        lines.append(f"  Updated: {station['last_reported'].strftime('%I:%M %p')}")
        lines.append("")  # blank line between stations
    
    return "\n".join(lines)

# Relevant API links
# https://gbfs.lyft.com/gbfs/2.3/bay/en/station_information.json
# https://gbfs.lyft.com/gbfs/2.3/bay/en/station_status.json