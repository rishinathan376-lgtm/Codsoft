import tkinter as tk
from tkinter import messagebox, ttk
import requests
import matplotlib.pyplot as plt

weather_data_list = []
API_KEY = "b6907d289e10d714a6e88b30761fae22"  # Test key (for demo use only)
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

class WeatherFetcher:
    def __init__(self, city):  # ✅ Fixed constructor
        self.city = city

    def get_weather(self, unit="metric"):
        params = {"q": self.city, "appid": API_KEY, "units": unit}
        try:
            response = requests.get(BASE_URL, params=params)
            if response.status_code != 200:
                messagebox.showerror("Error", f"City '{self.city}' not found or invalid API key!")
                return None

            data = response.json()
            temp = data["main"]["temp"]
            humidity = data["main"]["humidity"]
            condition = data["weather"][0]["description"].capitalize()
            wind = data["wind"]["speed"]

            return {
                "city": self.city,
                "temperature": temp,
                "humidity": humidity,
                "condition": condition,
                "wind": wind,
                "unit": "°C" if unit == "metric" else "°F"
            }

        except Exception as e:
            messagebox.showerror("Error", f"Network error: {e}")
            return None


def fetch_weather():
    city = entry_city.get().strip()
    if not city:
        messagebox.showerror("Input Error", "Please enter a city name.")
        return

    unit = unit_var.get()
    wf = WeatherFetcher(city)
    weather_info = wf.get_weather(unit)

    if weather_info:
        weather_data_list.append(weather_info)
        output_text = (
            f"🌍 City: {weather_info['city']}\n"
            f"🌡 Temperature: {weather_info['temperature']} {weather_info['unit']}\n"
            f"💧 Humidity: {weather_info['humidity']}%\n"
            f"🌬 Wind Speed: {weather_info['wind']} m/s\n"
            f"⛅ Condition: {weather_info['condition']}"
        )
        label_result.config(text=output_text, fg="blue")


def show_history():
    if not weather_data_list:
        messagebox.showinfo("No Data", "No weather records available.")
        return

    record_text = "---- Weather History ----\n"
    for record in weather_data_list:
        record_text += (
            f"{record['city']} - {record['temperature']} {record['unit']}, "
            f"{record['condition']}, Humidity {record['humidity']}%\n"
        )
    messagebox.showinfo("Weather History", record_text)


def visualize_data():
    if not weather_data_list:
        messagebox.showinfo("No Data", "No weather data to visualize.")
        return

    cities = [data["city"] for data in weather_data_list]
    temps = [data["temperature"] for data in weather_data_list]

    plt.bar(cities, temps, color="skyblue")
    plt.title("City Temperature Comparison")
    plt.xlabel("Cities")
    plt.ylabel(f"Temperature ({weather_data_list[-1]['unit']})")
    plt.grid(True)
    plt.show()


root = tk.Tk()
root.title("Smart Weather Dashboard")
root.geometry("500x500")
root.config(bg="#eaf4fc")

tk.Label(root, text="🌦 Smart Weather Dashboard", font=("Arial", 18, "bold"), bg="#eaf4fc", fg="darkblue").pack(pady=10)
tk.Label(root, text="Enter City Name:", bg="#eaf4fc").pack()
entry_city = tk.Entry(root, width=35)
entry_city.pack(pady=5)

unit_var = tk.StringVar(value="metric")
unit_frame = tk.Frame(root, bg="#eaf4fc")
unit_frame.pack()
tk.Label(unit_frame, text="Select Unit:", bg="#eaf4fc").pack(side=tk.LEFT)
ttk.Radiobutton(unit_frame, text="Celsius", variable=unit_var, value="metric").pack(side=tk.LEFT, padx=5)
ttk.Radiobutton(unit_frame, text="Fahrenheit", variable=unit_var, value="imperial").pack(side=tk.LEFT)

tk.Button(root, text="Get Weather", command=fetch_weather, bg="#90ee90").pack(pady=10)
tk.Button(root, text="Show History", command=show_history, bg="#add8e6").pack(pady=5)
tk.Button(root, text="Visualize Data", command=visualize_data, bg="#f0e68c").pack(pady=5)

label_result = tk.Label(root, text="", font=("Arial", 12), bg="#eaf4fc", justify="left")
label_result.pack(pady=20)

root.mainloop()
