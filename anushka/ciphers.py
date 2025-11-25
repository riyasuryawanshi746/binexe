##1. Caesar Ciphers
##2. Monoalphabetic Cipers
##3. Playfair Cipher
##4. Hill Cipher
##5. Polyalphabetic Ciphers

monoalphabetic_cipher={'a':'m','b':'n','c':'b','d':'v','e':'c','f':'x','g':'z','h':'a','i':'s','j':'d','k':'f','l':'g','m':'h','n':'j','o':'k','p':'l','q':'p','r':'o','s':'i','t':'u','u':'y','v':'t','w':'r','x':'e','y':'w','z':'q'}
alphabet_dict={'a':0,'b':1,'c':2,'d':3,'e':4,'f': 5,'g': 6,'h':7,'i':8,'j':9,'k':10,'l':11,'m':12,'n':13,'o':14,'p':15,'q':16,'r':17,'s':18,'t':19,'u':20,'v':21,'w':22,'x':23,'y':24,'z':25}
reverse_dict = {i: chr(i+97) for i in range(26)}

def caesar_encrypt(plain_text,key):
    
    for i in plain_text:
        if(i.isalpha()):
            
            
            if(i.islower()):
                base=ord('a')
            else:
                base=ord('A')
            
            print(chr(base+ (ord(i) - base + key)%26),end="")
        
        else:
            print(" ",end="")
      


def caesar_decrypt(cipher_text,key):
    
    for i in cipher_text:
        if(i.isalpha()):
            
        
            if(i.islower()):
                base=ord('a')
            else:
                base=ord('A')
            
            print(chr(base+ (ord(i) - base - key +26)%26),end="")
        else:
            print(" ",end="")

def caesar_attack():
    
    print("Let's attack with caesar cipher!")
    
    cipher_text=input("Enter the cipher text to be attacked: ")
    
    cipher_text=cipher_text.lower()
    
    print("\n")       
    for i in range(0,26):
        print(f"Decrypted text with Shift {i}: ",end="")
        caesar_decrypt(cipher_text,i)
        print("\n")
        
    
    
        
        
    

def mono_encrypt(plain_text):
    
    new_i=""
    
    for i in plain_text:
        if(i.isalpha()):
            
        
            if(i.isupper()):
                new_i=i.lower()
            
            if(new_i==""):
                print(monoalphabetic_cipher[i],end="")
            else:
                print(monoalphabetic_cipher[new_i].upper(),end="")
                new_i=""
        else:
            print(" ",end="")
        
def mono_decrypt(cipher_text):
    
    new_i=""
    values=list(monoalphabetic_cipher.values())
    keys=list(monoalphabetic_cipher.keys())
    
    for i in cipher_text:
        if(i.isalpha()):
            
            if(i.isupper()):
                new_i=i.lower()
            
            if(new_i==""):
                indx=values.index(i)
                print(keys[indx],end="")
            else:
                indx=values.index(new_i)
                print(keys[indx].upper(),end="")
                new_i=""
        else:
            print(" ",end="")
            
            
            
            
def monoalphabetic_attack():
    
    print("Let's attack Monoalphabetic Cipher using frequency analysis!\n")
    
    cipher_text=input("Enter the cipher text to be attacked: ")
    cipher_text=cipher_text.lower()
    
    
    eng_freq="etaoinshrdlcumwfgypbvkjxqz"
    
    
    freq={}
    for i in cipher_text:
        if i.isalpha():
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1
    
    
    sort_cipher_text=sorted(freq,key=freq.get,reverse=True)
    
    
    mapping={}
    for i in range(0,len(sort_cipher_text)):
        if i<len(eng_freq):
            mapping[sort_cipher_text[i]]=eng_freq[i]
    
    
    plaintext_guess=""
    for i in cipher_text:
        if i.isalpha():
            if i in mapping:
                plaintext_guess += mapping[i]
            else:
                plaintext_guess += "_"
        else:
            plaintext_guess += i
    
    
    print(f"Decrypted Guess for {cipher_text}: ", plaintext_guess)
    print("Mapping Used: ",mapping)





def create_playfair_matrix(plain_text,playfair_keyword):
    playfair_keyword=playfair_keyword.upper()
    playfair_matrix=[['','','','',''],['','','','',''],['','','','',''],['','','','',''],['','','','','']]
    alphabets="ABCDEFGHIKLMNOPQRSTUVWXYZ"
    done=[]
    row=0
    col=0
    for i in playfair_keyword:
        if i not in done:
            done.append(i)
            
            if(row<5):
                playfair_matrix[row][col]=i
                
                if(col<5):
                    col+=1
                if(col==5 and row<5):
                    row+=1
                    col=0
                
    
    for i in alphabets:
        if i not in done:
            done.append(i)
            
            if(row<5):
                if(i=='I'):
                    
                    
                    playfair_matrix[row][col]='J'
                else:
                    playfair_matrix[row][col]=i
                
                if(col<5):
                    col+=1
                if(col==5 and row<5):
                    row+=1
                    col=0    
    return playfair_matrix

def create_daigrams_playfair(plain_text):
    diagrams=[]
    length=len(plain_text)
    i=0
    plain_text=plain_text.upper()
    while i!=length:
        if(i+1!=len(plain_text)):
            if(plain_text[i]!=plain_text[i+1]):
                
                diagrams.append(plain_text[i]+plain_text[i+1])
                
                i+=2
                if(i==len(plain_text)-1):
                    break
               
                continue
            else:
                
                plain_text=plain_text[0:i+1]+'X'+plain_text[i+1:]
                length=len(plain_text)
    if(i!=length):
        diagrams.append(plain_text[-1]+'X')
    return diagrams
    
def playfair_encrypt(plain_text,playfair_keyword):
    
    
    
    plain_text=plain_text.lower().replace('j','i')
    
    
    playfair_matrix=create_playfair_matrix(plain_text,playfair_keyword)
    diagrams=create_daigrams_playfair(plain_text)
    
    dict={}
    for i in range(0,5):
        for j in range(0,5):
            dict[playfair_matrix[i][j]]=(i,j)
    #print(dict)
    
    for i in diagrams:
        a_row=dict[i[0]][0]
        
        a_col=dict[i[0]][1]
        
        b_row=dict[i[1]][0]
        
        b_col=dict[i[1]][1]
        
        
        if(a_row==b_row):
            if(a_col==4):
                
               print(playfair_matrix[a_row][0],end="")
            else:
                print(playfair_matrix[a_row][a_col+1],end="")
                
            if(b_col==4):
                
               print(playfair_matrix[b_row][0],end="")
            else:
                print(playfair_matrix[b_row][b_col+1],end="")
            
        elif(a_col==b_col):
            if(a_row==4):
                
               print(playfair_matrix[0][a_col],end="")
            else:
                print(playfair_matrix[a_row+1][a_col],end="")
                
            if(b_row==4):
                
               print(playfair_matrix[0][b_col],end="")
            else:
                print(playfair_matrix[b_row+1][a_col],end="")       
        
        else:
            print(playfair_matrix[a_row][b_col],end="")
            print(playfair_matrix[b_row][a_col],end="")
    
def playfair_decrypt(cipher_text,playfair_keyword):
    
    
    
    
    
    
    playfair_matrix=create_playfair_matrix(cipher_text,playfair_keyword)
    diagrams=create_daigrams_playfair(cipher_text)
    
    dict={}
    for i in range(0,5):
        for j in range(0,5):
            dict[playfair_matrix[i][j]]=(i,j)
    #print(dict)
    
    for i in diagrams:
        a_row=dict[i[0]][0]
        
        a_col=dict[i[0]][1]
        
        b_row=dict[i[1]][0]
        
        b_col=dict[i[1]][1]
        
        
        if(a_row==b_row):
            if(a_col==0):
                
               x=playfair_matrix[a_row][4]
            else:
               x=playfair_matrix[a_row][a_col-1]
                
            if(b_col==0):
                
               y=playfair_matrix[b_row][4]
            else:
               y=playfair_matrix[b_row][b_col-1]
            
        elif(a_col==b_col):
            if(a_row==0):
                
               x=playfair_matrix[4][a_col]
            else:
               x=playfair_matrix[a_row-1][a_col]
                
            if(b_row==0):
                
               y=playfair_matrix[4][b_col]
            else:
               y=playfair_matrix[b_row-1][a_col]       
        
        else:
            x=playfair_matrix[a_row][b_col]
            y=playfair_matrix[b_row][a_col]   

        if(x!='X'):
            print(x,end="")
        if(y!='X'):
            print(y,end="")            


def playfair_attack():
    cipher_text=input("Enter the cipher text to be attacked: ")
    print("Let's attack Playfair Cipher using digram frequency analysis!\n")
    cipher_text=cipher_text.upper().replace("J", "I")
    
   
    diagram_freq={}
    for i in range(0,len(cipher_text)-1,2):
        diagram=cipher_text[i]+cipher_text[i+1]
        if i in diagram_freq:
            diagram_freq[diagram]+=1
        else:
            diagram_freq[diagram] = 1
    
    
    sorted_diagrams=sorted(diagram_freq.items(),key=lambda x:x[1],reverse=True)
    
    
    print("Most frequent digrams in cipher text:")
    for diagram,freq in sorted_diagrams:
        print(f"{diagram} : {freq}")
    
    common_english = ["TH","HE","IN","ER","AN","RE","ND","ON","EN","AT"]
    
    if sorted_diagrams:
        top=sorted_diagrams[0][0]
        print(f"\nHit and trial: '{top}' could correspond to one of {common_english[:3]}")
    
    
    
   


def hill_encrypt(plain_text,keyword):
    
    
    plain_text=plain_text.lower()
    
    
    
    keyword=keyword.lower()
    
    key_matrix=[[0,0,0],[0,0,0],[0,0,0]]
    
    key_indx=0
    
    for i in range(0,3):
        for j in range(0,3):
            key_matrix[i][j]=alphabet_dict[keyword[key_indx]]
            key_indx+=1
            
            
    
    
    plain_text_matrix=[[0],[0],[0]]
    
    plain_text_indx=0
    
    for i in range(0,3):
        for j in range(0,1):
            plain_text_matrix[i][j]=alphabet_dict[plain_text[plain_text_indx]]
            plain_text_indx+=1
            
    
    
    
    cipher_text_matrix=[[0],[0],[0]]  
    
    for i in range(0,3):  
        total=0
        for j in range(0,3):  
            total+=key_matrix[i][j]*plain_text_matrix[j][0]
        cipher_text_matrix[i][0]=total%26
    
    
    
    
    for i in range(0,3):
        for j in range(0,1):
            print(reverse_dict[cipher_text_matrix[i][j]],end="")
    

    

def minor(m,i,j):
    return [row[:j]+row[j+1:] for row in (m[:i]+m[i+1:])]

def determinant(m):
    if len(m)==2:
        return m[0][0]*m[1][1]-m[0][1]*m[1][0]
    d=0
    for c in range(len(m)):
        d+=((-1)**c)* m[0][c]*determinant(minor(m,0,c))
    return d

def transpose(m):
    return [list(row) for row in zip(*m)]

def modInverse(a,m):
    a=a%m
    for x in range(1,m):
        if (a*x)%m==1:
            return x
    raise ValueError("No modular inverse exists for determinant!")

def inverse(m):
    d=determinant(m)%26
    det_inv=modInverse(d,26)

    
    cofactors=[]
    for r in range(len(m)):
        cofactorRow=[]
        for c in range(len(m)):
            mi=minor(m,r,c)
            cofactorRow.append(((-1)**(r+c))*determinant(mi))
        cofactors.append(cofactorRow)

    
    cofactors=transpose(cofactors)

    
    for r in range(len(cofactors)):
        for c in range(len(cofactors)):
            cofactors[r][c]=(cofactors[r][c]*det_inv)%26

    return cofactors   
    
    
    
def hill_decrypt(cipher_text,keyword):
    
    cipher_text=cipher_text.lower()
    
    
    keyword=keyword.lower()
    
    key_matrix=[[0,0,0],[0,0,0],[0,0,0]]
    
    key_indx=0
    
    for i in range(0,3):
        for j in range(0,3):
            key_matrix[i][j]=alphabet_dict[keyword[key_indx]]
            key_indx+=1
    
    
    inv_key_matrix=inverse(key_matrix)
    
    
    
    cipher_text_matrix=[[0],[0],[0]]
    
    cipher_text_indx=0
    
    for i in range(0,3):
        for j in range(0,1):
            cipher_text_matrix[i][j]=alphabet_dict[cipher_text[cipher_text_indx]]
            cipher_text_indx+=1
            
            
            
    plain_text_matrix=[[0],[0],[0]]
    for i in range(0,3):
        total=0
        for j in range(0,3):
            total+=inv_key_matrix[i][j]*cipher_text_matrix[j][0]
        plain_text_matrix[i][0]=total%26
        
        
    for i in range(0,3):
        for j in range(0,1):
            print(reverse_dict[plain_text_matrix[i][j]],end="")



def hill_attack():
    print("Let's attack Hill Cipher!")
    cipher_text=input("Enter 3-letter cipher text: ").lower()
    
    print("Since 3x3 Hill key is unknown, you can try likely 9-letter keys manually.")
    print("Example: try common words of 9 letters as key and see output.")
    
    while True:
        key=input("Enter 9-letter key guess (or 'exit' to stop): ").lower()
        if key=="exit":
            break
        print("Decryption attempt : ",end="")
        hill_decrypt(cipher_text,key)
        print()


def poly_encrypt(plain_text,key):
    
    
    
    if(len(key)<len(plain_text)):
        diff=(len(plain_text)//len(key))+1
        key=(key*diff)[:len(plain_text)]
    
    elif (len(key)>len(plain_text)):
        key = key[:len(plain_text)]
    
    
    plain_text=plain_text.lower()
    
    for i in range(0,len(key)):
        
        p=plain_text[i]
        k=key[i]
        c=(alphabet_dict[p]+alphabet_dict[k])%26
        for a,b in alphabet_dict.items():
            if b==c:
        
        
              print(a,end="")
              break
            
    
def poly_decrypt(cipher_text,key):
    
    
    
    if(len(key)<len(cipher_text)):
        diff=(len(cipher_text)//len(key))+1
        key=(key*diff)[:len(cipher_text)]
    
    elif (len(key)>len(cipher_text)):
        key = key[:len(cipher_text)]
    
    
    cipher_text=cipher_text.lower()
    
    for i in range(0,len(key)):
        
        c=cipher_text[i]
        k=key[i]
        p=(alphabet_dict[c]-alphabet_dict[k])%26
        for a,b in alphabet_dict.items():
            if b==p:
        
        
              print(a,end="")
              break

def poly_attack():
    print("Let's attack Polyalphabetic Cipher!")
    cipher_text=input("Enter cipher text: ")
    cipher_text=cipher_text.lower()
    
    max_key_len=int(input("Enter maximum key length to try: "))
    alphabet="abcdefghijklmnopqrstuvwxyz"
    
   
    if max_key_len==1:
        for a in alphabet:
            print("Trying key:",a," = ",end="")
            poly_decrypt(cipher_text,a)
            print()
    elif max_key_len==2:
        for a in alphabet:
            for b in alphabet:
                key=a+b
                print("Trying key:",key," = ",end="")
                poly_decrypt(cipher_text,key)
                print()
    elif max_key_len==3:
        for a in alphabet:
            for b in alphabet:
                for c in alphabet:
                    key=a+b+c
                    print("Trying key:",key," = ",end="")
                    poly_decrypt(cipher_text,key)
                    print()
    else:
        print("Key length too large for manual brute-force.")


    
#Menu

ch=1
choice=1
while(ch!=6):
    print('''
       
       Menu
       1. Caesar Ciphers
       2. Monoalphabetic Cipers
       3. Playfair Cipher
       4. Hill Cipher
       5. Polyalphabetic Ciphers
       6. Exit
    '''
    )
    ch=int(input("Enter your choice: "))
    if(ch in [1,2,3,4,5]):
        choice=0
        while(choice!=4):
            print('''
               
            Choose
            1. Encryption
            2. Decryption
            3. Attack
            4. Go back to Main Menu
            '''
    )
            choice=int(input("Enter your choice: "))
            if(ch==1 and choice ==1):
                plain_text=input("Enter plain text: ")
                key=int(input("Enter your key: "))
                print(f"Cipher text for {plain_text} is: ",end="")
                caesar_encrypt(plain_text,key)
            elif(ch==1 and choice==2):
                cipher_text=input("Enter cipher text: ")
                key=int(input("Enter your key: "))
                print(f"Plain text for {cipher_text} is: ",end="")
                caesar_decrypt(cipher_text,key)
            elif(ch==1 and choice==3):
                caesar_attack()
                
            elif(ch==2 and choice==1):
                plain_text=input("Enter plain text: ")
                print(f"Cipher text for {plain_text} is: ",end="")
                mono_encrypt(plain_text)
            elif(ch==2 and choice==2):
                cipher_text=input("Enter cipher text: ")
                print(f"Plain text for {cipher_text} is: ",end="")
                mono_decrypt(cipher_text)
            elif(ch==2 and choice==3):
                monoalphabetic_attack()
                
            elif(ch==3 and choice==1):
                
                plain_text=input("Enter plain text: ")
                playfair_keyword=input("Enter your keyword: ")
                print(f"Cipher text for {plain_text} is: ",end="")
                playfair_encrypt(plain_text,playfair_keyword)
            elif(ch==3 and choice==2):
                
                cipher_text=input("Enter cipher text: ")
                playfair_keyword=input("Enter your keyword: ")
                print(f"Plain text for {cipher_text} is: ",end="")
                playfair_decrypt(cipher_text,playfair_keyword)
            elif(ch==3 and choice==3):
                playfair_attack()
            
            elif(ch==4 and choice==1):
                
                
                plain_text=input("Enter plain text (3-letter): ")
                keyword=input("Enter 9-letter key (for 3x3 matrix): ")
                print(f"Cipher text for {plain_text} is: ",end="")
                hill_encrypt(plain_text,keyword)
            elif(ch==4 and choice==2):
                
                
                cipher_text=input("Enter cipher text (3-letter): ")
                keyword=input("Enter 9-letter key (for 3x3 matrix): ")
                print(f"Plain text for {cipher_text} is: ",end="")
                
                
                hill_decrypt(cipher_text,keyword)
            elif(ch==4 and choice==3):
                hill_attack()
            
            elif(ch==5 and choice==1):
                
                
                
                plain_text=input("Enter plain text: ")
                key=input("Enter your key: ")
                print(f"Cipher text for {plain_text} is: ",end="")
                poly_encrypt(plain_text,key)
            elif(ch==5 and choice==2):
                
                
                
                cipher_text=input("Enter cipher text: ")
                key=input("Enter your key: ")
                print(f"Plain text for {cipher_text} is: ",end="")
                
                poly_decrypt(cipher_text,key)
            elif(ch==5 and choice==3):
                poly_attack()
            
            elif(choice==4):
                break
           
    else:
        print("Thank you! Bye")
    
