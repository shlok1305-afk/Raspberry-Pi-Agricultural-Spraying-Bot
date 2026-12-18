# Raspberry Pi Agricultural Spraying Bot

## Project Overview

A Raspberry Pi-based agricultural robotic prototype designed for remote-controlled pesticide spraying. The system integrates a CSI camera, motor control hardware and an application-based control interface.

## Key Features

- Forward, backward, left and right movement control
- Application-based remote operation
- Raspberry Pi CSI camera integration
- Remote start and stop control of the spraying mechanism
- Hardware and software integration

## Hardware Components

| Component | Purpose |
|---|---|
| Raspberry Pi | Main processing unit |
| CSI Camera | Visual monitoring |
| Johnson DC Motors | Robot movement |
| BTS Motor Driver | Motor control |
| Spraying Mechanism | Liquid spraying |
| Robot Chassis | Mechanical structure |

## Project Background

Developed during the Autonomous Robotics Internship
under Kalam Pragati - ERA Foundation, Lucknow,
in July 2025.

## Skills Demonstrated

- Embedded Systems
- Raspberry Pi
- Robotics
- Motor Control
- Camera Interfacing
- Application-Based Control
- Hardware-Software Integration


## Software and Technologies

| Technology | Application |
|---|---|
| Python | Robot control programming |
| Tkinter | Graphical user interface development |
| Thonny IDE | Python development and testing |
| Raspberry Pi OS | System operating environment |
| GPIO | Motor driver and relay interfacing |
| CSI Camera | Live visual monitoring |
| BTS7960 | DC motor control |
| Dual-Channel Relay | Pump switching and control |

## System Architecture

```mermaid
flowchart TD
    A[Tkinter Control Interface] <--> B[Raspberry Pi]
    C[CSI Camera] --> B
    B --> D[BTS7960 Motor Drivers]
    D --> E[Johnson DC Motors]
    B --> F[Dual-Channel Relay]
    F --> G[Two Liquid Pumps]
```

## Working Principle

- The Raspberry Pi acts as the central processing
  and control unit.

- A Python-based graphical interface developed
  using Tkinter provides directional movement
  and spraying controls.

- Motor control commands are processed through
  the Raspberry Pi GPIO pins and BTS7960 motor
  drivers.

- The CSI camera provides visual feedback through
  the application interface.

- A dual-channel relay module controls the two
  liquid pumps used in the spraying mechanism.

- The software is developed and tested using
  Thonny IDE.

## My Contributions

As a member of the project team, I contributed to:

- Python-based robot control programming.
- Tkinter graphical interface development.
- Raspberry Pi and CSI camera integration.
- Motor driver and relay interfacing.
- Hardware assembly and system integration.
- Functional testing and prototype troubleshooting.

## Future Enhancements

- Wireless control and monitoring.
- MQTT-based IoT communication.
- Sensor-based autonomous navigation.
- Real-time telemetry and data logging.
- Automatic spraying based on sensor feedback.


## Source Code

The Python implementation reconstructs the original project
functionality based on the hardware architecture and control
interface developed during the internship.

[View Python Source Code](sprayingbot_control_code.py)

### Running in Simulation Mode

```bash
python sprayingbot_control_code.py
```

### Software Dependencies

- Python 3
- Tkinter
- GPIO Zero (hardware mode)
- Picamera2 (hardware mode)
- Pillow (camera preview)

**Note:** This is a reconstructed reference implementation.
GPIO assignments require verification against the physical
hardware before deployment.


## Project Gallery

### Completed Robot Prototype

<img src="./sprayingbot.png" width="450">

*Completed agricultural spraying robot prototype.
Background digitally edited for presentation.*

### Initial Hardware and Software Testing

<img src="./initial_stage.webp" width="550">

*Initial component interfacing and motor control testing.*

### Control Application and Camera Feed

<img src="./app_interface.webp" width="450">

*Graphical control interface with directional commands
and camera feed.*

### Hardware Assembly and Integration

<img src="./spraying_prototype.webp" width="450">

*Original prototype showing the mechanical structure,
electronic components, wiring and spraying assembly.*

### Python GUI Simulation

<img src="./gui-simulation.png.png" width="550">

*Reconstructed Tkinter control application running
in desktop simulation mode, demonstrating directional
controls, motor speed adjustment and pump switching.*


## Robot Demonstration

The following original project footage showcases the
assembled agricultural spraying robot and its mobility.


https://github.com/user-attachments/assets/adce3001-a2b8-4b48-9b6a-53c1e4835c29


### Detailed Hardware Walkthrough

This video showcases the assembled prototype from multiple
angles, highlighting the mechanical structure, Raspberry Pi,
motor drivers, wiring and spraying assembly.



https://github.com/user-attachments/assets/6124ddd2-8dea-46c9-99b4-e8fedbb4bf31

