from app.CRUD.groups_crud import GroupsCRUD
from app.service.note_service import Note


class Group:
    """A topic category that collects note ids, saved in the database."""

    def __init__(self, notes=None):
        self.crud = GroupsCRUD()
        # Pass in an existing Note so the group can see the same notes.
        self.notes = notes if notes is not None else Note()

    async def create(self, name):
        name = await self._check_name(name)
        group = await self.crud.create(name)
        return group.id

    async def get(self, group_id):
        group = await self.crud.get(group_id)
        if group is None:
            raise KeyError("Group not found.")
        return group

    async def edit(self, group_id, name):
        await self.get(group_id)
        name = await self._check_name(name, group_id)
        return await self.crud.update(group_id, name)

    async def add_note(self, group_id, note_id):
        await self.get(group_id)
        await self.notes.get(note_id)  # raises KeyError if the note does not exist
        if note_id in await self.crud.list_note_ids(group_id):
            raise ValueError("Note is already in this group.")
        await self.crud.add_note(group_id, note_id)
        return await self.get(group_id)

    async def remove_note(self, group_id, note_id):
        await self.get(group_id)
        if not await self.crud.remove_note(group_id, note_id):
            raise ValueError("Note is not in this group.")
        return await self.get(group_id)

    async def note_ids(self, group_id):
        await self.get(group_id)
        return await self.crud.list_note_ids(group_id)

    async def delete(self, group_id):
        await self.get(group_id)
        await self.crud.delete(group_id)

    async def list_all(self):
        return await self.crud.list_all()

    async def _check_name(self, name, group_id=None):
        """Strip and validate a name, and make sure it is not used by another group."""
        name = name.strip()
        if not name or len(name) > 50:
            raise ValueError("Name is required and must be 1-50 characters.")
        existing = await self.crud.get_by_name(name)
        if existing is not None and existing.id != group_id:
            raise ValueError("Group name already exists.")
        return name