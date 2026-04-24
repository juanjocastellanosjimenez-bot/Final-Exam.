"""
Inventory Supply Chain Risk Analyzer
Generated with GitHub Copilot assistance.
Identifies products where stock_level is below reorder_threshold.
"""

import csv


def analyze_inventory(filepath: str) -> None:
    """
    Reads the inventory CSV and prints all products that need reordering.
    Handles inconsistent/non-numeric stock_level values gracefully.
    """
    items_to_reorder = []
    skipped_items = []

    with open(filepath, newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)

        for row in reader:
            product_id = row["product_id"]
            category = row["category"]
            raw_stock = row["stock_level"].strip()
            raw_threshold = row["reorder_threshold"].strip()

            # Handle inconsistent/missing stock_level data
            try:
                stock_level = int(raw_stock)
            except ValueError:
                skipped_items.append((product_id, category, raw_stock if raw_stock else "missing"))
                continue

            try:
                reorder_threshold = int(raw_threshold)
            except ValueError:
                skipped_items.append((product_id, category, raw_threshold if raw_threshold else "missing"))
                continue

            if stock_level < reorder_threshold:
                items_to_reorder.append((product_id, category, stock_level, reorder_threshold))

    # --- Output ---
    print("=" * 55)
    print("   INVENTORY REORDER REPORT — SUPPLY CHAIN RISK ALERT")
    print("=" * 55)

    if items_to_reorder:
        print(f"\n{'Product ID':<12} {'Category':<15} {'Stock':>7} {'Threshold':>10}")
        print("-" * 48)
        for product_id, category, stock, threshold in items_to_reorder:
            print(f"{product_id:<12} {category:<15} {stock:>7} {threshold:>10}")
        print(f"\n  Total items needing reorder: {len(items_to_reorder)}")
    else:
        print("\n  All items are sufficiently stocked.")

    if skipped_items:
        print("\n--- Skipped (invalid/missing stock data) ---")
        for product_id, category, bad_value in skipped_items:
            print(f"  {product_id} ({category}): invalid value '{bad_value}'")

    print("=" * 55)


if __name__ == "__main__":
    analyze_inventory("inventory_data.csv")
