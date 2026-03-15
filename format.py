def hexdump_to_file(input_file, output_file):
    start_address = 0x1000  # Starting address
    bytes_per_line = 16

    with open(input_file, "rb") as f:
        data = f.read()

    with open(output_file, "w") as out:
        for i in range(0, len(data), bytes_per_line):
            chunk = data[i:i + bytes_per_line]
            # Format line: address + hex bytes
            line = f"{start_address + i:04X}: " + " ".join(f"{b:02X}" for b in chunk)
            out.write(line + "\n")  # write line to file

if __name__ == "__main__":
    input_file = "a.out"    # Replace with your binary file
    output_file = "lcd.txt" # Output file
    hexdump_to_file(input_file, output_file)