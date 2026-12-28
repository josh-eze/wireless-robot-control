# Testing and fault analysis

## Staged validation

| Stage | Method | Observation |
| --- | --- | --- |
| Motor driver | Bench test direction and PWM | Motor direction and speed control tested |
| Wi-Fi | Standalone connection check | Network joined and IP assigned |
| TCP | PowerShell Test-NetConnection on port 8080 | Reachability confirmed |
| System | Python client and independent battery supplies | Motion commands executed; no unexpected resets observed |

Responsiveness was described as having no noticeable delay, but was not timed. These are qualitative observations from the original research report, not new tests.

## Fault isolation

1. **PowerShell parsing errors:** long one-line commands failed before a TCP connection was attempted. A dedicated Python client removed this class of syntax error.
2. **Connection refusal:** subsequent disposed-object errors were cascading symptoms of the initial refusal. The Pico W server was inactive; restarting and confirming it was listening restored the unchanged commands.
3. **Server termination:** stopping the Pico W program produced laptop timeouts and refusals. Comparing client error timing with the device console identified the server state.

## Limitations and future validation

- No quantitative latency, range, battery runtime or motor current measurements.
- Testing occurred in one indoor environment using a phone hotspot.
- Watchdog implemented; deliberate wireless dropout trials were not documented.
- Open-loop motor control; no encoder feedback.
- Unauthenticated command server; not suitable for public networks.
- Future work: instrument command latency, measure range and energy use, validate watchdog timing, and evaluate closed-loop control.
