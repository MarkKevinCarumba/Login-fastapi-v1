
"""
passlib.context → passlib is a Python library for password hashing, widely used in web development for secure password storage.
CryptContext → A class in passlib that lets you manage password hashing schemes (like bcrypt, argon2, etc.) and verify passwords consistently.
"""
from passlib.context import CryptContext

"""
Explanation:
    pwd_context → This is the variable name we are assigning our hashing tool to.
    CryptContext(...) → Creates a password hashing context.
    schemes=["bcrypt"] → This tells passlib to use bcrypt algorithm for hashing passwords.
    bcrypt is strong, slow enough to prevent brute-force attacks, and widely supported.
    deprecated="auto" → This automatically marks old hashing schemes as deprecated if they are insecure. Right now it’s not too important but it’s good practice.

✅ Purpose: pwd_context now acts as our hashing tool. We can use it to hash passwords or verify hashed passwords.
"""
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


"""
Explanation:
    def hash_password(password: str): → This defines a function called hash_password.
    password: str → This is type hinting, it means password must be a string.
    return pwd_context.hash(password) → This calls the hash method of pwd_context to convert the plain password into a hashed password.
        Example: "demo123" → $2b$12$... (hashed string)

✅ Purpose: Every time you need to store a password, you call hash_password("plain_password") and save the hash, not the plain text.
"""
def hash_password(password: str):
    return pwd_context.hash(password)


fake_users_db = [
    {
        "id": 1,
        "email": "user1@test.com",
        "password": hash_password("password123"),
    },
    {
        "id": 2,
        "email": "user2@test.com",
        "password": hash_password("password123"),
    },
    {
        "id": 3,
        "email": "user3@test.com",
        "password": hash_password("password123"),
    },
    {
        "id": 4,
        "email": "admin@test.com",
        "password": hash_password("admin123"),
    },
    {
        "id": 5,
        "email": "demo@test.com",
        "password": hash_password("demo123"),
    },
]