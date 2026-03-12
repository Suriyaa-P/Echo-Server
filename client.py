import socket

def client():
    client = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

    host = '127.0.0.1'
    port = 8080

    print("Connecting to Echo Server....")
    client.connect((host,port))

    while True:
        try:
            query = input('You> ')
            
            if query.lower() == "quit" or query == "exit":
                break

            client.send(query.encode())

            respone = client.recv(1024)
            print(respone.decode())

        except Exception as err:
            print("Error:",err)

    client.close()
    print("Disconnected from Echo Server.")
if __name__ == '__main__':
    client()