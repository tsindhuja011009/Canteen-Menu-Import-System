import csv
import os

def read_canteen_csv():
    valid_items = []
    skipped_items = []

    # Find canteen.csv in the exact same folder as this Python file
    folder = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(folder, "canteen.csv")

    try:
        file = open(file_path, "r")
        reader = csv.reader(file)

        line_number = 0
        for row in reader:
            line_number = line_number + 1

            # Skip the first header line
            if line_number == 1:
                continue

            # Skip completely empty lines
            if len(row) == 0:
                continue

            try:
                # Check if all 5 columns are present
                if len(row) < 5:
                    raise ValueError("Missing columns")

                item_id = row[0].strip()
                name = row[1].strip()
                category = row[2].strip()
                price_text = row[3].strip()
                stock_text = row[4].strip()

                # Check if any value is empty
                if item_id == "" or name == "" or category == "" or price_text == "" or stock_text == "":
                    raise ValueError("Empty value found")

                # Convert price and stock to numbers
                price = float(price_text)
                stock = int(stock_text)

                # Check for valid positive price and non-negative stock
                if price <= 0:
                    raise ValueError("Price must be greater than 0")
                if stock < 0:
                    raise ValueError("Stock cannot be negative")

                # Save valid row as a simple list
                valid_items.append([item_id, name, category, price, stock])

            except ValueError as error:
                # Save line number, the bad row, and the reason
                skipped_items.append([line_number, row, str(error)])

        file.close()

    except FileNotFoundError:
        print("\nERROR: 'canteen.csv' not found! Keep it in the same folder as main.py.")

    return valid_items, skipped_items