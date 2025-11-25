def create_matrix(keyword):
    alphabet="ABCDEFGHIKLMNOPQRSTUVWXYZ"
    keyword=keyword.upper().replace("J","I")
    used=set()
    matrix=[['' for _ in range(5)] for _ in range(5)]
    row,col=0,0
    
    for i in keyword:
        if i not in used and i in alphabet:
            matrix[row][col]=i
            used.add(i)
            col+=1
            if col==5:
                row+=1
                col=0
                
                
    for i in alphabet:
        if i not in used:
            matrix[row][col]=i
            used.add(i)
            col+=1
            if col==5:
                row+=1
                col=0
    return matrix

def create_diagram(text):
    text=text.upper().replace("J","I")
    diagrams=[]
    i=0
    while i<len(text):
        if i+1<len(text):
            a=text[i]
            b=text[i+1]
            if a!=b:
                diagrams.append(a+b)
                i+=2
            else:
                diagrams.append(a+"X")
                i+=1 #dont forget
        else:
            diagrams.append(text[i]+"X")
            i+=1
            
    return diagrams

def playfair_encrypt(plaintext,key):
    plaintext=plaintext.upper()
    key=key.upper()
    matrix=create_matrix(key)
    diagrams=create_diagram(plaintext)
    
    pos={}
    for i in range(5):
        for j in range(5):
            pos[matrix[i][j]]=(i,j)
            
    ciphertext=""
    
    for pair in diagrams:
        a=pair[0]
        b=pair[1]
        r1,c1=pos[a]
        r2,c2=pos[b]
        if  r1==r2:
            ciphertext+=matrix[r1][(c1+1)%5]
            ciphertext+=matrix[r2][(c2+1)%5]
        elif c1==c2:
            ciphertext+=matrix[(r1+1)%5][c1]
            ciphertext+=matrix[(r2+1)%5][c2]
        else:
            ciphertext+=matrix[r1][c2]
            ciphertext+=matrix[r2][c1]
    return ciphertext

def playfair_decrypt(ciphertext,key):
    ciphertext=ciphertext.upper()
    key=key.upper()
    matrix=create_matrix(key)
    diagrams = [ciphertext[i:i+2] for i in range(0, len(ciphertext), 2)] #important
    
    pos={}
    for i in range(5):
        for j in range(5):
            pos[matrix[i][j]]=(i,j)
            
    plaintext=""
    
    for pair in diagrams:
        a=pair[0]
        b=pair[1]
        r1,c1=pos[a]
        r2,c2=pos[b]
        if  r1==r2:
            plaintext+=matrix[r1][(c1-1)%5]
            plaintext+=matrix[r2][(c2-1)%5]
        elif c1==c2:
            plaintext+=matrix[(r1-1)%5][c1]
            plaintext+=matrix[(r2-1)%5][c2]
        else:
            plaintext+=matrix[r1][c2]
            plaintext+=matrix[r2][c1]
    return plaintext
print(playfair_encrypt("riya","monarchy"))    
print(playfair_decrypt("AKBN","monarchy"))

            