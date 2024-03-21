import socket

# Create a socket object
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Get the local machine name and port
host = socket.gethostname()
port = 9999

# Bind to the port
server_socket.bind((host, port))

# Listen for incoming connections
server_socket.listen(5)

print("Server listening on port", port)

while True: 
    # Accept a connection
    client_socket, addr = server_socket.accept()
    print("Got a connection from", addr)

    while True:
    
        # Receive data from the client
        data = client_socket.recv(1024)
        if not data:
            break

        # Echo the received data back to the client
        client_socket.sendall(data)

    # Close the connection
    client_socket.close()