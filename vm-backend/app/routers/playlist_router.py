from fastapi import APIRouter, HTTPException, Query, Request
from app.dependencies import DatabaseSession, AuthorizedUser
from app.dtos.mood_entry_dto import MoodEntryRequest
from app.models.songs import Songs
from app.models.playlist import Playlist
from app.dtos.playlist_dto import GeneratedPlaylist, PlaylistUpdateRequest
from sqlmodel import select
from sqlalchemy.orm import selectinload
from app.services.openai_service import generate_playlist_with_OpenAI
from app.services.youtube_service import search_youtube_video
from app.services.rate_limiter_service import limiter


router = APIRouter(
    prefix="/playlist",
    tags=["Playlist"]
)

@router.post("/generate-playlist")
@limiter.limit("3/20 seconds")
async def generate_playlist(request: Request, mood_data: MoodEntryRequest): 
    #Validate the mood values in the request.
    try:
        playlist = await generate_playlist_with_OpenAI(mood_data)
        for song in playlist.songs:
            #Search for the song on YouTube and retrieve its video ID, description, thumbnail URL, and duration.
            video_data = await search_youtube_video(f"{song.title} by {song.artist}")
            song.description = video_data['description']
            song.youtube_url = video_data['youtube_url']
            song.thumbnail_url = video_data['thumbnail_url']
            song.duration = video_data['duration']
        return playlist
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to generate playlist: {str(e)}")

 
@router.post("/generate-personalised-playlist")
@limiter.limit("3/20 seconds")
async def generate_personalised_playlist(request: Request, mood_data: MoodEntryRequest, db: DatabaseSession, user: AuthorizedUser):
    saved_playlists_query = (
        select(Playlist)
        .where(Playlist.user_id == user.id)
        .options(selectinload(Playlist.songs))
        .order_by(Playlist.created_at.desc())
        .limit(5)  
    )
    result = await db.exec(saved_playlists_query)
    saved_playlists = result.all() 
    
    # Convert the saved songs to a string format for OpenAI input.
    saved_songs_str = ""
    for playlist in saved_playlists:
        for song in playlist.songs:
            saved_songs_str += f"{song.title} by {song.artist}\n"

    #Validate the mood values in the request.
    try: 
        playlist = await generate_playlist_with_OpenAI(mood_data, saved_songs_str)
        for song in playlist.songs:
            #Search for the song on YouTube and retrieve its video ID, description, thumbnail URL, and duration.
            video_data = await search_youtube_video(f"{song.title} by {song.artist}")
            song.description = video_data['description']
            song.youtube_url = video_data['youtube_url']
            song.thumbnail_url = video_data['thumbnail_url']
            song.duration = video_data['duration']
        return playlist
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to generate playlist: {str(e)}")
    

@router.get("/get-playlists/")
async def get_playlists(db: DatabaseSession, user: AuthorizedUser, sort: str = Query(default="newest"), search: str | None = Query(default=None)):
    query = select(Playlist).where(Playlist.user_id == user.id)

    if search:
        search = f"%{search.strip()}%"
        query = query.where(Playlist.name.ilike(search))
    
    result = await db.exec(query) 
    playlists = result.all()
    
    if sort == "oldest":
        playlists = sorted(playlists, key=lambda x: x.created_at)
    elif sort == "newest":
        playlists = sorted(playlists, key=lambda x: x.created_at, reverse=True)
    
    return playlists

    
@router.post("/save-playlist")
async def save_playlist(playlist: GeneratedPlaylist, db: DatabaseSession, user: AuthorizedUser):
    new_playlist = Playlist(
        name=playlist.name,
        description=playlist.description,
        user_id=user.id
    )
    
    db.add(new_playlist)
    
    #Flush the session to get the new playlist ID before adding songs.
    await db.flush()

    if new_playlist.id is None:
        raise HTTPException(status_code=400, detail="Failed to create playlist.")
    
    for song in playlist.songs:
        new_song = Songs(
            title=song.title,
            description=song.description,
            artist=song.artist,
            duration=song.duration,
            youtube_url=song.youtube_url,
            thumbnail_url=song.thumbnail_url,
            playlist_id=new_playlist.id
        )
        db.add(new_song)
    
    await db.commit()
    await db.refresh(new_playlist)
    return new_playlist


@router.put("/update-playlist/{playlist_id}")
async def update_playlist(playlist_id: int, playlist: PlaylistUpdateRequest, db: DatabaseSession, user: AuthorizedUser):
    query = select(Playlist).where(
        Playlist.id == playlist_id, 
        Playlist.user_id == user.id)
    
    result = await db.exec(query)
    existing_playlist = result.first()
    if not existing_playlist:
        raise HTTPException(status_code=404, detail="Playlist not found.")

    # Update the playlist's name and description
    existing_playlist.name = playlist.name
    existing_playlist.description = playlist.description

    await db.commit()
    await db.refresh(existing_playlist)
    return existing_playlist


@router.delete("/delete-playlist/{playlist_id}")
async def delete_playlist(playlist_id: int, db: DatabaseSession, user: AuthorizedUser):
    query = select(Playlist).where(
        Playlist.id == playlist_id, 
        Playlist.user_id == user.id)
    
    result = await db.exec(query)
    existing_playlist = result.first()
    if existing_playlist is None:
        raise HTTPException(status_code=404, detail="Playlist not found.")

    await db.delete(existing_playlist)
    await db.commit()
    return {"detail": "Playlist deleted successfully."} 
