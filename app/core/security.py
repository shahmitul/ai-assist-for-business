from fastapi import Depends, HTTPException, Security, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from typing import Optional
import jwt # PyJWT

# Security scheme for the "Authorize" button in Swagger UI
security = HTTPBearer()

# In a real app, these would be in your .env
SECRET_KEY = "your-super-secret-key-change-this"
ALGORITHM = "HS256"

async def get_current_user_id(credentials: HTTPAuthorizationCredentials = Security(security)) -> str:
    """
    Dependency that validates the JWT and returns the user_id (tenant_id).
    This user_id is then used as the namespace in Pinecone.
    """
    token = credentials.credentials
    
    # --- MOCK BYPASS FOR INITIAL DEVELOPMENT ---
    # If you send 'test-agent-123' as the token, it will act as that user.
    if token.startswith("test-agent"):
        return token
    # --------------------------------------------

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub") # 'sub' is the standard field for user ID
        if user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token missing subject (user_id)",
            )
        return user_id
    except jwt.PyJWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
        )

def create_access_token(data: dict):
    """Utility to create a token for testing."""
    to_encode = data.copy()
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)