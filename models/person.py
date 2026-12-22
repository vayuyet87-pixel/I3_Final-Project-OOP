from abc import ABC,abstractmethod
from utils.exceptions import InvalidInputError
from utils.validators import Validator

class Person(ABC):
    def __init__(self,name,phone):
        self.name=name
        self.phone=phone
    @property
    def name(self):
        return self._name
    @name.setter
    def name(self,value):
        if not Validator.valid_name(value):
            raise InvalidInputError(f"name {value} is invalid!")
        self._name=value.strip()
    @property
    def phone(self):
        return self._phone
    @phone.setter
    def phone(self,value):
        if not Validator.is_valid_phone(value):
            raise InvalidInputError(f"number {value} is not a phone number!")
        self._phone=value
    @abstractmethod
    def describe(self):
        pass 
