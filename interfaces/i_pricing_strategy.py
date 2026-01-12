from abc import ABC, abstractmethod

class IPricingStrategy(ABC):
    @abstractmethod
    def calculate_price(self, distance: float, weight: float) -> float: pass
    @abstractmethod
    def get_strategy_name(self) -> str: pass
    @abstractmethod
    def apply_discount(self, base_price: float) -> float: pass
    @abstractmethod
    def estimate_time(self, distance: float) -> float: pass
    @abstractmethod
    def get_currency_code(self) -> str: pass