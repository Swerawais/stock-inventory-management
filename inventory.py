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
