def process_text_file():
    # open a file in read mode
    with open("input.txt", "r") as file:
        content = file.read()
        print(content)

        # Count the number of words
        words = content.split()
        word_count = len(words)
        
        # Convert all text to uppercase
        uppercase_content = content.upper()
        
        # Write processed text and word count to output.txt
        with open('output.txt', 'w') as output_file:
            output_file.write("PROCESSED TEXT:\n")
            output_file.write("=" * 50 + "\n")
            output_file.write(uppercase_content)
            output_file.write("\n" + "=" * 50 + "\n")
            output_file.write(f"TOTAL WORD COUNT: {word_count}\n")
        
        # Print success message
        print("Success! File 'output.txt' has been created successfully.")
        print(f"Total words processed: {word_count}")
        
    except FileNotFoundError:
        print("Error: input.txt file not found. Please create it first.")
    except Exception as e:
        print(f"An error occurred: {e}")

# Run the program
if __name__ == "__main__":
    process_text_file()