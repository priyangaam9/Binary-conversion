num = int(input("Enter a decimal number: "))
og_num = num 
binary = " "

while num > 0: 
    remainder = num%2
    binary = str(remainder) + binary 
    num = num//2

print(og_num, "as a binary number is ", binary) 
