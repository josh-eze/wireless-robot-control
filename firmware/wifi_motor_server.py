# Imports
# network: handles Wi-Fi connectivity on the Pico W
# socket: used to create a TCP server for receiving commands
# time: used for delays and failsafe timing
# Pin, PWM: used for motor direction and speed control
import network
import socket
import time
from machine import Pin, PWM

# Onboard LED used as a visual indicator for Wi-Fi status
led = Pin("LED", Pin.OUT)

# Wi-Fi configuration
SSID = "YOUR_WIFI_SSID"
PASSWORD = "YOUR_WIFI_PASSWORD"   # Replace locally; do not commit credentials.

# TCP port that the Pico W will listen on for commands
PORT = 8080

# Motor pin definitions
STBY_PIN = 14                               # TB6612 standby/enable
AIN1_PIN, AIN2_PIN, PWMA_PIN = 21, 22, 20   # Motor A (left)
BIN1_PIN, BIN2_PIN, PWMB_PIN = 11, 12, 10   # Motor B (right)

# Motor setup
STBY = Pin(STBY_PIN, Pin.OUT)
AIN1 = Pin(AIN1_PIN, Pin.OUT)
AIN2 = Pin(AIN2_PIN, Pin.OUT)
PWMA = PWM(Pin(PWMA_PIN))
PWMA.freq(1000)   # 1 kHz PWM
BIN1 = Pin(BIN1_PIN, Pin.OUT)
BIN2 = Pin(BIN2_PIN, Pin.OUT)
PWMB = PWM(Pin(PWMB_PIN))
PWMB.freq(1000)

# Motor control functions
def stop():
    """Immediately stop both motors: PWM to zero, direction pins off."""
    PWMA.duty_u16(0)
    PWMB.duty_u16(0)
    AIN1.off(); AIN2.off()
    BIN1.off(); BIN2.off()

def set_motor_a(fwd: bool, duty: int):
    """Left motor. fwd: True forward, False backward. duty: 0-65535."""
    duty = max(0, min(65535, duty))   # clamp to valid range
    if duty == 0:
        AIN1.off(); AIN2.off()
        PWMA.duty_u16(0)
        return
    if fwd:
        AIN1.on(); AIN2.off()
    else:
        AIN1.off(); AIN2.on()
    PWMA.duty_u16(duty)

def set_motor_b(fwd: bool, duty: int):
    """Right motor. fwd: True forward, False backward. duty: 0-65535."""
    duty = max(0, min(65535, duty))
    if duty == 0:
        BIN1.off(); BIN2.off()
        PWMB.duty_u16(0)
        return
    if fwd:

        BIN1.on(); BIN2.off()
    else:
        BIN1.off(); BIN2.on()
    PWMB.duty_u16(duty)

# High-level motion commands
def forward(speed=45000):
    set_motor_a(True, speed)
    set_motor_b(True, speed)

def backward(speed=45000):
    set_motor_a(False, speed)
    set_motor_b(False, speed)

def left(speed=45000):
    """Rotate left in place: left motor backward, right motor forward."""
    set_motor_a(False, speed)
    set_motor_b(True, speed)

def right(speed=45000):
    """Rotate right in place: left motor forward, right motor backward."""
    set_motor_a(True, speed)
    set_motor_b(False, speed)

# Wi-Fi connection
def wifi_connect():
    """Connect to Wi-Fi; LED on when connected. Returns WLAN or None."""
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    led.off()
    if not wlan.isconnected():
        wlan.connect(SSID, PASSWORD)
        t0 = time.time()
        while not wlan.isconnected():   # wait up to 25 seconds
            if time.time() - t0 > 25:
                return None
            time.sleep(0.25)
    led.on()
    return wlan

wlan = wifi_connect()
if wlan is None:
    print("Wi-Fi failed. Check SSID/password.")
else:
    print("Wi-Fi OK:", wlan.ifconfig()[0])

# TCP socket server setup
stop()        # stop motors before enabling driver
STBY.on()     # enable TB6612 motor driver

addr = ("0.0.0.0", PORT)
s = socket.socket()
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind(addr)
s.listen(1)
s.settimeout(1.0)   # loop continues even if no client connects

print("Command server listening on port", PORT)
print("Commands: F,B,L,R,S | SPEED n (0-65535)")

speed = 45000                   # default motor speed
last_cmd_time = time.time()     # timestamp for failsafe

# Main server loop
while True:
    # Failsafe: stop motors if no command received for 2 seconds
    if time.time() - last_cmd_time > 2.0:
        stop()
    try:
        conn, client = s.accept()
        conn.settimeout(1.0)
        data = conn.recv(128)   # receive up to 128 bytes

        conn.close()
        if not data:
            continue
        msg = data.decode().strip().upper()
        last_cmd_time = time.time()
        if msg == "F":
            forward(speed)
        elif msg == "B":
            backward(speed)
        elif msg == "L":
            left(speed)
        elif msg == "R":
            right(speed)
        elif msg == "S":
            stop()
        elif msg.startswith("SPEED"):
            parts = msg.split()   # e.g. "SPEED 40000"
            if len(parts) == 2 and parts[1].isdigit():
                speed = max(0, min(65535, int(parts[1])))
                print("Speed set to", speed)
        else:
            stop()   # unknown command: stop for safety
    except OSError:
        pass   # accept() timeout: keep looping
