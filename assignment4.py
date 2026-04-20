# Task 1
# Write your function code below
def den_to_bin(den_num: int) -> int:
    """Converts a denary/decimal number into its binary form."""
    bin_num = ""
    while den_num > 0:
        bin_num += str(den_num % 2)
        #if the result is 1, then the bit is 1. If it is 0, the bit is 0
        den_num = den_num // 2

    return bin_num[::-1]


# Task 2
# Write your function code below
def den_to_hex(den_num):
    hex_list = []
    hex_chars = "0123456789ABCDEF"
    while den_num > 0:
        hex_value = den_num % 16
        hex_list.append(hex_chars[hex_value])
        den_num = den_num // 16
    hex_list.reverse()    
    return "".join(hex_list)


# Task 3
# Write your function code below
def bin_to_den(bin_str):
    reversed_bin = bin_str[::-1]
    converted = 0
    for i, digit in enumerate(reversed_bin):
        converted += int(digit) * (2**i)
    return converted


# Task 4
# Write your function code below
def bin_to_hex(bin_num):
    reversed_bin = bin_num[::-1]
    split_bin = [reversed_bin[index: index + 4] for index in range(0, len(reversed_bin), 4)]
    #splits bin_num into strings of 4 characters
    converted = ""
    for segment in split_bin:
        den_value = sum((int(digit) * (2**i) for i, digit in enumerate(segment)))
        #Converts each segment within into its denary numerical value
        alphabets = ["A", "B", "C", "D", "E", "F"]
        hex_digit = str(den_value) if den_value < 10 else alphabets[den_value - 10]
        converted += hex_digit
    return converted[::-1]


# Task 5
# Write your function code below
def hex_to_den(hex_str):
    reversed_hex = hex_str[::-1]
    converted = 0
    alphabets = ["A", "B", "C", "D", "E", "F"]
    for i, digit in enumerate(reversed_hex.upper()):
        if digit in alphabets:
            digit = str(10 + alphabets.index(digit))
        converted += int(digit) * 16**i
    return converted


# Task 6
# Write your function code below
def hex_to_bin(hex_str):
    """Converts a hexadecimal number into its binary form."""
    if hex_str == "" or hex_str == "0":
        return "0"
    split_hex = list(hex_str.upper())
    hex_chars = "0123456789ABCDEF"
    converted = ""
    values = [hex_chars.index(char) for char in split_hex]
    for value in values:
        bin_str = ""
        while value > 0:
            bin_str += str(value % 2)
            value = value // 2
        converted += bin_str[::-1]
    return converted





# DO NOT DELETE THE FOLLOWING
if __name__ == "__main__":
    # function tests and expected results (in comments)
    print(den_to_bin(791)) # '1100010111'
    print(den_to_hex(413)) # '19D'
    print(bin_to_den('11010111')) # 215
    print(bin_to_hex('111101010')) # '1EA'
    print(hex_to_den('FE9')) # 4073
    print(hex_to_bin('3eb')) # '1111101011'
    # add additional tests as needed
    
