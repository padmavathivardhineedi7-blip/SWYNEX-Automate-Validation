import csv
import json
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

INPUT_FILE = 'practice-data.csv'
OUTPUT_FILE = 'validated_invoices.json'
ERROR_LOG_FILE = 'validation_errors.log'

validated_invoices = []
validation_errors = []

def validate_and_calculate(row_num, row):
    required_cols = ['invoice_id', 'date', 'customer_code', 'quantity', 'unit_price', 'tax_rate']
    for col in required_cols:
        if col not in row or row[col] is None or row[col].strip() == '':
            return None, f"Row {row_num}: Missing required field '{col}' -> {row}"

    try:
        invoice_id = row['invoice_id'].strip()
        date_str = row['date'].strip()
        customer_code = row['customer_code'].strip()

        quantity = int(row['quantity'].strip())
        if quantity <= 0:
            return None, f"Row {row_num}: Quantity must be positive (> 0), got {quantity} -> {row}"

        unit_price = Decimal(row['unit_price'].strip())
        tax_rate = Decimal(row['tax_rate'].strip())

        if unit_price < Decimal('0') or tax_rate < Decimal('0'):
            return None, f"Row {row_num}: Negative unit_price or tax_rate not allowed -> {row}"

        qty_decimal = Decimal(quantity)
        subtotal = (qty_decimal * unit_price).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        tax_amount = (subtotal * (tax_rate / Decimal('100'))).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        total_amount = (subtotal + tax_amount).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

        record = {
            "invoice_id": invoice_id,
            "date": date_str,
            "customer_code": customer_code,
            "quantity": quantity,
            "unit_price": str(unit_price),
            "tax_rate": str(tax_rate),
            "subtotal": str(subtotal),
            "tax_amount": str(tax_amount),
            "total_amount": str(total_amount)
        }
        return record, None

    except (ValueError, InvalidOperation) as e:
        return None, f"Row {row_num}: Invalid numeric/decimal value ({e}) -> {row}"

def main():
    with open(INPUT_FILE, mode='r', encoding='utf-8') as infile:
        reader = csv.DictReader(infile)
        for idx, row in enumerate(reader, start=2):
            valid_record, error_msg = validate_and_calculate(idx, row)
            if error_msg:
                validation_errors.append(error_msg)
            else:
                validated_invoices.append(valid_record)

    with open(OUTPUT_FILE, mode='w', encoding='utf-8') as outfile:
        json.dump(validated_invoices, outfile, indent=4)

    with open(ERROR_LOG_FILE, mode='w', encoding='utf-8') as errfile:
        if validation_errors:
            for err in validation_errors:
                errfile.write(err + '\n')
        else:
            errfile.write("All rows passed validation successfully.\n")

    print(f"Validation complete! Validated: {len(validated_invoices)}, Errors: {len(validation_errors)}")

if __name__ == "__main__":
    main()