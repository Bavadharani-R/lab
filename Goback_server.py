import socket, time, random
HOST, PORT = '127.0.0.1', 65432
s = socket.socket(); s.bind((HOST, PORT)); s.listen(1)
print(f"Server listening on {HOST}:{PORT}...")
conn, addr = s.accept(); print("Connected:", addr)

buf = ""
while True:
    try:
        d = conn.recv(1024).decode()
        if not d: break
        buf += d
        while '\n' in buf:
            f, buf = buf.split('\n', 1)
            if not f: continue
            if random.random() < 0.2:
                print("Frame", f, "lost!"); conn.sendall(f"NACK:{f}\n".encode())
            else:
                print("Frame", f, "received"); time.sleep(0.2)
                conn.sendall(f"ACK:{f}\n".encode())
    except ConnectionResetError: break
conn.close(); print("Server closed.")