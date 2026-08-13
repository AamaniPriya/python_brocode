#indexing = accessing elements of a sequence using [] (indexing operator)
# [start : end : step]
credit_no="1246-7890-1234-5678"
#print(credit_no[0]) #1
#print(credit_no[0:4]) #print(credit[:4]) #1246
#print(credit_no[5:19]) #print(credit_no[5:]) #7890-1234-5678
#print(credit_no[-1]) #8
#print(credit_no[-2]) #7
#print(credit_no[-3]) #6
#print(credit_no[-4]) #5
#print(credit_no[::2]) #14-8013-68

"""
last_four_digits=credit_no[-4:]
print(f"XXXX-XXXX-{last_four_digits}")
"""

reverse_credit_no=credit_no[::-1]
print(f"Reverse of credit card number is: {reverse_credit_no}")
 