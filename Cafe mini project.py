# ===============================
# Python Cafe Billing System - Complete GUI Version
# Features:
# - Menu display
# - Add items with quantity
# - GST (5%) calculation
# - Discount (10% if subtotal >= 300)
# - GUI using Tkinter
# ===============================

import tkinter as tk
from tkinter import messagebox

# -------------------------------
# 1️⃣ DATA: Menu & Variables
# -------------------------------
menu = {
    "burger": 45,
    "sandwich": 40,
    "pizza": 70,
    "pasta": 65,
    "cold coffee": 50,
    "hot coffee": 50,
    "chai": 30
}

total_bill = 0  # Running total


# -------------------------------
# 2️⃣ FUNCTIONS: Business Logic
# -------------------------------

def add_item():
    """
    Function to add item and quantity to total bill.
    Handles errors for invalid item or quantity.
    """
    global total_bill
    item = item_entry.get().strip().lower()
    qty = qty_entry.get()

    # Validate item
    if item not in menu:
        messagebox.showerror("Error", f"{item.title()} is not available in the menu.")
        return

    # Validate quantity
    if not qty.isdigit() or int(qty) <= 0:
        messagebox.showerror("Error", "Enter a valid quantity.")
        return

    # Calculate cost and update total
    cost = menu[item] * int(qty)
    total_bill += cost

    messagebox.showinfo(
        "Item Added",
        f"{item.title()} x {qty} added.\nCurrent Total: ₹{total_bill}"
    )

    # Clear entry fields
    item_entry.delete(0, tk.END)
    qty_entry.delete(0, tk.END)


def generate_bill():
    """
    Function to calculate GST, discount, and display final bill.
    """
    gst = total_bill * 0.05  # 5% GST
    discount = 0

    # Apply discount if subtotal >= 300
    if total_bill >= 300:
        discount = total_bill * 0.10

    final_amount = total_bill + gst - discount

    bill_message = (
        f"Subtotal      : ₹{total_bill}\n"
        f"GST (5%)      : ₹{gst:.2f}\n"
        f"Discount      : ₹{discount:.2f}\n"
        f"Final Amount  : ₹{final_amount:.2f}"
    )

    messagebox.showinfo("Bill Summary", bill_message)


# -------------------------------
# 3️⃣ GUI: Setup Window & Widgets
# -------------------------------
root = tk.Tk()
root.title("Python Cafe Billing System")
root.geometry("450x550")  # Width x Height

# Title
tk.Label(root, text="☕ Python Cafe", font=("Arial", 18, "bold")).pack(pady=10)

# Display Menu dynamically
menu_text = ""
for item, price in menu.items():
    menu_text += f"{item.title():15} ₹{price}\n"

tk.Label(root, text="---- MENU ----", font=("Arial", 12, "bold")).pack()
tk.Label(root, text=menu_text, justify="left", font=("Arial", 10)).pack()

# Item Name Entry
tk.Label(root, text="Enter Item Name:", font=("Arial", 10)).pack(pady=5)
item_entry = tk.Entry(root)
item_entry.pack()

# Quantity Entry
tk.Label(root, text="Enter Quantity:", font=("Arial", 10)).pack(pady=5)
qty_entry = tk.Entry(root)
qty_entry.pack()

# Buttons
tk.Button(root, text="Add Item", command=add_item, width=15, bg="lightgreen").pack(pady=10)
tk.Button(root, text="Generate Bill", command=generate_bill, width=15, bg="lightblue").pack(pady=5)

# Start the GUI event loop
root.mainloop()
