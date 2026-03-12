import re

def main():
    full_name = get_full_name()
    print()
    password = get_password()
    print()    
    email = valid_email()
    print()
    phone = get_phone_number()
    print()
    zipcode = get_zipcode()
    print()
    first_name = get_first_name(full_name)   
    print("Hi " + first_name + ", thanks for creating an account.")     
    print(f"We'll text your confirmation code to this number: {phone}")
    print(f"ZIP code on file: {zipcode}")
    
def get_full_name():
    while True:
        name = input("Enter full name:       ").strip()
        if " " in name:
            return name
        else:
            print("You must enter your full name.")
    
def get_first_name(full_name):
    index1 = full_name.find(" ")
    first_name = full_name[:index1]
    return first_name

def valid_email():
    email_pattern = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
    while True:
        email = input("Enter email address:   ").strip()
        if email_pattern.fullmatch(email):
            return email
        else:
            print("Please enter a valid email address.")

def get_phone_number():
    while True:
        phone_input = input("Enter phone number:    ").strip()
        phone = normalize_phone_number(phone_input)
        if phone:
            return phone
        else:
            print("Please enter a valid phone number (10 digits, with optional +1 country code).")


def normalize_phone_number(phone_input):
    digits_only = "".join(char for char in phone_input if char.isdigit())
    if len(digits_only) == 11 and digits_only.startswith("1"):
        digits_only = digits_only[1:]
    if len(digits_only) == 10:
        return f"({digits_only[:3]}) {digits_only[3:6]}-{digits_only[6:]}"
    return None

def get_zipcode():
    while True:
        zipcode = input("Enter zipcode:         ").strip()
        zipcode = re.sub(r"[—–−]", "-", zipcode)
        if re.fullmatch(r"\d{5}", zipcode):
            return zipcode
        if re.fullmatch(r"\d{9}", zipcode):
            return zipcode
        if re.fullmatch(r"\d{5}-\d{4}", zipcode):
            return zipcode.replace("-", "")
        else:
            print("Please enter a valid US ZIP code (5 digits, 9 digits, or ZIP+4).")

    
def get_password():
    while True:
        digit = False
        cap_letter = False
        password = input("Enter password:        ").strip()
        for char in password:
            if char.isdigit():
                digit = True
            elif char.isupper():
                cap_letter = True
        if digit == False or cap_letter == False or len(password) < 8:
            print("Password must be 8 characters or more \n" +
                  "with at least one digit and one uppercase letter.")
        else:
            return password
        
if __name__ == "__main__":
    main()
