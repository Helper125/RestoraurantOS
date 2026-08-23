from sqlalchemy import select, String
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.table import Table, Reservation

class TableDB:
    def __init__(self, db: AsyncSession):
        self.db = db


    async def db_search_number_table(self, number):
            search = select(Table).where(Table.number == number)
            result = await self.db.execute(search)
            return result.scalar_one_or_none()
    
    async def db_create_table(self, number, seats, status):
        search_number = await self.db_search_number_table(number)
        if search_number is not None:
            return "Sorry but this number is exists"
        
        table = Table(number=number, seats=seats, status=status)
        self.db.add(table)
        await self.db.commit()
        await self.db.refresh(table)
        return table

    async def db_update_table(self, table_id, number, seats, status):
        edit = select(Table).where(Table.id == table_id)
        table = await self.db.scalar(edit)
        if not None and not table.number == number:
            table.number = number

        if not None and not table.seats == seats:
            table.seats = seats

        if not None and not table.status == status:
            table.status = status

        await self.db.commit()
        await self.db.refresh(table)

    async def db_delete_table(self, table_id):
        delete = select(Table).where(Table.id == table_id)
        table = await self.db.scalar(delete)

        await self.db.delete(table)
        await self.db.commit()