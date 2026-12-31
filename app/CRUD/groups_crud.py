from sqlalchemy import delete, select

from app.db import SessionLocal
from app.models import GroupNotes, Groups


class GroupsCRUD:
    """Create, read, update and delete groups and their notes in the database."""

    async def create(self, name: str) -> Groups:
        async with SessionLocal() as session:
            group = Groups(name=name)
            session.add(group)
            await session.commit()
            await session.refresh(group)
            return group

    async def get(self, group_id: int) -> Groups | None:
        async with SessionLocal() as session:
            return await session.get(Groups, group_id)

    async def get_by_name(self, name: str) -> Groups | None:
        async with SessionLocal() as session:
            return await session.scalar(select(Groups).where(Groups.name == name))

    async def list_all(self) -> list[Groups]:
        async with SessionLocal() as session:
            result = await session.scalars(select(Groups).order_by(Groups.id))
            return list(result)

    async def update(self, group_id: int, name: str) -> Groups | None:
        async with SessionLocal() as session:
            group = await session.get(Groups, group_id)
            if group is None:
                return None
            group.name = name
            await session.commit()
            await session.refresh(group)
            return group

    async def delete(self, group_id: int) -> bool:
        async with SessionLocal() as session:
            result = await session.execute(delete(Groups).where(Groups.id == group_id))
            await session.commit()
            return result.rowcount > 0

    async def add_note(self, group_id: int, note_id: int) -> None:
        async with SessionLocal() as session:
            session.add(GroupNotes(group_id=group_id, note_id=note_id))
            await session.commit()

    async def remove_note(self, group_id: int, note_id: int) -> bool:
        async with SessionLocal() as session:
            result = await session.execute(
                delete(GroupNotes).where(GroupNotes.group_id == group_id, GroupNotes.note_id == note_id)
            )
            await session.commit()
            return result.rowcount > 0

    async def list_note_ids(self, group_id: int) -> list[int]:
        async with SessionLocal() as session:
            result = await session.scalars(
                select(GroupNotes.note_id).where(GroupNotes.group_id == group_id).order_by(GroupNotes.note_id)
            )
            return list(result)
