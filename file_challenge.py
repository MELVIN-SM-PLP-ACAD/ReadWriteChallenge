def read_and_modify_file(input_file, output_file):
    try:
        # Open and read file
        with open(input_file, "r") as file:
            content = file.read()

        # Modify content (make uppercase for example)
        modified_content = content.upper()

        # Write to new file
        with open(output_file, "w") as file:
            file.write(modified_content)

        print(f"File successfully modified and saved to {output_file}")

    except FileNotFoundError:
        print(f"Error: The file '{input_file}' does not exist.")
    except PermissionError:
        print(f"Error: You don’t have permission to read '{input_file}'.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    # Ask user for filename
    filename = input("Enter the file name to read: ").strip()
    output = "modified_" + filename

    read_and_modify_file(filename, output)