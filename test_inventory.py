"""Automated tests for the inventory management system."""
# I acknowledge the use of ChatGPT to review code comments,
# layout and readability.

from inventory import Product, Inventory

# Product creation and validation tests
def test_add_product():
    inventory = Inventory()
    product = Product("P001", "Copper Pipe", "Pipes", 12.99, 50)
    assert inventory.add_product(product) == True
    assert len(inventory.products) == 1


def test_duplicate_product():
    inventory = Inventory()
    product = Product("P001", "Copper Pipe", "Pipes", 12.99, 50)
    inventory.add_product(product)
    assert inventory.add_product(product) == False


def test_invalid_price():
    inventory = Inventory()
    product = Product("P001", "Copper Pipe", "Pipes", -10, 50)
    assert inventory.add_product(product) == False


def test_zero_quantity():
    inventory = Inventory()
    product = Product("P001", "Copper Pipe", "Pipes", 12.99, 0)
    assert inventory.add_product(product) == True


def test_view_products():
    inventory = Inventory()
    product = Product("P001", "Copper Pipe", "Pipes", 12.99, 50)
    inventory.add_product(product)
    assert inventory.view_products() == [product]


def test_empty_inventory():
    inventory = Inventory()
    assert inventory.view_products() == []

# Search functionality tests
def test_search_by_name():
    inventory = Inventory()
    product = Product("P001", "Copper Pipe", "Pipes", 12.99, 50)
    inventory.add_product(product)
    assert inventory.search_products("pipe") == [product]


def test_search_by_id():
    inventory = Inventory()
    product = Product("P001", "Copper Pipe", "Pipes", 12.99, 50)
    inventory.add_product(product)
    assert inventory.search_products("P001") == [product]


def test_search_case_insensitive():
    inventory = Inventory()
    product = Product("P001", "Copper Pipe", "Pipes", 12.99, 50)
    inventory.add_product(product)
    assert inventory.search_products("PIPE") == [product]


def test_search_no_results():
    inventory = Inventory()
    product = Product("P001", "Copper Pipe", "Pipes", 12.99, 50)
    inventory.add_product(product)
    assert inventory.search_products("radiator") == []

# Product update tests
def test_update_product():
    inventory = Inventory()
    product = Product("P001", "Copper Pipe", "Pipes", 12.99, 50)
    inventory.add_product(product)

    assert inventory.update_product("P001", "Copper Tube", "Fittings", 14.99, 75) == True
    assert product.name == "Copper Tube"
    assert product.category == "Fittings"
    assert product.price == 14.99
    assert product.quantity == 75
    assert product.product_id == "P001"
    assert len(inventory.products) == 1


def test_update_nonexistent_product():
    inventory = Inventory()

    assert inventory.update_product("P999", "Copper Pipe", "Pipes", 14.99, 75) == False


def test_update_invalid_price():
    inventory = Inventory()
    product = Product("P001", "Copper Pipe", "Pipes", 12.99, 50)
    inventory.add_product(product)

    assert inventory.update_product("P001", "Copper Tube", "Fittings", -10, 75) == False
    assert product.name == "Copper Pipe"
    assert product.category == "Pipes"
    assert product.price == 12.99
    assert product.quantity == 50


def test_update_invalid_quantity():
    inventory = Inventory()
    product = Product("P001", "Copper Pipe", "Pipes", 12.99, 50)
    inventory.add_product(product)

    assert inventory.update_product("P001", "Copper Pipe", "Pipes", 14.99, -5) == False
    assert product.price == 12.99
    assert product.quantity == 50

# Product deletion tests
def test_delete_product():
    inventory = Inventory()
    product = Product("P001", "Copper Pipe", "Pipes", 12.99, 50)
    inventory.add_product(product)

    assert inventory.delete_product("P001") == True
    assert "P001" not in inventory.products
    assert inventory.view_products() == []


def test_delete_nonexistent_product():
    inventory = Inventory()

    assert inventory.delete_product("P999") == False


def test_delete_preserves_other_products():
    inventory = Inventory()
    product1 = Product("P001", "Copper Pipe", "Pipes", 12.99, 50)
    product2 = Product("P002", "Radiator", "Heating", 89.99, 20)

    inventory.add_product(product1)
    inventory.add_product(product2)

    assert inventory.delete_product("P001") == True
    assert inventory.view_products() == [product2]
    assert len(inventory.products) == 1

# Sorting algorithm tests
def test_sort_by_name():
    inventory = Inventory()
    product1 = Product("P001", "Radiator", "Heating", 89.99, 20)
    product2 = Product("P002", "Copper Pipe", "Pipes", 12.99, 50)
    product3 = Product("P003", "Boiler", "Heating", 599.99, 5)

    inventory.add_product(product1)
    inventory.add_product(product2)
    inventory.add_product(product3)

    assert inventory.sort_products("name") == [product3, product2, product1]


def test_sort_by_price():
    inventory = Inventory()
    product1 = Product("P001", "Radiator", "Heating", 89.99, 20)
    product2 = Product("P002", "Copper Pipe", "Pipes", 12.99, 50)
    product3 = Product("P003", "Boiler", "Heating", 599.99, 5)

    inventory.add_product(product1)
    inventory.add_product(product2)
    inventory.add_product(product3)

    assert inventory.sort_products("price") == [product2, product1, product3]


def test_sort_by_quantity():
    inventory = Inventory()
    product1 = Product("P001", "Radiator", "Heating", 89.99, 20)
    product2 = Product("P002", "Copper Pipe", "Pipes", 12.99, 50)
    product3 = Product("P003", "Boiler", "Heating", 599.99, 5)

    inventory.add_product(product1)
    inventory.add_product(product2)
    inventory.add_product(product3)

    assert inventory.sort_products("quantity") == [product3, product1, product2]


def test_sort_empty_inventory():
    inventory = Inventory()

    assert inventory.sort_products("name") == []


def test_sort_single_product():
    inventory = Inventory()
    product = Product("P001", "Copper Pipe", "Pipes", 12.99, 50)
    inventory.add_product(product)

    assert inventory.sort_products("price") == [product]


def test_sort_preserves_original_order():
    inventory = Inventory()
    product1 = Product("P001", "Radiator", "Heating", 89.99, 20)
    product2 = Product("P002", "Copper Pipe", "Pipes", 12.99, 50)

    inventory.add_product(product1)
    inventory.add_product(product2)

    assert inventory.sort_products("price") == [product2, product1]
    assert inventory.view_products() == [product1, product2]

# Low-stock and boundary tests
def test_low_stock_products():
    inventory = Inventory()
    product1 = Product("P001", "Copper Pipe", "Pipes", 12.99, 50)
    product2 = Product("P002", "Radiator", "Heating", 89.99, 10)
    product3 = Product("P003", "Boiler", "Heating", 599.99, 0)

    inventory.add_product(product1)
    inventory.add_product(product2)
    inventory.add_product(product3)

    assert inventory.low_stock_products(10) == [product2, product3]


def test_low_stock_boundary():
    inventory = Inventory()
    product = Product("P001", "Radiator", "Heating", 89.99, 10)
    inventory.add_product(product)

    assert inventory.low_stock_products(10) == [product]
    assert inventory.low_stock_products(9) == []


def test_out_of_stock():
    inventory = Inventory()
    product = Product("P001", "Boiler", "Heating", 599.99, 0)
    inventory.add_product(product)

    assert inventory.low_stock_products(0) == [product]


def test_no_low_stock_products():
    inventory = Inventory()
    product = Product("P001", "Copper Pipe", "Pipes", 12.99, 50)
    inventory.add_product(product)

    assert inventory.low_stock_products(10) == []


def test_low_stock_empty_inventory():
    inventory = Inventory()

    assert inventory.low_stock_products(10) == []

# Inventory value calculation tests
def test_inventory_value_multiple_products():
    inventory = Inventory()
    product1 = Product("P001", "Copper Pipe", "Pipes", 12.99, 50)
    product2 = Product("P002", "Radiator", "Heating", 89.99, 10)
    product3 = Product("P003", "Boiler", "Heating", 599.99, 2)

    inventory.add_product(product1)
    inventory.add_product(product2)
    inventory.add_product(product3)

    assert inventory.calculate_inventory_value() == 2749.38


def test_inventory_value_empty():
    inventory = Inventory()

    assert inventory.calculate_inventory_value() == 0


def test_inventory_value_zero_stock():
    inventory = Inventory()
    product = Product("P001", "Boiler", "Heating", 599.99, 0)
    inventory.add_product(product)

    assert inventory.calculate_inventory_value() == 0


def test_inventory_value_after_update():
    inventory = Inventory()
    product = Product("P001", "Copper Pipe", "Pipes", 12.99, 50)
    inventory.add_product(product)

    inventory.update_product("P001", "Copper Pipe", "Pipes", 14.99, 10)

    assert inventory.calculate_inventory_value() == 149.90


def test_inventory_value_after_deletion():
    inventory = Inventory()
    product1 = Product("P001", "Copper Pipe", "Pipes", 12.99, 50)
    product2 = Product("P002", "Radiator", "Heating", 89.99, 10)

    inventory.add_product(product1)
    inventory.add_product(product2)
    inventory.delete_product("P001")

    assert inventory.calculate_inventory_value() == 899.90

# CSV persistence and error handling tests
def test_save_products():
    inventory = Inventory()
    product = Product("P001", "Copper Pipe", "Pipes", 12.99, 50)
    inventory.add_product(product)

    assert inventory.save_products("test_inventory.tmp") == True


def test_load_products():
    inventory = Inventory()

    with open("test_inventory.tmp", "w") as file:
        file.write("P001,Copper Pipe,Pipes,12.99,50\n")

    assert inventory.load_products("test_inventory.tmp") == True

    product = inventory.products["P001"]

    assert product.name == "Copper Pipe"
    assert product.category == "Pipes"
    assert product.price == 12.99
    assert product.quantity == 50


def test_save_empty_inventory():
    inventory = Inventory()

    assert inventory.save_products("test_inventory.tmp") == True

    with open("test_inventory.tmp", "r") as file:
        assert file.read() == ""


def test_load_empty_inventory():
    inventory = Inventory()

    with open("test_inventory.tmp", "w") as file:
        file.write("")

    assert inventory.load_products("test_inventory.tmp") == True
    assert len(inventory.products) == 0


def test_load_missing_file():
    inventory = Inventory()

    assert inventory.load_products("missing_inventory.tmp") == False


def test_load_invalid_data():
    inventory = Inventory()

    with open("test_inventory.tmp", "w") as file:
        file.write("P001,Copper Pipe,Pipes,abc,50\n")

    assert inventory.load_products("test_inventory.tmp") == False


def test_preserve_inventory_after_failed_load():
    inventory = Inventory()
    product = Product("P001", "Copper Pipe", "Pipes", 12.99, 50)
    inventory.add_product(product)

    with open("test_inventory.tmp", "w") as file:
        file.write("P002,Radiator,Heating,abc,10\n")

    assert inventory.load_products("test_inventory.tmp") == False
    assert len(inventory.products) == 1
    assert inventory.products["P001"].price == 12.99

# Additional input validation tests
def test_invalid_nan_price():
    inventory = Inventory()
    product = Product("P001", "Copper Pipe", "Pipes", float("nan"), 50)

    assert inventory.add_product(product) == False


def test_invalid_infinite_price():
    inventory = Inventory()
    product = Product("P001", "Copper Pipe", "Pipes", float("inf"), 50)

    assert inventory.add_product(product) == False


def test_empty_product_name():
    inventory = Inventory()
    product = Product("P001", "", "Pipes", 12.99, 50)

    assert inventory.add_product(product) == False


def test_negative_quantity():
    inventory = Inventory()
    product = Product("P001", "Copper Pipe", "Pipes", 12.99, -5)

    assert inventory.add_product(product) == False


def test_update_infinite_price():
    inventory = Inventory()
    product = Product("P001", "Copper Pipe", "Pipes", 12.99, 50)
    inventory.add_product(product)

    assert inventory.update_product("P001", "Copper Pipe", "Pipes", float("inf"), 50) == False
    assert product.price == 12.99


# Run all automated tests

test_add_product()
test_duplicate_product()
test_invalid_price()
test_zero_quantity()
test_view_products()
test_empty_inventory()
test_search_by_name()
test_search_by_id()
test_search_case_insensitive()
test_search_no_results()
test_update_product()
test_update_nonexistent_product()
test_update_invalid_price()
test_update_invalid_quantity()
test_delete_product()
test_delete_nonexistent_product()
test_delete_preserves_other_products()
test_sort_by_name()
test_sort_by_price()
test_sort_by_quantity()
test_sort_empty_inventory()
test_sort_single_product()
test_sort_preserves_original_order()
test_low_stock_products()
test_low_stock_boundary()
test_out_of_stock()
test_no_low_stock_products()
test_low_stock_empty_inventory()
test_inventory_value_multiple_products()
test_inventory_value_empty()
test_inventory_value_zero_stock()
test_inventory_value_after_update()
test_inventory_value_after_deletion()
test_save_products()
test_load_products()
test_save_empty_inventory()
test_load_empty_inventory()
test_load_missing_file()
test_load_invalid_data()
test_preserve_inventory_after_failed_load()
test_invalid_nan_price()
test_invalid_infinite_price()
test_empty_product_name()
test_negative_quantity()
test_update_infinite_price()

print("All 45 tests passed")