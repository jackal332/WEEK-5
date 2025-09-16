def read_and_modify_file():
    """
    Reads a file, modifies its content, and writes to a new file.
    Handles various file-related errors.
    """
    # Get filename from user
    filename = input("Enter the filename to read: ")
    
    try:
        # Try to open and read the file
        with open(filename, 'r') as file:
            content = file.read()
            
        print(f"Successfully read from '{filename}'")
        
        # Modify the content (example: convert to uppercase)
        modified_content = content.upper()
        
        # Get output filename
        output_filename = input("Enter the output filename: ")
        
        # Try to write to the new file
        try:
            with open(output_filename, 'w') as output_file:
                output_file.write(modified_content)
            print(f"Successfully wrote modified content to '{output_filename}'")
            
        except PermissionError:
            print(f"Error: Permission denied when trying to write to '{output_filename}'")
        except IsADirectoryError:
            print(f"Error: '{output_filename}' is a directory, not a file")
        except OSError as e:
            print(f"Error: Could not write to file '{output_filename}': {e}")
            
    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist")
    except PermissionError:
        print(f"Error: Permission denied when trying to read '{filename}'")
    except IsADirectoryError:
        print(f"Error: '{filename}' is a directory, not a file")
    except UnicodeDecodeError:
        print(f"Error: Could not decode the file '{filename}'. It may not be a text file.")
    except OSError as e:
        print(f"Error: Could not read the file '{filename}': {e}")

# Run the program
if __name__ == "__main__":
    read_and_modify_file()