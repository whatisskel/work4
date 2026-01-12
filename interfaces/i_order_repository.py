from abc import ABC, abstractmethod
from typing import List, Any

class IOrderRepository(ABC):
    @abstractmethod
    def save(self, order: Any) -> None: pass
    @abstractmethod
    def get_by_id(self, order_id: str) -> Any: pass
    @abstractmethod
    def get_all(self) -> List[Any]: pass
    @abstractmethod
    def delete(self, order_id: str) -> bool: pass
    @abstractmethod
    def update_status(self, order_id: str, status: str) -> None: pass