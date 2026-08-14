from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User
from app.models.role import Role

class UserDB:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def db_register(self, username, email, phone, hash_password):
        reg = User(username=username, email=email, phone=phone, password=hash_password)
        self.db.add(reg)
        await self.db.commit()
        await self.db.refresh(reg)
        return reg


def add_role(db: AsyncSession):
    role = Role(title="User")
    db.add(role)
    db.commit()