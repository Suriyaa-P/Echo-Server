import socket
import threading

def handle_client(sockfd,client_addr):
    """ Handle Multiple Clients conversations. """
    print("Connected by {}".format(client_addr))
    try:
        while True:
            data = sockfd.recv(1024)

            if not data:
                print("Client Disconnected: {}".format(client_addr))
                break

            print("Received:",data.decode())

            message = "Echo: " + data.decode()
            sockfd.send(message.encode())

    except Exception as err:
        print("Error: ",err)

    finally:
        sockfd.close()


def start_echo_server():
    """ A Simple Serve that Echos or Print Back what you send. """
    server = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
    
    host = ''
    port = 8080

    server.bind((host,port))
    server.listen(5)

    print("Echo Server is Listening on {}:{}".format(host,port))

    try:
         while True:
            print("Waiting for a Connection...")
            sockfd,client_addr = server.accept()

            thread = threading.Thread(target=handle_client,kwargs={"sockfd":sockfd,"client_addr":client_addr})
            thread.daemon = True
            thread.start()
        
    except Exception as err:
        print("Error:",err)

    finally:
        server.close()
        
if __name__ == "__main__":
    start_echo_server()