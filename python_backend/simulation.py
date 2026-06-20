"""Pencil production line backend logic for Advanced Programming Project.
Run: python simulation.py
This simulates a state machine, quality faults and dashboard values.
"""
from dataclasses import dataclass
import random, time

@dataclass
class MachineState:
    state: str = "IDLE"
    produced: int = 0
    defective: int = 0
    temperature: float = 36.0
    current_station: str = "Waiting"

class PencilProductionLine:
    stations = ["Core Feed", "Body Assembly", "Eraser Holder", "Eraser Fit + QC"]
    def __init__(self):
        self.data = MachineState()
    def start(self):
        if self.data.state != "FAULT": self.data.state = "RUNNING"
    def stop(self): self.data.state = "STOPPED"
    def reset(self): self.data = MachineState()
    def repair(self):
        self.data.state = "RUNNING"; self.data.temperature = 40.0
    def cycle(self):
        if self.data.state != "RUNNING": return self.data
        self.data.temperature += random.uniform(0.2, 2.5)
        for station in self.stations:
            self.data.current_station = station
            time.sleep(0.2)
        defect = random.random() < 0.12 or self.data.temperature > 70
        self.data.produced += 1
        if defect:
            self.data.defective += 1
            self.data.state = "FAULT"
        return self.data
    def influx_line(self):
        return (f'pencil_line,station="{self.data.current_station}" produced={self.data.produced},'
                f'defective={self.data.defective},temperature={self.data.temperature:.1f},state="{self.data.state}"')

if __name__ == "__main__":
    line = PencilProductionLine(); line.start()
    for _ in range(20):
        line.cycle(); print(line.influx_line())
        if line.data.state == "FAULT":
            print("FAULT detected. Repairing machine..."); line.repair()
