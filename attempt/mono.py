monoalphabet_dict={'a':'n','b':'o','c':'p','d':'q','e':'r','f':'s','g':'t','h':'u','i':'v','j':'w','k':'x','l':'y','m':'z','n':'a','o':'b','p':'c','q':'d','r':'e','s':'f','t':'g','u':'h','v':'i','w':'j','x':'k','y':'l','z':'m'}

def monoalphabet_encrypt(plaintext):
    ciphertext=""
    for i in plaintext:
        if(i.isalpha()):
            new_i=""
            if(i.isupper()):
                new_i=i.lower()
            
            if new_i=="":
                ciphertext+=monoalphabet_dict[i]
            else:
                ciphertext+=monoalphabet_dict[new_i].upper()
        else:
            cipher+=i
    return ciphertext

def monoalphabet_decrypt(ciphertext):
    plaintext=""
    values=list(monoalphabet_dict.values())
    keys=list(monoalphabet_dict.keys())
    for i in ciphertext:
        if(i.isalpha()):
            new_i=""
            if(i.isupper()):
                new_i=i.lower()
            
            if new_i=="":
                idx=values.index(i)
                plaintext+=keys[idx]
            else:
                idx=values.index(new_i)
                plaintext+=keys[idx].upper()
        else:
            cipher+=i
    return plaintext

print(monoalphabet_encrypt("Riya"))
print(monoalphabet_decrypt("Evln"))
            
            