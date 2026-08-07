from sqladmin import Admin, ModelView

from app.database import engine
from app.models.music import Music
from app.models.author import Author


class MusicAdmin(ModelView, model=Music):
    column_list = [
        Music.id,
        Music.title,
        Music.artist,
        Music.genre,
        Music.summary,
        Music.author_id,
    ]


class AuthorAdmin(ModelView, model=Author):
    column_list = [
        Author.id,
        Author.name,
    ]


def setup_admin(app):
    admin = Admin(app, engine)

    admin.add_view(MusicAdmin)
    admin.add_view(AuthorAdmin)