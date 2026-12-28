# Client-side control program for LilyBot
# Runs on a laptop; sends single-character motion commands
# to the Raspberry Pi Pico W over TCP.
import socket

PICO_IP = "YOUR_PICO_IP"   # IP address printed by the Pico W
PORT = 8080               # TCP port the server listens on

def send(cmd):
    """Open a TCP connection, send one command, then close it."""
    try:
        s = socket.socket()
        s.connect((PICO_IP, PORT))
        s.send(cmd.encode())
        s.close()
        print("Sent:", cmd)
    except Exception as e:
        print("Error:", e)

print("Control Panel Ready")
print("Commands:")
print(" w = forward")
print(" s = backward")
print(" a = left")
print(" d = right")
print(" x = stop")
print(" q = quit")

while True:
    key = input("> ").lower()
    if key == "w":
        send("F")
    elif key == "s":
        send("B")
    elif key == "a":
        send("L")
    elif key == "d":
        send("R")
    elif key == "x":
        send("S")
    elif key == "q":
        break
    else:
        print("Unknown command")
