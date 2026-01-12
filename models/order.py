import uuid
from typing import Any

class Order:
    def __init__(self, customer, origin: str, destination: str, weight: float):
        self.id = str(uuid.uuid4())[:8]
        self.customer = customer
        self.origin = origin
        self.destination = destination
        self.weight = weight
        self.status = "Created"
        self.price = 0.0
        self.assigned_vehicle = None

    def set_price(self, price: float) -> None:
        self.price = price

    def set_status(self, status: str) -> None:
        self.status = status
        
    def assign_vehicle(self, vehicle) -> None:
        self.assigned_vehicle = vehicle
        
    def get_summary(self) -> str:
        v_info = self.assigned_vehicle.plate if self.assigned_vehicle else "None"
        return (f"Order #{self.id} | Customer: {self.customer.name} | "
                f"Route: {self.origin}->{self.destination} | "
                f"Price: {self.price:.2f} | Status: {self.status} | Vehicle: {v_info}")