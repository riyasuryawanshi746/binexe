import socket
import math
import json

def extendedgcd(a, m):
    if a == 0:
        return m, 0, 1
    gcd, x1, y1 = extendedgcd(m % a, a)
    x = y1 - (m // a) * x1
    y = x1
    return gcd, x, y

def EuclideanAlgo_for_GCDandMI(a, m):
    a = ((a % m) + m) % m
    if a == 0:
        return -1

    gcd, x, y = extendedgcd(a, m)
    if gcd != 1:
        return -1

    result = ((x % m) + m) % m
    return result

p2 = 18446744073709551437 
q2 = 18446744073709551427 
n2 = p2 * q2
phi_r = (p2 - 1) * (q2 - 1)
e = 65537 
d = EuclideanAlgo_for_GCDandMI(e, phi_r)

public_key_2 = (e, n2)
private_key_2 = (d, n2)

def caesar_cipher_decryption(ciphertext, key): 
    plaintext = ""
    key = key % 26
    if key < 0:
        key += 26

    for ch in ciphertext:
        if ch.isalpha():
            base = 'a' if ch.islower() else 'A'
            decrypted_char = chr((ord(ch) - ord(base) - key) % 26 + ord(base))
            plaintext += decrypted_char
        else:
            plaintext += ch
    return plaintext

def rsa_decrypt(ciphertext, private_key):
    d, n = private_key
    plaintext = pow(ciphertext, d, n)
    return plaintext

def register_with_third_party(name):
    print("Connecting you to the third party..")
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
    
    print(f"Third party says: {response}")
    
    client.close()

def receive_msg(private_key):
    try:
        server=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        server.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)  
        server.bind(("localhost",2222))
        server.listen(1)
        
        print("Waiting for incoming messages...")
        client,addr=server.accept()
        print(f"Connected with {addr}")
        
        data=client.recv(65536).decode()
        msg=json.loads(data)
        
        secret_msg=msg["secret_msg"]
        secret_key=msg["secret_key"]
        sender_name=msg["sender_name"]
        
        
        
        key=rsa_decrypt(secret_key, private_key)
        
        
        message=caesar_cipher_decryption(secret_msg, key)
        
        print(f"\nMessage received from {sender_name.upper()}!\n")
        
        
        print(f"Encoded Message: {secret_msg}")
        print("\n")
        print("\n")
        print(f"Decoding the message using secret key..\n")
        print(message)
        
        client.send("Message received!".encode())
        client.close()
        server.close()
    except Exception as e:
        print(f"Error receiving message: {e}")

#Menu   
ch=1

while(ch!=3):
    print('''
       
       Receiver's Menu
       1. Register Public Key with Third Party
       2. Wait for sender's message
       3. Exit
       
    ''')
    ch=int(input("Enter your choice: "))
    
    if(ch==1):
        name=input("Enter your name: ")
        register_with_third_party(name)
    elif(ch==2):
        receive_msg(private_key_2)  
    else:
        print("Thank You! Bye")