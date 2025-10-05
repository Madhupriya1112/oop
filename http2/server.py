import socket

HOST = "127.0.0.1"
PORT = 8080

myserver = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
myserver.bind((HOST, PORT))
myserver.listen(5)
print(f"Listening on http://{HOST}:{PORT}")

while True:
    client, address = myserver.accept()
    print(f"Accepted connection from {address}")

    msg = client.recv(1024).decode()
    print(f"Received Request:\n {msg}")

    response_body = "<html><body><h1>Response from my own web Server</h1><p>Welcome</p></body></html>"
    response = f"""HTTP/1.1 200 OK
Content-Type: text/html; charset:utf-8
Content-lenght:{len(response_body)}

                {response_body}"""
    client.sendall(response.encode())
    client.close()
    


