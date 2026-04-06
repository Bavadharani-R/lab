import socket, time
HOST, PORT, WIN = '127.0.0.1', 65432, 4
s = socket.socket(); s.connect((HOST, PORT))

frames = input("Enter frames (comma separated): ").split(',')
base = nxt = 0; buf = ""
while base < len(frames):
    while nxt < base+WIN and nxt < len(frames):
        print("Sending", frames[nxt]); s.sendall(f"{frames[nxt]}\n".encode())
        nxt += 1; time.sleep(0.2)
    buf += s.recv(1024).decode()
    while '\n' in buf:
        ack, buf = buf.split('\n', 1)
        if not ack: continue
        print("Received:", ack)
        f = ack.split(":")[1]
        if ack.startswith("ACK"): base = frames.index(f)+1
        else: nxt = frames.index(f); print("Resending from", f)
s.close(); print("All frames sent successfully.")