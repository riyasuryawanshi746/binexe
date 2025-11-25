monoalphabetic_cipher={'a':'m','b':'n','c':'b','d':'v','e':'c','f':'x','g':'z','h':'a','i':'s','j':'d','k':'f','l':'g','m':'h','n':'j','o':'k','p':'l','q':'p','r':'o','s':'i','t':'u','u':'y','v':'t','w':'r','x':'e','y':'w','z':'q'}

def mono_encrypt(plaintext):
    for i in plaintext:
        if(i.isalpha()):
            new_i=""
            if(i.isupper()):
                new_i=i.lower()
            
            if(new_i==""):
                print(monoalphabetic_cipher[i],end="")
            else:
                print(monoalphabetic_cipher[i].upper(),end="")
        else:
            print(" ",end="")

def mono_decrypt(ciphertext):
    keys=list(monoalphabetic_cipher.keys())
    values=list(monoalphabetic_cipher.values())
    for i in ciphertext:
        if(i.isalpha()):
            new_i=""
            if(i.isupper()):
                new_i=i.lower()
            
            if(new_i==""):
                indx=values.index(i)
                print(keys[indx],end="")
            else:
                indx=values.index(new_i)
                print(keys[indx].upper(),end="")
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
        mono_encrypt(plaintext)
    elif(ch==2):
        ciphertext=input("Enter ciphertext: ")
        mono_decrypt(ciphertext)
    elif(ch==3):
        break
    

    