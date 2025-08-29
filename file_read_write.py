# File Read & Write Challenge
def modify_file(input_file, output_file):
    try:
        with open(input_file, "r") as f:      # read file
            content = f.read()

        modified_content = content.upper()    # modify (uppercase)

        with open(output_file, "w") as f:     # write to new file
            f.write(modified_content)

        print(f"Modified file written to {output_file}")

    except FileNotFoundError:
        print(f"Error: The file '{input_file}' does not exist.")
    except Exception as e:
        print(f"An error occurred: {e}")
