import hashlib
import secrets
import string

PASSWORD_LENGTH = 10
NUMBER_OF_HASHES = 10


def generate_numeric_password(length):
    return "".join(secrets.choice(string.digits) for _ in range(length))


def md5_digest(password):
    return hashlib.md5(password.encode("ascii"), usedforsecurity=False).hexdigest()


for _ in range(NUMBER_OF_HASHES):
    password = generate_numeric_password(PASSWORD_LENGTH)
    print(md5_digest(password))