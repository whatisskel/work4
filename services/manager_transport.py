from typing import List
from interfaces.i_order_repository import IOrderRepository
from interfaces.i_pricing_strategy import IPricingStrategy
from interfaces.i_notification_service import INotificationService
from interfaces.i_vehicle import IVehicle
from models.order import Order
from models.customer import Customer

class TransportManager:
    def __init__(self, 
                 repo: IOrderRepository, 
                 notifier: INotificationService,
                 logistics_service):
        self.repo = repo
        self.notifier = notifier
        self.logistics = logistics_service
        self.vehicles: List[IVehicle] = []

    def add_vehicle(self, vehicle: IVehicle):
        self.vehicles.append(vehicle)

    def create_order(self, customer: Customer, origin: str, dest: str, weight: float, strategy: IPricingStrategy) -> Order:
        if not self.logistics.validate_route(origin, dest):
            raise ValueError("Invalid route")

        order = Order(customer, origin, dest, weight)
        dist = self.logistics.get_distance(origin, dest)
        price = strategy.calculate_price(dist, weight)
        order.set_price(price)
        
        self.repo.save(order)
        self.notifier.send_notification(customer.email, f"Order {order.id} created. Price: {price:.2f}")
        return order

    def process_order(self, order_id: str):
        order = self.repo.get_by_id(order_id)
        if not order:
            print("Order not found")
            return

        assigned = False
        for v in self.vehicles:
            if v.load_cargo(order.weight):
                v.start_engine()
                v.drive_to(order.destination)
                v.stop_engine()
                
                order.assign_vehicle(v)
                order.set_status("Delivered")
                self.repo.update_status(order_id, "Delivered")
                self.notifier.send_notification(order.customer.email, f"Order {order.id} delivered by {v.plate}")
                assigned = True
                break
        
        if not assigned:
            self.notifier.log_event("Error", f"No vehicle available for order {order_id}")

    def list_orders(self):
        orders = self.repo.get_all()
        for o in orders:
            print(o.get_summary())