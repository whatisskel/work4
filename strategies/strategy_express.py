from interfaces.i_pricing_strategy import IPricingStrategy

class ExpressPricingStrategy(IPricingStrategy):
    def calculate_price(self, distance: float, weight: float) -> float:
        return 25.0 + (distance * 2.5) + (weight * 1.0)

    def get_strategy_name(self) -> str:
        return "Express VIP"

    def apply_discount(self, base_price: float) -> float:
        return base_price * 0.95

    def estimate_time(self, distance: float) -> float:
        return distance / 80.0

    def get_currency_code(self) -> str:
        return "UAH"