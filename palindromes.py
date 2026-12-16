text=input("enter text: ")
# remove all spaces
text=text.replace('','')

#... and check if the word is equal to reverse its self
if len(text) > 1 and text.upper()== text[::-1].upper():
    print("its a palindromes")
else:
        print("its not a palindrome")
