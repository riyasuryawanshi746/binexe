import random
import hashlib
import math
import socket
import json

local_register={}
PEER_PORTS={
    "ALICE":5001,
    "BOB":5002,
    "CHARLIE":5003,
    "DAVID":5004
}

def modinv(a,m):
    
    m0,x0,x1=m,0,1
    while a>1:
        q=a//m
        a,m=m,a%m
        x0,x1=x1-q*x0,x0
    if x1<0:
        x1+=m0
    return x1


    
p=18446744073709551163
q=18446744073709551113

p_dh=18446744073709551437   
g=5


n=p*q

phi=(p-1)*(q-1)

e=65537

if(math.gcd(e,phi)!=1):
    
    for i in range(2,phi):
        g=math.gcd(i,phi)
        if(g==1):
            e=i
            break
        
d=modinv(e,phi)   

public_key=[e,n]
private_key=[d,n]    

def rsa_pub(plain_signature,pub_key):
    e=pub_key[0]
    n=pub_key[1]
    
    secret_signature=pow(plain_signature,e,n)
    
    return secret_signature

def rsa_pri(secret_signature,pri_key):
    d=pri_key[0]
    n=pri_key[1]
    
    plain_signature=pow(secret_signature,d,n)
    
    return plain_signature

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
    
    
def caesar_decrypt(cipher_text,key):
    plain_text=""
    for i in cipher_text:
        if(i.isalpha()):
            
        
            if(i.islower()):
                base=ord('a')
            else:
                base=ord('A')
            
            plain_text+=chr(base+ (ord(i) - base - key +26)%26)
        else:
            plain_text+=i
            
    return plain_text
    
    
def diffe():
    a=random.randint(2,p_dh-2)
    A=pow(g,a,p_dh)
    
    
    
    return a,A
    

def diffe_rsa_sign(A):
    
    
    
    h = int.from_bytes(hashlib.sha256(str(A).encode()).digest(), 'big')
    return rsa_pri(h % private_key[1], private_key)
    

def diffe_rsa_recover(signature, sender_name):
    e, n = local_register[sender_name.upper()]
    recovered_h = pow(signature, e, n)  
    return recovered_h

def compute_shift_key(a,R):
    S=int(pow(R,a,p_dh))
    return S%26
    
def sign_message(message):
    h=int.from_bytes(hashlib.sha256(message.encode()).digest(),'big')
    
    return rsa_pri(h,private_key)

def verify_signature(message,signature,name):
    h = int.from_bytes(hashlib.sha256(message.encode()).digest(), 'big')
    public_key=local_register[name.upper()]
    recovered_h=rsa_pub(signature,public_key)
    return h % public_key[1]==recovered_h


def register_with_third_party(name):
    print("Connecting you to the third party..")
    client=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    client.connect(("localhost",4444))
    name=name.upper()
    msg=f"Register {name} {public_key}"
    msg={
       "action":"Register",
       "key":public_key,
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
    
    
def send_msg():
    receiver=input("Enter the receiver's name [Bob / Alice / David]: ")
    if(receiver.upper() not in local_register.keys()):
        
        
        pub_key=get_public_key(receiver)
        local_register[receiver.upper()]=pub_key
    else:
        pub_key=local_register[receiver.upper()]
    
    
    print(f"\nPerforming SSL-1 Handshake with {receiver}!..Please wait\n")
    
    a,A=diffe()
    
    
    
    A_sign=diffe_rsa_sign(A)
    
    
    try:
        
        client=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        client.connect(("localhost",PEER_PORTS[receiver.upper()]))
        
        msg={
           "A":A,
           "A_sign":A_sign,
           "action":"ssl",
           "sender":"Charlie"
        }
        
        
        
        client.send((json.dumps(msg)).encode())
        
        response=client.recv(1024).decode()
        data=json.loads(response)
        
        R=data["R"]
        R_sign=data["R_sign"]
        
        
        
        R_recovered=diffe_rsa_recover(R_sign,receiver)
        
        h=int.from_bytes(hashlib.sha256(str(R).encode()).digest(), 'big')
        if(h%local_register[receiver.upper()][1]!= R_recovered):
            
            print("\nSignature invalid! It might be an attack!\n")
        
            client.close()
            return
        else:
            print(f"\nSSL-1 Verification successfull! You can now send messages to {receiver}\n")
            
            shift_key=compute_shift_key(a,R)
            
            while True:
                
                
                
                message=input("Enter the message to be sent (or enter 'EXIT' to close session): ")
                if message=="EXIT":
                    
                    
                    close_msg = "closenotify"                  
                    msg={
                      "action":"close notify",
                      "signature":sign_message(close_msg),
                      "message":close_msg
                    }
                    client.send((json.dumps(msg)).encode())
            
                    response=client.recv(1024).decode()
                
                    print(f"{receiver} says: {response}")
                    
                    print(f"Session Closed with {receiver}")
                    break
                    
                print("\nWe will encode your message using Caesar Cipher!\n")
                
                print(f"Connecting you to {receiver}. ")
        
                secret_msg=caesar_encrypt(message,shift_key)
                
                signature=sign_message(message)
                
                msg={
                   "secret_msg":secret_msg,
                   "signature":signature,
                   "action":"send"
                }
                
                client.send((json.dumps(msg)).encode())
                
                response=client.recv(1024).decode()
                
                print(f"{receiver} says: {response}")
            
            
            client.close()
    
    except Exception as e:
        print(f"Error connecting {receiver} for SSL: {e}")
    

def receive_msg():
    try:
        server=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        server.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)  
        server.bind(("localhost",PEER_PORTS["CHARLIE"]))
        server.listen(1)
        
        print("Waiting for a sender...")
        client,addr=server.accept()
        print(f"Connected with {addr}")
        
        data=client.recv(65536).decode()
        msg=json.loads(data)
        
        if msg["action"]=="ssl":
            A=msg["A"]
            A_sign=msg["A_sign"]
            
            
            
            
            
            global sender_name
            sender_name=msg["sender"]    
            if sender_name.upper() not in local_register:
                local_register[sender_name.upper()]=get_public_key(sender_name)
                
            
            
            

            
            
            
            

            sender_pub=local_register[sender_name.upper()]  
            sender_n=sender_pub[1]

            
            recovered_h=pow(A_sign,sender_pub[0],sender_pub[1])

            
            expected_h=int.from_bytes(hashlib.sha256(str(A).encode()).digest(),'big')

            
            expected_h_mod=expected_h%sender_n

            


            

           
            if recovered_h!=expected_h_mod:
            
                print("\nInvalid signature! Possible attack.")
                client.close()
                return
            
            print(f"\nSSL-1 verification with {sender_name} successful!")
            
            
            b,R=diffe()
            R_sign=diffe_rsa_sign(R)
            
            
            reply={
                "R":R,
                "R_sign":R_sign,
                "action":"ssl_reply"
            }
            client.send((json.dumps(reply)).encode())
            
            
            shift_key=compute_shift_key(b,A)
            print(f"Shift key established = {shift_key}")
            current_shift_key = shift_key
            
            
        try:   
            
            while True:
                data=client.recv(4096).decode()
                
                msg=json.loads(data)
                if msg["action"]=="close notify":
                    close_msg=msg["message"]
                    signature=msg["signature"]
                    if verify_signature(close_msg,signature,sender_name):
                        print(f"\nReceived CLOSE_NOTIFY from {sender_name}. Session closed.")
                        client.send("Close notify successfull!".encode())
                        break
                    else:
                        print("\nClose notify signature invalid!.")
                        client.send("Close notify failed".encode())
                elif msg["action"]=="send":
                    secret_msg=msg["secret_msg"]
                    signature=msg["signature"]
                    print("secret mesg",msg["secret_msg"])
                    print("secret sign",msg["signature"])
                    
                    message=caesar_decrypt(secret_msg,current_shift_key)
                    
                    
                    if verify_signature(message,signature,sender_name):
                        print(f"\nMessage received from {sender_name}:")
                        print(f"Encoded: {secret_msg}")
                        print(f"Decoded: {message}")
                        client.send("Message received and verified!".encode())
                    else:
                        print("\nSignature verification failed! Message may be tampered.")
                        client.send("Verification failed!".encode())
                        
        except Exception as e:
            print(f"Receiver loop error: {e}")
        
        client.close()
        server.close()
            
        
        
    except Exception as e:
        print(f"Error receiving message: {e}")
  
#Menu   
ch=1



while(ch!=4):
    print('''
       
       Charlie's Menu
       1. Register Public Key with Third Party
       2. Send Message
       3. Receive Message
       4. Exit
       
    '''
    )

    ch=int(input("Enter your choice: "))
    
    if(ch==1):
        
        register_with_third_party("Charlie")
        
    elif(ch==2):
        
        send_msg()
    elif(ch==3):
        receive_msg()
    else:
        print("Thank You! Bye")    
