import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

class RestaurantOrderManagement:
    def __init__(self, root):
        self.root = root
        self.root.title("Restaurant Management App")

        # Menu items and their prices in USD
        self.menu_items = {"Burger": 5.99,"Pizza": 8.99, "Pasta": 7.49, "Salad": 4.99, "Soda": 1.99}

        self.exchange_rate = 1.5  # USD to AUD

        self.setup_background(root)

        # Create a frame for the order form
        self.frame = ttk.Frame(root, padding="20")
        self.frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        # Heading
        ttk.Label(self.frame, text="Restaurant Order Management", font=("Helvetica", 16)).grid(row=0, column=0, columnspan=2, pady=10)

        # Create menu item labels and quantity entries
        self.menu_labels = {}
        self.menu_quantities = {}
        for idx, (item, price) in enumerate(self.menu_items.items(), start=1):
            label = ttk.Label(self.frame, text=f"{item} - ${price:.2f}")
            label.grid(row=idx, column=0, sticky=tk.W, pady=5)
            entry = ttk.Entry(self.frame, width=10)
            entry.grid(row=idx, column=1, pady=5)
            self.menu_labels[item] = label
            self.menu_quantities[item] = entry

        # Currency selection
        ttk.Label(self.frame, text="Currency:").grid(row=len(self.menu_items)+1, column=0, sticky=tk.W)
        self.currency_var = tk.StringVar()
        currency_dropdown = ttk.Combobox(self.frame, textvariable=self.currency_var, values=["USD", "AUD"], state="readonly")
        currency_dropdown.grid(row=len(self.menu_items)+1, column=1)
        currency_dropdown.current(0)  # Default to USD
        self.currency_var.trace("w", self.update_menu_prices)

        # Place Order button
        place_order_button = ttk.Button(self.frame, text="Place Order", command=self.place_order)
        place_order_button.grid(row=len(self.menu_items)+2, column=0, columnspan=2, pady=20)

    def setup_background(self, root):
        canvas = tk.Canvas(root, width=800, height=600)
        canvas.pack(fill="both", expand=True)

        from PIL import Image, ImageTk
        img = Image.open("background.png")
        img = img.resize((800, 600))
        background_image = ImageTk.PhotoImage(img)

        canvas.create_image(0, 0, image=background_image, anchor=tk.NW)
        canvas.image = background_image  

    def update_menu_prices(self, *args):
        currency = self.currency_var.get()
        if currency == "AUD":
            symbol = "A$"
            conversion_rate = self.exchange_rate
        else:
            symbol = "$"
            conversion_rate = 1

        for item, price in self.menu_items.items():
            converted_price = price * conversion_rate
            self.menu_labels[item].config(text=f"{item} - {symbol}{converted_price:.2f}")
            
    def place_order(self):
        total_cost = 0
        order_summary = "Your Order:\n\n"
        currency = self.currency_var.get()
        if currency == "AUD":
            symbol = "A$"
            conversion_rate = self.exchange_rate
        else:
            symbol = "$"
            conversion_rate = 1

        for item, entry in self.menu_quantities.items():
            quantity_str = entry.get()
            if quantity_str.isdigit():
                quantity = int(quantity_str)
                price = self.menu_items[item] * conversion_rate
                item_cost = price * quantity
                total_cost += item_cost
                if quantity > 0:
                    order_summary += f"{item} x {quantity} @ {symbol}{price:.2f} each: {symbol}{item_cost:.2f}\n"

        if total_cost > 0:
            order_summary += f"\nTotal Cost: {symbol}{total_cost:.2f}"
            messagebox.showinfo("Order Summary", order_summary)
        else:
            messagebox.showerror("Error", "Please order at least one item.")

if __name__ == "__main__":
    root = tk.Tk()
    app = RestaurantOrderManagement(root)
    root.geometry("800x600")
    root.mainloop()