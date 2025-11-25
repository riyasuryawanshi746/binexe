import socket
import json
import threading

# Public Diffie-Hellman parameters
p = 23  # Prime modulus (use larger prime in production)
g = 5   # Generator

user_register = {}

def client_request(conn, addr):
    print(f"Connected by {addr}")
    
    while True:
        try:
            data = conn.recv(1024).decode()
            if not data:
                break
            msg = json.loads(data)
            
            action = msg["action"]
            
            if action == "Register":
                public_key = msg["public_key"]
                name = msg["name"]
                
                user_register[name] = public_key
                
                conn.send(f"Registered {name} successfully with public key {public_key}".encode())
                
            elif action == "Get":
                name = msg["name"]
                
                if name in user_register.keys():
                    conn.send(json.dumps(user_register[name]).encode())
                else:
                    conn.send("NOT FOUND".encode())
                    
            elif action == "GetParams":
                # Send the public DH parameters (p, g)
                params = {"p": p, "g": g}
                conn.send(json.dumps(params).encode())
                
        except Exception as e:
            print(f"Error handling client: {e}")
            break
            
    conn.close()

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("localhost", 4444))
server.listen()
print("Third Party is listening on port 4444...")
print(f"Diffie-Hellman Parameters: p={p}, g={g}")

while True:
    conn, addr = server.accept()
    thread = threading.Thread(target=client_request, args=(conn, addr))
    thread.start()