# Setup and bench testing

These instructions are provided for reviewing the academic prototype. The appendix code has been syntax-checked after extraction but has not been rerun on physical hardware.

## Configuration

1. Install a suitable MicroPython firmware on a Pico W.
2. Review the GPIO map in [hardware.md](hardware.md) before connecting hardware.
3. Replace the Wi-Fi placeholders in a local copy of the firmware. Never commit passwords.
4. Run the firmware on the Pico W and confirm its console shows the network address and the listening port.
5. Replace the IP placeholder in a local copy of the desktop client with the address shown on the Pico W.
6. Use Python 3 on a laptop on the same isolated lab network: `python client/control_panel.py`.

Keep the motor supply disconnected during initial software checks. For motion testing, secure the chassis with wheels clear of the bench and keep an independent means of cutting motor power. Do not rely on the software watchdog as a safety-rated emergency stop.

## Command protocol

| Key | TCP command | Action |
| --- | --- | --- |
| w | F | Forward |
| s | B | Reverse |
| a | L | Rotate left |
| d | R | Rotate right |
| x | S | Stop |
| q | — | Exit client (send stop first) |

The server additionally accepts `SPEED n` with a duty value from 0 to 65535. The original keyboard client does not expose this command.

## Known implementation limitations

- The nominal two-second watchdog uses a whole-second clock and socket timeouts; exact stopping time was not measured.
- A malformed SPEED command does not explicitly stop the motors in the original code.
- Closing the keyboard client with q does not explicitly send a stop command.
- Socket errors and decode errors are not comprehensively handled; network authentication is absent.
- The original prototype code is preserved to accurately reflect the research. Improvements require separate testing before routine use.
