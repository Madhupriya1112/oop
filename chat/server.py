import socket

def start_server():
    HOST = 'localhost'
    PORT = 9001

    myServer = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    myServer.bind((HOST, PORT))
    myServer.listen(5)
    print(f"[LISTENING:] Server is listening pn {HOST}:{PORT}")

    conn, client_address = myServer.accept()
    print(f"Connected by {client_address}")

    while True:
        data = conn.recv(1024)
        if not data:
            break
        print("client:", data.decode())
        conn.sendall



start_server()