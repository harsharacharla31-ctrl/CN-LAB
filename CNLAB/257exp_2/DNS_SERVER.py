
import socket

HOST = "127.0.0.1"
PORT = 5000

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server_socket.bind((HOST, PORT))
server_socket.listen(5)

print("DNS Server is running...")
print("Waiting for client connection...")

while True:
    client_socket, address = server_socket.accept()
    print("Connected to:", address)

    try:
        domain = client_socket.recv(1024).decode().strip()
        print("Received domain:", domain)

        if not domain:
            response = "Error: Empty domain name."
        else:
            ip_addresses = socket.gethostbyname_ex(domain)[2]

            if ip_addresses:
                response = "IP Address(es): " + ", ".join(ip_addresses)
            else:
                response = "No IP address found."

    except socket.gaierror:
        response = "Error: Domain name could not be resolved."

    except UnicodeDecodeError:
        response = "Error: Invalid query received."

    except Exception as e:
        response = "Error: " + str(e)

    try:
        client_socket.sendall(response.encode())
    finally:
        client_socket.close()

    print("Response sent:", response)

