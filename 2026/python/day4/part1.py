from util import puzzle_input_as_lines

def check_subsequence_length(barcode, length):
    subsequence = ['?'] * length
    index = 0
    while index < len(barcode):
        for i, c in enumerate(subsequence):
            # Don't overshoot the end of the barcode;
            # These are essentially wildcards anyway
            if index + i < len(barcode):
                barcode_char = barcode[index + i]
                if barcode_char == '?' or barcode_char == c:
                    continue
                elif c == '?':
                    # Update the subsequence to match the new requirement
                    subsequence[i] = barcode_char
                else:
                    # Had a mismatch in the string, this barcode length is impossible
                    return False
        index += len(subsequence)
    return True

if __name__ == "__main__":
    barcodes = puzzle_input_as_lines("day04.txt")
    total = 0
    for barcode in barcodes:
        subsequence_length = 1
        while not check_subsequence_length(barcode, subsequence_length):
            subsequence_length += 1
        total += subsequence_length
    print(total)