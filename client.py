import socket

HOST = "127.0.0.1"
PORT = 5050

try:
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    client.connect((HOST, PORT))
    print("Connected to server")

    message = "Hello from client"
    client.send(message.encode())

    response = client.recv(1024).decode()
    print("Server says:", response)

    client.close()
    print("Connection closed")

except ConnectionRefusedError:
    print("Error: Server is not running")

except Exception as e:
    print("Error:", e)