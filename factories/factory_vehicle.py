from models.vehicle_truck import Truck
from models.vehicle_van import Van
from interfaces.i_vehicle import IVehicle

class VehicleFactory:
    @staticmethod
    def create_vehicle(v_type: str, plate: str, capacity: float) -> IVehicle:
        if v_type.lower() == "truck":
            return Truck(plate, capacity)
        elif v_type.lower() == "van":
            return Van(plate, capacity)
        else:
            raise ValueError(f"Unknown vehicle type: {v_type}")