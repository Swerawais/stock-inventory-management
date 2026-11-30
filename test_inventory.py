"""Tests for the core inventory management logic."""

from inventory import Product, Inventory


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
    product = Product("P002", "Basin Tap", "Taps", -10, 5)

    assert inventory.add_product(product) == False


def test_zero_quantity():
    inventory = Inventory()
    product = Product("P003", "Radiator", "Heating", 80, 0)

    assert inventory.add_product(product) == True


def test_view_products():
    inventory = Inventory()
    product = Product("P001", "Copper Pipe", "Pipes", 12.99, 50)

    inventory.add_product(product)

    assert inventory.view_products() == [product]


def test_empty_inventory():
    inventory = Inventory()

    assert inventory.view_products() == []


test_add_product()
test_duplicate_product()
test_invalid_price()
test_zero_quantity()
test_view_products()
test_empty_inventory()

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


test_search_by_name()
test_search_by_id()
test_search_case_insensitive()
test_search_no_results()

print("All tests passed")

