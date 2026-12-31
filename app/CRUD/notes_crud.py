from sqlalchemy import delete, select, update

from app.db import SessionLocal
from app.models import Note


class NotesCRUD:
    """Create, read, update and delete notes in the database."""

    async def create(self, title: str, content: str | None = None) -> Note:
        async with SessionLocal() as session:
            note = Note(title=title, content=content)
            session.add(note)
            await session.commit()
            await session.refresh(note)
            return note

    async def get(self, note_id: int) -> Note | None:
        async with SessionLocal() as session:
            return await session.get(Note, note_id)

    async def list_all(self) -> list[Note]:
        async with SessionLocal() as session:
            result = await session.scalars(select(Note).order_by(Note.id))
            return list(result)

    async def update(self, note_id: int, title: str | None = None, content: str | None = None) -> Note | None:
        async with SessionLocal() as session:
            note = await session.get(Note, note_id)
            if note is None:
                return None
            if title is not None:
                note.title = title
            if content is not None:
                note.content = content
            await session.commit()
            await session.refresh(note)
            return note

    async def increment_views(self, note_id: int) -> Note | None:
        return await self._increment(note_id, "views")

    async def increment_likes(self, note_id: int) -> Note | None:
        return await self._increment(note_id, "likes")

    async def delete(self, note_id: int) -> bool:
        async with SessionLocal() as session:
            result = await session.execute(delete(Note).where(Note.id == note_id))
            await session.commit()
            return result.rowcount > 0

    async def _increment(self, note_id: int, field: str) -> Note | None:
        async with SessionLocal() as session:
            stmt = update(Note).where(Note.id == note_id).values({field: getattr(Note, field) + 1})
            await session.execute(stmt)
            await session.commit()
        return await self.get(note_id)

note_crud= NotesCRUD
note_crud.create("my first note", "how to create crud class")