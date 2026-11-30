# Software Design

## Application Architecture

The application will use a modular architecture that separates
the user interfaces from the core inventory management logic.

- inventory.py: Contains the shared inventory management logic.
- cli.py: Provides the text-based user interface.
- gui.py: Provides the graphical user interface using Tkinter.
- inventory.csv: Stores product data between sessions.
- test_inventory.py: Contains automated tests.

Both interfaces will use the same inventory module to reduce
code duplication and maintain consistent behaviour.

## Data Structures

### Dictionary

A dictionary will store products using their unique product IDs
as keys. This allows products to be retrieved efficiently.

### List

Lists will be used to store search results, sorted products
and products identified as having low stock.

## Class Design

### Product

The Product class will represent an individual product with
the following attributes:

- product_id
- name
- category
- price
- quantity

### Inventory

The Inventory class will manage the collection of products
and provide methods for adding, viewing, searching, updating,
deleting and sorting products.

It will also handle stock calculations and data persistence.

## Algorithms

- Linear search will be used to find products by name.
- Python's sorted() function will be used to order products
  by name, price or quantity.
- Low-stock filtering will identify products with a quantity
  of five or fewer.
- Total inventory value will be calculated by multiplying
  each product's price by its quantity and summing the results.

## Data Persistence

Product information will be stored in a CSV file so that
inventory data can be saved and retrieved between sessions.

## Input Validation

The application will validate user inputs to prevent:

- Duplicate product IDs.
- Empty product names or categories.
- Negative prices.
- Negative stock quantities.
- Invalid numerical inputs.

## Design Principles

The application will follow modularity, reusability, high
cohesion and low coupling to improve maintainability and
reduce unnecessary code duplication.
