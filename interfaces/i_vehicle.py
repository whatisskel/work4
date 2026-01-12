from abc import ABC, abstractmethod

class IVehicle(ABC):
    @abstractmethod
    def start_engine(self) -> None: pass
    @abstractmethod
    def stop_engine(self) -> None: pass
    @abstractmethod
    def load_cargo(self, weight: float) -> bool: pass
    @abstractmethod
    def get_specifications(self) -> str: pass
    @abstractmethod
    def drive_to(self, location: str) -> None: pass