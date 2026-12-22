from models.person import Person

class Passenger(Person):
    def __init__(self,passenger_id,name,phone):
        super().__init__(name,phone)
        self.passenger_id=passenger_id

    def describe(self):
        return f"[{self.passenger_id}] {self.name} - {self.phone}"
    
    def to_dict(self):
        return {"passenger_id":self.passenger_id,"passenger_name":self.name,"passenger_phone":self.phone}

    @classmethod

    def from_dict(cls,data):
        return cls(
            data["passenger_id"],
            data["passenger_name"],
            data["passenger_phone"],
        )

    
    

