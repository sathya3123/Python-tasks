
def palindrome(a,b):
    if(b==a):
        return("palindrome")
    else:
        return("not palindrome")
a=input()
b=a[::-1]
x=palindrome(a,b)
print(x)

