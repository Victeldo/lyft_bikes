
## Temporary measure to test out the script
########################################################
import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))
########################################################

import requests
from utils.config import station_ids, station_name_to_id
import datetime

# response = requests.get("https://gbfs.lyft.com/gbfs/2.3/bay/en/station_information.json")
response = requests.get("https://gbfs.lyft.com/gbfs/2.3/bay/en/station_status.json")
data = response.json()

# print(data['data']['stations'][0])
for i in data['data']['stations']:
    if i['station_id'] in station_ids:
        print("Station Name: ", station_name_to_id[i['station_id']])
        print("Num Electric Bikes Available: ", i['num_ebikes_available'])
        print("Num Bikes Available (Total): ", i['num_bikes_available'])
        print("Num Docks Available: ", i['num_docks_available'])
        print("Last Reported: ", datetime.datetime.fromtimestamp(i['last_reported']))
        break
# https://gbfs.lyft.com/gbfs/2.3/bay/en/station_information.json
# https://gbfs.lyft.com/gbfs/2.3/bay/en/station_status.json