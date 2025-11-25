alphabet_dict={'a':0,'b':1,'c':2,'d':3,'e':4,'f': 5,'g': 6,'h':7,'i':8,'j':9,'k':10,'l':11,'m':12,'n':13,'o':14,'p':15,'q':16,'r':17,'s':18,'t':19,'u':20,'v':21,'w':22,'x':23,'y':24,'z':25}

def polyencrypt(plaintext,key):
    #sort out the key
    if(len(key)<len(plaintext)):
        diff=(len(plaintext)//len(key))+1
        key=(key*diff)[:len(plaintext)]
    elif(len(key)>len(plaintext)):
        key=key[:len(plaintext)]
        
    plaintext=plaintext.lower()
    key=key.lower()
    for i in range(0,len(key)):
        p=plaintext[i]
        k=key[i]
        c=(alphabet_dict[p]+alphabet_dict[k])%26
        for a,b in alphabet_dict.items():
            if b==c:
                print(a,end="")
                break
            
def polydecrypt(ciphertext,key):
    if(len(key)<len(ciphertext)):
        diff=(len(ciphertext)//len(key))+1
        key=(key*diff)[:len(ciphertext)]
    else:
        key=key[:len(ciphertext)]
    
    for i in range(0,len(key)):
        c=ciphertext[i]
        k=key[i]
        p=(alphabet_dict[c]-alphabet_dict[k])%26
        for a,b in alphabet_dict.items():
            if b==p:
                print(a,end="")
                break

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
        key=input("Enter key: ")
        polyencrypt(plaintext,key)
    elif(ch==2):
        ciphertext=input("Enter ciphertext: ")
        key=input("Enter key: ")
        polydecrypt(ciphertext,key)
    elif(ch==3):
        break