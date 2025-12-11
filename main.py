"""
Stock Portfolio Tracker

Allows users to enter stock holdings, validates symbols/quantities, calculates
per-stock and grand totals, displays a summary, and optionally saves a report
as text or CSV.
"""

from __future__ import annotations

import csv
from typing import Dict, List, Tuple


PRICES: Dict[str, float] = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 130,
    "AMZN": 140,
}


def get_user_input(prices: Dict[str, float]) -> List[Dict[str, float]]:
    """
    Collect stock symbols and quantities from the user.

    Returns a list of holdings dictionaries with keys: symbol, quantity.
    """
    holdings: List[Dict[str, float]] = []
    print("Enter your stock holdings. Leave stock symbol empty to finish.")

    while True:
        symbol = input("Stock symbol (e.g., AAPL) or press Enter to finish: ").strip().upper()
        if not symbol:
            break

        if symbol not in prices:
            print(f"Error: '{symbol}' is not in the supported list: {', '.join(prices.keys())}")
            continue

        qty_raw = input(f"Quantity owned for {symbol}: ").strip()
        try:
            quantity = float(qty_raw)
        except ValueError:
            print("Error: Quantity must be a number.")
            continue

        if quantity < 0:
            print("Error: Quantity cannot be negative.")
            continue

        holdings.append({"symbol": symbol, "quantity": quantity})

    return holdings


def calculate_portfolio_value(
    holdings: List[Dict[str, float]], prices: Dict[str, float]
) -> Tuple[List[Dict[str, float]], float]:
    """
    Calculate per-stock totals and grand total.

    Returns a tuple of (report rows, grand total).
    """
    rows: List[Dict[str, float]] = []
    grand_total = 0.0

    for holding in holdings:
        symbol = holding["symbol"]
        quantity = holding["quantity"]
        price = prices[symbol]
        total_value = quantity * price
        grand_total += total_value
        rows.append(
            {
                "symbol": symbol,
                "quantity": quantity,
                "price": price,
                "total": total_value,
            }
        )

    return rows, grand_total


def save_report(rows: List[Dict[str, float]], grand_total: float, file_type: str) -> str:
    """
    Save the portfolio report as a text or CSV file.

    Returns the file path of the saved report.
    """
    file_type = file_type.lower()
    if file_type in {"text", "txt"}:
        filename = "portfolio_report.txt"
        header = "Stock Portfolio Report"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"{header}\n")
            f.write("=" * len(header) + "\n\n")
            f.write(f"{'Stock':<10}{'Quantity':>12}{'Price':>12}{'Total':>15}\n")
            f.write("-" * 49 + "\n")
            for row in rows:
                f.write(
                    f"{row['symbol']:<10}{row['quantity']:>12.2f}{row['price']:>12.2f}{row['total']:>15.2f}\n"
                )
            f.write("-" * 49 + "\n")
            f.write(f"{'Grand Total':<34}{grand_total:>15.2f}\n")
    elif file_type == "csv":
        filename = "portfolio_report.csv"
        with open(filename, "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(["Stock", "Quantity", "Price", "Total"])
            for row in rows:
                writer.writerow(
                    [
                        row["symbol"],
                        f"{row['quantity']:.2f}",
                        f"{row['price']:.2f}",
                        f"{row['total']:.2f}",
                    ]
                )
            writer.writerow([])
            writer.writerow(["Grand Total", "", "", f"{grand_total:.2f}"])
    else:
        raise ValueError("Unsupported file type. Use 'text' or 'csv'.")

    return filename


def display_summary(rows: List[Dict[str, float]], grand_total: float) -> None:
    """Print the portfolio summary to the console."""
    if not rows:
        print("No holdings to display.")
        return

    print("\nPortfolio Summary")
    print("-" * 70)
    print(f"{'Stock':<10}{'Quantity':>12}{'Price':>12}{'Total Value':>20}")
    print("-" * 70)
    for row in rows:
        print(
            f"{row['symbol']:<10}{row['quantity']:>12.2f}{row['price']:>12.2f}{row['total']:>20.2f}"
        )
    print("-" * 70)
    print(f"{'Grand Total':<34}{grand_total:>20.2f}")


def main() -> None:
    print("Welcome to the Stock Portfolio Tracker!")
    holdings = get_user_input(PRICES)

    if not holdings:
        print("No stocks entered. Exiting.")
        return

    rows, grand_total = calculate_portfolio_value(holdings, PRICES)
    display_summary(rows, grand_total)

    save_choice = input("\nDo you want to save the report as a text or CSV file? (text/csv/no): ").strip().lower()
    if save_choice in {"text", "txt", "csv"}:
        filename = save_report(rows, grand_total, save_choice)
        print(f"Report saved to '{filename}'.")
    else:
        print("Report not saved.")


if __name__ == "__main__":
    main()

