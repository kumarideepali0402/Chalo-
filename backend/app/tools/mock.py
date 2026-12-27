async def search_flights(destination: str) -> list[dict]:
    """Search flight options to a destination. Prices are per person, one way, in INR."""
    return [
        {"airline": "IndiGo", "destination": destination, "price": 4500, "departure": "06:15"},
        {"airline": "Air India", "destination": destination, "price": 6200, "departure": "13:40"},
        {"airline": "Vistara", "destination": destination, "price": 9800, "departure": "18:05"},
    ]


async def search_hotels(destination: str) -> list[dict]:
    """Search places to stay in a destination. Prices are per room per night, in INR."""
    return [
        {"name": "Backpacker Hostel", "destination": destination, "price_per_night": 600, "rating": 3.9},
        {"name": "City Comfort Inn", "destination": destination, "price_per_night": 2200, "rating": 4.2},
        {"name": "Grand Palace Resort", "destination": destination, "price_per_night": 7500, "rating": 4.7},
    ]


async def search_activities(destination: str) -> list[dict]:
    """Search things to do and places to eat in a destination. Costs are per person, in INR."""
    return [
        {"name": "Old town walking tour", "destination": destination, "cost": 0, "type": "sightseeing"},
        {"name": "Local food trail", "destination": destination, "cost": 800, "type": "food"},
        {"name": "Guided adventure day trip", "destination": destination, "cost": 3500, "type": "adventure"},
    ]


