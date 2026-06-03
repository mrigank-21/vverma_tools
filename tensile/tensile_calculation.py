import pandas as pd
import os
import glob

def process_multiple_files(input_folder, output_folder, max_values_file):
    """
    Reads all CSV files from the input folder, processes each one, 
    generates output files, and saves all max values in a single max_values.csv.
    """
    # Get all CSV files in the input folder
    input_files = glob.glob(os.path.join(input_folder, "*.csv"))

    if not input_files:
        print("No CSV files found in the input folder!")
        return

    max_values_list = []  # List to store max stress and strain values

    for input_file in input_files:
        # Generate output file name
        output_filename = os.path.join(output_folder, os.path.basename(input_file).replace(".csv", "_output.csv"))
        
        print(f"Processing: {input_file} → {output_filename}")

        # Step 1: Read CSV and extract required columns
        df = pd.read_csv(
            input_file,
            skiprows=9,     # Skip first 9 rows (Excel row 10 is the first data row)
            usecols=[9, 2], # Columns J (index 9) and C (index 2)
            header=None,    # No headers in input file
            dtype=str       # Preserve formatting
        )

        # Step 2: Add column headers
        df.columns = ["tensile stress", "tensile strain"]

        # Step 3: Convert tensile stress and strain to numeric
        df["tensile stress"] = pd.to_numeric(df["tensile stress"], errors='coerce')
        df["tensile strain"] = pd.to_numeric(df["tensile strain"], errors='coerce')

        # Step 4: Adjust tensile strain (subtract first value)
        first_value = df.loc[0, "tensile strain"]
        df["adjusted tensile strain"] = df["tensile strain"] - first_value

        # Step 5: Multiply adjusted tensile strain by 100
        df["scaled tensile strain"] = df["adjusted tensile strain"] * 100

        # Step 6: Save the processed data to output file
        df.to_csv(output_filename, index=False)

        # Step 7: Find max tensile stress and corresponding scaled tensile strain
        if df["tensile stress"].notna().sum() == 0:
            print(f"Warning: No valid tensile stress values found in {input_file}!")
            continue  # Skip this file if there are no valid values

        max_stress_idx = df["tensile stress"].idxmax()
        max_stress = df.loc[max_stress_idx, "tensile stress"]
        max_strain = df.loc[max_stress_idx, "scaled tensile strain"]

        # Step 8: Append max values to list
        max_values_list.append({"File": os.path.basename(input_file), "Max Stress": max_stress, "Max Strain": max_strain})

    # Step 9: Save all max values to a single CSV
    if max_values_list:
        max_df = pd.DataFrame(max_values_list)
        max_df.to_csv(max_values_file, index=False)
        print(f"All max values saved to {max_values_file}")
    else:
        print("No valid data found in any input files. Max values file not created.")

# Example usage
input_folder = "input_data"  # Folder containing input CSV files
output_folder = "processed_outputs"  # Folder to save processed CSV files
max_values_file = "max_values.csv"  # Final max values file

# Ensure output folder exists
os.makedirs(output_folder, exist_ok=True)

# Run the function
process_multiple_files(input_folder, output_folder, max_values_file)
