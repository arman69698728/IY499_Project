# Tax rates for each country

countries = {
    "UK": 10,
    "Bangladesh": 25,
    "Japan": 8,
    "Germany": 19,
    "USA": 7,
    "India": 15
}

# Extra rates for different fuel types
fuel_types = {
    "Petrol": 1.0,
    "Diesel": 1.1,
    "Hybrid": 0.8,
    "Electric": 0.5
}



import tkinter as tk

root = tk.Tk()
root.title("International Car Tax System")
root.geometry("450x400")

# Country and fuel types
countries = ["UK", "Bangladesh", "Japan", "Germany", "USA", "India"]
fuels = ["Petrol", "Diesel", "Hybrid", "Electric"]

# Heading
tk.Label(
    root,
    text="International Car Tax System",
    font=("Arial", 17, "bold")
).pack(pady=15)

# Country selection
tk.Label(root, text="Select Country").pack()

country_box = tk.StringVar()
tk.OptionMenu(root, country_box, *countries).pack(pady=5)

# Fuel selection
tk.Label(root, text="Select Fuel Type").pack()

fuel_box = tk.StringVar()
tk.OptionMenu(root, fuel_box, *fuels).pack(pady=5)

# Enter car price
tk.Label(root, text="Enter Car Price").pack(pady=5)

price_entry = tk.Entry(root)
price_entry.pack(pady=5)

root.mainloop()

