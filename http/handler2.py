import mimetypes
import os
import json

API_PATH = "/api"


def get_content_type(file_path):
    mime_type, _ = mimetypes.guess_type(file_path)
    return mime_type or "application/octet-stream"

def read_file(file_path):
    if not os.path.exists(file_path):
        return None
    with open(file_path, 'rb') as file:
        return file.read()
    
def build_response(status_code, content, content_type="text/html"):
    error_dict = {
        200: "ok",
        404: "Not Found",
        405: "Method Not Allowed",
        500: "Internal Server Error"
    }
    reason = error_dict.get(status_code)
    
    headers = [
        f"HTTP/1.1 {status_code} {reason}",
        f"Content-Length: {len(content)}",
        f"Content-Type: {content_type}",
        "Connection: close",
        "",
        ""
    ]
    if(content_type == API_PATH):
        payload = headers + content
        return payload.encode() + content

        

    encoded_headers = "\r\n".join(headers).encode()
    return encoded_headers + content

def send_response(client, response):
    client.sendall(handle_request(client, response))
    client.close()
    
def handle_api_request(path):
    if path == "/api/todo":
        return build_response(200, b'{"message": "API Todo List"}', "application/json",path)
    return build_response(404, b"API Not Found", "application/json")

def handle_static_request(path, root):
    full_path = os.path.join(root, path.lstrip('/'))
    content = read_file(full_path)
    if content is None:
        return build_response(404, b"<h1>404 Not Found</h1>")
    else:
        content_type = get_content_type(full_path)
        return build_response(200, content, content_type)
      
def handle_post_request(path, body):
    if path == "/api/data":
        try:
            data = json.loads(body)
            response = json.dumps({"received": data})
            return build_response(200, response, "application/json")
        except json.JSONDecodeError:
            return build_response(400, '{"error": "Invalid JSON"}', "application/json")


def handle_request(client, root):
    try:
        request = client.recv(1024).decode()
        if not request:
            return

        headers, _,body = request.partition("\r\n\r\n")
        request_lines = headers.splitlines()
        first_line = request_lines[0]

        method, path, _ = first_line.split()

        if method == "GET":
            if path == "/":
                path = "/index.html"
            if path.startswith(API_PATH):
                return handle_api_request(path, root)
            else:
                return handle_static_request(path, root)

        elif method == "POST":
            content_length = 0
            for line in request_lines:
                if line.startswith("Content-Length:"):
                    content_length = int(line.split(":")[1].strip())
            if content_length > len(body):
                remaining = content_length - len(body)
                body += client.recv(remaining).decode()

            if path.startswith(API_PATH):
                return handle_api_request(path, body)
            else:
                return handle_post_request(path, body)

        else:
            client.sendall(build_response(405, b"Method not allowed yet"), root)
            return

    except Exception as e:
        print(f"Error: {e}")
        return build_response(500, b"500 Internal Server Error", root)