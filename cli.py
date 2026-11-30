"""Text-based interface for the inventory management system."""

from inventory import Product, Inventory

inventory = Inventory()

while True:
    print("\nStock and Inventory Management System")
    print("1. Add product")
    print("2. View all products")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        product_id = input("Enter product ID: ").strip()
        name = input("Enter product name: ").strip()
        category = input("Enter category: ").strip()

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
                print("Unit price:", product.price)
                print("Stock quantity:", product.quantity)

    elif choice == "3":
        print("Goodbye")
        break

    else:
        print("Invalid choice. Please try again.")
