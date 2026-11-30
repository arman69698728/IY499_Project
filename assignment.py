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

# Create the main window
root = tk.Tk()
root.title("International Car Tax System")
root.geometry("450x400")



# Run the window
root.mainloop()
