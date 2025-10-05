import socket
import threading


def recive_message(client):
    while True:
        try:
            data = client.recv(1024)
            print("\n" + data.decode())
        except:
            break

def start_client():
    HOST = 'localhost'
    PORT = 8080

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((HOST, PORT))
    threading.Thread(target=recive_message, args=(client,) daemon=True).start()

    print("connected to chat. Type message and press enter to send.")
    while True:
        msg = input()
        if msg == 'exit':
            break

    client.sendall(msg.encode())

    client.close()

start_client()
