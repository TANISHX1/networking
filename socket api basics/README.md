
## required knowledge 
- During send / receive data always remember : 
    - str is text (Unicode), while bytes is raw 0-255 values. The network only carries bytes.
    - Encode before sending and decode after receiving.
    - TCP connect flow: SYN, then SYN-ACK if a listener exists, or RST if not.
    - Socket states: a server must go bind, then listen, then accept before a client can connect.
    - Start the server first, then the client.
- one port can have more than one socket (but 2 socket can't bind() at same port ).
- one socket can't use multiple ports

## server clinet connection 
### server
server is a program which listens for incoming connection requests (SYN packets handle by kernel , server application nerver sees it ) . 

- it follows a sequence before listening :
  - first, it  creates a socket (internally ,asks the os for a avaliable socket )
  - ,then binds to a specific port. 
  - then it goes to listening state . and accepts the incoming connection requests
 - also , server only listen in binded port and cannot send receive data on listening port . 
- for every connection (or client ) it creates a separate socket for server clinet communication  ( sending / receving data )  .
- then ,`go back and accepts `another queued  connections (connections which has completed the handshake in kernel )  
- at a time only one  socket can be binded to a given IP:port (exception SO_REUSEPORT) , 
- multiple sockets (that are accepted ) can use the same local port without binding . 
- client sends data on the server port . the kernel de-multiplexer use 4 tuples to identifies that the incoming request is a new connection request or the connection socket already exists

### clinet
client is a program which initiates the connection request . it also follows a procedure before send a request :

- it creates a socket (internally , it asks the os for a socket is available , ) 
- performs a DNS lookup (first the host file of the system , configured DNS resolver ) through c library , this step only happens if domin or hostname is used instead of ip .
- connect    
  - bind to a ephemeral port (client dont binds , kernel does it internally ) 
  -  performs a TCP 3 way handshake (SYN -> SYN-ACK -> ACK ) ), 
- after that it starts data send receive . 
- and at last connection close (client sends FIN Packet , if client is closing  )

we cannot directly use the network devices or kernel modules for communication because the applications runs on user space . so systems like unix /linux and C provides a system -call interface or api called Socket (also a socket is a file descriptor in unix like sys ) to communicate with kernel network stack for communication. and the kernel network stack talks to the network devices .
operations like send , recv , are blocking operations by default

### Output
![Alt Text](image.png)

## Questions

1. __What role does bind() play on the server side?__  
: bind() binds a socket to the local ip:port (ip and port is given a tuple to bind())

2. __Would a client ever call bind()?__  
: client can call bind() to bind in a specific port . but generally client does not manually calls the bind() . and during connect() OS internally calls bind() to bind the clinet socket on a ephemeral port on client machine

3. __Speculate on why accept() returns a new socket as opposed to just reusing the one we called listen() with__  
: because the listen socket can only accepts new incoming connection requests (connections which has completed the handshake with the servers kernel) and it only listen , also each connection have its own state (4-tuples , buffer ,sequence number ) . if server port is used then only one connection is served at a time . . in TCP , each reliable connection requires one socket in server . that's why each clinet connection requires seperate socket .

4. __What would happen if the server didn’t loop to another accept() call?__  
 What would happen when a second client tried to connect?:the clinet will complete the handshake with server kernel and it is queued in a backloged queue and server will not get a socket for second client because the server dont loop ( accept returns a new socket , through which 2 way communication happens ) . and the requests send by the second client will not be fulfilled . because the server has no socket for second client (send cal will succed in client but recv will blocked (if using in by default ) )
5. __if one computer is using TCP port 3490, can another computer use port 3490?__:  
yes , because both IP address and port number are used to uniquely identify the systems for communication . if systems are using same port number then they will have unique ip address

6. __Speculate about why ports exist. What functionality do they make possible that plain IP addresses do not?__  
:port addresses are used in transport layer . ports are used to communicate with the running processes ( processes which is binded to ports ) in the system .
ip addresses helps to uniquely identify a system in a network . if system A has to make 2 or more connection with system B ,then plain ip address is not sufficient it also requires one more number (port address ) to differentiate the 2 or more different connections that are system A is trying to make with B


7. __When a router sees an IP address, how does it know where to forward it?__
  when a router gets a ip packet with a ip address . it checks the destination ip address in the packet and performs a routing table lookup to get the information of where to forward the packet

8. __Same question, except for IPv6 and its 16-byte addresses?__
  at most 2^128 ip addresses ,NAT is the reason the shortage is survivable: many devices share one public IP.

9. __Speculate on why the IP header wraps up the TCP header in the layered model, and not the other way around.__
    - The layers nest as Ethernet → IP → TCP → data.
    - The outermost header belongs to the first thing that has to read it. Every router on the path reads only the IP header to forward the packet.
    - The TCP header is read only by the end hosts, so it sits inside.
    - If TCP were outside, routers would have to unwrap TCP just to find the destination IP, which breaks the layering.

10. __If UDP is unreliable and TCP is reliable, speculate on why one might ever use UDP__
   UDP is unreliable but it is stilled used because of its fast simple and fast data delivery . UDP is used for real time data transmission , VOip ,DNS etc.. because using a TCP protocol for a small request is not suitable (because it include congestion control , error control ,retransmission etc..)

## Remember

- Socket: a kernel-managed endpoint (fd) identified by protocol + local IP:port (+ remote IP:port once connected).

- What does accept() in python return? A new connected socket plus the client’s address.

- How does the server serve many clients on one port? The kernel demultiplexes by 4-tuple.

- Why is recv() not message-based? TCP is a byte-stream protocol . and it can be message-based if UDP protocol is used  

- What is TIME_WAIT? The state kept by the active closer, which lets old packets expire and makes sure the final ACK arrives.

- bind() vs listen() vs accept(): assign an address; mark the socket passive and start the backlog; take one completed connection.

- Packet vs circuit switching: shared links and independent packets, vs a reserved dedicated path.