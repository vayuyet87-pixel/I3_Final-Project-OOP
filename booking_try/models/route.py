from utils.exceptions import InvalidInputError

class Route:
    def __init__(self,route_id,origin,destination,distance_km,base_price):
        if origin.strip().lower()==destination.strip().lower():
            raise InvalidInputError("Origin and Destination nust be difference!")
        if distance_km <=0 or base_price<=0:
            raise InvalidInputError("Distance and price must be postive!")
        self.route_id=route_id
        self.origin=origin
        self.destination=destination
        self.distance_km=distance_km
        self.base_price=base_price
    def __str__(self):
        return f"{self.origin}->{self.destination} ({self.distance_km},{self.base_price})"

    def to_dict(self):
        return {"route_id": self.route_id,"origin":self.origin,
                "destination":self.destination,"distance_km":self.distance_km,
                "base_price":self.base_price}

    @classmethod
    def from_dict(cls,data):
        return cls(data["route_id"],data["origin"],
                   data["destination"],float(data["distance_km"]),
                   float(data["base_price"]))

    
