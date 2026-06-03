import openpyxl

# Function to get user input
def get_user_input():
    time_intervals = input("Enter time intervals (separated by spaces, e.g., 0 15 60 120): ").split()
    time_intervals = [int(t) for t in time_intervals]
    num_samples = int(input("Enter the number of samples (e.g., 3): "))
    sample_names = [f"Sample {chr(65 + i)}" for i in range(num_samples)]
    add_dissolution = input("Add Dissolution row? (Y/N): ").strip().upper()
    return time_intervals, sample_names, add_dissolution == 'Y'

# Function to get sample weights (sample-wise)
def get_sample_weights(time_intervals, sample_names, add_dissolution):
    weights = {sample: [] for sample in sample_names}
    for sample in sample_names:
        print(f"\nEnter weights for {sample}:")
        for time in time_intervals:
            weight = float(input(f"Time {time} minutes: "))
            weights[sample].append(weight)
        if add_dissolution:
            dissolution_weight = float(input("Dissolution weight: "))
            weights[sample].append(dissolution_weight)
    return weights

# Function to display the matrix
def display_matrix(time_intervals, sample_names, add_dissolution, weights):
    print("\nCurrent Matrix:")
    headers = ["Time (min)"] + sample_names
    print("\t\t\t".join(headers))
    for idx, time in enumerate(time_intervals):
        row = [str(time)] + [str(weights[sample][idx]) for sample in sample_names]
        print("\t\t\t\t".join(row))
    if add_dissolution:
        dissolution_row = ["Dissolution"] + [str(weights[sample][-1]) for sample in sample_names]
        print("\t\t\t".join(dissolution_row))

# Function to validate/edit the matrix
def validate_and_edit_weights(time_intervals, sample_names, add_dissolution, weights):
    while True:
        display_matrix(time_intervals, sample_names, add_dissolution, weights)
        validate = input("\nValidate the matrix? (Y/N): ").strip().upper()
        if validate == 'Y':
            break
        elif validate == 'N':
            try:
                row_idx = int(input("Enter row index to modify (1-based, dissolution is last): "))
                col_idx = int(input("Enter column index to modify (1-based): "))
                new_value = float(input("Enter new value: "))
                
                # Validate indices
                max_row = len(time_intervals) + (1 if add_dissolution else 0)
                if row_idx < 1 or row_idx > max_row or col_idx < 1 or col_idx > len(sample_names):
                    print("Invalid indices! Try again.")
                    continue
                
                # Update weights
                sample = sample_names[col_idx - 1]
                if row_idx <= len(time_intervals):
                    weights[sample][row_idx - 1] = new_value  # Time interval
                else:
                    weights[sample][-1] = new_value  # Dissolution
                print("Value updated!")
            except ValueError:
                print("Invalid input! Use numbers for indices/value.")
        else:
            print("Invalid choice! Enter Y or N.")

# Function to calculate swelling percentage
def calculate_swelling_percentage(sample_names, weights):
    swelling_percentages = {sample: [] for sample in sample_names}
    for sample in sample_names:
        weight_at_time_0 = weights[sample][0]  # Weight at time 0
        for weight in weights[sample]:
            swelling_percentage = ((weight - weight_at_time_0) / weight_at_time_0) * 100
            swelling_percentages[sample].append(swelling_percentage)
    return swelling_percentages

# Function to create Excel file
def create_excel_file(time_intervals, sample_names, add_dissolution, weights, swelling_percentages):
    workbook = openpyxl.Workbook()
    sheet = workbook.active

    # Add headers
    headers = ["Time (min)"] + sample_names + [f"{sample} Swelling %" for sample in sample_names]
    sheet.append(headers)

    # Add time intervals and weights
    for idx, time in enumerate(time_intervals):
        row = [time] + [weights[sample][idx] for sample in sample_names] + [swelling_percentages[sample][idx] for sample in sample_names]
        sheet.append(row)

    # Add Dissolution row if applicable
    if add_dissolution:
        dissolution_row = ["Dissolution"] + [weights[sample][-1] for sample in sample_names] + [swelling_percentages[sample][-1] for sample in sample_names]
        sheet.append(dissolution_row)

    # Save the workbook
    workbook.save("sample_data_with_swelling.xlsx")
    print("\nExcel file 'sample_data_with_swelling.xlsx' created successfully!")

# Main program
if __name__ == "__main__":
    time_intervals, sample_names, add_dissolution = get_user_input()
    weights = get_sample_weights(time_intervals, sample_names, add_dissolution)
    validate_and_edit_weights(time_intervals, sample_names, add_dissolution, weights)
    swelling_percentages = calculate_swelling_percentage(sample_names, weights)
    create_excel_file(time_intervals, sample_names, add_dissolution, weights, swelling_percentages)