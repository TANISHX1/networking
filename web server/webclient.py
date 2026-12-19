import socket
import sys

if len(sys.argv) <3 :
    print("Usage: webclient.py <host> <port> ")
    sys.exit(1)

s =socket.socket()
host = sys.argv[1]
port = int(sys.argv[2])
s.connect((host,port))

request = "GET / HTTP/1.1\r\n"+f"Host: {host}\r\n"+"Connection: Close\r\n\r\n"

s.sendall(request.encode("ISO-8859-1"))
rawresponse = b""
while True:
    chunk = s.recv(4096)
    if not chunk:
        break
    rawresponse+=chunk
s.close()
decoded = rawresponse.decode("ISO-8859-1")
 
if "\r\n\r\n" in decoded:
    header , body = decoded.split("\r\n\r\n",1)
    print("="*20,"Header","="*20)
    print(header)
    print("="*20,"Body","="*20)
    print(body)
else:
    print("Nothing is here")