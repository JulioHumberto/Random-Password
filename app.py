import string
import random

def generate_password(value):
    data = string.punctuation + string.ascii_letters + string.digits
    return ''.join(random.choice(data) for _ in range(value))

characteres = int(input("How many character: "))
print("Password: ", generate_password(characteres))