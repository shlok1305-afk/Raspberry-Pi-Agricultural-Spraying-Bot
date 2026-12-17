"""Agricultural spraying robot — portfolio reconstruction, December 2026.

Recreated from the team's project description, not the original internship code.
Default: desktop simulation (no GPIO or camera). Run --hardware only after
a qualified person verifies the actual wiring, ratings and relay polarity.
Use water for bench tests, not pesticides. A physical emergency stop and
independent motor/pump power isolation are required for real operation.
"""

import argparse
import queue
import threading
import time
import tkinter as tk
from tkinter import ttk

# Illustrative BCM pin assignments, NOT recovered from the original prototype.
# Each BTS7960 board uses RPWM, LPWM and a shared enable signal to R_EN/L_EN.
LEFT_MOTOR = (12, 13, 17)
RIGHT_MOTOR = (18, 19, 27)
PUMP_PINS = (22, 23)
RELAY_ACTIVE_HIGH = False  # Example only: verify the actual relay module.
MAX_PUMP_SECONDS = 5
DIRECTIONS = {"forward": (1, 1), "backward": (-1, -1),
              "left": (-1, 1), "right": (1, -1), "stop": (0, 0)}


class Robot:
    """Common simulation/hardware interface for motors and pumps."""

    def __init__(self, hardware=False):
        self.hardware = hardware
        self.devices = []
        self.motors = []
        self.relays = []
        self.motion = (0, 0)
        self.pumps = [False, False]
        if hardware:
            from gpiozero import DigitalOutputDevice, PWMOutputDevice
            try:
                for rpwm, lpwm, enable in (LEFT_MOTOR, RIGHT_MOTOR):
                    en = DigitalOutputDevice(enable, initial_value=False)
                    self.devices.append(en)
                    rp = PWMOutputDevice(rpwm, initial_value=0, frequency=1000)
                    self.devices.append(rp)
                    lp = PWMOutputDevice(lpwm, initial_value=0, frequency=1000)
                    self.devices.append(lp)
                    self.motors.append((rp, lp, en))
                for pin in PUMP_PINS:
                    relay = DigitalOutputDevice(
                        pin, active_high=RELAY_ACTIVE_HIGH, initial_value=False)
                    self.devices.append(relay)
                    self.relays.append(relay)
            except Exception:
                self.close()
                raise

    def drive(self, direction, speed):
        if direction not in DIRECTIONS or not 0 <= speed <= 1:
            raise ValueError("Invalid motion command")
        self.stop()
        self.motion = DIRECTIONS[direction]
        if self.hardware:
            for (rp, lp, en), sign in zip(self.motors, self.motion):
                if sign and speed:
                    rp.value = speed if sign > 0 else 0
                    lp.value = speed if sign < 0 else 0
                    en.on()

    def stop(self):
        for rp, lp, en in self.motors:
            en.off()
            rp.value = lp.value = 0
        self.motion = (0, 0)

    def set_pump(self, index, enabled):
        if index not in (0, 1):
            raise ValueError("Invalid pump")
        if self.hardware:
            self.relays[index].value = bool(enabled)
        self.pumps[index] = bool(enabled)

    def stop_all(self):
        self.stop()
        for i in range(2):
            if not self.hardware or i < len(self.relays):
                self.set_pump(i, False)

    def close(self):
        try:
            self.stop_all()
        finally:
            for device in reversed(self.devices):
                device.close()


class ControlApp:
    def __init__(self, root, robot):
        self.root, self.robot = root, robot
        self.frames = queue.Queue(maxsize=1)
        self.camera_stop = threading.Event()
        self.pump_timers = [None, None]
        root.title("Agricultural Spraying Robot | Reconstructed UI")
        root.geometry("650x620")
        root.protocol("WM_DELETE_WINDOW", self.close)
        root.bind("<Escape>", lambda event: self.stop_all())
        root.bind("<ButtonRelease-1>", lambda event: self.stop_motion())
        root.bind("<FocusOut>", self.focus_lost)
        frame = ttk.Frame(root, padding=15)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text="Agricultural Spraying Robot",
                  font=("Arial", 18, "bold")).pack()
        ttk.Label(frame, text="Hardware mode" if robot.hardware
                  else "SIMULATION — no physical outputs").pack(pady=4)
        self.camera = ttk.Label(frame, text="CSI camera preview unavailable in simulation",
                                anchor="center")
        self.camera.pack(fill="both", expand=True, pady=8)
        self.speed = tk.DoubleVar(value=30)
        ttk.Label(frame, text="Motor speed (%)").pack()
        ttk.Scale(frame, from_=0, to=100, variable=self.speed).pack(fill="x")
        controls = ttk.Frame(frame)
        controls.pack(pady=8)
        for name, row, col in (("forward", 0, 1), ("left", 1, 0),
                               ("right", 1, 2), ("backward", 2, 1)):
            button = ttk.Button(controls, text=name.title())
            button.grid(row=row, column=col, padx=4, pady=4)
            button.bind("<ButtonPress-1>", lambda e, d=name: self.move(d))
            button.bind("<ButtonRelease-1>", lambda e: self.stop_motion())
            button.bind("<Leave>", lambda e: self.stop_motion())
        ttk.Button(controls, text="STOP", command=self.stop_all).grid(row=1, column=1)
        pumps = ttk.Frame(frame)
        pumps.pack(pady=8)
        self.pump_buttons = []
        for i in range(2):
            button = ttk.Button(pumps, text=f"Pump {i+1}: OFF",
                                command=lambda n=i: self.toggle_pump(n))
            button.pack(side="left", padx=6)
            self.pump_buttons.append(button)
        self.status = tk.StringVar(value="Stopped")
        ttk.Label(frame, textvariable=self.status).pack()
        ttk.Label(frame, text="Hold a direction to move. Esc stops all outputs.").pack()
        if robot.hardware:
            self.camera.configure(text="Starting camera...")
            threading.Thread(target=self.camera_worker, daemon=True).start()
            root.after(60, self.update_camera)

    def move(self, direction):
        self.robot.drive(direction, self.speed.get() / 100)
        self.status.set(direction.title())

    def stop_motion(self):
        self.robot.stop()
        self.status.set("Drive stopped")

    def focus_lost(self, event):
        # Wait for Tk to finish switching focus between widgets.
        self.root.after_idle(self.check_focus)

    def check_focus(self):
        if self.root.focus_get() is None:
            self.stop_all()

    def toggle_pump(self, index):
        self.set_pump(index, not self.robot.pumps[index])

    def set_pump(self, index, enabled):
        timer = self.pump_timers[index]
        if timer is not None:
            self.root.after_cancel(timer)
            self.pump_timers[index] = None
        self.robot.set_pump(index, enabled)
        self.pump_buttons[index].configure(
            text=f"Pump {index+1}: {'ON' if enabled else 'OFF'}")
        if enabled:
            self.pump_timers[index] = self.root.after(
                MAX_PUMP_SECONDS * 1000, lambda: self.set_pump(index, False))

    def stop_all(self):
        self.stop_motion()
        for i in range(2):
            self.set_pump(i, False)
        self.status.set("All outputs stopped")

    def camera_worker(self):
        """Capture off the GUI thread so the controls stay responsive."""
        camera = None
        try:
            from picamera2 import Picamera2
            from PIL import Image
            camera = Picamera2()
            camera.configure(camera.create_preview_configuration(
                main={"size": (480, 270), "format": "BGR888"}))
            camera.start()
            while not self.camera_stop.is_set():
                frame = Image.fromarray(camera.capture_array())
                if self.frames.full():
                    try:
                        self.frames.get_nowait()
                    except queue.Empty:
                        pass
                self.frames.put_nowait(frame)
                time.sleep(0.05)
        except Exception as error:
            if not self.frames.full():
                self.frames.put_nowait(f"Camera unavailable: {error}")
        finally:
            if camera is not None:
                camera.close()

    def update_camera(self):
        try:
            frame = self.frames.get_nowait()
        except queue.Empty:
            pass
        else:
            if isinstance(frame, str):
                self.camera.configure(text=frame, image="")
            else:
                from PIL import ImageTk
                self.photo = ImageTk.PhotoImage(frame)
                self.camera.configure(image=self.photo, text="")
        if not self.camera_stop.is_set():
            self.root.after(60, self.update_camera)

    def close(self):
        self.camera_stop.set()
        try:
            self.stop_all()
            self.robot.close()
        finally:
            self.root.destroy()


def self_test():
    robot = Robot()
    for name, expected in DIRECTIONS.items():
        robot.drive(name, 0.3)
        assert robot.motion == expected
    robot.set_pump(0, True)
    assert robot.pumps == [True, False]
    robot.set_pump(1, True)
    assert robot.pumps == [True, True]
    robot.stop_all()
    assert robot.motion == (0, 0) and robot.pumps == [False, False]
    robot.close()
    print("Simulation logic tests passed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--hardware", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
    else:
        if args.hardware:
            if input("Verified wiring and safe water-only bench test? Type YES: ") != "YES":
                raise SystemExit("Hardware mode cancelled.")
        root = tk.Tk()
        robot = Robot(args.hardware)
        try:
            ControlApp(root, robot)
            root.mainloop()
        finally:
            robot.close() if robot.devices and not robot.devices[0].closed else None
