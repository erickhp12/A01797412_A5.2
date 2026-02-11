"""Compute total sales from a price catalogue and sales record."""

import json
import sys
import time


def load_json_file(file_path):
    """Load and parse a JSON file, returning None on error."""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)
        return data
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
    except json.JSONDecodeError as err:
        print(f"Error: File '{file_path}' contains invalid JSON. {err}")
    return None


def build_price_catalogue(catalogue_data):
    """Build a dictionary of product prices from catalogue data."""
    prices = {}
    for item in catalogue_data:
        try:
            title = item.get("title")
            price = item.get("price")
            if title is None or price is None:
                print(f"Warning: Invalid catalogue entry: {item}")
                continue
            price = float(price)
            if price < 0:
                print(f"Warning: Negative price for '{title}': {price}")
                continue
            prices[title] = price
        except (TypeError, ValueError) as err:
            print(f"Warning: Could not process catalogue entry "
                  f"{item}: {err}")
    return prices


def compute_sales(prices, sales_data):
    """Compute total sales and return individual sale details."""
    results = []
    total = 0.0

    for sale in sales_data:
        try:
            product = sale.get("Product")
            quantity = sale.get("Quantity")

            if product is None or quantity is None:
                print(f"Warning: Invalid sale entry: {sale}")
                continue

            if product not in prices:
                print(f"Warning: Product '{product}' not found "
                      f"in catalogue. Skipping.")
                continue

            quantity = int(quantity)
            if quantity < 0:
                print(f"Warning: Negative quantity for "
                      f"'{product}': {quantity}. Skipping.")
                continue

            unit_price = prices[product]
            subtotal = unit_price * quantity
            total += subtotal
            results.append({
                "product": product,
                "quantity": quantity,
                "unit_price": unit_price,
                "subtotal": subtotal,
            })
        except (TypeError, ValueError) as err:
            print(f"Warning: Could not process sale entry "
                  f"{sale}: {err}")

    return results, total


def format_results(results, total, elapsed_time):
    """Format sales results into a human-readable string."""
    lines = []
    lines.append("=" * 60)
    lines.append("             SALES RESULTS REPORT")
    lines.append("=" * 60)
    lines.append("")
    lines.append(f"{'Product':<20} {'Qty':>5} {'Unit Price':>12} "
                 f"{'Subtotal':>12}")
    lines.append("-" * 60)

    for item in results:
        lines.append(
            f"{item['product']:<20} "
            f"{item['quantity']:>5} "
            f"${item['unit_price']:>11,.2f} "
            f"${item['subtotal']:>11,.2f}"
        )

    lines.append("-" * 60)
    lines.append(f"{'TOTAL':<20} {'':>5} {'':>12} "
                 f"${total:>11,.2f}")
    lines.append("=" * 60)
    lines.append("")
    lines.append(f"Time elapsed: {elapsed_time:.4f} seconds")

    return "\n".join(lines)


def main():
    """Main function to compute sales from command-line arguments."""
    if len(sys.argv) != 3:
        print("Usage: python computeSales.py "
              "priceCatalogue.json salesRecord.json")
        sys.exit(1)

    catalogue_path = sys.argv[1]
    sales_path = sys.argv[2]

    start_time = time.time()

    catalogue_data = load_json_file(catalogue_path)
    if catalogue_data is None:
        catalogue_data = []

    sales_data = load_json_file(sales_path)
    if sales_data is None:
        sales_data = []

    prices = build_price_catalogue(catalogue_data)
    if not prices:
        print("Warning: No valid products found in catalogue.")

    results, total = compute_sales(prices, sales_data)

    elapsed_time = time.time() - start_time

    output = format_results(results, total, elapsed_time)

    try:
        with open("SalesResults.txt", 'w', encoding='utf-8') as file:
            file.write(output + "\n")
    except IOError as err:
        print(f"Error: Could not write results file: {err}")


if __name__ == "__main__":
    main()
