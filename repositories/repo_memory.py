from interfaces.i_order_repository import IOrderRepository
from typing import List, Any

class InMemoryOrderRepository(IOrderRepository):
    def __init__(self):
        self._db = {}

    def save(self, order: Any) -> None:
        self._db[order.id] = order
        print(f"[DB] Order {order.id} saved.")

    def get_by_id(self, order_id: str) -> Any:
        return self._db.get(order_id)

    def get_all(self) -> List[Any]:
        return list(self._db.values())

    def delete(self, order_id: str) -> bool:
        if order_id in self._db:
            del self._db[order_id]
            return True
        return False
        
    def update_status(self, order_id: str, status: str) -> None:
        if order_id in self._db:
            self._db[order_id].set_status(status)