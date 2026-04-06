import socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)      
s.bind(('localhost', 12345))
s.listen(1)
print("Server waiting for connection...")
conn, addr = s.accept()
print("Connected from", addr)
while True:
    data = conn.recv(1024).decode()
    if not data:
        break
    print("Received Frame:", data)
    ack = input("Send ACK? (yes/no): ")
    if ack == "y":
        conn.send("ACK".encode())
    else:
        print("ACK not sent (simulate loss)")
conn.close()
s.close()