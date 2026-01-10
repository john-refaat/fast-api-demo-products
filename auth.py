from datetime import datetime, timedelta
from typing import Optional

import bcrypt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt

from dependencies import get_user_repository
from models import User
from repository import UserRepository

# Configuration
SECRET_KEY = "your-secret-key-change-this-in-production"  # Change this!
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Password hashing
def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Check if password matches hash"""
    try:
        # bcrypt requires bytes, so we encode the strings
        return bcrypt.checkpw(
            plain_password.encode('utf-8'),
            hashed_password.encode('utf-8')
        )
    except Exception:
        return False

def get_password_hash(password: str) -> str:
    """Hash a password"""
    # Generate a salt and hash the password
    pwd_bytes = password.encode('utf-8')
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(pwd_bytes, salt)
    return hashed.decode('utf-8')
# Token scheme
security = HTTPBearer()

# Simple in-memory user storage (replace with database in production)
# fake_users_db = {
#     "admin": {
#         "username": "admin",
#         "hashed_password": get_password_hash("admin123"),  # Password: admin123
#     }
# }


def load_users(repo: UserRepository):
    count = repo.count()
    print(f"Users table contains {count} records.")
    if count == 0:
        repo.add("admin", get_password_hash("admin123"))
        print("Added admin user")


async def get_auth_service(repo: UserRepository = Depends(get_user_repository)):
    return AuthService(repo)


class AuthService:
    def __init__(self, repository):
        print("Initializing AuthService...")
        self.repository = repository

    def authenticate_user(self, username: str, password: str):
        """Verify username and password"""
        user = self.repository.find_by_username(username)
        if not user:
            return False
        if not verify_password(password, user.hashed_password):
            return False
        return User(id = user.id, username=user.username, hashed_password=user.hashed_password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """Create a JWT token"""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security),
                     repository: UserRepository = Depends(get_user_repository)):
    """Validate token and return current user"""
    token = credentials.credentials
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    #user = fake_users_db.get(username)
    user = repository.find_by_username(username)
    if user is None:
        raise credentials_exception
    return User(id = user.id, username=user.username, hashed_password=user.hashed_password)
