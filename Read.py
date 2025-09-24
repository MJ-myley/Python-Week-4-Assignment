def file_read_write():
    # Ask user for the input filename
    input_file = input("Enter the filename to read: ")

    try:
        # Try to open and read the file
        with open(input_file, "r") as f:
            content = f.read()

        # Modify the content (example: convert to uppercase)
        modified_content = content.upper()

        # Write the modified content to a new file
        output_file = "modified_" + input_file
        with open(output_file, "w") as f:
            f.write(modified_content)

        print(f"✅ File has been read and modified version saved as '{output_file}'")

    except FileNotFoundError:
        print("❌ Error: The file was not found. Please check the filename.")
    except PermissionError:
        print("❌ Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


# Run the function
file_read_write()
