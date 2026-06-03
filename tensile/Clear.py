import os
import glob

def delete_processed_and_input_files(input_folder, output_folder, max_values_file):
    """
    Deletes all processed output files, the max_values.csv file, and all input files.
    """

    # Convert paths to absolute (fixes issues with script running from different locations)
    input_folder = os.path.abspath(input_folder)
    output_folder = os.path.abspath(output_folder)
    max_values_file = os.path.abspath(max_values_file)

    # Delete all files inside the input folder
    input_files = glob.glob(os.path.join(input_folder, "*.csv"))
    for file in input_files:
        try:
            os.remove(file)
            print(f"Deleted input file: {file}")
        except PermissionError:
            print(f"Cannot delete {file}. Close the file if open and try again.")

    # Delete all processed output files
    output_files = glob.glob(os.path.join(output_folder, "*.csv"))
    for file in output_files:
        try:
            os.remove(file)
            print(f"Deleted processed output file: {file}")
        except PermissionError:
            print(f"Cannot delete {file}. Close the file if open and try again.")

    # Delete max_values.csv if it exists
    if os.path.exists(max_values_file):
        try:
            os.remove(max_values_file)
            print(f"Deleted max values file: {max_values_file}")
        except PermissionError:
            print(f"Cannot delete {max_values_file}. Close the file if open and try again.")

    print("Cleanup complete! 🚀")

# Example usage
input_folder = "input_data"  # Folder containing input CSV files
output_folder = "processed_outputs"  # Folder containing processed CSV files
max_values_file = "max_values.csv"  # Max values file

# Run the function
delete_processed_and_input_files(input_folder, output_folder, max_values_file)
