def playfair_matrix(keyword):
    keyword=keyword.upper().replace("J","I")
    matrix=[['' for _ in range(5)] for _ in range(5)]
    alphabets="ABCDEFGHIKLMNOPQRSTUVWXYZ"
    used=set()
    row=col=0
    
    for ch in keyword:
        if ch not in used and ch in alphabets:
            matrix[row][col]=ch
            used.add(ch)
            col+=1
            if col==5:
                col=0
                row+=1
    
    for ch in alphabets:
        if ch not in used:
            matrix[row][col]=ch
            used.add(ch)
            col+=1
            if col==5:
                col=0
                row+=1
                
    return matrix

def create_diagrams(plaintext):
    plaintext=plaintext.upper().replace("J","I")
    diagrams=[]
    i=0
    while i<len(plaintext):
        a=plaintext[i]
        if i+1<len(plaintext):
            b=plaintext[i+1]
            if a!=b:
                diagrams.append(a+b)
                i+=2 #2 charater down
            else:
                diagrams.append(a+"X")
                i+=1
        else:
            diagrams.append(a + "X")
            i += 1
    return diagrams
                
def playfair_encrypt(plaintext,keyword):
    matrix=playfair_matrix(keyword)
    diagrams=create_diagrams(plaintext)
    
    # Create position map
    pos={}
    for i in range(5):
        for j in range(5):
            pos[matrix[i][j]]=(i,j)
    
    ciphertext=""
    for pair in diagrams:
        a,b=pair[0],pair[1]
        r1,c1=pos[a]
        r2,c2=pos[b]
        if r1==r2:
            ciphertext+=matrix[r1][(c1+1)%5]
            ciphertext+=matrix[r2][(c2+1)%5]
        elif c1==c2:
            ciphertext+=matrix[(r1+1)%5][c1]
            ciphertext+=matrix[(r2+1)%5][c2]
        else:
            ciphertext+=matrix[r1][c2]
            ciphertext+=matrix[r2][c1]
            
    return ciphertext
    
def playfair_decrypt(ciphertext,keyword):
    matrix=playfair_matrix(keyword)
    diagrams=create_diagrams(ciphertext)
    plaintext=""
    pos={}
    #pos map
    for i in range(5):
        for j in range(5):
            pos[matrix[i][j]]=(i,j)
    
    for pair in diagrams:
        a,b=pair[0],pair[1]
        r1,c1=pos[a]
        r2,c2=pos[b]
        if r1==r2:
            plaintext+=matrix[r1][(c1-1)%5]
            plaintext+=matrix[r2][(c2-1)%5]
        elif c1==c2:
            plaintext+=matrix[(r1-1)%5][c1]
            plaintext+=matrix[(r2-1)%5][c2]
        else:
            plaintext+=matrix[r1][c2]
            plaintext+=matrix[r2][c1]
    return plaintext
    
while True:
    print("""
    ==========================
          PLAYFAIR MENU
    ==========================
    1. Encrypt
    2. Decrypt
    3. Exit
    """)

    choice = input("Enter choice: ")

    if choice == "1":
        pt = input("Enter plaintext: ")
        key = input("Enter Playfair keyword: ")
        cipher = playfair_encrypt(pt, key)
        print(f"\nEncrypted text: {cipher}\n")

    elif choice == "2":
        ct = input("Enter ciphertext: ")
        key = input("Enter Playfair keyword: ")
        plain = playfair_decrypt(ct, key)
        print(f"\nDecrypted text: {plain}\n")

    elif choice == "3":
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Try again.")

        
        
    
    