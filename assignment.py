def process_input_file():
    input_filename = "input.txt"
    output_filename = "output.txt"

    try:
        # Open and read the input file
        with open(input_filename, 'r') as infile:
            content = infile.read()

        # Modify the content (convert to uppercase)
        modified_content = content.upper()

        # Write the modified content to a new file
        with open(output_filename, 'w') as outfile:
            outfile.write(modified_content)

        print(f"✅ File processed successfully!")
        print(f"🔁 Modified content written to: {output_filename}")

    except FileNotFoundError:
        print(f"❌ Error: The file '{input_filename}' was not found.")
    except IOError:
        print(f"❌ Error: Could not read or write the file.")

    input("\nPress Enter to exit...")  # So the window stays open

# Run the function
process_input_file()
