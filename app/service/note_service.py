from app.CRUD.notes_crud import NotesCRUD


class Note:
    """A note with view and like counters, saved in the database."""

    def __init__(self):
        self.crud = NotesCRUD()

    async def create(self, title, content=""):
        title = self._check_title(title)
        note = await self.crud.create(title, content)
        return note.id

    async def get(self, note_id):
        note = await self.crud.get(note_id)
        if note is None:
            raise KeyError("Note not found.")
        return note

    async def open(self, note_id):
        await self.get(note_id)
        return await self.crud.increment_views(note_id)

    async def edit(self, note_id, title, content):
        await self.get(note_id)
        return await self.crud.update(note_id, title=title.strip() or None, content=content)

    async def like(self, note_id):
        await self.get(note_id)
        return await self.crud.increment_likes(note_id)

    async def delete(self, note_id):
        await self.get(note_id)
        await self.crud.delete(note_id)

    async def list_all(self):
        return await self.crud.list_all()

    def _check_title(self, title):
        title = title.strip()
        if not title or len(title) > 100:
            raise ValueError("Title is required and must be 1-100 characters.")
        return title
