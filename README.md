# Python Loan Data Analysis

A beginner-friendly Python file-handling and data-analysis project. It reads a loan dataset from a CSV file and uses NumPy to calculate the mean, median, and standard deviation of the loan amounts.

## Features

- Opens a CSV file with Python's `open()` function.
- Uses `numpy.genfromtxt()` with `delimiter=","` to read comma-separated data.
- Automatically looks for a loan amount or total price column in the header.
- Calculates mean, median, and standard deviation using NumPy.
- Uses a `with open(...)` context manager so the file is closed safely, including when an error occurs.
- Handles missing dataset files and invalid numeric values with helpful messages.

## Requirements

- Python 3
- NumPy

Install NumPy if needed:

```bash
python -m pip install numpy
```

## Dataset Setup

1. Download the loan dataset from the assignment's Google Drive link.
2. Place the CSV file in the same folder as `loan_analysis.py`.
3. Rename the file to `loan_data.csv`, or change the `CSV_FILE` variable at the top of `loan_analysis.py` to match the filename.
4. Ensure the CSV's first row contains column headers and includes a loan amount column (for example, `LoanAmount` or `Total Price`).

Dataset link: https://drive.google.com/file/d/16RjrvW2NG8Rt0AbblsflA8iJdxSXfl5C/view?usp=drive_link

## Run the Analysis

Open a terminal in the project folder and run:

```bash
python loan_analysis.py
```

The program prints the number of valid loan amounts and their mean, median, and standard deviation. The standard deviation uses NumPy's default population calculation (`ddof=0`).

## Concepts Practiced

- File input/output and resource management
- CSV parsing with NumPy
- NumPy arrays and descriptive statistics
- Column/header handling
- Basic error handling

## Note

The dataset itself is not included in this repository. Download it from the link above and place it in the project folder before running the analysis.
