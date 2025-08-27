
def modify_file(input_file, output_file):
    try:
        with open(input_file, "r") as infile:
            content = infile.read()

        # Modify the content (example: uppercase conversion)
        modified_content = content.upper()

        with open(output_file, "w") as outfile:
            outfile.write(modified_content)

        print(f"✅ Modified content written to {output_file}")

    except FileNotFoundError:
        print(f"❌ The file {input_file} was not found.")
    except Exception as e:
        print(f"⚠️ An error occurred: {e}")


# Example usage
modify_file("input.txt", "output.txt")
