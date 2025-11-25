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
p2 = 18446744073709551437 
q2 = 18446744073709551427 
n2 = p2 * q2
phi_r = (p2 - 1) * (q2 - 1)
e = 65537 
d = mi(e, phi_r)

public_key_2 = (e, n2)
private_key_2 = (d, n2)


# Network functions
def register_with_third_party(name):
    print("connecting you to the third party...")
    client=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    client.connect(("localhost",4444))
    name=name.upper()
    msg={
    "action":"Register",
    "key":public_key_2,
    "name":name
    }
    client.send(json.dumps(msg).encode())
    response=client.recv(1024).decode()
    print(response)


# CORRECTED receive_message function (for the second code block)
def receive_message(private_key_2):
    server=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
    server.bind(("localhost",2222))
    server.listen(1)
    print("Waiting for incoming messages...")

    conn,addr=server.accept()
    print(f"Connected with {addr}")
    try:
        data=conn.recv(65536).decode()
        msg=json.loads(data)
        secret_msg=msg["secret_msg"]
        secret_key=msg["secret_key"]
        sender_name=msg["sender_name"]
        
        # RSA Decrypt the Caesar Key
        key=rsa_decrypt(secret_key,private_key_2)
        
        # Caesar Decrypt the message and capture the result
        plaintext = caesar_decrypt(secret_msg,key)
        
        print(f"--- Message from {sender_name} ---")
        print(f"Decrypted Message: {plaintext}") # Print the decrypted message
        print("-----------------------------\n")
        
        # Send confirmation back to the sender
        conn.send("Message received and decrypted successfully.".encode())
        
    except Exception as e:
        print(f"Error receiving or decrypting message: {e}")
        conn.send("Error processing message.".encode())
        
    conn.close()
    server.close()

ch=1
while(ch!=3):
    print(
        '''
        Menu:
        1. register to third party
        2. wait for message
        3. exit
        '''
    )
    ch=int(input("Enter choice: "))
    if(ch==1):
        name=input("Enter your name: ")
        register_with_third_party(name)
    elif(ch==2):
        receive_message(private_key_2)
    elif(ch==3):
        break
