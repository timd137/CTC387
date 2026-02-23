#Timothy Duong
#CTC 387 Lab 2

binary_num_str = input("Enter a 6 bit binary number: ") #should work with binary numbers of arbitrary length

binary_num = int(binary_num_str)
decimal_num = 0
exponent = 0

while binary_num != 0:
    if binary_num % 10 == 1:
        decimal_num = decimal_num + 2**exponent
    exponent = exponent + 1
    binary_num = binary_num // 10

print("The binary number", binary_num_str, "in decimal form is", decimal_num)
