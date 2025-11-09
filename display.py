import tkinter as tk
from scripts.bike_checker import fetch_station_status, format_display, format_station_status, format_display

def create_window():
    # Create main window
    window = tk.Tk()
    window.title("Bike Availability")
    window.geometry("400x300")  # width x height
    
    # Create a label for displaying text
    label = tk.Label(
        window,
        text="Loading...",
        font=("Courier", 14),  # monospace font
        justify="left",
        padx=20,
        pady=20
    )
    label.pack()
    
    return window, label

def update_display(label):
    """Fetch data and update the label"""
    raw_data = fetch_station_status()
    stations_list = format_station_status(raw_data)
    formatted_text = format_display(stations_list)
    label.config(text=formatted_text)

def main():
    window, label = create_window()
    
    # Initial update
    update_display(label)
    
    # Refresh every 90 seconds (90000 milliseconds)
    def refresh():
        update_display(label)
        window.after(90000, refresh)  # Schedule next refresh
    
    window.after(90000, refresh)  # Start refresh loop
    
    window.mainloop()  # Keep window open

if __name__ == "__main__":
    main()