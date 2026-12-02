
# Stock and Inventory Management System

## GenAI Acknowledgement

I acknowledge the use of ChatGPT to assist with refining and polishing this README.
## About the Project

This is a stock and inventory management system developed in Python. it was created to manage products, keep track of stock levels and calculate the total value of their inventory.

The system has two versions: a text-based interface (CLI) and a graphical interface (GUI) built using Tkinter. Both versions share the same core logic and provide the same functionality.

## Features

- Add new products
- View all products
- Search by product ID or name
- Update product information
- Delete products
- Sort products by name, price or quantity
- Identify low-stock products
- Calculate total inventory value
- Save and load inventory using a CSV file


## Requirements

- Python 3.11 or later
- Tkinter


## Installation

1. Install Python from https://www.python.org/downloads/
2. Clone the repository or download it as a ZIP file.
3. Open the project folder in a terminal.
4. Check that Python is installed:

   ```bash
   python --version
   ```

5. Check that Tkinter is available:

   ```bash
   python -m tkinter
   ```

## How to Run

### Text-based version

```bash
python cli.py
```

Select a number from the menu to manage the inventory.

### Graphical version

```bash
python gui.py
```

Put in the product details into the input fields and use the buttons to carry out the needed operations.

### Saving and loading

Both versions use `inventory.csv` to store product information. The file is created when the inventory is saved.

Save changes prior to closing the application. Loading a saved inventory will replace the current inventory after confirmation.

## Project Files

| File | Description |
| --- | --- |
| inventory.py | Product classes and shared inventory logic |
| cli.py | Text-based interface |
| gui.py | Graphical interface |
| test_inventory.py | Automated tests |
| requirements.md | Project requirements |
| design.md | Application design |
| README.md | Project information and instructions |
| .gitignore | Excludes unnecessary files from Git |

## Design

Products are kept in a dictionary using their IDs. Lists are used for searching, sorting and displaying filtered products.

Bubble Sort is used to sort products by name, price or quantity. CSV files allow inventory data to be saved and loaded.

The core logic is kept separate from both interfaces to reduce duplication and make the code easier to maintain and test.

## Testing

There are 45 automated tests covering the main features, invalid inputs and boundary cases.

To run the tests:

```bash
python test_inventory.py
```

Expected output:

```text
All 45 tests passed
```

Both the text-based and graphical versions were also tested manually.

## Version Control

Git and GitHub were used to manage the project during development. Separate branches were used for product management, GUI development and final improvements.

Pull requests were used to merge completed changes into the main branch. GitHub issues were used to track the functional requirements.

## Limitations and Future Improvements

The current system stores data locally, requires manual saving and is designed for a single user.

Future improvements could include:

- Database storage
- Automatic saving
- User accounts
- Stock movement history
- A more efficient sorting algorithm



