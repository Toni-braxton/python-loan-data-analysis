"""Analyze loan amounts in a CSV file using NumPy.

Place the dataset CSV in this folder and name it loan_data.csv,
or update CSV_FILE below to match the downloaded filename.
"""

import os
import numpy as np

CSV_FILE = "loan_data.csv"


def find_loan_amount_column(column_names):
    """Find a likely loan amount column from the CSV header."""
    normalized = {
        name: "".join(character.lower() for character in name if character.isalnum())
        for name in column_names
    }

    # Prefer explicit loan amount / total price fields.
    for name, key in normalized.items():
        if "loan" in key and "amount" in key:
            return name
    for name, key in normalized.items():
        if "totalprice" in key or ("total" in key and "amount" in key):
            return name
    for name, key in normalized.items():
        if key in {"loanamount", "amount", "loanvalue", "totalprice"}:
            return name

    return None


def main():
    if not os.path.isfile(CSV_FILE):
        print(f"Dataset not found: {CSV_FILE}")
        print("Download the CSV dataset and place it in this folder.")
        print("If its filename differs, update CSV_FILE in loan_analysis.py.")
        return

    # Use open() to access the file, and a context manager to ensure it closes.
    try:
        with open(CSV_FILE, "r", encoding="utf-8-sig", newline="") as csv_file:
            data = np.genfromtxt(
                csv_file,
                delimiter=",",
                names=True,
                dtype=None,
                encoding="utf-8",
                autostrip=True,
                invalid_raise=False,
            )
    except (OSError, ValueError) as error:
        print(f"Could not read the CSV file: {error}")
        return

    if data.dtype.names is None:
        print("Could not identify column names. Make sure the CSV has a header row.")
        return

    data = np.atleast_1d(data)
    column_names = data.dtype.names
    amount_column = find_loan_amount_column(column_names)

    if amount_column is None:
        print("Could not automatically identify the loan amount column.")
        print("Available columns:", ", ".join(column_names))
        print("Update find_loan_amount_column() to match the dataset's header.")
        return

    try:
        amounts = np.asarray(data[amount_column], dtype=float)
    except (TypeError, ValueError):
        print(f"The '{amount_column}' column contains values that are not numeric.")
        return

    # Exclude missing or non-finite values from the statistics.
    amounts = amounts[np.isfinite(amounts)]
    if amounts.size == 0:
        print(f"No valid numeric loan amounts were found in '{amount_column}'.")
        return

    print("Loan Dataset Statistical Summary")
    print("--------------------------------")
    print(f"File: {CSV_FILE}")
    print(f"Loan amount column: {amount_column}")
    print(f"Valid loan records: {amounts.size}")
    print(f"Mean loan amount: {np.mean(amounts):.2f}")
    print(f"Median loan amount: {np.median(amounts):.2f}")
    print(f"Standard deviation: {np.std(amounts):.2f}")


if __name__ == "__main__":
    main()
