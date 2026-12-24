import socket
import json
import os

HOST = '0.0.0.0'
PORT = 5000

os.makedirs("received_files", exist_ok=True)


def receive_exact(conn, size):
    data = b''

    while len(data) < size:
        chunk = conn.recv(min(4096, size - len(data)))

        if not chunk:
            raise ConnectionError("Connection closed unexpectedly")

        data += chunk

    return data


def receive_header(conn):
    header = b''

    while not header.endswith(b'\n'):
        chunk = conn.recv(1)

        if not chunk:
            raise ConnectionError("Connection closed")

        header += chunk

    return json.loads(header.decode())


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((HOST, PORT))
server.listen(5)

print("TCP Server is running...")
print("Waiting for client connection...")


while True:
    conn, address = server.accept()

    print("\nConnected to:", address)

    try:
        header = receive_header(conn)

        filename = os.path.basename(header["filename"])
        filesize = header["filesize"]

        data = receive_exact(conn, filesize)

        filepath = os.path.join("received_files", filename)

        with open(filepath, "wb") as file:
            file.write(data)

        print("File received successfully:", filename)

        conn.sendall(b"File transferred successfully!")

    except Exception as e:
        print("Error:", e)
        conn.sendall(b"Transfer failed!")

    finally:
        conn.close()