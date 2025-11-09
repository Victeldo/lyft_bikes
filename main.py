from scripts.bike_checker import fetch_station_status, format_station_status

def main():
    data = fetch_station_status()
    output = format_station_status(data)

if __name__ == "__main__":
    main()