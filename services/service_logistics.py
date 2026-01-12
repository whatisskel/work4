class LogisticsService:
    def get_distance(self, origin: str, destination: str) -> float:
        # Імітація дистанції
        return (len(origin) + len(destination)) * 10.0
        
    def validate_route(self, origin: str, destination: str) -> bool:
        return origin != destination