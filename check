import socket

HOST = 'localhost'
PORT = 9001

def start_client():
    myClient = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    myClient.connect((HOST< PORT))
    print("Connected to server. Type your messages and press enter")

    while True:
        msg = input("You:")
        if msg.lower() == "exit":
            break
        myClient.sendall(msg.encode())
        data = myClient.recv(1024)
        print("Server", data.decode())


start_client()
