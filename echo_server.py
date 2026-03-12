import socket

def echo_server():
    """ A Simple Serve that Echos or Print Back what you send. """
    server = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
    
    host = ''
    port = 8080

    server.bind((host,port))
    server.listen(5)

    print("Echo Server is Listening on {}:{}".format(host,port))

    while True:
        try:
            print("Waiting for a Connection...")
            sockfd,client_addr = server.accept()

            print("Connected by {}".format(client_addr))
            # sockfd.send(b'Successfully Connected to Echo Server....')

            data = sockfd.recv(1024)

            if not data:
                print("Client Disconnected: {}".format(client_addr))
                break

            print("Received:",data.decode())

            message = "Echo: " + data.decode()
            sockfd.send(message.encode())

        except Exception as err:
            print("Error:",err)

        sockfd.close()

    server.close()


if __name__ == "__main__":
    echo_server()