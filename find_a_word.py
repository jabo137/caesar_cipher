# enter the word
word= input("enter the word you wish to find: ").upper()
jabo=input("enter the string you wish to find: ").upper()

found=True
start=0

for ch in word :
    pos=jabo.find(ch,start)
    while pos < 0:
        found=False
        break
    start=pos+1
if found:
    print("yes")
else:
    print("no")
