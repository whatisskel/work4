from interfaces.i_driver import IDriver

class Driver(IDriver):
    def __init__(self, name: str, license_category: str):
        self.name = name
        self.category = license_category
        self.assigned_vehicle = None
        self.status = "Available"
        self.experience_years = 2

    def assign_vehicle(self, vehicle_plate: str) -> None:
        self.assigned_vehicle = vehicle_plate
        self.status = "Working"
        print(f"Driver {self.name} assigned to {vehicle_plate}")

    def release_vehicle(self) -> None:
        print(f"Driver {self.name} released vehicle {self.assigned_vehicle}")
        self.assigned_vehicle = None
        self.status = "Available"

    def update_status(self, status: str) -> None:
        self.status = status

    def get_driver_info(self) -> str:
        return f"Driver: {self.name} | Cat: {self.category} | Exp: {self.experience_years}y | Status: {self.status}"

    def add_experience(self, years: int) -> None:
        self.experience_years += years