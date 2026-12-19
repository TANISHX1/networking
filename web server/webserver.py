import socket
import sys

port =int 
if len(sys.argv) ==2:
    port = sys.argv[1]
else:
    port = 28333
    
s =socket.socket()
s.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
s.bind(('',port))
s.listen()

while True:
    new_conn = s.accept()
    new_socket = new_conn[0]
    try:
        data = ""
        # data reciving  loop
        while True:
            chunk = new_socket.recv(4096)
            chunk = chunk.decode("ISO-8859-1")
            if "\r\n\r\n" in chunk:
                data+=chunk
                break
            data+=chunk 
        print("clinet request : \n",data)
        response = "HTTP/1.1 200 OK \r\n "+"Content-Type: text/plain\r\n"+"Content-Length: 6\r\n"+ "Connection : Close\r\n\n"+"Hello!\r\n\r\n"
        new_socket.sendall(response.encode("ISO-8859-1"))
        new_socket.close()
            
    except KeyboardInterrupt:
        print("Server is exiting...")
        sys.exit(0)