from sqlalchemy import ForeignKey, PrimaryKeyConstraint, String , Text 
from sqlalchemy.orm import DeclarativeBase , Mapped , mapped_column


class Base(DeclarativeBase):
    pass


class Note(Base):
    __tablename__ = "notes"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(225))
    content: Mapped[str|None] = mapped_column(Text)
    views: Mapped[int] = mapped_column(server_default="0")
    likes: Mapped[int] = mapped_column(server_default="0")



class Groups(Base):
    __tablename__ = "groups" 

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))


class GroupNotes(Base):
    __tablename__ = "group_notes"
    __table_args__ = (PrimaryKeyConstraint("group_id", "note_id"),)

    group_id: Mapped[int] = mapped_column(ForeignKey("groups.id", ondelete="CASCADE"))
    note_id: Mapped[int] = mapped_column(ForeignKey("notes.id", ondelete="CASCADE"))