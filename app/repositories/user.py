from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User

class UserDB:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def db_register(self, username, email, phone, hash_password):
        reg = User(username=username, email=email, phone=phone, password=hash_password)
        self.db.add(reg)
        await self.db.commit()
        await self.db.refresh(reg)
        return reg


    async def db_search_user_username(self, username):
        search_user = select(User).where(User.username == username)
        execute_user = await self.db.execute(search_user)
        return execute_user.scalar_one_or_none()

    async def db_search_user_email(self, email):
        search_user = select(User).where(User.email == email)
        execute_user = await self.db.execute(search_user)
        return execute_user.scalar_one_or_none()


    async def db_login(self, email):
        login = select(User).where(User.email == email)
        execute_user = await self.db.execute(login)
        return execute_user.scalar_one_or_none()

    async def db_get_user_by_id(self, user_id):
        user = await self.db.get(User, user_id)
        return user