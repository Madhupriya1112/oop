import socket
import threading

clients = []

def broadcast(message, sender):
    for client in client:
        if client != sender:
            try:
                client.sendall(message)
            except:
                clients.remove(client)




def handle_client(client, address):
    print(f"[NEW CONNECTION] from {address}")
    clients.append(client)

    while True:
        try:
            message = client.recv(1024)
            if not message:
                break
            print(f"[{address}] {message.decode}")
            broadcast(message, client)

        finally:
            print(f"[DISCONNECTED] {address} Disconnected")
            client.remove(client)
            client.close()


def start_server():
    HOST = 'localhost'
    PORT = 8080

    myServer = socket.socket(socket.AF_INET, socket. SOCK_STREAM)
    myServer.bind((HOST, PORT))
    myServer.listen(5)
    print(f"[LISTENING] Server is listening on {HOST}:{PORT}")

    while True:
        client, address = myServer.accept()
        myThread = threading.Thread(target=handle_client, args=(client, address))
        myThread.start()

start_server()