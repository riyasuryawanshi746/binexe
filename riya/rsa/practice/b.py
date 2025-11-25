import math
import socket
import json

#helper functions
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

def rsa_encrypt(caesar_key, pub_key):
    e = pub_key[0]
    n = pub_key[1]

    secret_key = pow(caesar_key, e, n)

    return secret_key

def rsa_decrypt(secret_key, priv_key):
    d = priv_key[0]
    n = priv_key[1]

    caesar_key = pow(secret_key, d, n)

    return caesar_key


def caesar_encrypt(plaintext,key):
    ciphertext = "" # Initialize an empty string
    for i in plaintext:
        if(i.isalpha()):
            if(i.islower()):
                base=ord('a')
            else:
                base=ord('A')
            # Concatenate the character to the string
            ciphertext += chr(base+(ord(i)-base+key)%26) 
        elif i.isspace():
            ciphertext += " " # Explicitly handle spaces
        else:
            ciphertext += i # Optionally handle other characters
            
    return ciphertext # <<< CRITICAL FIX: RETURN THE ENCRYPTED STRING

def caesar_decrypt(ciphertext,key):
    plaintext = "" # Initialize an empty string
    for i in ciphertext:
        if(i.isalpha()):
            if(i.islower()):
                base=ord('a')
            else:
                base=ord('A')
            # Concatenate the character to the string
            # Add 26 to ensure the modulo operation works correctly even if the shift results in a negative number
            plaintext += chr(base+(ord(i)-base-key+26)%26) 
        elif i.isspace():
            plaintext += " "
        else:
            plaintext += i
            
    return plaintext # <<< FIX: RETURN THE DECRYPTED STRING

# RSA parameters
p1=18446744073709551557
q1=18446744073709551533

n1=p1*q1
phi_1=(p1-1)*(q1-1)
e=65537

if(math.gcd(e,phi_1)!=1):
    for i in range(2,phi_1):
        g=math.gcd(i,phi_1)
        if(g==1):
            e=i
            break

d=mi(e,phi_1)
public_key_1=[e,n1]
private_key_1=[d,n1]


# Network functions
def register_with_third_party(name):
    print("connecting you to the third party...")
    client=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    client.connect(("localhost",4444))
    name=name.upper()
    msg={
    "action":"Register",
    "key":public_key_1,
    "name":name
    }
    client.send(json.dumps(msg).encode())
    response=client.recv(1024).decode()
    print(response)

def get_pub_key(name):
    print("fetching receiver's public key from third party...")
    client=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    client.connect(("localhost",4444))
    name=name.upper()
    msg={
        "action":"Get",
        "name":name
    }
    client.send(json.dumps(msg).encode())
    response=client.recv(1024).decode()
    if(response=="NOT FOUND"):
        print("Receiver not registered with third party.")
        return
    else:
        public_key=json.loads(response)
        print("Done!")
        return public_key

def send_message(name):
    receiver=input("Enter the receiver's name: ")
    pub_key=get_pub_key(receiver)
    if(pub_key is None):
        print("Cannot send message! Receiver not found!")
        return
    else:
        message=input("Enter the message to be sent: ")
        print("\nWe will encode your message using Caesar Cipher!\n")
        key=int(input("Enter the key: "))
        secret_key=int(rsa_encrypt(key,pub_key))
        print(f"Connecting you to {receiver}. ")
        secret_msg=caesar_encrypt(message,key)
        try:
            client=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
            client.connect(("localhost",2222))
            msg={
                "secret_msg":secret_msg,
                "secret_key":secret_key,
                "sender_name":name
            }
            client.send(json.dumps(msg).encode())
            response=client.recv(1024).decode()
            print(f"{receiver} says: {response}")
            client.close()
        except Exception as e:
            print(f"Error sending message: {e}")
names=[]
ch=1
while(ch!=3):
    print(
        '''
        Menu:
        1. register to third party
        2. send message
        3. exit
        '''
    )
    ch=int(input("Enter choice: "))
    if(ch==1):
        name=input("Enter your name: ")
        register_with_third_party(name)
        names.append(name)
    elif(ch==2):
        send_message(names[0])
    elif(ch==3):
        break
