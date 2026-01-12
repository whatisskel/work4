from abc import ABC, abstractmethod

class IDriver(ABC):
    @abstractmethod
    def assign_vehicle(self, vehicle_plate: str) -> None: pass
    @abstractmethod
    def release_vehicle(self) -> None: pass
    @abstractmethod
    def update_status(self, status: str) -> None: pass
    @abstractmethod
    def get_driver_info(self) -> str: pass
    @abstractmethod
    def add_experience(self, years: int) -> None: pass