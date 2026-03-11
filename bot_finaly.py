from collections import UserDict
from datetime import datetime, timedelta
from unittest import result
import pickle


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

class Name(Field):
    
		pass

class Phone(Field):
    def __init__(self, value):
        self.value = value 
  
  
    
@property
def value(self):
        return self._value
    
@value.setter
def value(self, new_value):
        if len(new_value) == 10 and new_value.isdigit():
            self._value = new_value
        else:
            raise ValueError("Invalid phone")
	

class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []
        self.birthday = None

    def add_phone(self, phone):
        self.phones.append(Phone(phone))
        return "Phone added."

    def remove_phone(self, phone):
        for p in self.phones:
            if p.value == phone:
                self.phones.remove(p)
                return "Phone removed."
            
    def add_birthday(self, birthday):
        self.birthday = Birthday(birthday)
        return "Birthday added."
        
    def show_birthday(self):
        if self.birthday:
            return self.birthday.value.strftime("%d.%m.%Y")
        

    def __str__(self):           
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}, birthday: {self.birthday.value.strftime('%d.%m.%Y') if self.birthday else 'No birthday'}"

    
  

    def edit_phone(self, old_phone, new_phone):
        for p in self.phones:
            if p.value == old_phone:
                p.value = new_phone
                return "Phone updated."
        return "Phone not found."

    

    def find_phone(self, phone):
        for p in self.phones:
            if p.value == phone:
             return p
        return None



class AddressBook(UserDict):
    
    def add_record(self, record):
        self.data[record.name.value] = record


    def find(self, name):
        return self.data.get(name)
    
    def delete(self, name):
        if name in self.data:
            self.data.pop(name)
            return "Contact deleted."
        return "Contact not found."



    def get_upcoming_birthdays(self):
        result = []
        today = datetime.today().date()
        for name, record in self.data.items():
            if record.birthday:
                birthday = record.birthday.value.date()
                birthday_this_year = birthday.replace(year=today.year)
                if birthday_this_year < today:
                    birthday_this_year = birthday_this_year.replace(year=today.year + 1)
                if today <= birthday_this_year <= today + timedelta(days=7):
                    if birthday_this_year.weekday() >= 5:
                     birthday_this_year = birthday_this_year + timedelta(days=2)
                result.append({
                    "name": name,
                    "congratulation_date": birthday_this_year.strftime("%d.%m.%Y")
                })
        return result


class Birthday(Field):
    def __init__(self, value):
        try:
            date = datetime.strptime(value, "%d.%m.%Y")
            super().__init__(date)
        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")
        


def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me name and phone please."
        except KeyError:
            return "Contact not found."
        except IndexError:
            return "Enter user name."
        except Exception as e:
            return f"An error occurred: {e}"
    return inner

def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args


@input_error
def add_contact(args, contacts):
    name, phone = args
    record = Record(name)
    record.add_phone(phone)
    contacts.add_record(record)
    return "Contact added."

@input_error
def change_contact(args, contacts):
    name, phone = args
    
    if name in contacts:
        contacts = contacts[name]
        contacts.edit_phone(contacts.phones[0].value, phone)
        return "Phone is changed."
    else:
        return "Contact not found."
    

@input_error
def show_phone(args, contacts):
    name = args[0]
    if name in contacts:
        return contacts[name]
    else:
        return "Contact not found."
    
@input_error
def add_birthday(args, book):
    name, birthday = args
    record = book.find(name)
    record.add_birthday(birthday)
    return "Birthday added."

@input_error
def show_birthday(args, book):
    name = args[0]
    record = book.find(name)
    return record.show_birthday()

@input_error
def birthdays(args, book):
    return book.get_upcoming_birthdays()

        
def show_all(args, contacts):
    result = ""
    for name, record in contacts.data.items():
        result += f"{record}\n"
    return result



def save_data(book, filename="addressbook.pkl"):
    with open(filename, "wb") as f:
        pickle.dump(book, f)

def load_data(filename="addressbook.pkl"):
    try:
        with open(filename, "rb") as f:
            return pickle.load(f)
    except FileNotFoundError:
        return AddressBook()


def main():
    contacts = load_data()
    print("Welcome to the assistant bot!")
    
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        commands = {
            "add": add_contact,
            "change": change_contact,
            "phone": show_phone,
            "all": show_all,
            "add-birthday": add_birthday, 
            "show-birthday": show_birthday,   
            "birthdays": birthdays}
        
        if command in ["close", "exit"]:
            save_data(contacts)  
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command in commands:
            print(commands[command](args, contacts))
        else:
            print("Invalid command.")


        
        

if __name__ == "__main__":
    main()



