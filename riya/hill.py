import numpy as np
def mi(a,m):
    r1,r2=m,a
    t1,t2=0,1
    while(r2!=0):
        q=r1//r2
        r=r1%r2
        t=t1-q*t2
        r1,r2=r2,r
        t1,t2=t2,t
    if r1!=1:
        return -1
    
    return t1%m

#Inverse of 3x3 matrix mod 26
def matrix_mod_inv(matrix):
    det=int(np.round(np.linalg.det(matrix)))
    det=det%26
    
    det_inv=mi(det,26)
    if det_inv==-1:
        return
    
    adjoint = np.zeros((3,3), dtype=int)

    for i in range(3):
        for j in range(3):
            # Minor matrix
            minor = np.delete(np.delete(matrix, i, axis=0), j, axis=1)

            # Cofactor
            adjoint[j][i] = ((-1)**(i+j)) * int(np.round(np.linalg.det(minor)))

    return (det_inv * adjoint) % 26
    
def encrypt_block(block,keymatrix):
    block_vector=np.array([[ord(block[0])-65],
                            [ord(block[1])-65],
                            [ord(block[2])-65]])
    ciphervector=np.dot(keymatrix,block_vector)%26
    return ''.join(chr(int(ciphervector[i][0])+65) for i in range (3))

def decrypt_block(block,invkeymatrix):
    block_vector=np.array([[ord(block[0])-65],[ord(block[1])-65],[ord(block[2])-65]])
    plaintext=np.dot(invkeymatrix,block_vector)%26
    return ''.join(chr(int(plaintext[i][0])+65) for i in range(3))
    
def hillencrypt(message,key):
    if len(message)!=3:
        return
    if len(key)!=9:
        return
    message=message.upper()
    key=key.upper()
    
    keymatrix=np.zeros((3,3),dtype=int)
    k=0
    for i in range(3):
        for j in range(3):
            keymatrix[i][j]=ord(key[k])-65
            k+=1
    
    ciphertext=""
    for i in range(0,len(message),3):
        block=message[i:i+3]
        ciphertext+=encrypt_block(block,keymatrix)
        
    print(ciphertext)
    return ciphertext

def hilldecrypt(ciphertext,key):
    if len(ciphertext)!=3:
        return
    if len(key)!=9:
        return
    ciphertext=ciphertext.upper()
    key=key.upper()
    keymatrix=np.zeros((3,3),dtype=int)
    k=0
    for i in range(3):
        for j in range(3):
            keymatrix[i][j]=ord(key[k])-65
            k+=1
    
    invkeymatrix=matrix_mod_inv(keymatrix)
    plaintext=""
    for i in range(0,len(ciphertext),3):
        block=ciphertext[i:i+3]
        plaintext+=decrypt_block(block,invkeymatrix)
    print(plaintext)
    return plaintext

def menu():
    while True:
        print("""
        ============================
              HILL CIPHER MENU
        ============================
        1. Encrypt Message
        2. Decrypt Message
        3. Exit
        """)

        choice = input("Enter choice: ")

        if choice == "1":
            message = input("Enter message: ")
            key = input("Enter 9-letter key: ")
            hillencrypt(message, key)

        elif choice == "2":
            cipher = input("Enter ciphertext: ")
            key = input("Enter 9-letter key: ")
            hilldecrypt(cipher, key)

        elif choice == "3":
            print("Exiting...")
            break

        else:
            print("Invalid choice! Try again.")

menu()

    