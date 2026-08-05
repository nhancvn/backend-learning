from fastapi import APIRouter
from app.schemas.music import MusicCreate
router = APIRouter()
music_list = [
    {
        "id": 1,
        "title": "Lemon",
        "artist": "Kenshi Yonezu",
        "genre": "J-Pop"
    },
    {
        "id": 2,
        "title": "Pretender",
        "artist": "Official HIGE DANDism",
        "genre": "J-Pop"
    }

]

@router.get("/api/music")
def get_music():
    return music_list

@router.get("/api/music/{music_id}")
def get_music_by_id(music_id: int):
    for music in music_list:
        if music["id"] == music_id:
            return music
        
    return {
        "message": "Music not found"
    }

@router.post("/api/music")
def create_music(music: MusicCreate):

    new_music = {
        "id": len(music_list) + 1,
        "title": music.title,
        "artist": music.artist,
        "genre": music.genre
    }

    music_list.append(new_music)

    return new_music

@router.delete("/api/music/{music_id}")
def delete_music(music_id: int):

    for music in music_list:
        if music["id"] == music_id:
            music_list.remove(music)

            return {
                "message": "Delete successfully"
            }

    return {
        "message": "Music not found"
    }

@router.put("/api/music/{music_id}")
def update_music(music_id: int, music: MusicCreate):

    for item in music_list:
        if item["id"] == music_id:

            item["title"] = music.title
            item["artist"] = music.artist
            item["genre"] = music.genre

            return item

    return {
        "message": "Music not found"
    }