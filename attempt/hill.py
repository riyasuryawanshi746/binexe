import numpy as np
def mi(a, m):
    r1, r2 = m, a
    t1, t2 = 0, 1

    while r2 != 0:
        q = r1 // r2
        r = r1 % r2
        t = t1 - q * t2

        r1, r2 = r2, r
        t1, t2 = t2, t

    if r1 != 1:
        return -1   # Inverse doesn't exist

    return t1 % m   # Return positive inverse


def matrix_mod_inv(matrix):
    det=int(np.round(np.linalg.det(matrix)))
    det=det%26
    det_inv=mi(det,26)
    
    #now adjoint
    adjoint_mat=np.zeros((3,3),dtype=int)
    for i in range(3):
        for j in range(3):
            minor=np.delete(np.delete(matrix,i,axis=0),j,axis=1)
            adjoint_mat[j][i]=((-1)**(i+j)) * int(np.round(np.linalg.det(minor)))
    return (det_inv*adjoint_mat)%26
    
def block_encrypt(block,keymatrix):
    block_vector=np.array([[ord(block[0])-65],[ord(block[1])-65],[ord(block[2])-65]])
    cipher=np.dot(keymatrix,block_vector)%26
    return ''.join(chr(int(cipher[i][0])+65) for i in range(3))

def block_decrypt(block,invkeymatrix):
    block_vector=np.array([[ord(block[0])-65],[ord(block[1])-65],[ord(block[2])-65]])
    plain=np.dot(invkeymatrix,block_vector)%26
    return ''.join(chr(int(plain[i][0])+65) for i in range(3))
    
def encrypt(plaintext,key):
    if len(plaintext)!=3:
        return None
    if len(key)!=9:
        return None
    
    plaintext=plaintext.upper()
    key=key.upper()
    
    keymatrix=np.zeros((3,3),dtype=int)
    k=0
    for i in range(3):
        for j in range(3):
            keymatrix[i][j]=ord(key[k])-65
            k+=1
    
    ciphertext=""
    for i in range(0,len(plaintext),3):
        block=plaintext[i:i+3]
        ciphertext+=block_encrypt(block,keymatrix)
        
    return ciphertext

def decrypt(ciphertext,key):
    if len(ciphertext)!=3:
        return None
    if len(key)!=9:
        return None
    
    ciphertext=ciphertext.upper()
    key=key.upper()
    
    keymatrix=np.zeros((3,3),dtype=int)
    k=0
    for i in range(3):
        for j in range(3):
            keymatrix[i][j]=ord(key[k])-65
            k+=1
    inv_keymatrix=matrix_mod_inv(keymatrix)
    
    plaintext=""
    for i in range(0,len(ciphertext),3):
        block=ciphertext[i:i+3]
        plaintext+=block_decrypt(block,inv_keymatrix)
        
    return plaintext
        
    