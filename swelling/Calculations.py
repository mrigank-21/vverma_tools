import openpyxl
import math
import os

def calculate_stats(swelling_data):
    averages = []
    std_errors = []
    for row in swelling_data:
        n = len(row)
        if n < 2:
            averages.append(None)
            std_errors.append(None)
            continue
        avg = sum(row) / n
        variance = sum((x - avg) ** 2 for x in row) / (n - 1)  # sample variance
        std_dev = math.sqrt(variance)
        std_err = std_dev / math.sqrt(n)
        averages.append(avg)
        std_errors.append(std_err)
    return averages, std_errors

# File path
input_filename = r"C:\Users\kmrig\OneDrive - IIT Kanpur\Desktop\Swelling_project\sample_data_with_swelling.xlsx"

# Check if file exists
if not os.path.exists(input_filename):
    print(f"❌ Error: File '{input_filename}' not found.")
    exit()

# Load workbook
try:
    wb = openpyxl.load_workbook(input_filename)
    sheet = wb.active
except Exception as e:
    print(f"❌ Failed to open workbook: {e}")
    exit()

# Get headers
headers = [cell.value for cell in sheet[1]]

# Detect swelling % columns dynamically
swelling_columns = [i + 1 for i, val in enumerate(headers) if isinstance(val, str) and "Swelling %" in val]

if not swelling_columns:
    print("❌ No 'Swelling %' columns found in the Excel file.")
    exit()

# Extract swelling % values row-wise
swelling_data = []
for row in sheet.iter_rows(min_row=2, max_col=max(swelling_columns), values_only=True):
    row_values = []
    for col_idx in swelling_columns:
        val = row[col_idx - 1]
        if isinstance(val, (int, float)):
            row_values.append(val)
    swelling_data.append(row_values)

# Calculate averages and std errors
averages, std_errors = calculate_stats(swelling_data)

# Write results to new columns
avg_col = len(headers) + 1
err_col = len(headers) + 2
sheet.cell(row=1, column=avg_col).value = "Average Swelling"
sheet.cell(row=1, column=err_col).value = "Std Error"

for i, (avg, err) in enumerate(zip(averages, std_errors), start=2):
    sheet.cell(row=i, column=avg_col).value = round(avg, 4) if avg is not None else None
    sheet.cell(row=i, column=err_col).value = round(err, 4) if err is not None else None

# Save the updated file
output_filename = os.path.join(os.path.dirname(input_filename), "sample_data_with_stats.xlsx")
wb.save(output_filename)

print(f"✅ New file saved as '{output_filename}' with added average and corrected std error columns.")
