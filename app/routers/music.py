from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.music import Music
from app.schemas.music import MusicCreate
router = APIRouter()

@router.get("/api/music")
def get_music(db: Session = Depends(get_db)):
    return db.query(Music).all()

@router.get("/api/music/{music_id}")
def get_music_by_id(
    music_id: int,
    db: Session = Depends(get_db)
):
    music = db.query(Music).filter(Music.id == music_id).first()

    if music:
        return music

    return {
        "message": "Music not found"
    }
@router.post("/api/music")
def create_music(
    music: MusicCreate,
    db: Session = Depends(get_db)
):

    new_music = Music(
        title = music.title,
        artist = music.artist,
        genre = music.genre
    )

    db.add(new_music)
    db.commit()
    db.refresh(new_music)

    return new_music

@router.delete("/api/music/{music_id}")
def delete_music(
    music_id: int,
    db: Session = Depends(get_db)
):

    music = db.query(Music).filter(Music.id == music_id).first()

    if music is None:
        return {
            "message": "Music not found"
        }

    db.delete(music)
    db.commit()

    return {
        "message": "Delete successfully"
    }

@router.put("/api/music/{music_id}")
def update_music(
    music_id: int,
    music: MusicCreate,
    db: Session = Depends(get_db)
):

    update_music = db.query(Music).filter(Music.id == music_id).first()

    if update_music is None:
        return {
            "message": "Music not found"
        }

    update_music.title = music.title
    update_music.artist = music.artist
    update_music.genre = music.genre

    db.commit()
    db.refresh(update_music)

    return update_music