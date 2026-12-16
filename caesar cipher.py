# input the text you want to encrypt

text = input("enter the message: ")
shift=0

while shift==0:
    try:
        shift=int(input("enter the cipher shift value()1..25: "))
        if shift not in range(1,26):
            raise ValueError
    except ValueError:
        shift =0
    if shift==0:
        print("incorrect shift value!")

cipher=""

for char in text:
    # is it a letter?
    if char.isalpha():
        #shift its code.
        code= ord(char) + shift
        # find the code of the first letter(upper- or lowers-case)
        if char.isupper():
            first = ord('A')
        else:
            first =  ord('a')
        # make correction
        code-= first
        code %=26
        #append the encoded character to the message.
        cipher +=chr(first+code)
    else:
            #append the original character to the message.
            cipher+= char
    print(cipher)

