import os


# on path="selext there which part of diractory
#         contents you want to print"
def print_directory_contents(path="/"):
    try:
        contents = os.listdir(path)
        print(f"Contents of '{path}':")
        for item in contents:
            print(item)
    except FileNotFoundError:
        print(f"Error: The directory '{path}' does not exist.")
    except PermissionError:
        print(f"Error: Permission denied to access the directory '{path}'.")
    except OSError as error:
        print(f"Error: An OS error occurred: {error}")

# Example usage
print_directory_contents() 
 # Prints contents of the current directory
