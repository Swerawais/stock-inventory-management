"""Graphical interface for the inventory management system."""

import tkinter as tk
from inventory import Product, Inventory

inventory = Inventory()


def display_products(products):
    product_list.delete(0, tk.END)

    for product in products:
        product_list.insert(tk.END,
                            product.product_id + " | " +
                            product.name + " | " +
                            product.category + " | £" +
                            str(product.price) + " | " +
                            str(product.quantity))


def view_products():
    products = inventory.view_products()
    display_products(products)


def add_product():
    product_id = id_entry.get().strip()
    name = name_entry.get().strip()
    category = category_entry.get().strip()

    try:
        price = float(price_entry.get())
        quantity = int(quantity_entry.get())

        product = Product(product_id, name, category, price, quantity)

        if inventory.add_product(product):
            status_label["text"] = "Product added successfully."
            view_products()
        else:
            status_label["text"] = "Invalid product information or duplicate ID."

    except ValueError:
        status_label["text"] = "Please enter a valid price and quantity."


def search_products():
    search_term = search_entry.get().strip()

    if search_term == "":
        status_label["text"] = "Please enter a search term."
    else:
        results = inventory.search_products(search_term)
        display_products(results)

        if len(results) == 0:
            status_label["text"] = "No matching products found."
        else:
            status_label["text"] = "Matching products displayed."


def update_product():
    product_id = id_entry.get().strip()

    if product_id not in inventory.products:
        status_label["text"] = "Product not found."
    else:
        name = name_entry.get().strip()
        category = category_entry.get().strip()

        try:
            price = float(price_entry.get())
            quantity = int(quantity_entry.get())

            if inventory.update_product(product_id, name, category, price, quantity):
                status_label["text"] = "Product updated successfully."
                view_products()
            else:
                status_label["text"] = "Invalid product information."

        except ValueError:
            status_label["text"] = "Please enter a valid price and quantity."


def delete_product():
    product_id = id_entry.get().strip()

    if product_id not in inventory.products:
        status_label["text"] = "Product not found."
        return

    def confirm_delete():
        inventory.delete_product(product_id)
        status_label["text"] = "Product deleted successfully."
        view_products()
        confirmation.destroy()

    def cancel_delete():
        status_label["text"] = "Deletion cancelled."
        confirmation.destroy()

    confirmation = tk.Toplevel(root)
    confirmation.title("Confirm deletion")
    confirmation.grab_set()

    tk.Label(confirmation, text="Are you sure you want to delete this product?").pack(pady=10)

    tk.Button(confirmation, text="Yes", command=confirm_delete).pack()
    tk.Button(confirmation, text="No", command=cancel_delete).pack()


def sort_by_name():
    products = inventory.sort_products("name")
    display_products(products)
    status_label["text"] = "Products sorted by name."


def sort_by_price():
    products = inventory.sort_products("price")
    display_products(products)
    status_label["text"] = "Products sorted by price."


def sort_by_quantity():
    products = inventory.sort_products("quantity")
    display_products(products)
    status_label["text"] = "Products sorted by quantity."


def low_stock():
    try:
        threshold = int(threshold_entry.get())

        if threshold < 0:
            status_label["text"] = "Threshold cannot be negative."
        else:
            results = inventory.low_stock_products(threshold)
            display_products(results)

            if len(results) == 0:
                status_label["text"] = "No low-stock products found."
            else:
                status_label["text"] = "Low-stock products displayed."

    except ValueError:
        status_label["text"] = "Please enter a valid whole number."


def calculate_value():
    total = inventory.calculate_inventory_value()
    status_label["text"] = "Total inventory value: £" + str(total)


def save_inventory():
    if inventory.save_products("inventory.csv"):
        status_label["text"] = "Inventory saved successfully."
    else:
        status_label["text"] = "Unable to save inventory."


def load_inventory():
    if inventory.load_products("inventory.csv"):
        view_products()
        status_label["text"] = "Inventory loaded successfully."
    else:
        status_label["text"] = "Unable to load inventory."


root = tk.Tk()
root.title("Stock and Inventory Management System")
root.geometry("700x650")

heading = tk.Label(root, text="Stock and Inventory Management System")
heading.pack(pady=10)

tk.Label(root, text="Product ID:").pack()
id_entry = tk.Entry(root)
id_entry.pack()

tk.Label(root, text="Product name:").pack()
name_entry = tk.Entry(root)
name_entry.pack()

tk.Label(root, text="Category:").pack()
category_entry = tk.Entry(root)
category_entry.pack()

tk.Label(root, text="Unit price (£):").pack()
price_entry = tk.Entry(root)
price_entry.pack()

tk.Label(root, text="Stock quantity:").pack()
quantity_entry = tk.Entry(root)
quantity_entry.pack()

button_frame = tk.Frame(root)
button_frame.pack(pady=5)

tk.Button(button_frame, text="Add product", command=add_product).pack(side=tk.LEFT)
tk.Button(button_frame, text="Update product", command=update_product).pack(side=tk.LEFT)
tk.Button(button_frame, text="Delete product", command=delete_product).pack(side=tk.LEFT)

tk.Button(root, text="View all products", command=view_products).pack()

search_frame = tk.Frame(root)
search_frame.pack(pady=5)

tk.Label(search_frame, text="Search by ID or name:").pack(side=tk.LEFT)
search_entry = tk.Entry(search_frame)
search_entry.pack(side=tk.LEFT)
tk.Button(search_frame, text="Search", command=search_products).pack(side=tk.LEFT)

sort_frame = tk.Frame(root)
sort_frame.pack(pady=5)

tk.Button(sort_frame, text="Sort by name", command=sort_by_name).pack(side=tk.LEFT)
tk.Button(sort_frame, text="Sort by price", command=sort_by_price).pack(side=tk.LEFT)
tk.Button(sort_frame, text="Sort by quantity", command=sort_by_quantity).pack(side=tk.LEFT)

stock_frame = tk.Frame(root)
stock_frame.pack(pady=5)

tk.Label(stock_frame, text="Low-stock threshold:").pack(side=tk.LEFT)
threshold_entry = tk.Entry(stock_frame, width=10)
threshold_entry.pack(side=tk.LEFT)
tk.Button(stock_frame, text="Low stock", command=low_stock).pack(side=tk.LEFT)

product_list = tk.Listbox(root, width=85, height=8)
product_list.pack(pady=10)

file_frame = tk.Frame(root)
file_frame.pack(pady=5)

tk.Button(file_frame, text="Calculate inventory value", command=calculate_value).pack(side=tk.LEFT)
tk.Button(file_frame, text="Save inventory", command=save_inventory).pack(side=tk.LEFT)
tk.Button(file_frame, text="Load inventory", command=load_inventory).pack(side=tk.LEFT)

status_label = tk.Label(root, text="Ready")
status_label.pack()

root.mainloop()
