#Without REGEX

import random
import string

uppercase = string.ascii_uppercase
lowercase = string.ascii_lowercase
digits = string.digits
special = "!@#$%&*"

password = []

password.append(random.choice(uppercase))
password.append(random.choice(lowercase))
password.append(random.choice(digits))
password.append(random.choice(digits))
password.append(random.choice(special))

all_chars = uppercase + lowercase + digits + special

while len(password) < 16:
    char = random.choice(all_chars)

    if char not in password:
        password.append(char)

random.shuffle(password)

password = "".join(password)

print("Generated Password:", password)


# With REGEX

import random
import string
import re

pattern = r'^(?=.*[A-Z])(?=.*[a-z])(?=.*\d.*\d)(?=.*[!@#$%&*])[A-Za-z\d!@#$%&*]{16}$'

chars = string.ascii_letters + string.digits + "!@#$%&*"

while True:
    password = ''.join(random.sample(chars, 16))  # ensures no repeating characters

    if re.match(pattern, password):
        print("Generated Password:", password)
        break