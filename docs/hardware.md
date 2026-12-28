# Hardware and wiring

## Prototype components

- Raspberry Pi Pico W: control and Wi-Fi networking.
- TB6612 dual H-bridge: drives the two DC motors.
- USB power bank: powers the Pico W.
- Four-AA battery pack: powers the motor driver VM supply.
- Existing LilyBot two-wheel differential-drive chassis.

## Driver signal connections

| TB6612 signal | Pico W connection | Function |
| --- | --- | --- |
| AIN1 | GPIO 21 | Left direction |
| AIN2 | GPIO 22 | Left direction |
| PWMA | GPIO 20 | Left speed |
| BIN1 | GPIO 11 | Right direction |
| BIN2 | GPIO 12 | Right direction |
| PWMB | GPIO 10 | Right speed |
| STBY | GPIO 14 | Enable |
| VCC | 3.3 V output | Logic supply |
| GND | Common ground | Signal reference |
| VM | Four-AA battery pack | Motor supply |

```mermaid
flowchart TB
    PB["USB power bank"] --> P["Pico W"]
    AA["Four-AA pack"] -->|"VM"| D["TB6612"]
    P -->|"3.3 V → VCC"| D
    P -->|"GP21, GP22, GP20 → AIN1, AIN2, PWMA"| D
    P -->|"GP11, GP12, GP10 → BIN1, BIN2, PWMB"| D
    P -->|"GP14 → STBY"| D
    P ---|"Shared GND"| D
    D -->|"Motor A"| A["Left motor"]
    D -->|"Motor B"| B["Right motor"]
```

This is a logical wiring diagram reconstructed from the report, not an original CAD schematic. Verify actual board pin labels and electrical ratings before energizing hardware.

![Actual prototype during development](../images/robot-prototype.jpg)

## Design rationale

Motor current and electrical noise can cause supply voltage dips. Separating the motor and controller supplies helps limit their effect on the microcontroller; the common ground establishes a shared logic reference. Testing observed no unexpected controller resets with this arrangement.
