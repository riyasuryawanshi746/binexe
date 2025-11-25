
import math
import socket
import json

def mi_euclidean(r1,r2):
   
    a=r1
    b=r2
    t1=0
    t2=1
   
    while (r2!=0):
        
        q=r1//r2
        r=r1%r2
        t=t1 - (t2*q)
       
       
        r1=r2
        r2=r
        
        t1=t2
        t2=t
        
        
    return t1%b


    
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
        
d=mi_euclidean(e,phi_1)   

public_key_1=[e,n1]
private_key_1=[d,n1]    

def rsa_encrypt(caesar_key,pub_key):
    e=pub_key[0]
    n=pub_key[1]
    
    secret_key=pow(caesar_key,e,n)
    
    return secret_key

def caesar_encrypt(plain_text,key):
    cipher_text=""
    for i in plain_text:
        if(i.isalpha()):
            
            
            if(i.islower()):
                base=ord('a')
            else:
                base=ord('A')
            
            cipher_text+=chr(base+ (ord(i) - base + key)%26)
        
        else:
            cipher_text+=i
    
    return cipher_text
   
def register_with_third_party(name):
    print("Connecting you to the third party..")
    client=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    client.connect(("localhost",4444))
    name=name.upper()
    msg=f"Register {name} {public_key_1}"
    msg={
       "action":"Register",
       "key":public_key_1,
       "name":name
    }
    client.send(json.dumps(msg).encode())
    
    response=client.recv(1024).decode()
    
    print(f"Third party says: {response}")
    
    client.close()


def get_public_key(name):
    
    print(f"Fetching {name.upper()}'s public key..")
    client=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    client.connect(("localhost",4444))
    name=name.upper()
    msg={
       "action":"Get",
       
       "name":name
    }
    
    client.send(json.dumps(msg).encode())
    
    response=client.recv(1024).decode()
    client.close()
    if response=="NOT FOUND":
        print("User not found!")
        return None
    else:
        pub_key=json.loads(response)
        print("Done!")
        return pub_key
    
    
  
def send_msg(name):
    receiver=input("Enter the receiver's name: ")
    pub_key=get_public_key(receiver)
    if pub_key is None:
        print("Cannot send message! Receiver not found!")
        return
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
        
        print(f"Message sent successfully")
        print(f"{receiver} says: {response}")
        
        client.close()
    
    except Exception as e:
        print(f"Error sending message: {e}")
    
    
#Menu   
ch=1

names=[]

while(ch!=3):
    print('''
       
       Sender Menu
       1. Register Public Key with Third Party
       2. Send Message
       3. Exit
       
    '''
    )

    ch=int(input("Enter your choice: "))
    
    if(ch==1):
        name=input("Enter your name: ")
        register_with_third_party(name)
        names.append(name)
    elif(ch==2):
        
        send_msg(names[0])
    else:
        print("Thank You! Bye")
    