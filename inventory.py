"""Core logic for the stock and inventory management system."""


class Product:
    def __init__(self, product_id, name, category, price, quantity):
        self.product_id = product_id
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity


class Inventory:
    def __init__(self):
        self.products = {}

    def add_product(self, product):
        if product.product_id.strip() == "":
            return False

        if product.name.strip() == "":
            return False

        if product.category.strip() == "":
            return False

        if product.price < 0 or product.quantity < 0:
            return False

        if product.product_id in self.products:
            return False

        self.products[product.product_id] = product
        return True

    def view_products(self):
        products = []

        for product_id, product in self.products.items():
            products.append(product)

        return products

    def search_products(self, search_term):
        results = []

        for product_id, product in self.products.items():
            if search_term.lower() in product_id.lower() or search_term.lower() in product.name.lower():
                results.append(product)

        return results

    def update_product(self, product_id, name, category, price, quantity):
        if product_id not in self.products:
            return False

        if name.strip() == "" or category.strip() == "":
            return False

        if price < 0 or quantity < 0:
            return False

        product = self.products[product_id]

        product.name = name
        product.category = category
        product.price = price
        product.quantity = quantity

        return True

    def delete_product(self, product_id):
        if product_id not in self.products:
            return False

        del self.products[product_id]

        return True

    def sort_products(self, sort_by):
        products = self.view_products()

        for i in range(0, len(products) - 1):
            for j in range(0, len(products) - i - 1):

                if sort_by == "name":
                    first = products[j].name.lower()
                    second = products[j + 1].name.lower()

                elif sort_by == "price":
                    first = products[j].price
                    second = products[j + 1].price

                elif sort_by == "quantity":
                    first = products[j].quantity
                    second = products[j + 1].quantity

                else:
                    return products

                if first > second:
                    products[j], products[j + 1] = products[j + 1], products[j]

        return products

    def low_stock_products(self, threshold):
        results = []

        for product_id, product in self.products.items():
            if product.quantity <= threshold:
                results.append(product)

        return results
        
    def calculate_inventory_value(self):
         total = 0

         for product_id, product in self.products.items():
            total = total + (product.price * product.quantity)

         return round(total, 2)

