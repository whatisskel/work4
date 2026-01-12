from interfaces.i_vehicle import IVehicle

class Van(IVehicle):
    def __init__(self, plate: str, capacity: float):
        self.plate = plate
        self.capacity = capacity
        self.current_load = 0.0
        self.is_running = False
        self.location = "Base"

    def start_engine(self) -> None:
        self.is_running = True
        print(f"[Van {self.plate}] Engine Started (Electric).")

    def stop_engine(self) -> None:
        self.is_running = False
        print(f"[Van {self.plate}] Engine Stopped.")

    def load_cargo(self, weight: float) -> bool:
        if self.current_load + weight <= self.capacity:
            self.current_load += weight
            print(f"[Van {self.plate}] Quick loaded {weight}kg.")
            return True
        print(f"[Van {self.plate}] Not enough space for {weight}kg.")
        return False

    def get_specifications(self) -> str:
        return f"Type: VAN   | Plate: {self.plate} | Cap: {self.capacity}kg | Load: {self.current_load}kg"

    def drive_to(self, location: str) -> None:
        if self.is_running:
            self.location = location
            print(f"[Van {self.plate}] Courier delivery to {location}...")
        else:
            print("Cannot drive, engine is off.")