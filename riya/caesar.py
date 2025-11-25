def caesar_encrypt(plaintext,key):
    for i in plaintext:
        if(i.isalpha()):
            if(i.islower()):
                base=ord('a')
            else:
                base=ord('A')
            print(chr(base+(ord(i)-base+key)%26),end="")
        else:
            print(" ",end="")

def caesar_decrypt(ciphertext,key):
    for i in ciphertext:
        if(i.isalpha()):
            if(i.islower()):
                base=ord('a')
            else:
                base=ord('A')
            print(chr(base+(ord(i)-base-key+26)%26),end="")
        else:
            print(" ",end="")

ch=0
while(ch!=3):
    print(
        '''
        Menu:
        1. encrypt
        2. decrypt
        3. exit
        '''
    )
    ch=int(input("Enter choice: "))
    if(ch==1):
        plaintext=input("Enter plaintext: ")
        key=int(input("Enter key: "))
        caesar_encrypt(plaintext,key)
    elif(ch==2):
        ciphertext=input("Enter ciphertext: ")
        key=int(input("Enter key: "))
        caesar_decrypt(ciphertext,key)
    elif(ch==3):
        break
    

    