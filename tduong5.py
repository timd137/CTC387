#Timothy Duong
#CTC 387 Lab 5

def decimal_to_binary(integer): # Converts a decimal number into a binary number
    binary_num = 0
    exponent = 0
    while integer != 0:
        remainder = integer % 2
        if remainder == 1:
            binary_num = binary_num + 10**exponent
        exponent = exponent + 1
        integer = integer // 2
    return binary_num

def create_8_bit_binary_num(binary_num): # Adds leading zeros to the binary number
    binary_num_str = str(binary_num)     # if it is less than 8 characters long
    binary_num_str_length = len(binary_num_str)
    if binary_num_str_length < 8:
        new_binary_num_str = "0" * (8-binary_num_str_length) + binary_num_str
    elif binary_num_str_length == 8:
        new_binary_num_str = binary_num_str
    return new_binary_num_str

def octet_from_ip_address(ip_address): # Extracts an octet (in decimal form) from
    num_str = ""                       # an IP address
    i = 0
    while i < len(ip_address) and ip_address[i] != ".": # Octets are separated by periods
        num_str = num_str + ip_address[i]
        i = i + 1
    return int(num_str)

def new_string_from_index(index, string): # Creates a new string that starts at
    new_string = ""                       # specified index
    while index < len(string):
        new_string = new_string + string[index]
        index = index + 1
    return new_string

def decimal_ip_to_binary_ip(ip_address_decimal):
    ip_address_binary = ""
    i = 0
    while len(ip_address_decimal) > 0:
        octet_in_decimal = octet_from_ip_address(ip_address_decimal)
        octet_in_binary = decimal_to_binary(octet_in_decimal)
        eight_bit_octet_in_binary = create_8_bit_binary_num(octet_in_binary)
        if len(ip_address_binary) > 26: # First 3 octets are longer than 24 chars due to the periods
            ip_address_binary = ip_address_binary + eight_bit_octet_in_binary # No period at the end
        else:
            ip_address_binary = ip_address_binary + eight_bit_octet_in_binary + "."
        i = len(str(octet_in_decimal)) + 1 # The + 1 skips the period in an IP address
        ip_address_decimal = new_string_from_index(i, ip_address_decimal)
    return ip_address_binary

ip_address_decimal = input("Enter an IP address in dotted-decimal format: ")
ip_address_binary = decimal_ip_to_binary_ip(ip_address_decimal)
print("The IP address", ip_address_decimal, "in binary notation is", ip_address_binary)
