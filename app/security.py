
"""
from datetime import datetime, timedelta

Word-by-word:
datetime → gives you the current time
timedelta → lets you add or subtract time

Why needed?
JWT tokens must expire
You calculate: now + 30 minutes

👉 Similar to:
Date.now() + 30 * 60 * 1000
"""
from datetime import datetime, timedelta

"""
from jose import jwt

What is jose?
A Python library for JWT (JSON Web Tokens)

What is jwt?
The tool that:
Encodes data into a token

Decodes tokens later
👉 This replaces backend auth sessions.
"""
from jose import jwt

"""
from passlib.context import CryptContext

What is passlib?
A password-security library

What is CryptContext?
A manager for:
Hashing passwords
Verifying passwords
Switching algorithms safely

👉 You NEVER compare passwords directly.
"""
from passlib.context import CryptContext

# Used to sign JWT tokens
SECRET_KEY="SECRET_KEY_CHANGE_LATER"
# The encryption algorithm used for JWT signing
ALGORITHM = "HS256"
# Token expires after 30 minutes
ACCESS_TOKEN_EXPIRE_MINUTES = 30


"""
pwd_context = CryptContext(...)
pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

Breakdown:
schemes=["bcrypt"]
Use bcrypt for password hashing
Industry standard

deprecated="auto"
Allows future algorithm upgrades
Old hashes still verify correctly

👉 Think of this as:
“My app uses bcrypt for passwords.”
"""
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

"""
PASSWORD VERIFICATION FUNCTION
What happens here:
Takes plain password
Hashes it internally
Compares it with stored hash
Returns True or False
"""
def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

"""
TOKEN CREATION FUNCTION
5️⃣ TOKEN CREATION FUNCTION
This is the heart of login authentication.

What is data?
Information you want to store inside token

Usually:
{"sub": user.email}
sub = subject (JWT standard)

Copy the data
to_encode = data.copy()

Why copy?
Prevents modifying original dictionary
Safe coding practice

Create expiration time
expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

Breakdown:
datetime.utcnow() → current UTC time
timedelta(...) → add 30 minutes
Result → expiration timestamp
JWT expects UTC time, not local.

Add expiration to token payload
to_encode.update({"exp": expire})

Now your token contains:
{
  "sub": "user@email.com",
  "exp": 1700000000
}

📌 JWT automatically checks exp when decoding.
Encode JWT token
return jwt.encode(
    to_encode,
    SECRE_KEY,
    algorithm=ALGORITHM
)
"""
def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)