n = "23"
b = "13"
#implicit type casting 
print( n+b )

# explicit typecasting 
f = "15"
d= 2 
sum = int(f ) + d
print("the sum is : ",sum)
#when there is question and ans in same line
a =  'i am , "bivan dangol how are you'
print(a)

#multiline setting
print("\n multiline")
ram="""iam bivan 
how are you
are you fine 
whata usp"""
print(ram)

# string slicing
nm = "harry"
print(nm[len(nm)-3:len(nm)])
print(len(nm))


#string method
#string are imutable cant be change but can make copy
#rstrip - changes at back only
#replace



ab = "bivan"

print(ab.upper())
print(ab.lower())
print(ab.endswith("n"))
print(ab.replace("bivan","simran"))
#print(ab.rstrip("!"))
print(ab.capitalize())
print(ab.isalpha())

#if else condtion