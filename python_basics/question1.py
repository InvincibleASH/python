import re

def validate_ip(ip):
    parts = ip.split(".")

    if len(parts) != 4:
        return "Invalid IP: IPv4 address must contain 4 octets separated by '.'"

    for part in parts:
        if not part.isdigit():
            return "Invalid IP: Each octet must contain only numbers"

        num = int(part)
        if num < 0 or num > 255:
            return "Invalid IP: Each octet must be between 0 and 255"

    return "Valid IPv4 address"

def validate_email(email):
    if "@gmail.com" not in email:
        return "Invalid Email: Email must contain '@gmail.com'"

    pattern = r'^[a-z0-9._%+-]+@gmail\.com$'

    if not re.match(pattern, email):
        return ("Invalid Email: Username must contain only lowercase letters, "
                "numbers, and allowed symbols (._%+-)")

    return "Valid Gmail address"

ip = input("Enter an IPv4 address: ")
email = input("Enter a Gmail address: ")

print(validate_ip(ip))
print(validate_email(email))