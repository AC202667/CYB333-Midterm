import socket

target = "invalidhost123"

try:
    socket.gethostbyname(target)
except socket.gaierror:
    print("Error: Host could not be resolved")