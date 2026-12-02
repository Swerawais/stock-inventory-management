# I acknowledge the use of ChatGPT to review code comments,
# layout and readability.
"""Text-based interface for the inventory management system."""

from inventory import Product, Inventory

inventory = Inventory()
filename = "inventory.csv"

# Keep the menu running until the user chooses to exit.
while True:
    print("\nStock and Inventory Management System")
    print("1. Add product")
    print("2. View all products")
    print("3. Search products")
    print("4. Update product")
    print("5. Delete product")
    print("6. Sort products")
    print("7. View low-stock products")
    print("8. Calculate total inventory value")
    print("9. Save inventory")
    print("10. Load inventory")
    print("11. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        product_id = input("Enter product ID: ").strip()
        name = input("Enter product name: ").strip()
        category = input("Enter category: ").strip()

 # Handle invalid numerical input without closing the application.
        try:
            price = float(input("Enter unit price: "))
            quantity = int(input("Enter stock quantity: "))

            product = Product(product_id, name, category, price, quantity)

            if inventory.add_product(product):
                print("Product added successfully.")
            else:
                print("Invalid product information or duplicate ID.")

        except ValueError:
            print("Please enter a valid price and quantity.")

    elif choice == "2":
        products = inventory.view_products()

        if len(products) == 0:
            print("No products in the inventory.")
        else:
            for product in products:
                print("\nProduct ID:", product.product_id)
                print("Name:", product.name)
                print("Category:", product.category)
                print("Unit price: £" + format(product.price, ".2f"))
                print("Stock quantity:", product.quantity)

    elif choice == "3":
        search_term = input("Enter product ID or name: ").strip()

        if search_term == "":
            print("Please enter a search term.")
        else:
            results = inventory.search_products(search_term)

            if len(results) == 0:
                print("No matching products found.")
            else:
                for product in results:
                    print("\nProduct ID:", product.product_id)
                    print("Name:", product.name)
                    print("Category:", product.category)
                    print("Unit price: £" + format(product.price, ".2f"))
                    print("Stock quantity:", product.quantity)

    elif choice == "4":
        product_id = input("Enter product ID to update: ").strip()

        if product_id not in inventory.products:
            print("Product not found.")
        else:
            name = input("Enter new product name: ").strip()
            category = input("Enter new category: ").strip()

            try:
                price = float(input("Enter new unit price: "))
                quantity = int(input("Enter new stock quantity: "))

                if inventory.update_product(product_id, name, category, price, quantity):
                    print("Product updated successfully.")
                else:
                    print("Invalid product information.")

            except ValueError:
                print("Please enter a valid price and quantity.")

    elif choice == "5":
        product_id = input("Enter product ID to delete: ").strip()

        if product_id not in inventory.products:
            print("Product not found.")
        else:
 # Request confirmation to prevent accidental deletion.
            confirmation = input("Are you sure you want to delete this product? (y/n): ").strip().lower()

            if confirmation == "y":
                if inventory.delete_product(product_id):
                    print("Product deleted successfully.")
            else:
                print("Deletion cancelled.")

    elif choice == "6":
        print("\nSort products by:")
        print("1. Name")
        print("2. Price")
        print("3. Quantity")

        sort_choice = input("Enter your choice: ")

        if sort_choice == "1":
            products = inventory.sort_products("name")
        elif sort_choice == "2":
            products = inventory.sort_products("price")
        elif sort_choice == "3":
            products = inventory.sort_products("quantity")
        else:
            print("Invalid sorting choice.")
            continue

        if len(products) == 0:
            print("No products in the inventory.")
        else:
            print("\nSorted products:")

            for product in products:
                print("\nProduct ID:", product.product_id)
                print("Name:", product.name)
                print("Category:", product.category)
                print("Unit price: £" + format(product.price, ".2f"))
                print("Stock quantity:", product.quantity)

    elif choice == "7":
        try:
            threshold = int(input("Enter low-stock threshold: "))

            if threshold < 0:
                print("Threshold cannot be negative.")
            else:
                results = inventory.low_stock_products(threshold)

                if len(results) == 0:
                    print("No low-stock products found.")
                else:
                    print("\nLow-stock products:")

                    for product in results:
                        print("\nProduct ID:", product.product_id)
                        print("Name:", product.name)
                        print("Category:", product.category)
                        print("Unit price: £" + format(product.price, ".2f"))
                        print("Stock quantity:", product.quantity)

        except ValueError:
            print("Please enter a valid whole number.")

    elif choice == "8":
        total = inventory.calculate_inventory_value()
        print("\nTotal inventory value: £" + format(total, ".2f"))

    elif choice == "9":
        if inventory.save_products(filename):
            print("Inventory saved successfully.")
        else:
            print("Unable to save inventory.")

    elif choice == "10":
 # Warn the user before replacing the current inventory.
        confirmation = input("Loading will replace the current inventory. Continue? (y/n): ").strip().lower()

        if confirmation == "y":
            if inventory.load_products(filename):
                print("Inventory loaded successfully.")
            else:
                print("Unable to load inventory. File missing or invalid.")
        else:
            print("Loading cancelled.")

    elif choice == "11":
        print("Goodbye")
        break

    else:
        print("Invalid choice. Please try again.")
