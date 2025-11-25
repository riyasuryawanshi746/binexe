alphabet_dict={chr(i+97):i for i in range(26)}
reverse_dict={i:chr(i+97) for i in range(26)}

def polyencrypt(plaintext,key):
    key=key.lower()
    plaintext=plaintext.lower()
    
    if len(key)<len(plaintext):
        diff=len(plaintext)//len(key)+1
        key=(key*diff)[:len(plaintext)]
    else:
        key=key[:len(plaintext)]
    
    ciphertext=""
    for i in range(len(key)):
        c=(alphabet_dict[plaintext[i]]+alphabet_dict[key[i]])%26
        ciphertext+=reverse_dict[c]
        
    return ciphertext
    
def polydecrypt(ciphertext,key):
    key=key.lower()
    ciphertext=ciphertext.lower()
    
    if len(key)<len(ciphertext):
        diff=len(ciphertext)//len(key)+1
        key=(key*diff)[:len(ciphertext)]
    else:
        key=key[:len(ciphertext)]
    
    plaintext=""
    for i in range(len(key)):
        c=(alphabet_dict[ciphertext[i]]-alphabet_dict[key[i]])%26
        plaintext+=reverse_dict[c]
        
    return plaintext
    
print(polyencrypt("riya","ab"))
print(polydecrypt("rjyb","ab"))