class Validation:
    @staticmethod
    def is_valid_phone(phone):
        return phone.isdigit() and phone.startswith("0") and 8<=len(phone)<=10
    @staticmethod
    def valid_name(name):
        return len(name.strip())>=2


class Validator(Validation):
    pass
