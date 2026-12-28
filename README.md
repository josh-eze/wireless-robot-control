# Wireless Robot Control

**Embedded systems · Hardware bring-up · Wi-Fi communication**

A battery-powered differential-drive robot controlled over Wi-Fi using a Raspberry Pi Pico W and a TB6612 motor driver.

**Josh Ezerioha** · Bates College · Summer 2025 research

<p align="center">
  <img src="images/robot-prototype.jpg" width="340" alt="Actual robot prototype with Pico W, motor driver breadboard and battery pack">
</p>

<p align="center"><em>Original robot prototype during development.</em></p>

## What I built

I extended the existing LilyBot platform from a wired prototype to a fully untethered robot. The project focused on coordinating motor control, network communication and independent battery power while keeping the system straightforward to test and debug.

| Hardware | Software |
| --- | --- |
| Raspberry Pi Pico W (RP2040) | MicroPython firmware |
| TB6612 dual H-bridge | Python TCP client |
| Two DC motors | Wi-Fi / TCP, port 8080 |
| USB power bank and four-AA battery pack | PWM speed control, 1 kHz |

## System architecture

```mermaid
flowchart LR
    PC["Laptop · Python client"] -->|"Wi-Fi / TCP"| PICO["Pico W · MicroPython"]
    PICO -->|"Direction + PWM"| DRIVER["TB6612 motor driver"]
    DRIVER --> ML["Left DC motor"]
    DRIVER --> MR["Right DC motor"]
    USB["USB power bank"] --> PICO
    AA["4 × AA battery pack"] --> DRIVER
    PICO -. "Common ground / 3.3 V logic" .- DRIVER
```

The motor and controller supplies are separate, with a shared signal ground. This reduces the risk of motor-induced supply dips resetting the microcontroller.

## Testing & troubleshooting

| Validation stage | Observed outcome |
| --- | --- |
| Motor-driver bench test | Direction and speed control |
| Wi-Fi connectivity | Pico W joined the test network |
| TCP server bring-up | Port 8080 reachable from laptop |
| End-to-end control | Forward, reverse, turns and stop |
| Untethered operation | No USB connection to laptop; no controller resets observed |

**Debugging example:** When TCP connections failed, I compared the laptop errors with the Pico W console and traced the issue to a server that was not running. Restarting it restored the same commands without rewriting the client code. Replacing lengthy PowerShell commands with a dedicated Python client also removed recurring parsing errors.

See [test results and limitations](docs/testing.md) for the detailed evidence.

## Explore the project

| File | Contents |
| --- | --- |
| [Firmware](firmware/wifi_motor_server.py) | Wi-Fi connection, TCP server, motor direction and PWM |
| [Python client](client/control_panel.py) | Keyboard-driven motion commands |
| [Hardware and wiring](docs/hardware.md) | Power architecture and GPIO mapping |
| [Test results](docs/testing.md) | Test sequence, faults and limitations |
| [Setup guide](docs/setup.md) | Configuration and safe bench testing |

## Current limitations

This was an academic prototype, not a production robot. Testing was qualitative; latency, range, runtime and current draw were not measured. The original firmware implements a command watchdog, but a dedicated loss-of-link trial was not documented. The server has no authentication and should only be used on a controlled lab network.

The source files are transcribed from the research report appendix with network-specific values replaced by placeholders. Original control logic is preserved; the extracted files have been syntax-checked, not retested on hardware. Known edge cases are documented in the setup guide.

**Research context:** LilyBot platform extension, Digital and Computational Studies, Bates College.
