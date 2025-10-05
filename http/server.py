import socket

# Server configuration
SERVER_HOST = '127.0.0.1'  # Localhost
SERVER_PORT = 12345        # Port to listen on

# Create socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Reuse the socket address
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

# Bind the socket to host and port
server_socket.bind((SERVER_HOST, SERVER_PORT))

# Listen for incoming connections
server_socket.listen(5)
print(f"Listening on port {SERVER_PORT} ...")

while True:
    # Accept a client connection
    client_socket, client_address = server_socket.accept()

    # Print client information
    print("Client socket:", client_socket)
    print("Client address:", client_address)

    data = "HTTP/1.1 200 OK\r\n"
    data += "content-Type: text/html; charset=utf-8\r\n"
    data += "\r\n"
    data += "<html><body> Hello World</body></html>\r\n\r\n"
    # Optional: receive a message
    message = client_socket.recv(1024).decode()
    print("Received from client:", message)

    # Optional: close sockets
    client_socket.close()
    server_socket.close()
