import mimetypes
import os


def get_content_type(file_path):
    mime_type, _ = mimetypes.guess_type(file_path)
    return mime_type or 'application/octet-stream'

def read_file(file_path):
    if not os.path.isfile(file_path):
        return None
    with open(file_path, 'rb') as file:
        return file.read()
    
def build_response(status_code, content, content_type='text/html'):
    error_dict = {
        200: "OK",
        404: "Not Found",
        405: "Method Not Allowed",
        500: "Internal Server Error"
    }
    reason = error_dict.get(status_code, "Unknown Status")

    headers = [
        f"HTTP/1.1 {status_code} {reason}",
        f"Content-Type: {content_type}",
        f"Content-Length: {len(content)}",
        "Connection: close",
        "",
        ""
    ]
    
    encoded_header = "\r\n".join(headers).encode('utf-8')
    return encoded_header + content

def handle_request(client,root):
    try:
        request = client.recv(1024).decode('utf-8')
        if not request:
            return
            
        request_lines = request.splitlines()
        first_line = request_lines[0]
        
        parts = first_line.split()
        if len(parts) < 2:
            client.sendall(build_response(400, b"<h1>400 Bad Request</h1>"))
            return
            
        method, path = parts[0], parts[1]
        
        if method != 'GET':
            content = b"<h1>405 Method Not Allowed</h1>"
            client.sendall(build_response(405, content))
            return
        
        if path == '/':
            path = '/index.html'

        full_path = os.path.join(root, path.lstrip('/'))
        content = read_file(full_path)

        if content is None:
            content = b"<h1>404 File Not Found</h1>"
            response = build_response(404, content)
        else:
            content_type = get_content_type(full_path)
            response = build_response(200, content, content_type)
        
        client.sendall(response)

    except Exception as e:
        print(f"Error: {e}")
        error_content = b"<h1>500 Internal Server Error</h1>"
        client.sendall(build_response(500, error_content))
    finally:
        client.close()

