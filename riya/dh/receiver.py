import socket
import json
import random

# Diffie-Hellman parameters
p = None
g = None

# Receiver's keys
private_key = None
public_key = None

def get_dh_parameters():
    global p, g
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(("localhost", 4444))
    
    msg = {"action": "GetParams"}
    client.send(json.dumps(msg).encode())
    
    response = client.recv(1024).decode()
    params = json.loads(response)
    
    p = params["p"]
    g = params["g"]
    
    print(f"Retrieved DH parameters: p={p}, g={g}")
    client.close()

def generate_keys():
    global private_key, public_key, p, g
    
    if p is None or g is None:
        get_dh_parameters()
    
    # Generate random private key
    private_key = random.randint(2, p - 2)
    
    # Calculate public key: g^private_key mod p
    public_key = pow(g, private_key, p)
    
    print(f"Generated Private Key: {private_key}")
    print(f"Generated Public Key: {public_key}")

def register_with_third_party(name):
    global public_key
    
    if public_key is None:
        generate_keys()
    
    print("Connecting to third party...")
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(("localhost", 4444))
    name = name.upper()
    
    msg = {
        "action": "Register",
        "public_key": public_key,
        "name": name
    }
    client.send(json.dumps(msg).encode())
    
    response = client.recv(1024).decode()
    print(f"Third party says: {response}")
    
    client.close()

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

def receive_msg():
    try:
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind(("localhost", 2222))
        server.listen(1)
        
        print("Waiting for incoming messages...")
        client, addr = server.accept()
        print(f"Connected with {addr}")
        
        data = client.recv(65536).decode()
        msg = json.loads(data)
        
        secret_msg = msg["secret_msg"]
        sender_name = msg["sender_name"]
        sender_public_key = msg["sender_public_key"]
        
        print(f"\nMessage received from {sender_name.upper()}!")
        print(f"Sender's Public Key: {sender_public_key}")
        
        # Compute shared secret: sender_public_key^private_key mod p
        shared_secret = pow(sender_public_key, private_key, p)
        print(f"Computed Shared Secret: {shared_secret}")
        
        # Derive Caesar key from shared secret
        caesar_key = shared_secret % 26
        print(f"Caesar Key: {caesar_key}")
        
        # Decrypt message
        message = caesar_cipher_decryption(secret_msg, caesar_key)
        
        print(f"\nEncrypted Message: {secret_msg}")
        print(f"Decrypted Message: {message}")
        
        client.send("Message received!".encode())
        client.close()
        server.close()
    except Exception as e:
        print(f"Error receiving message: {e}")

# Menu
ch = 1

while ch != 3:
    print('''
       
       Receiver's Menu
       1. Register Public Key with Third Party
       2. Wait for sender's message
       3. Exit
       
    ''')
    ch = int(input("Enter your choice: "))
    
    if ch == 1:
        name = input("Enter your name: ")
        register_with_third_party(name)
    elif ch == 2:
        receive_msg()
    else:
        print("Thank You! Bye")