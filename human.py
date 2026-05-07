class Human:

    def __init__(self):
        self.__name = input("Enter name: ")
        self.__id = input("Enter ID: ")
        self.__gender = input("Enter gender: ")
        self.__phone = input("Enter phone number: ")

    
    def get_name(self):
        return self.__name

    def get_id(self):
        return self.__id

    def get_gender(self):
        return self.__gender

    def get_phone(self):
        return self.__phone

    
    def set_phone(self, new_phone):
        self.__phone = new_phone

    # Common method to display information
    def display_info(self):
        print(f"Name: {self.__name}")
        print(f"ID: {self.__id}")
        print(f"Gender: {self.__gender}")
        print(f"Phone: {self.__phone}")

