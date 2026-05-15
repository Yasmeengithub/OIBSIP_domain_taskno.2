import socket
import threading

HOST = '127.0.0.1'
PORT = 5555

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

clients = []
usernames = []

def broadcast(message):
    for client in clients:
        try:
            client.send(message)
        except:
            pass

def handle_client(client):
    while True:
        try:
            message = client.recv(1024)

            # Save chat history
            with open("chat_history.txt", "ab") as file:
                file.write(message + b"\n")

            broadcast(message)

        except:
            index = clients.index(client)
            clients.remove(client)

            username = usernames[index]
            usernames.remove(username)

            broadcast(f"{username} left the chat!".encode())

            client.close()
            break

def receive():
    print("Server is running...")

    while True:
        client, address = server.accept()

        print(f"Connected with {str(address)}")

        client.send("USERNAME".encode())
        username = client.recv(1024).decode()

        usernames.append(username)
        clients.append(client)

        print(f"Username: {username}")

        broadcast(f"{username} joined the chat!".encode())

        client.send("Connected to server!".encode())

        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()

receive()