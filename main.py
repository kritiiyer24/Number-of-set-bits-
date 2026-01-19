n=int(input("Enter a Number:")) 
binary=bin(n)[2:]
print(binary)
one=binary.count("1")
zero=binary.count("0")
print(one)
print(zero)