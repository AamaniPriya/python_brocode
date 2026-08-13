#format specifiers = {value:flags} format a value based on what flags are inserted 
# .(number)f = round to that many decimal places (fixed point)
# :(number) = allocate that many spaces
# :03 = allocate and zero pad that many spaces
# :< = left justify
# ;> = right justify
# :^ = center align
# :+ = use a plus sign to indicate positive value
# := = place sign to leftmost position 
# : = insert a space before positive numbers
# :, = comma separator

price1=3.14159 
price2 = -9878.65
price3 = 12.34
price4=1234567.89

print(f"Price 1: ${price1:.2f}")
print(f"Price 2: ${price2: 10}")
print(f"Price 2: ${price2:012}")
print(f"Price 3: ${price3:<10}")
print(f"Price 3: ${price3:>10}")
print(f"Price 3: ${price3:^10}")
print(f"Price 3: ${price3:+}") #print(f"Price 3: ${price3: }") 
print(f"Price 2: ${price2:+}") #-987.65
print(f"Price 2: ${price2:,}")
print(f"Price 4: ${price4:+,.2f}")

"""c:/Users/admin/OneDrive/Desktop/Python/format_specifiers.py
Price 1: $3.14
Price 2: $  -9878.65
Price 2: $-00009878.65
Price 3: $12.34     
Price 3: $     12.34
Price 3: $  12.34   
Price 3: $+12.34
Price 2: $-9878.65
Price 2: $-9,878.65
Price 4: $+1,234,567.89
"""



