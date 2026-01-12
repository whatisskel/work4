class Customer:
    def __init__(self, name: str, phone: str, email: str):
        self.name = name
        self.phone = phone
        self.email = email
        self.loyalty_points = 0
        self.order_history = []

    def add_loyalty_points(self, points: int) -> None:
        self.loyalty_points += points

    def get_contact_info(self) -> str:
        return f"{self.name} <{self.email}>"
        
    def add_order_to_history(self, order_id: str) -> None:
        self.order_history.append(order_id)
        
    def is_vip(self) -> bool:
        return self.loyalty_points > 100