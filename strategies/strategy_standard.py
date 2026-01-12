from interfaces.i_pricing_strategy import IPricingStrategy

class StandardPricingStrategy(IPricingStrategy):
    def calculate_price(self, distance: float, weight: float) -> float:
        return 10.0 + (distance * 1.5) + (weight * 0.5)

    def get_strategy_name(self) -> str:
        return "Standard Economy"

    def apply_discount(self, base_price: float) -> float:
        return base_price

    def estimate_time(self, distance: float) -> float:
        return distance / 60.0

    def get_currency_code(self) -> str:
        return "UAH"