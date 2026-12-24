import socket
import os
import json

HOST = '127.0.0.1'
PORT = 5000


def send_data(filename, data):

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    client.connect((HOST, PORT))

    header = {
        "filename": filename,
        "filesize": len(data)
    }

    client.sendall(json.dumps(header).encode() + b'\n')

    client.sendall(data)

    response = client.recv(1024).decode()

    print("\nServer Response:", response)

    client.close()


while True:

    print("\n===== TCP FILE SHARING APPLICATION =====")

    print("1. Send Text Message")
    print("2. Send File")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':

        message = input("Enter your message: ")

        data = message.encode()

        send_data("message.txt", data)

    elif choice == '2':

        filepath = input("Enter file path: ")

        if os.path.isfile(filepath):

            filename = os.path.basename(filepath)

            with open(filepath, "rb") as file:
                data = file.read()

            send_data(filename, data)

        else:
            print("File not found!")

    elif choice == '3':

        print("Client disconnected.")
        break

    else:
        print("Invalid choice!")