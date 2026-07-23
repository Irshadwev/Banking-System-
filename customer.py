class Customer:

    def __init__(self, id, name, contact_number):
        self.id = id
        self.name = name 
        self.contact_number = contact_number

    @property
    def id(self):
        return self._id
    
    @id.setter
    def id(self, value):
        if not isinstance(value, int) or value <= 0:
            raise ValueError("Invalid id!")
        else:
            self._id = value

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Invalid Name!")
        else:
            self._name = value

    @property
    def contact_number(self):
        return self._contact_number
    
    @contact_number.setter
    def contact_number(self, value):
        if not isinstance(value, str) or len(value) > 13 or not value.startswith("+92"):
            raise ValueError("Invalid contact_number!")
        else:
            self._contact_number = value

    def customer_info(self):
        return (f"ID: {self._id}"
                f"\tName: {self._name}"
                f"\nContact Number: {self._contact_number}")