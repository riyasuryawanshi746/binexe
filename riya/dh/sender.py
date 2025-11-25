import socket
import json
import random

# Diffie-Hellman parameters
p = None
g = None

# Sender's keys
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

def get_public_key(name):
    print(f"Fetching {name.upper()}'s public key...")
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(("localhost", 4444))
    name = name.upper()
    
    msg = {
        "action": "Get",
        "name": name
    }
    
    client.send(json.dumps(msg).encode())
    
    response = client.recv(1024).decode()
    client.close()
    
    if response == "NOT FOUND":
        print("User not found!")
        return None
    else:
        pub_key = json.loads(response)
        print(f"Retrieved public key: {pub_key}")
        return pub_key

def caesar_encrypt(plain_text, key):
    cipher_text = ""
    key = key % 26
    
    for i in plain_text:
        if i.isalpha():
            if i.islower():
                base = ord('a')
            else:
                base = ord('A')
            cipher_text += chr(base + (ord(i) - base + key) % 26)
        else:
            cipher_text += i
    
    return cipher_text

def send_msg(name):
    receiver = input("Enter the receiver's name: ")
    receiver_pub_key = get_public_key(receiver)
    
    if receiver_pub_key is None:
        print("Cannot send message! Receiver not found!")
        return
    
    # Compute shared secret: receiver_public_key^private_key mod p
    shared_secret = pow(receiver_pub_key, private_key, p)
    print(f"\nComputed Shared Secret: {shared_secret}")
    
    # Derive Caesar key from shared secret
    caesar_key = shared_secret % 26
    print(f"Caesar Key: {caesar_key}")
    
    message = input("\nEnter the message to be sent: ")
    
    secret_msg = caesar_encrypt(message, caesar_key)
    
    print(f"\nEncrypted Message: {secret_msg}")
    print(f"Connecting to {receiver}...")
    
    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect(("localhost", 2222))
        
        msg = {
            "secret_msg": secret_msg,
            "sender_name": name,
            "sender_public_key": public_key
        }
        
        client.send(json.dumps(msg).encode())
        
        response = client.recv(1024).decode()
        
        print(f"\nMessage sent successfully!")
        print(f"{receiver} says: {response}")
        
        client.close()
    
    except Exception as e:
        print(f"Error sending message: {e}")

# Menu
ch = 1
names = []

while ch != 3:
    print('''
       
       Sender Menu
       1. Register Public Key with Third Party
       2. Send Message
       3. Exit
       
    ''')

    ch = int(input("Enter your choice: "))
    
    if ch == 1:
        name = input("Enter your name: ")
        register_with_third_party(name)
        names.append(name)
    elif ch == 2:
        if len(names) == 0:
            print("Please register first!")
        else:
            send_msg(names[0])
    else:
        print("Thank You! Bye")