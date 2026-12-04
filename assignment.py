# Tax rates for each country
tax_rates = {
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

# Calculate car tax
def calculate_tax():
    country = country_box.get()
    fuel = fuel_box.get()
    price = float(price_entry.get())

    tax = price * tax_rates[country] / 100
    tax = tax * fuel_types[fuel]

    total = price + tax

    result_label.config(
        text=f"Car Tax: {tax:.2f}\nTotal Price: {total:.2f}"
    )

import tkinter as tk

# Create the main window
root = tk.Tk()
root.title("International Car Tax System")
root.geometry("450x450")

# Country and fuel options
country_list = ["UK", "Bangladesh", "Japan", "Germany", "USA", "India"]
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
tk.OptionMenu(root, country_box, *country_list).pack(pady=5)

# Fuel selection
tk.Label(root, text="Select Fuel Type").pack()

fuel_box = tk.StringVar()
tk.OptionMenu(root, fuel_box, *fuels).pack(pady=5)

# Enter car price
tk.Label(root, text="Enter Car Price").pack(pady=5)

price_entry = tk.Entry(root)
price_entry.pack(pady=5)

# Calculate button
tk.Button(
    root,
    text="Calculate Tax",
    command=calculate_tax
).pack(pady=10)

# Show result
result_label = tk.Label(
    root,
    text="",
    font=("Arial", 13, "bold")
)
result_label.pack(pady=10)

# Run the program
root.mainloop()
