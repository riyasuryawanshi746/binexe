
import socket
import json
import threading

user_register={}

def client_request(conn,addr):
    print(f"Connected by {addr}")
    
    while True:
        try:
            
            data=conn.recv(1024).decode()
            if not data:
                break
            msg=json.loads(data)
            
            action=msg["action"]
            
            if action=="Register":
                key=msg["key"]
                name=msg["name"]
                
                user_register[name]=key
                
                conn.send(f"Registered {name} successfully".encode())
                
            elif action=="Get":
                
                name=msg["name"]
                
                if(name in user_register.keys()):
                    conn.send(json.dumps(user_register[name]).encode())
                else:
                    conn.send("NOT FOUND".encode())
        except Exception as e:
                print(f"Error handling client: {e}")
                
            
    conn.close()        
        
server=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server.bind(("localhost",4444))
server.listen()
print("Third Party is listening on port 4445...")

while True:
    
    conn,addr=server.accept()
    thread=threading.Thread(target=client_request,args=(conn,addr))
    thread.start()