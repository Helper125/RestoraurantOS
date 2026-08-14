import jwt
from datetime import datetime, timedelta, timezone
from app.core.config import settings
from app.repositories.user import UserDB

def create_access_token(user_id):
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)

    payload = {
        "sub": str(user_id),
        "exp": expire
    }
    token = jwt.encode(payload, settings.JWT_SECRET_KEY, settings.ALGORITHM)
    return token


def decode_access_token(jwt_token: str):
    payload = jwt.decode(jwt_token, settings.JWT_SECRET_KEY, settings.ALGORITHM)
    return payload


async def get_current_user(token, session):
    user_token = decode_access_token(token)
    user_id = int(user_token.get("sub"))
    user = await UserDB(session).db_get_user_by_id(user_id)
    return user