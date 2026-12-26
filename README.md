# SWYNEX Python Developer Internship - Task 2: Automate Validation

## 1. Project Overview & Workflow
This project automates invoice data validation and financial calculations using Python's `Decimal` module for exact arithmetic precision. It verifies positive quantities, validates numeric fields, calculates accurate subtotals, tax amounts, and final totals, and separates valid invoices from invalid records.

**Workflow:**
`practice-data.csv` (Input) ➔ `validator.py` (Positive Quantity Check & Decimal Arithmetic) ➔ `validated_invoices.json` (Valid Output) + `validation_errors.log` (Error Log)

## 2. How to Run
1. Ensure Python 3 is installed on your system.
2. Place `practice-data.csv` and `validator.py` in the same folder.
3. Open Command Prompt/Terminal in that folder and run:
   ```bash
   python validator.py